"""Checks for anomale_rescore.py that need no torch (run on the Mac): metrics vs sklearn, matched subsets vs
extra_analyses.matched, the gate, bit packing, and phase 2 on synthetic predictions."""
import json, sys, tempfile, zlib
from pathlib import Path
import numpy as np
from sklearn.metrics import f1_score, matthews_corrcoef
sys.path.insert(0, str(Path(__file__).resolve().parent))
import anomale_rescore as rs
import extra_analyses as ea

rng = np.random.default_rng(1)
bad = 0
for t in range(3000):                                       # 1. metrics, incl. degenerate cases
    n = int(rng.integers(1, 60)); y = (rng.random(n) < rng.random()).astype(int); p = (rng.random(n) < rng.random()).astype(int)
    f, m = rs.f1_mcc(*rs.counts(y, p))
    if abs(f - f1_score(y, p, average="macro", zero_division=0)) > 1e-12 or abs(m - matthews_corrcoef(y, p)) > 1e-12:
        bad += 1
print("metrics vs sklearn: mismatches", bad, "of 3000"); assert bad == 0

y = (rng.random(5000) < 0.1).astype(int); p = (rng.random(5000) < 0.15).astype(int); tf = rng.random(5000) < 0.5
seed = zlib.crc32(b"F/own_s0")                              # 2. subsets and twin effect vs extra_analyses
subs = rs.subsets(y, int(y[tf].sum()), int((y[tf] == 0).sum()), seed)
ref = ea.matched(y, p.astype(float), p, int(y[tf].sum()), int((y[tf] == 0).sum()), seed)
te = rs.twin_effect(y, p, tf, subs)
print("matched f1/mcc ours", round(te["f1_matched"], 12), round(te["mcc_matched"], 12), "extra_analyses", round(ref["f1_macro"], 12), round(ref["mcc"], 12))
assert abs(te["f1_matched"] - ref["f1_macro"]) < 1e-12 and abs(te["mcc_matched"] - ref["mcc"]) < 1e-12

old = {"detector": "hbos", "view": "emb", "train_on": "benign", "n_bins": 5, "contamination": 0.01,   # 3. gate
       "f1": 0.5, "mcc": 0.1, "f1_tf": 0.4, "mcc_tf": 0.05, "n": 10, "n_tf": 4}
new = json.loads(json.dumps(old))
assert rs.same_row(new, old)
assert not rs.same_row({**new, "f1": 0.500001}, old)
assert not rs.same_row({**new, "n_bins": 10}, old)
e_old = {"detector": "if", "view": "raw", "train_on": "all", "n_estimators": 20, "contamination": 0.2, "error": "x"}
assert rs.same_row(dict(e_old), e_old) and not rs.same_row({**e_old, "error": "y"}, e_old)
print("gate: ok")

for n in (1, 7, 8, 9, 1132131):                             # 4. bit packing
    q = (rng.random(n) < 0.3).astype(int)
    assert np.array_equal(np.unpackbits(np.packbits(q.astype(bool)))[:n].astype(int), q)
print("packing: ok")

with tempfile.TemporaryDirectory() as d:                    # 5. phase 2 end to end on synthetic predictions
    out = Path(d); n = 4001
    y = (rng.random(n) < 0.12).astype(np.int8); tf = rng.random(n) < 0.53
    ps = [(rng.random(n) < 0.2).astype(int) for _ in range(3)]
    saved = [{"detector": "pca", "view": "emb", "train_on": "benign", "n_components": k, "contamination": 0.04} for k in (5, 10, 15)]
    np.savez_compressed(out / "own_s0_s0_preds_emb.npz", y=y, rows=np.arange(n), tf=tf,
                        bits=np.stack([np.packbits(p.astype(bool)) for p in ps]), idx=np.arange(3))
    class A: seed = 0
    k = rs.analyse(A, "own_s0", saved, out, "F")
    rows = [json.loads(l) for l in open(out / "own_s0_s0_twins.jsonl")]
    sub = rs.subsets(y.astype(int), int(y[tf].sum()), int((y[tf] == 0).sum()), zlib.crc32(b"F/own_s0"))
    for r, p in zip(rows, ps):
        f_t = f1_score(y[tf], p[tf], average="macro", zero_division=0)
        f_m = np.mean([f1_score(y[i], p[i], average="macro", zero_division=0) for i in sub])
        assert abs(r["twin_f1"] - (f_t - f_m)) < 1e-12 and r["n_components"] in (5, 10, 15)
    print("phase 2:", k, "settings, twin effects match a direct sklearn computation")
print("ALL CHECKS PASSED")
