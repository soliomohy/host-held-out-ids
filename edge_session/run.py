"""usage: run.py {full|reduced} SEED JOBS  (edge_session/PROTOCOL.md)"""
import sys, json, warnings; sys.path.insert(0, "hostcv"); sys.path.insert(0, "src")
import numpy as np
from surrogate import L
warnings.filterwarnings("ignore"); fs, s, j = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
DROP = ["udp.stream", "tcp.seq", "tcp.ack", "tcp.ack_raw", "tcp.checksum"]
X, y, m = L.load_netflow("data/hostcv/Edge-IIoTset.csv", None, 0, True, with_meta=True); X = L.feature_set(X, "core")
if fs == "reduced": X = X.drop(columns=DROP)
assert X.shape[1] == (39 if fs == "full" else 34)
idx = L.split_idx("group", y, m, s); g = m["group"].to_numpy(); yv = y.to_numpy()
b = g[yv == 0]; h, c = np.unique(b, return_counts=True); top = h[np.argsort(-c)][:3]; te = set(np.unique(g[idx[1]]))
mk = L.make_clf
L.make_clf = lambda seed: mk(seed).set_params(n_jobs=j)
for clf in ("rf", "xgb", "lgbm"):
    L.CLF = clf
    for arm, r in (("host", L.run_strict(X, y, "base", None, s, idx=idx)), ("matched", L.run_matched_random(X, y, idx, s))):
        o = dict(fs=fs, seed=s, clf=clf, arm=arm, mcc=r["mcc"], bal_acc=r["bal_acc"], auc=r["auc"], tnr=r["tnr"], tpr=r["tpr"], n_features=X.shape[1], top_benign_hosts_on_test=[int(t in te) for t in top], test_attack=float(yv[idx[1]].mean()))
        open(f"results_edge_session/{fs}_{s}.jsonl", "a").write(json.dumps(o) + "\n")
