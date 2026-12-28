"""Write <csv>.dtypes.json (the column dtypes of a full pandas read) for GraphIDS's row-only reading, and check
that reading only a split's rows gives exactly the full read's rows (values, dtypes, index, column order).

Run on ids-reeval with pandas 2.3.3 (the version pinned by GraphIDS's uv.lock; venv-anomale has it):
    ~/reeval/venv-anomale/bin/python ~/reeval/graphids_dtypes.py NF-CSE-CIC-IDS2018-v2 NF-CSE-CIC-IDS2018-v3
"""
import json
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.expanduser("~/reeval"))
from rowread import dtypes_path, read_rows  # copy of GraphIDS utils/rowread.py  # noqa: E402

R = os.path.expanduser("~/reeval")
CHECK = ("own_s0", "host_s0", "ctrl_s0", "time_s0")

for name in sys.argv[1:]:
    csv = os.path.join(R, "nf", name, f"{name}.csv")
    t0 = time.time()
    full = pd.read_csv(csv)
    with open(dtypes_path(csv), "w") as f:
        json.dump({c: str(t) for c, t in full.dtypes.items()}, f, indent=1)
    print(f"{name}: {len(full)} rows, {full.shape[1]} columns, dtypes written ({round(time.time() - t0)} s)",
          dict(pd.Series([str(t) for t in full.dtypes]).value_counts()))
    for p in CHECK:
        split = os.path.join(R, "splits", "graphids", name, f"{p}.npz")
        if not os.path.exists(split):
            continue
        z = np.load(split)
        rows = np.concatenate([z["train"], z["val"], z["test"]])
        a = full.loc[np.unique(rows)]
        b = read_rows(csv, rows)
        pd.testing.assert_frame_equal(a, b, check_exact=True)
        for k in ("train", "val", "test"):  # what GraphIDS's file mode then takes
            pd.testing.assert_frame_equal(full.loc[z[k]], b.loc[z[k]], check_exact=True)
        print(f"  {p}: {len(b)} rows read alone == full read .loc[rows]  OK")
    del full
print("ALL CHECKS PASSED")
