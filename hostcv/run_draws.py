"""Fresh host draws: trained models + surrogate. usage: run_draws.py NAME FIRST LAST JOBS   (PROTOCOL.md)"""
import sys, json, time, warnings
import numpy as np, pandas as pd
from sklearn.metrics import matthews_corrcoef
from surrogate import Lookup, L
from files import load
warnings.filterwarnings("ignore")
name, a, b, jobs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
X, y, g = load(name); yv = y.to_numpy(); S = Lookup(X, y, g, 1); inv = np.unique(g, return_inverse=True)[1]
XV = X.to_numpy()
with open(f"results_hostcv/draws_{name}_{a}_{b}.jsonl", "w") as f:
    for s in range(a, b + 1):
        try:
            te_h = S.draw(np.random.default_rng(s))
        except ValueError as e:
            f.write(json.dumps(dict(file=name, seed=s, status=str(e))) + "\n"); f.flush(); continue
        te = te_h[inv]; sm, un = S.score(te_h)
        r = dict(file=name, seed=s, status="ok", surrogate=sm, unseen=un, n_test=int(te.sum()), attack_share=float(yv[te].mean()))
        t = time.time()
        for c in ("rf", "xgb", "lgbm"):
            L.CLF = c; k = L.make_clf(s).set_params(n_jobs=jobs).fit(XV[~te], yv[~te])
            r[c] = float(matthews_corrcoef(yv[te], k.predict(XV[te])))
        r["sec"] = round(time.time() - t, 1); f.write(json.dumps(r) + "\n"); f.flush()
