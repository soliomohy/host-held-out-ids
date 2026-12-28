#!/usr/bin/env bash
# A10a (2026-12-02): the dgl branch's own preprocessing, one seed after another, on ids-reeval (128 GB; the GPU container's
# 24 GB limit killed the full CSV read). Each seed gets its own data directory /opt/reeval/dgl_data/s<S>, the SAME
# absolute path as on the GPU container, so the cache (and graphbolt's preprocessed metadata) is valid there unchanged.
# Then copy each s<S> folder to the GPU container (see testbed / protocol note A10a) and run graphids_dgl_queue.sh there.
#   tmux new -d -s dglprep "bash ~/reeval/graphids_dgl_prep.sh 2>&1 | tee -a /opt/reeval/dgl_data/prep.log; sleep 86400"
# CSV: set CSV=... if not at the default. Restartable: a seed with .prep_done is skipped.
set -u
R=/opt/reeval
G=$R/GraphIDS-dgl
PY=${PY:-$HOME/miniforge3/envs/dgl/bin/python}
CSV=${CSV:-$HOME/reeval/nf/NF-CSE-CIC-IDS2018-v3/NF-CSE-CIC-IDS2018-v3.csv}
NAME=NF-CSE-CIC-IDS2018-v3
COMMIT=bd874661ead55a320b91c0151b2eb496e4a2ee9b
[ "$(git -C $G rev-parse HEAD)" = "$COMMIT" ] || { echo "STOP: $G is not at $COMMIT"; exit 1; }
ch=$(git -C $G status --porcelain --untracked-files=no -- . ':!scalers')
[ -z "$ch" ] || { echo "STOP: tracked files changed in $G:"; echo "$ch"; exit 1; }
[ -s "$CSV" ] || { echo "STOP: no CSV at $CSV"; exit 1; }
for S in ${SEEDS:-24 0 1 2 3 4 5 6 7 8 9}; do
  D=$R/dgl_data/s$S
  [ -e $D/.prep_done ] && { echo "--- s$S already prepared, skipped"; continue; }
  rm -rf $D/graph_data; mkdir -p $D/$NAME; ln -sfn "$CSV" $D/$NAME/$NAME.csv
  echo "--- $(date '+%F %T') prep seed $S"
  if nice -n 10 $PY ~/reeval/graphids_dgl_prep.py --clone $G --data_dir $D --seed $S > $D/prep.log 2>&1; then
    tail -n 1 $D/prep.log; du -sh $D/graph_data; touch $D/.prep_done
  else
    echo "--- prep seed $S FAILED (exit $?), see $D/prep.log"; tail -n 5 $D/prep.log
  fi
done
echo "=== $(date '+%F %T') prep finished: $(ls $R/dgl_data/s*/.prep_done 2>/dev/null | wc -l) seeds ready"
