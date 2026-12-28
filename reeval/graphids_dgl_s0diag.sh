#!/usr/bin/env bash
# S0DIAG (2026-12-03): why does A10's own_s0 (GraphIDS dgl, NF-CSE-CIC-IDS2018-v3, seed 0) end at macro F1 0.4654 with
# threshold 0.211, while seeds 1-9 get 0.90-0.97 with thresholds 2e-5..8e-4? Hypothesis: the code's supervised threshold search
# (utils/trainers.py find_threshold: 500 even steps between the validation errors' min and max) is too coarse when one
# validation error is huge. This re-runs seed 0 UNCHANGED (same command, same env, same cached data) in a SEPARATE copy of the
# clone, with read-only diagnostics hooked in (reeval_diag.py: per-epoch validation/test error statistics, fine-grid
# threshold, arrays at the checkpoint epoch). It touches nothing of A10: not $R/GraphIDS-dgl, not $R/dgl_data, not
# $R/runs/graphids_dgl (no runs.jsonl line, no .done). Output: $R/runs/graphids_dgl_s0diag/.
#   bash graphids_dgl_s0diag.sh prep      # copy the clone and the seed-0 cache, hook the diagnostics, check the diff
#   tmux new -d -s s0diag "bash /opt/reeval/graphids_dgl_s0diag.sh run 2>&1 | tee -a /opt/reeval/runs/graphids_dgl_s0diag/queue.log; sleep 86400"
set -u
R=/opt/reeval
G=$R/GraphIDS-dgl; G2=$R/GraphIDS-dgl-s0diag
DD2=$R/dgl_data_s0diag
OUT=$R/runs/graphids_dgl_s0diag
PY=/opt/miniforge3/envs/dgl/bin/python
NAME=NF-CSE-CIC-IDS2018-v3
COMMIT=bd874661ead55a320b91c0151b2eb496e4a2ee9b
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUBLAS_WORKSPACE_CONFIG=:4096:8 WANDB_MODE=offline
mkdir -p $OUT

if [ "${1:-}" = prep ]; then
  [ "$(git -C $G rev-parse HEAD)" = "$COMMIT" ] || { echo "STOP: $G is not at $COMMIT"; exit 1; }
  [ -d $G2 ] || cp -a $G $G2
  [ -d $DD2/s0 ] || { mkdir -p $DD2; cp -a $R/dgl_data/s0 $DD2/s0; }
  rm -f $G2/checkpoints/GraphIDS_${NAME}_0.ckpt        # the copy's own seed-0 checkpoint (else the code loads it instead of training)
  cp $R/reeval_diag.py $G2/reeval_diag.py
  $PY - $G2 <<'PYEOF'
import sys
g = sys.argv[1]
def sub(path, old, new):
    s = open(path).read()
    if new in s:
        return                                   # this hook is already in place
    assert s.count(old) == 1, (path, old[:50], s.count(old))
    open(path, "w").write(s.replace(old, new))
sub(g + "/utils/trainers.py", "import time\n", "import os\nimport time\nimport reeval_diag\n")
sub(g + "/utils/trainers.py",
    "        test_f1, test_pr_auc, _, _, _ = test(\n            model, test_loader, ae_batch_size, window_size, device, threshold\n        )\n",
    "        test_f1, test_pr_auc, _te, _tl, _ = test(\n            model, test_loader, ae_batch_size, window_size, device, threshold\n        )\n"
    "        if os.environ.get(\"REEVAL_DIAG\"):\n"
    "            reeval_diag.epoch_record(epoch, val_errors, val_labels, threshold, _te, _tl, test_f1, test_pr_auc, val_pr_auc)\n")
s = open(g + "/main.py").read()
if "reeval_diag" not in s:
    old = "    precision, recall, _ = precision_recall_curve(test_labels.cpu(), errors.cpu())\n"
    assert s.count(old) == 1
    open(g + "/main.py", "w").write(s.replace(old,
        "    if os.environ.get(\"REEVAL_DIAG\"):\n        import reeval_diag\n        reeval_diag.final_dump(errors, test_labels, threshold)\n" + old))
print("hooks in place")
PYEOF
  git -C $G2 diff -- main.py utils/trainers.py > $OUT/graphids_dgl_s0diag.patch
  echo "changed tracked files: $(git -C $G2 diff --name-only -- . ':!scalers' | tr '\n' ' ')"
  echo "original clone untouched: $(git -C $G status --porcelain --untracked-files=no -- . ':!scalers' | wc -l) changed files"
  exit 0
fi

# run
[ -e $G2/reeval_diag.py ] && [ -d $DD2/s0 ] || { echo "STOP: run prep first"; exit 1; }
ch=$(git -C $G2 diff --name-only -- . ':!scalers' | tr '\n' ' ')
[ "$ch" = "main.py utils/trainers.py " ] || { echo "STOP: unexpected changes in $G2: $ch"; exit 1; }
rm -f $G2/checkpoints/GraphIDS_${NAME}_0.ckpt $OUT/val_diag.jsonl $OUT/best_epoch_arrays.npz $OUT/final_test_scores.npz
echo "--- $(date '+%F %T') $NAME s0diag (seed 0) start"
t0=$(date +%s)
(cd $G2 && REEVAL_DIAG=$OUT $PY main.py --data_dir $DD2/s0 --config configs/$NAME.yaml --seed 0) > $OUT/s0diag.log 2>&1
rc=$?
f1=$(grep -a "^Test macro F1-score:" $OUT/s0diag.log | tail -n 1 | awk '{print $NF}')
pr=$(grep -a "^Test PR-AUC:" $OUT/s0diag.log | tail -n 1 | awk '{print $NF}')
dt=$(( $(date +%s) - t0 ))
echo "--- $(date '+%F %T') s0diag exit $rc in ${dt}s; Test macro F1-score: ${f1:-?} PR-AUC: ${pr:-?}"
[ $rc -eq 0 ] && touch $OUT/s0diag.done
