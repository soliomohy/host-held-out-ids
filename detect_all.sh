#!/usr/bin/env bash
# Run the three tools on every planted file, apply the decision rule, compare with our table. Resumable.
# Usage: bash detect_all.sh v2|nfstream|zeek   -> work/detect_<capture>
set -eu
cd "$(dirname "$0")"
C=${1:?v2, nfstream or zeek}; PY=${PY:-.venv/bin/python}
$PY planting/detect.py run --dir work/planted_$C --out work/detect_$C --jobs "${JOBS:-4}"
$PY planting/detect.py score --dir work/planted_$C --out work/detect_$C
$PY - "$C" <<'P'
import sys, pandas as pd
r = lambda p: pd.read_csv(p, dtype=str, keep_default_na=False).set_index("file").sort_index()
c = sys.argv[1]; e, m = r(f"expected/detect_matrix_{c}.csv"), r(f"work/detect_{c}/detect_matrix.csv").reindex(columns=["dbs", "idsaudit", "leakdepth"])
m = m.reindex(e.index); d = m[e.columns].ne(e); print(f"{int((~d).sum().sum())} of {e.size} cells agree with the paper's table")
for f, t in d.stack()[lambda s: s].index: print("DIFFERENT", f, t, "paper", e.at[f, t], "yours", m.at[f, t])
sys.exit(int(d.any().any()))
P
