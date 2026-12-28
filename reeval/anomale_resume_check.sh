#!/usr/bin/env bash
# A8 check: does an interrupted and resumed Anomal-E run give exactly the same model and detector grid as an
# uninterrupted one? Runs on ids-reeval on the 2% mini split of own_s13 (anomale_smoke/mini_s13.npz), 60 epochs,
# HBOS + Isolation Forest (IF draws unseeded random numbers, so it shows whether the RNG state is carried over).
#   cd ~/reeval && bash anomale_resume_check.sh 2>&1 | tee anomale_resume_check.log
set -eu
R=~/reeval; PY=$R/venv-anomale/bin/python
CSV=$R/nf/NF-CSE-CIC-IDS2018-v2/NF-CSE-CIC-IDS2018-v2.csv
S=$R/anomale_smoke/mini_s13.npz
T=$R/anomale_resume_check; rm -rf $T; mkdir -p $T/A $T/B $T/C $T/D
run() { $PY -W ignore $R/anomale_reeval.py --csv $CSV --split $S --seed 13 --epochs 60 --ckpt-every 20 \
        --detectors hbos,if --threads 8 "$@"; }
echo "== A: uninterrupted"
run --out $T/A | grep -E "^graphs|^DONE" | cut -c1-120
echo "== B: stopped after 30 epochs (last checkpoint at 20), then resumed"
run --out $T/B --stop-after 30 | grep -E "stopping|checkpoint" || true
run --out $T/B --resume | grep -E "resumed|^DONE" | cut -c1-120
echo "== C: only the finished model kept (as for the runs cut by the shutdown), then resumed"
cp $T/A/mini_s13_s13_dgi.pt $T/C/
run --out $T/C --resume | grep -E "^DONE" | cut -c1-120
echo "== D: the post-training file kept, then resumed"
cp $T/A/mini_s13_s13_posttrain.pt $T/D/
run --out $T/D --resume | grep -E "^DONE" | cut -c1-120
echo "== compare with A"
$PY - <<EOF
import json, torch
T = "$T"
def grid(d): return [json.loads(l) for l in open(f"{T}/{d}/mini_s13_s13_grid.jsonl")]
def model(d): return torch.load(f"{T}/{d}/mini_s13_s13_dgi.pt", weights_only=False)
A, MA = grid("A"), model("A")
ok = True
for d, what in (("B", "interrupted at epoch 30, resumed from the epoch-20 checkpoint"),
                ("C", "grid rerun from the saved model only (pre-A8 runs)"),
                ("D", "grid rerun from the post-training file")):
    M = model(d)
    same_model = all(torch.equal(MA[k], M[k]) for k in MA)
    G = grid(d)
    same_grid = G == A
    ndiff = sum(1 for x, y in zip(A, G) if x != y) + abs(len(A) - len(G))
    print(("OK  " if same_model else "FAIL"), d, "model identical:", same_model, "|", what)
    print(("OK  " if same_grid else "FAIL"), d, f"grid identical: {same_grid} ({len(G)} rows, {ndiff} differ)")
    ok &= same_model and same_grid
rb = [json.loads(l) for l in open(f"{T}/B/runs.jsonl")][-1]; ra = [json.loads(l) for l in open(f"{T}/A/runs.jsonl")][-1]
print("best loss / epoch A:", ra["best_loss"], ra["best_epoch"], " B:", rb["best_loss"], rb["best_epoch"])
print("RESUME CHECK", "PASSED" if ok else "FAILED")
EOF
