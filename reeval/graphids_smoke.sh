#!/usr/bin/env bash
# CPU smoke test of the GraphIDS re-evaluation patch (split_mode file + score dump) on ids-reeval.
# Uses a small synthetic file only; touches nothing in ~/reeval/splits or ~/reeval/nf.
# Run:  cd ~/reeval && tar xzf graphids_reeval.tgz && bash graphids_smoke.sh 2>&1 | tee smoke.log
set -eu
R=~/reeval
V=$R/venv-graphids
T=$R/smoke
rm -rf $T && mkdir -p $T/data/NF-UNSW-NB15-v2 $T/splits

echo "== 1. environment (CPU wheels; GPU environment comes later on the GPU host)"
if [ ! -x $V/bin/python ]; then
  python3 -m venv $V
  $V/bin/pip -q install --upgrade pip
  $V/bin/pip -q install torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu
  $V/bin/pip -q install torch-geometric==2.7.0 scikit-learn pandas pyarrow pyyaml wandb tqdm
  $V/bin/pip -q install pyg_lib -f https://data.pyg.org/whl/torch-2.8.0+cpu.html || echo "pyg_lib not installed (PyG falls back if it can)"
fi
$V/bin/python -c "import torch, torch_geometric; print('torch', torch.__version__, 'pyg', torch_geometric.__version__)"

echo "== 2. synthetic NetFlow-like file (named NF-UNSW-NB15-v2 because GraphIDS only accepts its own names)"
$V/bin/python - <<'EOF'
import numpy as np, pandas as pd, os
rng = np.random.default_rng(0); n = 30000
hosts = [f"10.0.{i // 250}.{i % 250}" for i in range(80)]
src = rng.choice(hosts, n); dst = rng.choice(hosts[:20], n)
fam = np.where(rng.random(n) < 0.1, rng.choice(["DoS", "Exploits", "Recon"], n), "Benign")
m = fam != "Benign"; src[m] = rng.choice(hosts[:10], m.sum())
df = pd.DataFrame({"IPV4_SRC_ADDR": src, "L4_SRC_PORT": rng.integers(1024, 65535, n), "IPV4_DST_ADDR": dst,
                   "L4_DST_PORT": rng.choice([80, 443, 53], n), "PROTOCOL": rng.choice([6, 17], n),
                   "IN_BYTES": rng.integers(40, 2000, n) + 3000 * m, "OUT_BYTES": rng.integers(0, 500, n),
                   "IN_PKTS": rng.integers(1, 20, n), "OUT_PKTS": rng.integers(0, 20, n) + 15 * m,
                   "FLOW_DURATION_MILLISECONDS": rng.integers(0, 5000, n),
                   "Label": m.astype(int), "Attack": fam})
df.to_csv(os.path.expanduser("~/reeval/smoke/data/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv"), index=False)
print("rows", n, "attack share", round(m.mean(), 3))
EOF

echo "== 3. split file from prep_splits.py (host protocol, seed 0)"
~/reeval/.venv/bin/python $R/prep_splits.py --paper graphids --csv $T/data/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv \
  --name NF-UNSW-NB15-v2 --out $T/splits --seeds 0-0 --protocols host
SPLIT=$T/splits/graphids/NF-UNSW-NB15-v2/host_s0.npz

echo "== 4. patched GraphIDS, split_mode file, 2 epochs on CPU, with score dump"
cd $R/GraphIDS
$V/bin/python main.py --dataset NF-UNSW-NB15-v2 --data_dir $T/data --split_mode file --split_file $SPLIT \
  --dump_scores $T/scores_host_s0.npz --num_epochs 2 --batch_size 1024 --patience 5 --seed 0 \
  --checkpoint $T/ckpt_host_s0.ckpt

echo "== 5. same code, original stratified mode (regression check: must still run unchanged)"
$V/bin/python main.py --dataset NF-UNSW-NB15-v2 --data_dir $T/data --num_epochs 1 --batch_size 1024 --seed 24 \
  --checkpoint $T/ckpt_strat.ckpt

echo "== 6. checks on the score dump"
~/reeval/.venv/bin/python - <<EOF
import numpy as np, pandas as pd
from sklearn.metrics import f1_score, average_precision_score
d = np.load("$T/scores_host_s0.npz"); z = np.load("$SPLIT")
df = pd.read_csv("$T/data/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv")
rows, err, lab, thr = d["rows"], d["errors"], d["labels"], float(d["threshold"])
checks = {
  "every test row scored exactly once": len(rows) == len(z["test"]) and len(np.unique(rows)) == len(rows)
                                         and set(rows.tolist()) == set(z["test"].tolist()),
  "labels match the CSV rows": bool(np.array_equal(lab, df.Label.to_numpy()[rows])),
  "F1 recomputed from dump == GraphIDS F1": abs(f1_score(lab, (err > thr).astype(int), average="macro") - float(d["test_f1"])) < 1e-9,
  "PR-AUC recomputed == GraphIDS PR-AUC": abs(average_precision_score(lab, err) - float(d["test_pr_auc"])) < 1e-9,
  "no test host in training": len(set(df.IPV4_SRC_ADDR.to_numpy()[z["test"]]) & set(df.IPV4_SRC_ADDR.to_numpy()[np.concatenate([z["train"], z["val"]])])) == 0,
}
tf = np.isin(rows, z["test_tf"])
for k, v in checks.items(): print(("OK  " if v else "FAIL"), k)
print(f"twin-free subset: {tf.sum()} of {len(rows)} test edges; F1 on it = "
      f"{f1_score(lab[tf], (err[tf] > thr).astype(int), average='macro'):.4f} (synthetic data: the value means nothing)")
print("SMOKE TEST", "PASSED" if all(checks.values()) else "FAILED")
EOF
