import sys, time
import numpy as np, pandas as pd
from surrogate import Lookup, L
name, path, fs = sys.argv[1:4]
X, y, m = L.load_netflow(path, None, 0, True, with_meta=True)
X = L.feature_set(X, fs); g = m["group"].to_numpy()
print(name, X.shape, "hosts", len(np.unique(g)), list(X.columns), flush=True)
r = pd.read_csv("results_ctrl/ctrl_long.csv"); r = r[(r.dataset == name) & (r.pipeline == "base")]
P = r.pivot(index="seed", columns="clf", values="mcc"); P["pool"] = P.mean(axis=1)
nt = r[r.clf == "rf"].set_index("seed").n_test
for bins in (None, 1, 2, 4):
    t = time.time(); S = Lookup(X, y, g, bins); t1 = time.time() - t
    out = []
    for s in range(10):
        te = S.draw(np.random.default_rng(s)); n = int((S.ha + S.hb)[te].sum())
        assert n == int(nt[s]), ("split differs", s, n, nt[s])
        out.append(S.score(te))
    o = np.array(out); t2 = (time.time() - t - t1) / 10
    print(f"bins={bins} cells={S.nc} build={t1:.1f}s draw={t2:.3f}s  corr(surrogate MCC, model):",
          {c: round(float(np.corrcoef(o[:, 0], P[c])[0, 1]), 2) for c in P}, " corr(unseen share, pool)",
          round(float(np.corrcoef(o[:, 1], P["pool"])[0, 1]), 2), "sur", np.round(o[:, 0], 2), flush=True)
print("pool", np.round(P["pool"].to_numpy(), 2))
