#!/usr/bin/env bash
# Prepare every split of amendment A1 on ids-reeval (CPU only, no model). Run inside tmux:
#   cd ~/reeval && bash run_prep.sh > prep.log 2>&1
# Output: ~/reeval/splits/<paper>/<file>/<protocol>_s<seed>.npz and ~/reeval/splits/splits.jsonl
set -u
PY=~/reeval/.venv/bin/python
P=~/reeval/prep_splits.py
NF=~/reeval/nf
OUT=~/reeval/splits
echo "START $(date)"
run() { echo "== $* $(date +%T)"; $PY $P "$@" --out $OUT || echo "FAILED: $*"; }
# small files first, so problems show early
run --paper graphids        --csv $NF/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv             --name NF-UNSW-NB15-v2
run --paper graphids        --csv $NF/NF-UNSW-NB15-v3/NF-UNSW-NB15-v3.csv             --name NF-UNSW-NB15-v3
run --paper flowtransformer --csv $NF/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv             --name NF-UNSW-NB15-v2
run --paper egraphsage      --csv $NF/NF-ToN-IoT/NF-ToN-IoT.csv                       --name NF-ToN-IoT
run --paper egraphsage      --csv $NF/NF-BoT-IoT/NF-BoT-IoT.csv                       --name NF-BoT-IoT --protocols own
# large files
run --paper anomale         --csv $NF/NF-CSE-CIC-IDS2018-v2/NF-CSE-CIC-IDS2018-v2.csv --name NF-CSE-CIC-IDS2018-v2
run --paper flowtransformer --csv $NF/NF-CSE-CIC-IDS2018-v2/NF-CSE-CIC-IDS2018-v2.csv --name NF-CSE-CIC-IDS2018-v2
run --paper graphids        --csv $NF/NF-CSE-CIC-IDS2018-v2/NF-CSE-CIC-IDS2018-v2.csv --name NF-CSE-CIC-IDS2018-v2
run --paper graphids        --csv $NF/NF-CSE-CIC-IDS2018-v3/NF-CSE-CIC-IDS2018-v3.csv --name NF-CSE-CIC-IDS2018-v3
echo "DONE $(date)"
