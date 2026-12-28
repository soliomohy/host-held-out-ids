#!/usr/bin/env bash
# Anomal-E re-evaluation script: environment, smoke test on a small real subset, and CPU timing (ids-reeval).
# Run: cd ~/reeval && bash anomale_smoke.sh 2>&1 | tee anomale_smoke.log
set -eu
R=~/reeval
V=$R/venv-anomale
CSV=$R/nf/NF-CSE-CIC-IDS2018-v2/NF-CSE-CIC-IDS2018-v2.csv
OWN=$R/splits/anomale/NF-CSE-CIC-IDS2018-v2/own_s13.npz
T=$R/anomale_smoke && mkdir -p $T

echo "== 1. environment (dgl 2.1.0 from PyPI + torch 2.1.2 CPU; data.dgl.ai is avoided, its DNS fails validation)"
if ! $V/bin/python -c "import torch, dgl, pyod, category_encoders" 2>/dev/null; then
  [ -x $V/bin/python ] || python3 -m venv $V
  $V/bin/pip -q install --upgrade pip
  $V/bin/pip -q install torch==2.1.2 --index-url https://download.pytorch.org/whl/cpu
  $V/bin/pip -q install dgl==2.1.0 torchdata==0.7.1   # dgl 2.1 imports torchdata.datapipes, removed after 0.7; 0.7.1 is torch 2.1.2's release
  $V/bin/pip -q install "numpy<2" "pandas<3" "scikit-learn<1.6" category_encoders==2.5.1.post0 pyod networkx pyyaml pydantic
fi
$V/bin/python -c "import torch, torchdata, dgl, pandas, numpy, sklearn, category_encoders, pyod; print('torch', torch.__version__, 'torchdata', torchdata.__version__, 'dgl', dgl.__version__, 'pandas', pandas.__version__, 'numpy', numpy.__version__, 'sklearn', sklearn.__version__)"

echo "== 2. small split from the real own_s13 split (2% of train and test rows; real columns, real twins)"
$V/bin/python - <<EOF
import numpy as np
z = np.load("$OWN"); rng = np.random.default_rng(0)
tr = np.sort(rng.choice(z["train"], len(z["train"]) // 50, replace=False))
te = np.sort(rng.choice(z["test"], len(z["test"]) // 50, replace=False))
np.savez("$T/mini_s13.npz", train=tr, val=np.array([], dtype=np.int64), test=te, test_tf=np.intersect1d(te, z["test_tf"]))
print("mini split: train", len(tr), "test", len(te), "twin-free", len(np.intersect1d(te, z["test_tf"])))
EOF

echo "== 3. smoke run: 20 epochs, HBOS grid only"
$V/bin/python $R/anomale_reeval.py --csv $CSV --split $T/mini_s13.npz --out $T --seed 13 --epochs 20 --detectors hbos

echo "== 4. checks"
$V/bin/python - <<EOF
import json, numpy as np, pandas as pd
d = pd.read_csv("$CSV", usecols=["IPV4_SRC_ADDR", "IPV4_DST_ADDR"])
G =[json.loads(l) for l in open("$T/mini_s13_s13_grid.jsonl")]
run = [json.loads(l) for l in open("$T/runs.jsonl")][-1]
z = np.load("$T/mini_s13.npz")
ok = {"grid has 2 views x 2 training sets x 36 settings = 144 rows": len(G) == 144,
      "every row has a score or an error": all(("f1" in g) or ("error" in g) for g in G),
      # nodes are bare IPs, so a flow with source IP = destination IP is a self-loop, kept once by to_directed()
      "test edges = 2 x test flows - self-loop flows (directed multigraph)":
          run["test_edges"] == 2 * len(z["test"]) - int((d.IPV4_SRC_ADDR.iloc[z["test"]].values == d.IPV4_DST_ADDR.iloc[z["test"]].values).sum()),
      "raw view scores one row per flow": all(g["n"] == len(z["test"]) for g in G if g["view"] == "raw" and "n" in g),
      "twin-free subsets used": all(g.get("n_tf", 0) > 0 for g in G if "n" in g)}
for k, v in ok.items(): print("OK  " if v else "FAIL", k)
best = max((g for g in G if g["view"] == "emb" and g["train_on"] == "benign" and "f1" in g), key=lambda g: g["f1"])
print("best HBOS/emb/benign on test (published procedure, 20 epochs, 2% data; value means nothing):", best)
print("ANOMALE SMOKE", "PASSED" if all(ok.values()) else "FAILED")
EOF

echo "== 5. CPU timing on the full own_s13 split: 5 epochs, no detectors (graph build + seconds per epoch)"
$V/bin/python $R/anomale_reeval.py --csv $CSV --split $OWN --out $T/timing --seed 13 --epochs 5 --detectors none
