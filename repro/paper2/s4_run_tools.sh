#!/bin/bash
# Step 4. Every tool invocation behind Paper 2's numbers (Mac unless marked VM). Run from the project root:
#   bash repro/paper2/s4_run_tools.sh            (all local runs; takes a while)
# Requires steps 1-3. Environments: .venv (idsaudit), third_party/venv_ld (leakdepth), third_party/venv_dbs (DataBadSmells).
set -u
cd "$(dirname "$0")/../.."
export PYTHONPATH=idsaudit/src
P=.venv/bin/python; C=third_party/cmp_data; A=data/audit_new
# --- idsaudit C1-C3 on the comparison samples (results_audit/cmp/*)
$P -m idsaudit.cli $C/NF-ToN-IoT.csv   --label Label --drop Attack --skip C4,C5 --out results_audit/cmp/NF-ToN-IoT
$P -m idsaudit.cli $C/NF-UNSW-NB15.csv --label Label --drop Attack --skip C4,C5 --out results_audit/cmp/NF-UNSW-NB15
$P -m idsaudit.cli $C/ToN-raw.csv      --label label --drop type   --skip C4,C5 --out results_audit/cmp/ToN-raw
$P -m idsaudit.cli $C/Edge-raw.csv     --label Attack_label --drop Attack_type --skip C4,C5 --out results_audit/cmp/Edge-raw
# --- idsaudit on the raw files (results_audit/{ton_raw,unsw_raw,botiot_raw_full})
$P -m idsaudit.cli $A/ton/Train_Test_Network_dataset/train_test_network.csv --label label --drop type --group-col src_ip --skip C5 --out results_audit/ton_raw
$P -m idsaudit.cli $A/unsw/UNSW-NB15_{1,2,3,4}.csv --names $A/unsw/NUSW-NB15_features.csv --label Label --drop attack_cat \
    --group-col srcip --time-col Stime --max-rows 400000 --skip C5 --out results_audit/unsw_raw
$P -m idsaudit.cli "$A"/botiot/5%/All\ features/UNSW_2018_IoT_Botnet_Full5pc_{1,2,3,4}.csv --label attack --drop category,subcategory \
    --group-col saddr --time-col stime --max-rows 0 --skip C4,C5 --out results_audit/botiot_raw_full
# --- idsaudit C4 with the size/class-mix control, 10 seeds (results_audit/c4ctl/*)
$P -m idsaudit.cli $C/NF-ToN-IoT.csv --label Label --drop Attack --group-col IPV4_SRC_ADDR --seeds 10 --skip C1,C2,C3,C5 --out results_audit/c4ctl/NF-ToN-IoT
$P -m idsaudit.cli $C/ToN-raw.csv --label label --drop type --group-col src_ip --seeds 10 --skip C1,C2,C3,C5 --out results_audit/c4ctl/ToN-raw
$P -m idsaudit.cli $A/unsw/UNSW-NB15_{1,2,3,4}.csv --names $A/unsw/NUSW-NB15_features.csv --label Label --drop attack_cat \
    --group-col srcip --time-col Stime --max-rows 400000 --seeds 10 --skip C1,C2,C3,C5 --out results_audit/c4ctl/UNSW-raw
# --- idsaudit on CIC-IDS2017 (results_audit/cic2017/idsaudit)
$P -m idsaudit.cli $A/cic2017/cic2017_sample400k.csv --label Label --drop src_file --group-col "Source IP" --time-col ts_fixed \
    --seeds 10 --skip C5 --out results_audit/cic2017/idsaudit
# --- leakdepth (results_audit/leakdepth/*.json)
third_party/venv_ld/bin/python third_party/run_leakdepth.py
third_party/venv_ld/bin/python repro/paper2/s6_leakdepth_dedup_check.py
third_party/venv_ld/bin/python repro/paper2/s7_leakdepth_cic2017.py
# --- DataBadSmells (third_party/cmp_results/*). The full 61-column Edge run (in run_dbs.sh) crashed after ~2 h because the
#     metadata listed text columns from the first 50,000 rows only; it was replaced by the Edge-50k run below.
bash third_party/run_dbs.sh
T=$PWD/third_party
( cd $T/cmp_results && $T/venv_dbs/bin/python $T/DataBadSmells/src/netstats.py --metadata $T/cmp_meta/Edge-50k.json \
    --results $T/cmp_results/Edge-50k --csv $T/cmp_data/Edge-50k.csv --test SingleFeatureEfficacyTest --target DDoS_UDP > $T/cmp_results/Edge-50k.log 2>&1 )
bash third_party/run_dbs_cic.sh
# --- VM runs (not executed by this script): raw Edge-IIoTset C1-C3 and the VM C1/C2 runs on NF-CSE and CIC-IoT-2023
#   VM: PYTHONPATH=idsaudit/src /opt/ids/bin/python -m idsaudit.cli $HOME/ids-new/DNN-EdgeIIoT-dataset.csv --label Attack_label \
#       --drop Attack_type --skip C4,C5 --out results/audit_edge
#   VM: compute/run_batch6.sh (10-seed host experiment), compute/run_batch7.sh (host experiment with controls)
#   VM: the C1/C2 lines of compute/run_c5.sh (NF-CSE-CIC-IDS2018, CIC-IoT-2023)
