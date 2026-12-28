"""Is the rebuilt Edge-IIoTset file the one the recorded runs used? LightGBM on seeds 0-3 against the recorded MCC."""
import json, numpy as np
from sklearn.metrics import matthews_corrcoef as M
from surrogate import Lookup, L
from files import load
rec = {r["seed"]: r["mcc"] for r in map(json.loads, open("results_ctrl/A_ctrl_lgbm_Edge-IIoTset.jsonl")) if r["pipeline"] == "base"}
X, y, g = load("Edge-IIoTset"); S = Lookup(X, y, g, 1); inv = np.unique(g, return_inverse=True)[1]; X = X.to_numpy(); y = y.to_numpy(); L.CLF = "lgbm"
for s in range(4):
    te = S.draw(np.random.default_rng(s))[inv]; k = L.make_clf(s).fit(X[~te], y[~te]); print(s, "here", round(M(y[te], k.predict(X[te])), 6), "recorded", round(rec[s], 6), flush=True)
