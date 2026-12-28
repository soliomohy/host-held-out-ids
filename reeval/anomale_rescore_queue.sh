#!/usr/bin/env bash
# Amendment A11: re-score finished Anomal-E runs on the VM that ran them (no training; replays each run's detector
# grid from its saved encoder, gate against the saved grid, then twins net of class mix). Same lists as A3.
# Restartable: a run with a .done marker is skipped.
#   mkdir -p ~/reeval/runs/anomale_rescore   # first, or tee cannot open queue.log (2026-12-08: found after launch)
#   tmux new -s rescore "bash ~/reeval/anomale_rescore_queue.sh $(bash ~/reeval/anomale_runlists.sh <alias>) 2>&1 | tee -a ~/reeval/runs/anomale_rescore/queue.log; sleep 86400"
set -u
R=~/reeval
PY=$R/venv-anomale/bin/python
NAME=NF-CSE-CIC-IDS2018-v2
CSV=$R/nf/$NAME/$NAME.csv
RUNS=$R/runs/anomale/$NAME
OUT=$R/runs/anomale_rescore/$NAME
mkdir -p $OUT
echo "=== $(date '+%F %T') $(hostname): $# runs: $*"
for P in "$@"; do
  SPLIT=$R/splits/anomale/$NAME/$P.npz
  SEED=${P##*_s}
  [ -f $SPLIT ] || { echo "--- $P: no split file, skipped"; continue; }
  [ -f $RUNS/${P}_s${SEED}_dgi.pt ] || { echo "--- $P: no saved encoder, skipped"; continue; }
  [ -f $OUT/$P.done ] && { echo "--- $P already done"; continue; }
  echo "--- $(date '+%F %T') $P (seed $SEED) start"
  START=$(date +%s)
  $PY $R/anomale_rescore.py --csv $CSV --split $SPLIT --seed $SEED --runs $RUNS --out $OUT > $OUT/$P.log 2>&1
  RC=$?
  SECS=$(( $(date +%s) - START ))
  if [ $RC -ne 0 ]; then echo "--- $P FAILED (exit $RC, ${SECS}s); last lines:"; tail -n 5 $OUT/$P.log; continue; fi
  echo "$SECS" > $OUT/$P.done
  echo "--- $(date '+%F %T') $P done in ${SECS}s; $(grep -E '^GATE' $OUT/$P.log | cut -c1-120)"
done
echo "=== $(date '+%F %T') queue finished"
