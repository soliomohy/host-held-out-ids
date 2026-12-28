#!/usr/bin/env bash
# Testbed v3 impact experiments (U2): strand E's impact runs (planting/impact.py, seeds 0-9, RF / XGBoost / LightGBM,
# impact_summary.py), unchanged, on one v3 exporter's base. Settings: testbed_v3/README.md ("Analysis settings for
# v3"), roles planting/testbed_v3_roles.json. P5 (sessions 4-5) is added later as separate *_p5 runs, as in strand E.
# Usage (project root; Mac or VM):  EX=nfstream bash compute/run_impact_v3.sh      (EX = nfstream | zeek)
#   PY=... to use another interpreter; CLFS="rf xgb lgbm" (default, run one after another, all cores each).
# Resumable: impact.py skips records already in its output; planting is skipped if all 27 files are present.
# The planted files are re-made with the same arguments as the detection run, and their MD5s must equal the
# manifests of that run (committed in data/testbed_v3/planted_<EX>_detect_manifests/ or the live manifests).
set -u
cd "$(dirname "$0")/.."
EX=${EX:?set EX=nfstream or EX=zeek}
PY=${PY:-.venv/bin/python}
case $EX in
  nfstream) B=backup_runs/testbed_v3/labels; BASE="$B/balanced_s1.nfstream.csv $B/balanced_s2.nfstream.csv $B/balanced_s3.nfstream.csv";;
  zeek)     B=data/testbed_v3/zeek_fixed;    BASE="$B/balanced_s1.zeek.csv $B/balanced_s2.zeek.csv $B/balanced_s3.zeek.csv";;
  *) echo "EX must be nfstream or zeek"; exit 1;;
esac
PL=data/testbed_v3/planted_$EX
OUT=results_planted_v3/$EX/impact
mkdir -p $OUT
for f in $BASE; do [ -s "$f" ] || { echo "missing $f"; exit 1; }; done
ARGS=(--p2-addr=172.31.1.250 --p8-addrs=172.31.1.240,172.31.1.241,172.31.1.242,172.31.1.243
      '--device-re=172\.31\.1\.(2\d|[3-5]\d|6[0-6])|172\.31\.2\.(2\d|3[0-3])')
echo "START $EX $(date)"; $PY -c "import sklearn, xgboost, lightgbm, pandas, numpy as n; print('versions: sklearn', sklearn.__version__, 'xgboost', xgboost.__version__, 'lightgbm', lightgbm.__version__, 'pandas', pandas.__version__, 'numpy', n.__version__)"

# 1. planted files: keep the detection run's manifests, re-plant, and require identical MD5s
n=$(ls $PL/P*.csv 2>/dev/null | wc -l)
if [ "$n" -lt 27 ]; then
  mkdir -p $PL/.detect_manifests && cp -n $PL/*.manifest.json $PL/.detect_manifests/ 2>/dev/null
  nice -n 10 $PY planting/plant.py --base $BASE --out $PL --seed 0 "${ARGS[@]}" > $OUT/plant.log 2>&1 || { tail $OUT/plant.log; exit 1; }
  grep -q "^FAIL" $OUT/plant.log && { echo "planting failed"; exit 1; }
  $PY - "$PL" <<'EOF' || exit 1
import json, sys, glob, os
pl = sys.argv[1]; bad = 0; n = 0
for p in glob.glob(os.path.join(pl, ".detect_manifests", "*.manifest.json")):
    old = json.load(open(p)); new = json.load(open(os.path.join(pl, os.path.basename(p))))
    n += 1
    if old.get("md5") != new.get("md5"):
        bad += 1; print("MD5 differs from the detection run:", os.path.basename(p))
print(f"planted files checked against the detection run: {n}, differing: {bad}")
sys.exit(1 if bad or n < 27 else 0)
EOF
fi

# 2. impact runs, one classifier after another (each uses all cores: n_jobs=-1)
for c in ${CLFS:-rf xgb lgbm}; do
  echo "== $c $(date)"
  nice -n 10 $PY planting/impact.py --dir $PL --out $OUT/impact_$c.jsonl --clf $c --seeds 10 --roles planting/testbed_v3_roles.json \
      > $OUT/$c.log 2>&1 || { echo "$c FAILED"; tail -n 5 $OUT/$c.log; }
  tail -n 1 $OUT/$c.log
done

# 3. summary
$PY planting/impact_summary.py $OUT/impact_*.jsonl --out $OUT/summary > $OUT/summary.log 2>&1 && echo "summary written"
echo "DONE $EX $(date)"
