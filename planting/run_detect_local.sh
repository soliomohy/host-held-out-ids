#!/usr/bin/env bash
# Detection runs on the Mac, one problem at a time to limit disk use (the Mac had 5.7 GB free on 2026-11-25):
# plant the problem's files, run the three tools on them, then delete their CSVs (manifests, change records, tool
# outputs and DataBadSmells samples are kept; P0_base and P0s1_base are kept for the comparisons).
# Deterministic: plant.py with seed 0 writes the same files (MD5 in the manifests) as compute/run_batch9.sh on the VM.
# Usage (project root): nohup bash planting/run_detect_local.sh > results_planted/detect_run.log 2>&1 &
set -u
cd "$(dirname "$0")/.."
PY=.venv/bin/python
# Defaults = testbed v2 (strand E). Testbed v3 (2026-12-02): set BASE, PL, OUT and PLANT_ARGS (README of testbed_v3).
BASE=${BASE:-"data/testbed_v2/balanced_s1.csv data/testbed_v2/balanced_s2.csv data/testbed_v2/balanced_s3.csv"}
PL=${PL:-data/testbed_v2/planted}
OUT=${OUT:-results_planted/detect}
PLANT_ARGS=${PLANT_ARGS:-}
mkdir -p $PL $OUT
echo "START $(date)"; df -h . | tail -1
$PY planting/plant.py --base $BASE --out $PL --seed 0 $PLANT_ARGS --only P0,P0s || exit 1
$PY planting/detect.py run --dir $PL --out $OUT --files P0_base,P0s1_base --jobs 4 || exit 1
for P in P1 P2 P3 P4 P6 P7 P8; do
  echo "== $P $(date)"
  $PY planting/plant.py --base $BASE --out $PL --seed 0 $PLANT_ARGS --only $P || exit 1
  FILES=$(cd $PL && ls ${P}_*.csv ${P}c_*.csv 2>/dev/null | sed 's/\.csv$//' | paste -sd, -)
  $PY planting/detect.py run --dir $PL --out $OUT --files "$FILES" --jobs 4 || exit 1
  for f in ${FILES//,/ }; do rm -f "$PL/$f.csv"; done
  df -h . | tail -1
done
$PY planting/detect.py score --dir $PL --out $OUT
echo "DONE $(date)"
