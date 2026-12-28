#!/usr/bin/env bash
# Amendment L1 (planting/README.md): rerun every lgbm impact record with boost_from_average=False, on the Mac, pinned env.
# 1. check the Mac's planted copies against the manifests (MD5); 2. lgbm runs (resumable); 3. nothing else.
# Usage (project root): nohup bash compute/run_l1_mac.sh > results_l1_logs_master.log 2>&1 &
set -u
cd "$(dirname "$0")/.."
PY=.venv/bin/python
L=results_l1_logs; mkdir -p $L
check() {  # planted dir, reference manifest dir, [file glob]
  $PY - "$1" "$2" "${3:-P*.manifest.json}" <<'P' || exit 1
import json, sys, glob, os, hashlib
new, ref, pat = sys.argv[1], sys.argv[2], sys.argv[3]; bad = n = 0
for p in sorted(glob.glob(os.path.join(ref, pat))):
    m = json.load(open(p)); f = os.path.join(new, m["file"]); n += 1
    h = hashlib.md5(open(f, "rb").read()).hexdigest() if os.path.exists(f) else "missing"
    if h != m["md5"]: bad += 1; print("MD5 MISMATCH", f, h, m["md5"])
print(f"{new}: {n} files checked against {ref}, mismatches {bad}"); sys.exit(1 if bad or n == 0 else 0)
P
}
echo "START $(date -u)"; $PY -c "import lightgbm, sklearn, numpy, pandas; print('versions: lightgbm', lightgbm.__version__, 'sklearn', sklearn.__version__, 'numpy', numpy.__version__, 'pandas', pandas.__version__)"
B2=data/testbed_v2; V3=data/testbed_v3
check $B2/planted_x1 $B2/planted
check $V3/planted_nfstream $V3/planted_nfstream
check $V3/planted_zeek_x1 $V3/planted_zeek "P[0-46-9]*.manifest.json"   # P5 lives in planted_zeek_p5 (checked below)
check $V3/planted_nfstream_p5 $V3/planted_nfstream "P5_*.manifest.json"
check $V3/planted_zeek_p5 $V3/planted_zeek "P5_*.manifest.json"
echo "planted files OK $(date -u)"
A="--clf lgbm --seeds 10 --lgbm-no-boost-from-average"
R3="--roles planting/testbed_v3_roles.json"
files() { $PY -c "import json,sys;print(','.join(sorted({json.loads(l)['file'] for l in open(sys.argv[1])})))" "$1"; }
V2FILES=$(files results_planted/impact_lgbm.jsonl)
NFFILES=$(files results_planted_v3/nfstream/impact/impact_lgbm.jsonl)
ZFILES=$(files results_planted_v3/zeek/impact/impact_lgbm.jsonl)
run() { echo "== $1 $(date -u)"; shift; $PY planting/impact.py "$@" > $L/$LOG.log 2>&1; tail -n 1 $L/$LOG.log; }
LOG=v2_lgbm;     run v2     --dir $B2/planted_x1 --out results_planted/impact_lgbm_l1.jsonl $A --files "$V2FILES"
LOG=v2_lgbm_p5;  run v2p5   --dir $B2/planted_x1 --out results_planted/impact_lgbm_p5_l1.jsonl $A --files P5_h1,P5_h4
LOG=nf_lgbm_p5;  run nfp5   --dir $V3/planted_nfstream_p5 --out results_planted_v3/nfstream/impact/impact_lgbm_p5_l1.jsonl $A $R3 --files P5_h1,P5_h4
LOG=zeek_lgbm_p5; run zeekp5 --dir $V3/planted_zeek_p5 --out results_planted_v3/zeek/impact/impact_lgbm_p5_l1.jsonl $A $R3 --files P5_h1,P5_h4
LOG=nf_lgbm;     run nf     --dir $V3/planted_nfstream --out results_planted_v3/nfstream/impact/impact_lgbm_l1.jsonl $A $R3 --files "$NFFILES"
LOG=zeek_lgbm;   run zeek   --dir $V3/planted_zeek_x1 --out results_planted_v3/zeek/impact/impact_lgbm_l1.jsonl $A $R3 --files "$ZFILES"
echo "L1 DONE $(date -u)"
