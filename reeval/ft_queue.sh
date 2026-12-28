#!/usr/bin/env bash
# FlowTransformer re-evaluation queue (CPU VM). 50 runs per file, UNSW-v2 first:
#   own_last (the code's LastRows at its own share; reproduction) and last10: one split, model seeds 0-9;
#   random10, host, ctrl: split seed = model seed, 0-9.
# Restartable via .done markers; a failed run is logged and the queue moves on.
#   tmux new -s ft "bash ~/reeval/ft_queue.sh 2>&1 | tee -a ~/reeval/runs/flowtransformer/queue.log; sleep 86400"
set -u
R=~/reeval
PY=$R/venv-ft/bin/python
OUT=$R/runs/flowtransformer
export FT_SRC=$R/FlowTransformer TF_CPP_MIN_LOG_LEVEL=2
mkdir -p $OUT
for NAME in NF-UNSW-NB15-v2 NF-CSE-CIC-IDS2018-v2; do
  CSV=$R/nf/$NAME/$NAME.csv; S=$R/splits/flowtransformer/$NAME; D=$OUT/$NAME; mkdir -p $D
  jobs=""
  for s in 0 1 2 3 4 5 6 7 8 9; do jobs="$jobs own_last_s0:$s"; done
  for s in 0 1 2 3 4 5 6 7 8 9; do jobs="$jobs last10_s0:$s"; done
  for p in random10 host ctrl; do for s in 0 1 2 3 4 5 6 7 8 9; do jobs="$jobs ${p}_s$s:$s"; done; done
  for j in $jobs; do
    SPLIT=${j%%:*}; SEED=${j##*:}; RUN=${SPLIT}_s$SEED
    [ -f $D/$RUN.done ] && { echo "--- $NAME $RUN already done"; continue; }
    echo "--- $(date '+%F %T') $NAME $RUN start"
    START=$(date +%s)
    $PY -W ignore $R/ft_reeval.py --csv $CSV --split $S/$SPLIT.npz --out $D --seed $SEED > $D/$RUN.log 2>&1
    RC=$?; SECS=$(( $(date +%s) - START ))
    if [ $RC -ne 0 ]; then echo "--- $NAME $RUN FAILED (exit $RC, ${SECS}s)"; tail -n 5 $D/$RUN.log; continue; fi
    echo "$SECS" > $D/$RUN.done
    echo "--- $NAME $RUN done in ${SECS}s; $(grep '^DONE' $D/$RUN.log | cut -c1-220)"
  done
done
echo "=== $(date '+%F %T') queue finished"
