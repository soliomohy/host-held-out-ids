#!/usr/bin/env bash
# Paper 2: host-grouped split WITH controls on TWIN-FREE data (exact-row dedup, then drop rows whose non-identifier columns and
# label repeat another row), seeds 0..9, strict baseline only. NF-CSE-CIC-IDS2018 (noid) and Edge-IIoTset (core).
# Run inside ~/ids-compute-bundle after unpacking batch8_bundle.tgz (replaces src/ids_lf.py; adds --twin-free):
#   setsid nohup bash compute/run_batch8.sh > logs8_master.log 2>&1 < /dev/null &
set -u
PY=/opt/ids/bin/python
OUT=results/full8
mkdir -p $OUT logs8
R="$PY src/ids_lf.py"
stream() { c=$1; cores=$2
  (
  for d in "NF-CSE-CIC-IDS2018 noid" "Edge-IIoTset core"; do
    set -- $d; ds=$1; shift
    taskset -c $cores $R --data data/$ds.csv --max-rows 0 --seeds 10 --clf $c --split group --group-control --twin-free \
        --featsets "$@" --pipelines base --protocols strict --out $OUT/A_twin_${c}_$ds.jsonl
  done
  ) > logs8/$c.log 2>&1 &
}
stream rf 0-7
stream xgb 8-15
stream lgbm 16-23
wait; echo "BATCH8 DONE $(date)"; echo ALLDONE8
