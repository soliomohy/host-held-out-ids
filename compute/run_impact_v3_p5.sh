#!/usr/bin/env bash
# Testbed v3 P5 impact runs (captured host-confined sessions 4-5), as strand E's *_p5 runs on v2:
# plant.py --only '' --captured P5_h1=<s4>:hosts_per_family=1 P5_h4=<s5>:hosts_per_family=4, then impact.py
# --files P5_h1,P5_h4. Reference P0s1_base is already in the main v3 impact records.
# rf and lgbm run where the main v3 rf/lgbm ran (ids-reeval: nfstream, reeval-6: zeek); xgb runs on the Mac with
# --xgb-base-score 0.5 (Amendment X1: every corrected xgb record from one machine and one version).
# Usage (project root):  EX=nfstream bash compute/run_impact_v3_p5.sh          (CLFS default "rf lgbm")
#                        EX=zeek CLFS=xgb PL=data/testbed_v3/planted_zeek_p5 bash compute/run_impact_v3_p5.sh
# Resumable (impact.py skips records already written). Prints the P5 files' MD5s so VM and Mac copies can be compared.
set -u
cd "$(dirname "$0")/.."
EX=${EX:?set EX=nfstream or EX=zeek}
PY=${PY:-.venv/bin/python}
CLFS=${CLFS:-rf lgbm}
case $EX in
  nfstream) B=backup_runs/testbed_v3/labels; BASE="$B/balanced_s1.nfstream.csv $B/balanced_s2.nfstream.csv $B/balanced_s3.nfstream.csv";;
  zeek)     B=data/testbed_v3/zeek_fixed;    BASE="$B/balanced_s1.zeek.csv $B/balanced_s2.zeek.csv $B/balanced_s3.zeek.csv";;
  *) echo "EX must be nfstream or zeek"; exit 1;;
esac
CAP=backup_runs/testbed_v3/labels          # sessions 4-5 (Zeek converted with the fixed zeek_flows.py)
S4=$CAP/host_confined_s4.$EX.csv; S5=$CAP/host_confined_s5.$EX.csv
PL=${PL:-data/testbed_v3/planted_$EX}
OUT=results_planted_v3/$EX/impact
mkdir -p $OUT $PL
for f in $BASE $S4 $S5; do [ -s "$f" ] || { echo "missing $f"; exit 1; }; done
echo "START P5 $EX $(date -u)"; $PY -c "import sklearn, xgboost, lightgbm, pandas, numpy as n; print('versions: sklearn', sklearn.__version__, 'xgboost', xgboost.__version__, 'lightgbm', lightgbm.__version__, 'pandas', pandas.__version__, 'numpy', n.__version__)"

if [ ! -s $PL/P5_h1.csv ] || [ ! -s $PL/P5_h4.csv ]; then
  nice -n 10 $PY planting/plant.py --base $BASE --out $PL --seed 0 --only '' \
      --captured P5_h1=$S4:hosts_per_family=1 P5_h4=$S5:hosts_per_family=4 > $OUT/plant_p5.log 2>&1 || { tail $OUT/plant_p5.log; exit 1; }
  grep -q "^FAIL" $OUT/plant_p5.log && { echo "planting failed"; tail $OUT/plant_p5.log; exit 1; }
  tail -n 3 $OUT/plant_p5.log
fi
$PY -c "import hashlib,sys; [print('md5', p, hashlib.md5(open(p,'rb').read()).hexdigest()) for p in sys.argv[1:]]" $PL/P5_h1.csv $PL/P5_h4.csv

for c in $CLFS; do
  echo "== $c $(date -u)"
  if [ "$c" = xgb ]; then o=$OUT/impact_xgb_p5_x1.jsonl; x="--xgb-base-score 0.5"; else o=$OUT/impact_${c}_p5.jsonl; x=""; fi
  nice -n 10 $PY planting/impact.py --dir $PL --out $o --clf $c --seeds 10 --roles planting/testbed_v3_roles.json \
      --files P5_h1,P5_h4 $x > $OUT/${c}_p5.log 2>&1 || { echo "$c FAILED"; tail -n 5 $OUT/${c}_p5.log; }
  tail -n 1 $OUT/${c}_p5.log; echo "records: $(wc -l < $o)"
done
echo "DONE P5 $EX $(date -u)"
