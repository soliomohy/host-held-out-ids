"""leakdepth on one planted/base testbed file (run with third_party/venv_ld/bin/python; called by detect.py).
Row-random stratified 70/30 split, seed 0 (as in the Paper 2 tool comparison). Session = capture unit; flow start is
given in seconds so that leakdepth's 300 s session unit means 300 s.
Usage: ld_one.py <file.csv> <out.json>"""
import sys
import warnings

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

import leakdepth as ld

warnings.filterwarnings("ignore")
src, out = sys.argv[1], sys.argv[2]
df = pd.read_csv(src, low_memory=False)            # pandas defaults: an empty field is missing (needed for P7)
df["ts_s"] = df.FLOW_START_MILLISECONDS / 1000.0
cm = ld.ColumnMap(label="Attack", benign="Benign", attack="Label", src="IPV4_SRC_ADDR", dst="IPV4_DST_ADDR",
                  sport="L4_SRC_PORT", dport="L4_DST_PORT", proto="PROTOCOL", time="ts_s", capture="SESSION",
                  exclude=("FLOW_START_MILLISECONDS",))
t = ld.FlowTable(df, cm, src.rsplit("/", 1)[-1])
tr, te = train_test_split(np.arange(len(t)), test_size=0.3, stratify=t.y, random_state=0)
rep = ld.audit(t, np.sort(tr), np.sort(te))
rep.to_json(out)
print("ok", len(t), [f.id for f in rep.findings][:30])
