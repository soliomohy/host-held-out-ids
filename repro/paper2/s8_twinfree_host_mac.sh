#!/bin/bash
# Step 8. Host-grouped experiment with the size/class-mix control on TWIN-FREE data (feature-vector twins removed after
# exact-row dedup: rows whose non-identifier columns and label repeat another row). Local files: NF-ToN-IoT, NF-UNSW-NB15.
# Same settings as compute/run_batch7.sh (seeds 0-9, strict baseline, noid features); outputs results_twinhost/.
cd "$(dirname "$0")/../.."
for c in rf xgb lgbm; do
  .venv/bin/python src/ids_lf.py --data data/NF-ToN-IoT.csv data/NF-UNSW-NB15.csv --max-rows 0 --seeds 10 --clf $c \
      --split group --group-control --twin-free --featsets noid --pipelines base --protocols strict \
      --out results_twinhost/A_twin_${c}.jsonl > results_twinhost/A_twin_${c}.log 2>&1
  echo "$c done $(date)"
done
echo ALLDONE_TWINHOST_MAC
