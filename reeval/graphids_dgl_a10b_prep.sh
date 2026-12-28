#!/usr/bin/env bash
# A10b (DRAFT, 2026-12-02; used only if A10 reproduces): host and ctrl caches for the dgl branch, on ids-reeval.
# 1. A patched clone $R/GraphIDS-dgl-a10b: bd87466 + reeval/graphids_dgl_file_split.patch, nothing else.
# 2. The split files (the main-branch runs' host/ctrl seeds 0-9 and own_s0) are checked against their recorded MD5s.
# 3. Check before use: own_s0 built through the patch's file mode must hold the same data as A10a's unpatched s0
#    cache (graphids_dgl_cachecmp.py). If not, stop: nothing else is built.
# 4. host_s0-9 and ctrl_s0-9: the code's own preprocessing (graphids_dgl_prep.py, force_reload) with --split_file,
#    each into /opt/reeval/dgl_data/<tag> (the same absolute path as on the GPU container).
#   tmux new -d -s a10bprep "bash ~/reeval/graphids_dgl_a10b_prep.sh 2>&1 | tee -a /opt/reeval/dgl_data/a10b_prep.log; sleep 86400"
# Restartable: a tag with .prep_done is skipped; the check is skipped once it has passed (.a10b_check_ok).
set -u
R=/opt/reeval
G=$R/GraphIDS-dgl
G2=$R/GraphIDS-dgl-a10b
PATCH=~/reeval/graphids_dgl_file_split.patch
PY=${PY:-$HOME/miniforge3/envs/dgl/bin/python}
CSV=${CSV:-$HOME/reeval/nf/NF-CSE-CIC-IDS2018-v3/NF-CSE-CIC-IDS2018-v3.csv}
SPL=${SPL:-$HOME/reeval/splits/graphids/NF-CSE-CIC-IDS2018-v3}
NAME=NF-CSE-CIC-IDS2018-v3
COMMIT=bd874661ead55a320b91c0151b2eb496e4a2ee9b
DD=$R/dgl_data

# 1. patched clone
if [ ! -d $G2 ]; then
  git clone -q $G $G2 && git -C $G2 checkout -q $COMMIT && git -C $G2 apply $PATCH || { echo "STOP: could not make $G2"; exit 1; }
fi
[ "$(git -C $G2 rev-parse HEAD)" = "$COMMIT" ] || { echo "STOP: $G2 is not at $COMMIT"; exit 1; }
git -C $G2 apply --check -R $PATCH 2>/dev/null || { echo "STOP: $G2 does not hold exactly the patch"; exit 1; }
ch=$(git -C $G2 diff --name-only -- . ':!scalers' | tr '\n' ' ')
[ "$ch" = "main.py utils/dataloaders.py " ] || { echo "STOP: files changed in $G2: $ch"; exit 1; }
echo "patched clone OK: $COMMIT + $(md5sum < $PATCH | cut -c1-32)"

# 2. split files
(cd $(dirname $(dirname $(dirname $SPL))) && md5sum -c --quiet ~/reeval/graphids_dgl_a10b_splits.md5) \
  || { echo "STOP: split files missing or MD5 mismatch"; exit 1; }
echo "split files OK: $(wc -l < ~/reeval/graphids_dgl_a10b_splits.md5)"

prep() {   # tag seed split-file
  local D=$DD/$1
  [ -e $D/.prep_done ] && { echo "--- $1 already prepared, skipped"; return 0; }
  rm -rf $D/graph_data; mkdir -p $D/$NAME; ln -sfn "$CSV" $D/$NAME/$NAME.csv
  echo "--- $(date '+%F %T') prep $1 (seed $2, $(basename $3))"
  if nice -n 10 $PY ~/reeval/graphids_dgl_prep.py --clone $G2 --data_dir $D --seed $2 --split_file $3 > $D/prep.log 2>&1; then
    tail -n 1 $D/prep.log; du -sh $D/graph_data; touch $D/.prep_done
  else
    echo "--- prep $1 FAILED (exit $?), see $D/prep.log"; tail -n 5 $D/prep.log; return 1
  fi
}

# 3. check before use
if [ ! -e $DD/.a10b_check_ok ]; then
  [ -e $DD/s0/.prep_done ] || { echo "STOP: A10a's s0 cache is missing on this machine"; exit 1; }
  prep check_own_s0 0 $SPL/own_s0.npz || exit 1
  $PY ~/reeval/graphids_dgl_cachecmp.py $DD/s0 $DD/check_own_s0 || { echo "STOP: file mode differs from the code's own split"; exit 1; }
  touch $DD/.a10b_check_ok
fi

# 4. host and ctrl
for P in host ctrl; do for S in ${SEEDS:-0 1 2 3 4 5 6 7 8 9}; do
  prep ${P}_s$S $S $SPL/${P}_s$S.npz
done; done
echo "=== $(date '+%F %T') A10b prep finished: $(ls $DD/{host,ctrl}_s*/.prep_done 2>/dev/null | wc -l) of 20 ready"
