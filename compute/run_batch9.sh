#!/usr/bin/env bash
# Paper 2, planted-artifact validation: impact experiments (planting/impact.py), seeds 0..9, RF / XGBoost / LightGBM.
# Needs the three labelled balanced sessions in data/testbed_v2/ (balanced_s1.csv, balanced_s2.csv, balanced_s3.csv).
# Captured P5/P6 files (host_confined / time_confined sessions), if present, are copied in as P5_*.csv / P6_*.csv
# before this script runs; they are picked up automatically.
# Run inside ~/ids-compute-bundle after unpacking batch9_bundle.tgz:
#   setsid nohup bash compute/run_batch9.sh > logs9_master.log 2>&1 < /dev/null &
set -u
PY=/opt/ids/bin/python
BASE="data/testbed_v2/balanced_s1.csv data/testbed_v2/balanced_s2.csv data/testbed_v2/balanced_s3.csv"
PL=data/testbed_v2/planted
OUT=results/planted
mkdir -p $OUT logs9
for f in $BASE; do [ -s "$f" ] || { echo "missing $f"; exit 1; }; done

# 1. planted files (deterministic, seed 0; each file is verified against the base and has a manifest with its MD5)
# captured host-confined sessions (P5): 1 host per family = session 4, 4 hosts per family = session 5 (if present)
CAP=""
[ -s data/testbed_v2/host_confined_s4.csv ] && CAP="$CAP P5_h1=data/testbed_v2/host_confined_s4.csv:hosts_per_family=1"
[ -s data/testbed_v2/host_confined_s5.csv ] && CAP="$CAP P5_h4=data/testbed_v2/host_confined_s5.csv:hosts_per_family=4"
WANT=$((27 + $(echo $CAP | wc -w)))
if [ ! -s $PL/index.csv ] || [ "$(tail -n +2 $PL/index.csv | wc -l)" -lt $WANT ]; then
  $PY planting/plant.py --base $BASE --out $PL --seed 0 ${CAP:+--captured $CAP} > logs9/plant.log 2>&1 \
      || { cat logs9/plant.log; exit 1; }
fi
grep -c "^OK " logs9/plant.log 2>/dev/null; grep -q "^FAIL" logs9/plant.log 2>/dev/null && { echo "planting failed"; exit 1; }

# 2. impact runs, one stream per classifier on its own cores (resumable: rerunning skips finished records)
stream() { c=$1; cores=$2
  taskset -c $cores $PY planting/impact.py --dir $PL --out $OUT/impact_$c.jsonl --clf $c --seeds 10 \
      > logs9/$c.log 2>&1 &
}
stream rf 0-7
stream xgb 8-15
stream lgbm 16-23
wait

# 3. summary
$PY planting/impact_summary.py $OUT/impact_*.jsonl --out $OUT/summary > logs9/summary.log 2>&1
echo "BATCH9 DONE $(date)"; echo ALLDONE9
