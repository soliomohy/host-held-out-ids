#!/usr/bin/env bash
# Paper 2: host-grouped split WITH controls (random baseline + size/class-mix matched random baseline), seeds 0..9, strict baseline only.
# Run inside ~/ids-compute-bundle after unpacking batch7_bundle.tgz (replaces src/ids_lf.py):
#   setsid nohup bash compute/run_batch7.sh > logs7_master.log 2>&1 < /dev/null &
# Same datasets, feature sets and classifiers as stream A of run_batch5.sh; the 'base' grouped rows must reproduce results_step2 (check).
set -u
PY=/opt/ids/bin/python
OUT=results/full7
mkdir -p $OUT logs7
R="$PY src/ids_lf.py"
stream() { c=$1; cores=$2
  (
  for d in "NF-ToN-IoT noid" "NF-UNSW-NB15 noid" "NF-CSE-CIC-IDS2018 noid" "Edge-IIoTset core"; do
    set -- $d; ds=$1; shift
    taskset -c $cores $R --data data/$ds.csv --max-rows 0 --seeds 10 --clf $c --split group --group-control \
        --featsets "$@" --pipelines base --protocols strict --out $OUT/A_ctrl_${c}_$ds.jsonl
  done
  ) > logs7/$c.log 2>&1 &
}
stream rf 0-7
stream xgb 8-15
stream lgbm 16-23
wait; echo "BATCH7 DONE $(date)"; echo ALLDONE7
