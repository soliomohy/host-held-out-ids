#!/usr/bin/env bash
# E-GraphSAGE re-evaluation queue (the GPU container on the GPU host, GPU, plain-PyTorch backend checked in A6).
# Order: NF-ToN-IoT own_s123 (reproduction), own_s0-9, host_s0-9, ctrl_s0-9; NF-BoT-IoT own_s123, own_s0-9.
# PYTHONHASHSEED = seed (feature order, A6). Restartable via .done markers; a failed run is logged and skipped.
#   tmux new -s egs "bash /opt/reeval/egraphsage_queue.sh 2>&1 | tee -a /opt/reeval/runs/egraphsage/queue.log; sleep 86400"
set -u
R=/opt/reeval
PY=/opt/venv-egs/bin/python
OUT=$R/runs/egraphsage
mkdir -p $OUT
for NAME in NF-ToN-IoT NF-BoT-IoT; do
  CSV=$R/nf/$NAME/$NAME.csv
  D=$OUT/$NAME && mkdir -p $D
  for P in own_s123 own_s{0..9} host_s{0..9} ctrl_s{0..9}; do
    SPLIT=$R/splits/egraphsage/$NAME/$P.npz
    [ -f $SPLIT ] || continue                       # NF-BoT-IoT: own only
    [ -f $D/$P.done ] && { echo "--- $NAME $P already done"; continue; }
    SEED=${P##*_s}
    echo "--- $(date '+%F %T') $NAME $P (seed $SEED) start"
    START=$(date +%s)
    PYTHONHASHSEED=$SEED $PY -W ignore $R/egraphsage_reeval.py --csv $CSV --split $SPLIT --out $D --seed $SEED \
      --device cuda:0 --backend torch > $D/$P.log 2>&1
    RC=$?; SECS=$(( $(date +%s) - START ))
    if [ $RC -ne 0 ]; then echo "--- $NAME $P FAILED (exit $RC, ${SECS}s)"; tail -n 5 $D/$P.log; continue; fi
    echo "$SECS" > $D/$P.done
    echo "--- $NAME $P done in ${SECS}s; $(grep '^DONE' $D/$P.log | cut -c1-200)"
  done
done
echo "=== $(date '+%F %T') queue finished"
