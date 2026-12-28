import time, json, numpy as np
from sklearn.metrics import matthews_corrcoef as M
from surrogate import L
X, y, m = L.load_netflow("data/NF-ToN-IoT.csv", None, 0, True, with_meta=True); X = L.feature_set(X, "noid")
tr, te = L.split_idx("group", y, m, 0)
for c in ("xgb", "lgbm", "rf"):
    L.CLF = c; t = time.time(); k = L.make_clf(0).fit(X.iloc[tr], y.iloc[tr]); p = k.predict(X.iloc[te])
    rec = [json.loads(l) for l in open(f"results_ctrl/A_ctrl_{c}_NF-ToN-IoT.jsonl")]
    r = [q["mcc"] for q in rec if q["seed"] == 0 and q["pipeline"] == "base"][0]
    print(c, "here", round(M(y.iloc[te], p), 6), "recorded", round(r, 6), f"{time.time()-t:.0f}s", flush=True)
