#!/usr/bin/env bash
# GraphIDS re-evaluation queue (the GPU container on the GPU host). Runs every split file of the given datasets, one after another.
# Order per dataset: own_s24 (reproduction), own_s0-9, host_s0-9, ctrl_s0-9, time_s0-9 (v3 files only).
# Each run: the authors' config file unchanged, --split_mode file, model seed = split seed, score dump, then
# graphids_score.py (all / twin-free / twins), then the run's graph cache is removed (it is rebuilt per split anyway).
# Restartable: a run with a .done marker is skipped. A failed run is logged and the queue moves on.
#   tmux new -s queue "bash /opt/reeval/graphids_queue.sh NF-UNSW-NB15-v3 NF-UNSW-NB15-v2 2>&1 | tee -a /opt/reeval/runs/graphids/queue.log"
set -u
R=/opt/reeval
PY=/opt/venv-graphids/bin/python
G=$R/GraphIDS
CACHE=$R/nf/pyg_graph_data
OUT=$R/runs/graphids
mkdir -p $OUT $CACHE

for NAME in "$@"; do
  CSV=nf/$NAME/$NAME.csv
  echo "=== $(date '+%F %T') $NAME: checking the CSV against graphids_transfer.md5"
  if ! (cd $R && grep -F " $CSV" graphids_transfer.md5 | md5sum -c --quiet -); then
    echo "=== $NAME: CSV missing or MD5 mismatch, dataset skipped"; continue
  fi
  D=$OUT/$NAME && mkdir -p $D
  for P in own_s24 own_s{0..9} host_s{0..9} ctrl_s{0..9} time_s{0..9}; do
    SPLIT=$R/splits/graphids/$NAME/$P.npz
    [ -f $SPLIT ] || continue                      # e.g. time on v2 files: not applicable, no split file
    [ -f $D/$P.done ] && { echo "--- $NAME $P already done"; continue; }
    SEED=${P##*_s}
    echo "--- $(date '+%F %T') $NAME $P (seed $SEED) start"
    before=$(ls $CACHE)
    START=$(date +%s)
    (cd $G && $PY main.py --config configs/$NAME.yaml --data_dir $R/nf --split_mode file --split_file $SPLIT \
        --seed $SEED --dump_scores $D/${P}_scores.npz --checkpoint $D/$P.ckpt) > $D/$P.log 2>&1
    RC=$?
    SECS=$(( $(date +%s) - START ))
    for c in $(ls $CACHE); do echo "$before" | grep -qx "$c" || rm -rf "$CACHE/$c"; done
    if [ $RC -ne 0 ] || [ ! -f $D/${P}_scores.npz ]; then
      echo "--- $NAME $P FAILED (exit $RC, ${SECS}s); last lines:"; tail -n 5 $D/$P.log; continue
    fi
    $PY $R/graphids_score.py --scores $D/${P}_scores.npz --split $SPLIT --tag $NAME/$P --out $OUT/results.jsonl \
      && echo "$SECS" > $D/$P.done
    echo "--- $NAME $P done in ${SECS}s; $(grep -E '^(Test macro|Peak GPU)' $D/$P.log | tr '\n' ' ')"
  done
done
echo "=== $(date '+%F %T') queue finished"
