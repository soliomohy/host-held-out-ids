#!/usr/bin/env bash
# LUCID re-evaluation queue (A9, dataset D2), CPU on reeval-4. 40 runs: own, time, host, ctrl x seeds 0-9.
# Step 0 runs lucid_precheck.py once (no training) and stops unless it says ok (see that script's gate).
# Restartable: a run with <tag>.done, or a <tag>.json recorded as "not applicable", is skipped; a failed run is
# logged and the queue moves on.
#   tmux new -s lucid "bash ~/reeval/lucid_queue.sh 2>&1 | tee -a ~/lucid_runs/queue.log; sleep 86400"
# Trace files can be overridden: CIC=... CSE=... bash ~/reeval/lucid_queue.sh
set -u
R=~/reeval; L=$R/lucid-ddos; PY=~/miniconda3/envs/lucid/bin/python
OUT=${OUT:-~/lucid_runs}
CIC=${CIC:-~/lucid_data/cic2017_parse/100t-100n-DOS2017-preprocess.data}
CSE=${CSE:-~/lucid_data/cse2018_parse/100t-100n-DOS2018-preprocess.data}
export TF_CPP_MIN_LOG_LEVEL=2
mkdir -p $OUT
for f in "$CIC" "$CSE"; do [ -s "$f" ] || { echo "missing trace file: $f"; exit 1; }; done
TR="--trace CIC2017=$CIC --trace CSE2018=$CSE --host-trace CSE2018"

if [ ! -f $OUT/precheck.json ]; then
  echo "--- $(date '+%F %T') precheck"
  ( cd $L && $PY $R/lucid_precheck.py --lucid $L $TR --out $OUT/precheck.json ) > $OUT/precheck.log 2>&1 \
    || { echo "precheck FAILED"; tail -n 20 $OUT/precheck.log; exit 1; }
  cat $OUT/precheck.log
fi
grep -q '"ok": true' $OUT/precheck.json || { echo "precheck says STOP (see $OUT/precheck.log); nothing trained"; exit 1; }

for p in own time host ctrl; do
  for s in 0 1 2 3 4 5 6 7 8 9; do
    RUN=${p}_s$s
    [ -f $OUT/$RUN.done ] && { echo "--- $RUN already done"; continue; }
    grep -qs '"status": "not applicable"' $OUT/$RUN.json && { echo "--- $RUN recorded as not applicable"; continue; }
    echo "--- $(date '+%F %T') $RUN start"
    START=$(date +%s)
    ( cd $L && $PY -W ignore $R/lucid_reeval.py --lucid $L $TR --proto $p --seed $s --out $OUT ) > $OUT/$RUN.log 2>&1
    RC=$?; SECS=$(( $(date +%s) - START ))
    if [ $RC -ne 0 ]; then echo "--- $RUN FAILED (exit $RC, ${SECS}s)"; tail -n 5 $OUT/$RUN.log; continue; fi
    echo "--- $RUN finished in ${SECS}s; $(grep -E '^(DONE|NOT APPLICABLE|\{)' $OUT/$RUN.log | tail -n 1 | cut -c1-220)"
  done
done
echo "=== $(date '+%F %T') queue finished"
