"""Step 6 (run with third_party/venv_ld/bin/python). leakdepth overlap on NF-ToN-IoT and NF-UNSW-NB15 after the same exact-row
deduplication our experiments apply. Usage: third_party/venv_ld/bin/python repro/paper2/s6_leakdepth_dedup_check.py"""
import warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd, leakdepth as ld
from sklearn.model_selection import train_test_split
ROOT = Path(__file__).resolve().parents[2]
NF = dict(label="Attack", benign="Benign", attack="Label", src="IPV4_SRC_ADDR", dst="IPV4_DST_ADDR", sport="L4_SRC_PORT",
          dport="L4_DST_PORT", proto="PROTOCOL")
for n in ["NF-ToN-IoT", "NF-UNSW-NB15"]:
    df = pd.read_csv(ROOT / f"third_party/cmp_data/{n}.csv"); d2 = df.drop_duplicates().reset_index(drop=True)
    t = ld.FlowTable(d2, ld.ColumnMap(**NF), n)
    tr, te = train_test_split(np.arange(len(t)), test_size=0.3, stratify=t.y, random_state=0)
    rep = ld.audit(t, np.sort(tr), np.sort(te))
    print(n, f"raw {len(df):,} -> deduplicated {len(d2):,}")
    for r in rep.results["split_overlap"]:
        print(f"   {r['unit']:9s} {r['overlap_share']:.2%}")
