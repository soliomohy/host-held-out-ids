#!/usr/bin/env bash
# Artifact scan on the six datasets (Paper 2). Run inside ~/ids-compute-bundle after unpacking artifact_bundle.tgz:
#   setsid nohup bash run_artifact_scan.sh > logs_scan_master.log 2>&1 < /dev/null &
# Edge-IIoTset is scanned from the RAW file (spelling of placeholders must be visible); the other five from the converted CSVs.
# Three seeds (different 50/50 splits) so the flags can be checked for stability.  Single process, one core is enough.
set -u
PY=/opt/ids/bin/python
RAW_EDGE=$HOME/ids-new/DNN-EdgeIIoT-dataset.csv
mkdir -p results/scan logs_scan
for seed in 0 1 2; do
  taskset -c 0-3 $PY -I src/artifact_scan.py --seed $seed --out results/scan/seed$seed --data \
    "NF-BoT-IoT=data/NF-BoT-IoT.csv:Label:Attack" \
    "NF-ToN-IoT=data/NF-ToN-IoT.csv:Label:Attack" \
    "NF-UNSW-NB15=data/NF-UNSW-NB15.csv:Label:Attack" \
    "NF-CSE-CIC-IDS2018=data/NF-CSE-CIC-IDS2018.csv:Label:Attack" \
    "CIC-IoT-2023=data/CIC-IoT-2023.csv:Label:Attack" \
    "Edge-IIoTset=$RAW_EDGE:Attack_label:Attack_type" > logs_scan/seed$seed.log 2>&1
  echo "seed $seed done $(date)"
done
echo ALLDONE_SCAN
