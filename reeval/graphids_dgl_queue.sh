#!/usr/bin/env bash
# Amendment A10 (2026-12-02): GraphIDS on the authors' DGL implementation (branch dgl, bd87466, UNPATCHED),
# NF-CSE-CIC-IDS2018-v3, own split, seed 24 first (reported separately), then seeds 0-9.
# Each run: the README's command with --seed S, the config file unchanged. A10a (2026-12-02): the seed's data (20%
# sample, 80/10/10 split, scaler, graphs) is built by the code's own preprocessing on ids-reeval with --reload_dataset
# semantics (graphids_dgl_prep.sh) in /opt/reeval/dgl_data/s<S> and copied here; this run loads that cache (no CSV
# read, so no --reload_dataset here, which would rebuild it). The seed's old checkpoint is removed first (the code loads an existing checkpoint instead of
# training). Score = the run's printed "Test macro F1-score" / "Test PR-AUC". Runs in the GPU container on the GPU host.
# Restartable: a run with a .done marker is skipped; a failed run is logged and the queue moves on.
#   tmux new -d -s dgl "bash /opt/reeval/graphids_dgl_queue.sh 2>&1 | tee -a /opt/reeval/runs/graphids_dgl/queue.log; sleep 86400"
# Seeds can be limited for a first check: SEEDS="24" bash graphids_dgl_queue.sh
set -u
R=/opt/reeval
G=$R/GraphIDS-dgl                      # git clone -b dgl, checked out at bd87466
DD=$R/dgl_data                         # per seed: $DD/s<S>/graph_data/NF-CSE-CIC-IDS2018-v3_0_2 (A10a, copied from ids-reeval)
OUT=$R/runs/graphids_dgl
PY=/opt/miniforge3/envs/dgl/bin/python
NAME=NF-CSE-CIC-IDS2018-v3
COMMIT=bd874661ead55a320b91c0151b2eb496e4a2ee9b
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUBLAS_WORKSPACE_CONFIG=:4096:8 WANDB_MODE=offline
mkdir -p $OUT

# The code must be the authors' commit, unchanged. scalers/ is excluded: --reload_dataset deletes and rewrites
# scalers/scaler_<name>.pkl, a tracked file, by design.
[ "$(git -C $G rev-parse HEAD)" = "$COMMIT" ] || { echo "STOP: $G is not at $COMMIT"; exit 1; }
ch=$(git -C $G status --porcelain --untracked-files=no -- . ':!scalers')
[ -z "$ch" ] || { echo "STOP: tracked files changed in $G:"; echo "$ch"; exit 1; }

for S in ${SEEDS:-24 0 1 2 3 4 5 6 7 8 9}; do
  T=own_s$S
  [ -e $OUT/$T.done ] && { echo "--- $T already done, skipped"; continue; }
  D=$DD/s$S; C=$D/graph_data/${NAME}_0_2
  ok=1; for p in train_benign val test; do for f in metadata.yaml edges.npy node_features.npy edge_features.npy labels.npy; do
    [ -s $C/$p/$f ] || ok=0; done; done
  [ -e $D/.prep_done ] && [ $ok = 1 ] || { echo "--- $T: no complete cache in $C (prepare on ids-reeval and copy), skipped"; continue; }
  rm -f $G/checkpoints/GraphIDS_${NAME}_$S.ckpt
  echo "--- $(date '+%F %T') $NAME $T (seed $S) start"
  t0=$(date +%s)
  (cd $G && $PY main.py --data_dir $D --config configs/$NAME.yaml --seed $S) > $OUT/$T.log 2>&1
  rc=$?
  f1=$(grep -a "^Test macro F1-score:" $OUT/$T.log | tail -n 1 | awk '{print $NF}')
  pr=$(grep -a "^Test PR-AUC:" $OUT/$T.log | tail -n 1 | awk '{print $NF}')
  mem=$(grep -a "^Peak GPU memory usage:" $OUT/$T.log | tail -n 1 | awk '{print $(NF-1)}')
  dt=$(( $(date +%s) - t0 ))
  if [ $rc -eq 0 ] && [ -n "$f1" ] && [ -n "$pr" ]; then
    printf '{"tag": "%s", "seed": %s, "dataset": "%s", "commit": "%s", "prep": "ids-reeval (A10a)", "test_macro_f1": %s, "test_pr_auc": %s, "peak_gpu_mb": %s, "seconds": %s}\n' \
      "$T" "$S" "$NAME" "$COMMIT" "$f1" "$pr" "${mem:-null}" "$dt" >> $OUT/runs.jsonl
    touch $OUT/$T.done
    echo "--- $NAME $T done in ${dt}s; Test macro F1-score: $f1 PR-AUC: $pr peak GPU MB: ${mem:-?}"
  else
    echo "--- $NAME $T FAILED (exit $rc, ${dt}s; 137 = killed, usually memory), see $OUT/$T.log"
    tail -n 5 $OUT/$T.log
  fi
done
echo "=== $(date '+%F %T') queue finished: $(ls $OUT/*.done 2>/dev/null | wc -l) runs done"
