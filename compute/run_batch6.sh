#!/usr/bin/env bash
# Paper 2: grouped-host split, extra seeds 3..9 (seeds 0..2 already exist in results_step2/A_group_*).
# Run inside ~/ids-compute-bundle after copying the new src/ids_lf.py:
#   setsid nohup bash run_batch6.sh > logs6_master.log 2>&1 < /dev/null &
# Same settings as stream A of run_batch5.sh; seeds are the outer loop so partial files hold complete seeds.
set -u
PY=/opt/ids/bin/python
OUT=results/full6
mkdir -p $OUT logs6
R="$PY src/ids_lf.py"
stream() { c=$1; cores=$2
  (
  for d in "NF-ToN-IoT noid" "NF-UNSW-NB15 noid" "NF-CSE-CIC-IDS2018 noid" "Edge-IIoTset core"; do
    set -- $d; ds=$1; shift
    taskset -c $cores $R --data data/$ds.csv --max-rows 0 --seed-start 3 --seeds 10 --clf $c --split group \
        --featsets "$@" --pipelines base sel out --out $OUT/A_group_${c}_$ds.jsonl
  done
  ) > logs6/$c.log 2>&1 &
}
stream rf 0-7
stream xgb 8-15
stream lgbm 16-23
wait; echo "BATCH6 DONE $(date)"; echo ALLDONE6
