"""T2: surrogate host gap (no model trained). usage: warn.py LABEL FILE"""
import sys, json
import numpy as np
from sklearn.model_selection import train_test_split
from surrogate import Lookup, coarsen, mcc
from files import load
import pandas as pd
lab, f = sys.argv[1:3]; X, y, g = load(f); yv = y.to_numpy()
cell = pd.DataFrame(coarsen(X, 1)).groupby(list(range(X.shape[1])), sort=False).ngroup().to_numpy(); nc = cell.max() + 1
rnd = []
for s in range(10):
    tr, te = train_test_split(np.arange(len(yv)), test_size=.3, stratify=yv, random_state=s)
    A = np.bincount(cell[tr], weights=yv[tr], minlength=nc); N = np.bincount(cell[tr], minlength=nc)
    p = np.where(N == 0, A.sum() > N.sum() - A.sum(), A > N - A)[cell[te]]; t = yv[te] == 1
    rnd.append(mcc((p & t).sum(), (p & ~t).sum(), (~p & t).sum(), (~p & ~t).sum()))
S = Lookup(X, y, g, 1); h = []; bad = 0
for s in range(10000, 11000):
    try: h.append(S.score(S.draw(np.random.default_rng(s)))[0])
    except ValueError: bad += 1
r = dict(case=lab, hosts=len(S.ug), random=100*np.mean(rnd), host=100*np.mean(h) if h else None, host_sd=100*np.std(h) if h else None, invalid=bad)
r["gap"] = r["random"] - r["host"] if h else None; r["warn"] = bool(h) and bool(r["gap"] >= 10)
open("results_hostcv/warn.jsonl", "a").write(json.dumps(r) + "\n")
