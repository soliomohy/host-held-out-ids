"""Trained models on random stratified splits (truth for T2 on the six files). usage: random_side.py NAME SEED JOBS"""
import sys, json, warnings; import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import matthews_corrcoef
from surrogate import L; from files import load
warnings.filterwarnings("ignore"); n, s, j = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
X, y, g = load(n); X, y = X.to_numpy(), y.to_numpy(); tr, te = train_test_split(np.arange(len(y)), test_size=.3, stratify=y, random_state=s)
r = dict(file=n, seed=s)
for c in ("rf", "xgb", "lgbm"):
    L.CLF = c; r[c] = float(matthews_corrcoef(y[te], L.make_clf(s).set_params(n_jobs=j).fit(X[tr], y[tr]).predict(X[te])))
open("results_hostcv/random_side.jsonl", "a").write(json.dumps(r) + "\n")
