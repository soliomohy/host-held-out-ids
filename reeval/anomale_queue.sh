#!/usr/bin/env bash
# Anomal-E re-evaluation queue on one CPU VM (ids-reeval or its clones on server6-8).
# Runs the given split stems of NF-CSE-CIC-IDS2018-v2 one after another with the full published procedure
# (4000 DGI epochs, every detector setting scored). Model seed = split seed (own_s13 -> 13).
# Restartable: a run with a .done marker is skipped; a failed run is logged and the queue moves on.
#   tmux new -s anomale "bash ~/reeval/anomale_queue.sh own_s13 own_s0 host_s0 ctrl_s0 2>&1 | tee -a ~/reeval/runs/anomale/queue.log; sleep 86400"
set -u
R=~/reeval
PY=$R/venv-anomale/bin/python
NAME=NF-CSE-CIC-IDS2018-v2
CSV=$R/nf/$NAME/$NAME.csv
OUT=$R/runs/anomale/$NAME
mkdir -p $OUT
echo "=== $(date '+%F %T') $(hostname): $# runs: $*"
for P in "$@"; do
  SPLIT=$R/splits/anomale/$NAME/$P.npz
  [ -f $SPLIT ] || { echo "--- $P: no split file, skipped"; continue; }
  [ -f $OUT/$P.done ] && { echo "--- $P already done"; continue; }
  SEED=${P##*_s}
  echo "--- $(date '+%F %T') $P (seed $SEED) start"
  START=$(date +%s)
  $PY $R/anomale_reeval.py --csv $CSV --split $SPLIT --out $OUT --seed $SEED --resume >> $OUT/$P.log 2>&1   # A8: resume; log appended
  RC=$?
  SECS=$(( $(date +%s) - START ))
  if [ $RC -ne 0 ]; then echo "--- $P FAILED (exit $RC, ${SECS}s); last lines:"; tail -n 5 $OUT/$P.log; continue; fi
  echo "$SECS" > $OUT/$P.done
  echo "--- $(date '+%F %T') $P done in ${SECS}s; $(grep -E '^DONE' $OUT/$P.log | cut -c1-160)"
done
echo "=== $(date '+%F %T') queue finished"
