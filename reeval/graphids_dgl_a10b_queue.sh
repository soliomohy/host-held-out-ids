#!/usr/bin/env bash
# A10b (DRAFT, 2026-12-02): GraphIDS dgl branch, NF-CSE-CIC-IDS2018-v3, host_s0-9 then ctrl_s0-9, on the GPU container.
# Runs ONLY if A10 reproduced: it reads A10's runs.jsonl and stops unless own_s0-9 are all done with a mean macro F1
# of at least 92.34 (A10's rule). Code: the patched clone $R/GraphIDS-dgl-a10b (bd87466 + graphids_dgl_file_split.patch,
# checked as in the prep script). The data come from caches built on ids-reeval by graphids_dgl_a10b_prep.sh and
# copied by graphids_dgl_copy.sh (DIRS=host_s0..ctrl_s9), so the patch's dataloader part is not used here; the only
# active change is main.py's score dump (REEVAL_DUMP: test errors, labels, threshold). Each run: the README's command
# with --seed S (= the split seed, as in the main-branch runs), the config unchanged, no --reload_dataset; the seed's
# checkpoint is removed first (the code loads an existing one instead of training). After a run that succeeded,
# the run's cache is removed here (it stays on ids-reeval). Restartable: a run with a .done marker is skipped.
#   tmux new -d -s a10b "bash /opt/reeval/graphids_dgl_a10b_queue.sh 2>&1 | tee -a /opt/reeval/runs/graphids_dgl_a10b/queue.log; sleep 86400"
set -u
R=/opt/reeval
G2=$R/GraphIDS-dgl-a10b
PATCH=$R/graphids_dgl_file_split.patch
DD=$R/dgl_data
A10=$R/runs/graphids_dgl/runs.jsonl
OUT=$R/runs/graphids_dgl_a10b
PY=/opt/miniforge3/envs/dgl/bin/python
NAME=NF-CSE-CIC-IDS2018-v3
COMMIT=bd874661ead55a320b91c0151b2eb496e4a2ee9b
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUBLAS_WORKSPACE_CONFIG=:4096:8 WANDB_MODE=offline
mkdir -p $OUT

# gate: A10 must have reproduced
$PY - "$A10" <<'PYEOF' || exit 1
import json, sys
f1 = {}
for l in open(sys.argv[1]):
    r = json.loads(l)
    if r["tag"] in {f"own_s{s}" for s in range(10)}:
        f1[r["tag"]] = 100 * r["test_macro_f1"]
if len(f1) < 10:
    print(f"STOP: A10 has {len(f1)} of 10 seeds; A10b waits for the verdict"); sys.exit(1)
m = sum(f1.values()) / 10
if m < 92.34:
    print(f"STOP: A10 not reproduced (mean {m:.2f} < 92.34); by A10, no further dgl runs"); sys.exit(1)
print(f"A10 reproduced (mean {m:.2f} >= 92.34): A10b may run")
PYEOF

# patched clone (made here from the A10 clone if missing), exactly the patch
if [ ! -d $G2 ]; then
  git clone -q $R/GraphIDS-dgl $G2 && git -C $G2 checkout -q $COMMIT && git -C $G2 apply $PATCH || { echo "STOP: could not make $G2"; exit 1; }
fi
[ "$(git -C $G2 rev-parse HEAD)" = "$COMMIT" ] || { echo "STOP: $G2 is not at $COMMIT"; exit 1; }
git -C $G2 apply --check -R $PATCH 2>/dev/null || { echo "STOP: $G2 does not hold exactly the patch"; exit 1; }
ch=$(git -C $G2 diff --name-only -- . ':!scalers' | tr '\n' ' ')
[ "$ch" = "main.py utils/dataloaders.py " ] || { echo "STOP: files changed in $G2: $ch"; exit 1; }

for P in host ctrl; do for S in ${SEEDS:-0 1 2 3 4 5 6 7 8 9}; do
  T=${P}_s$S
  [ -e $OUT/$T.done ] && { echo "--- $T already done, skipped"; continue; }
  D=$DD/$T; C=$D/graph_data/${NAME}_0_2
  ok=1; for p in train_benign val test; do for f in metadata.yaml edges.npy node_features.npy edge_features.npy labels.npy; do
    [ -s $C/$p/$f ] || ok=0; done; done
  [ -e $D/.prep_done ] && [ $ok = 1 ] || { echo "--- $T: no complete cache in $C (prepare on ids-reeval and copy), skipped"; continue; }
  rm -f $G2/checkpoints/GraphIDS_${NAME}_$S.ckpt
  echo "--- $(date '+%F %T') $NAME $T (seed $S) start"
  t0=$(date +%s)
  (cd $G2 && REEVAL_DUMP=$OUT/${T}_scores.npz $PY main.py --data_dir $D --config configs/$NAME.yaml --seed $S) > $OUT/$T.log 2>&1
  rc=$?
  f1=$(grep -a "^Test macro F1-score:" $OUT/$T.log | tail -n 1 | awk '{print $NF}')
  pr=$(grep -a "^Test PR-AUC:" $OUT/$T.log | tail -n 1 | awk '{print $NF}')
  mem=$(grep -a "^Peak GPU memory usage:" $OUT/$T.log | tail -n 1 | awk '{print $(NF-1)}')
  dt=$(( $(date +%s) - t0 ))
  if [ $rc -eq 0 ] && [ -n "$f1" ] && [ -n "$pr" ] && [ -s $OUT/${T}_scores.npz ]; then
    printf '{"tag": "%s", "protocol": "%s", "seed": %s, "dataset": "%s", "commit": "%s", "patch": "graphids_dgl_file_split.patch", "prep": "ids-reeval (A10b)", "test_macro_f1": %s, "test_pr_auc": %s, "peak_gpu_mb": %s, "seconds": %s}\n' \
      "$T" "$P" "$S" "$NAME" "$COMMIT" "$f1" "$pr" "${mem:-null}" "$dt" >> $OUT/runs.jsonl
    touch $OUT/$T.done; rm -rf $D/graph_data
    echo "--- $NAME $T done in ${dt}s; Test macro F1-score: $f1 PR-AUC: $pr peak GPU MB: ${mem:-?}"
  else
    echo "--- $NAME $T FAILED (exit $rc, ${dt}s; 137 = killed, usually memory), see $OUT/$T.log"
    tail -n 5 $OUT/$T.log
  fi
done; done
echo "=== $(date '+%F %T') A10b queue finished: $(ls $OUT/*.done 2>/dev/null | wc -l) of 20 runs done"
