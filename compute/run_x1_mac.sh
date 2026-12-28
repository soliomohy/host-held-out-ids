#!/usr/bin/env bash
# Amendment X1 (planting/README.md): rerun every xgb impact record with base_score=0.5, on the Mac, pinned env.
# 1. re-plant v2 and v3-Zeek where the planted CSVs are not on the Mac; every MD5 must equal the existing manifests;
#    v3-nfstream's local CSVs are checked against their manifests. 2. xgb runs (resumable). 3. nothing else.
set -u
cd "$(dirname "$0")/.."
PY=.venv/bin/python
L=results_x1_logs; mkdir -p $L
check() {  # planted dir, reference manifest dir
  $PY - "$1" "$2" <<'P' || exit 1
import json, sys, glob, os, hashlib
new, ref = sys.argv[1], sys.argv[2]; bad = n = 0
for p in sorted(glob.glob(os.path.join(ref, "P*.manifest.json"))):
    m = json.load(open(p)); f = os.path.join(new, m["file"]); n += 1
    h = hashlib.md5(open(f, "rb").read()).hexdigest() if os.path.exists(f) else "missing"
    if h != m["md5"]: bad += 1; print("MD5 MISMATCH", f, h, m["md5"])
print(f"{new}: {n} files checked against {ref}, mismatches {bad}"); sys.exit(1 if bad or n == 0 else 0)
P
}
echo "START $(date -u)"
check data/testbed_v3/planted_nfstream data/testbed_v3/planted_nfstream
B2=data/testbed_v2
[ -s data/testbed_v2/planted_x1/index.csv ] || $PY planting/plant.py --base $B2/balanced_s1.csv $B2/balanced_s2.csv $B2/balanced_s3.csv \
   --out $B2/planted_x1 --seed 0 --captured P5_h1=$B2/host_confined_s4.csv:hosts_per_family=1 P5_h4=$B2/host_confined_s5.csv:hosts_per_family=4 > $L/plant_v2.log 2>&1 || { tail $L/plant_v2.log; exit 1; }
check $B2/planted_x1 $B2/planted
Z=data/testbed_v3/zeek_fixed
[ -s data/testbed_v3/planted_zeek_x1/index.csv ] || $PY planting/plant.py --base $Z/balanced_s1.zeek.csv $Z/balanced_s2.zeek.csv $Z/balanced_s3.zeek.csv \
   --out data/testbed_v3/planted_zeek_x1 --seed 0 --p2-addr=172.31.1.250 --p8-addrs=172.31.1.240,172.31.1.241,172.31.1.242,172.31.1.243 \
   '--device-re=172\.31\.1\.(2\d|[3-5]\d|6[0-6])|172\.31\.2\.(2\d|3[0-3])' > $L/plant_zeek.log 2>&1 || { tail $L/plant_zeek.log; exit 1; }
check data/testbed_v3/planted_zeek_x1 data/testbed_v3/planted_zeek
echo "planted files OK $(date -u)"
V2FILES=$($PY -c "import json;print(','.join(sorted({json.loads(l)['file'] for l in open('results_planted/impact_xgb.jsonl')})))")
$PY planting/impact.py --dir $B2/planted_x1 --out results_planted/impact_xgb_x1.jsonl --clf xgb --seeds 10 --xgb-base-score 0.5 --files "$V2FILES" > $L/v2_xgb.log 2>&1; tail -n 1 $L/v2_xgb.log
$PY planting/impact.py --dir $B2/planted_x1 --out results_planted/impact_xgb_p5_x1.jsonl --clf xgb --seeds 10 --xgb-base-score 0.5 --files P5_h1,P5_h4 > $L/v2_xgb_p5.log 2>&1; tail -n 1 $L/v2_xgb_p5.log
$PY planting/impact.py --dir data/testbed_v3/planted_nfstream --out results_planted_v3/nfstream/impact/impact_xgb_x1.jsonl --clf xgb --seeds 10 --xgb-base-score 0.5 --roles planting/testbed_v3_roles.json > $L/nf_xgb.log 2>&1; tail -n 1 $L/nf_xgb.log
$PY planting/impact.py --dir data/testbed_v3/planted_zeek_x1 --out results_planted_v3/zeek/impact/impact_xgb_x1.jsonl --clf xgb --seeds 10 --xgb-base-score 0.5 --roles planting/testbed_v3_roles.json > $L/zeek_xgb.log 2>&1; tail -n 1 $L/zeek_xgb.log
echo "X1 DONE $(date -u)"
