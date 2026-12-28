import sys, json; sys.path.insert(0, "hostcv"); import numpy as np
from sklearn.model_selection import train_test_split
from surrogate import Lookup, L, coarsen, mcc
from files import load
import pandas as pd
X, y, g = load("Edge-IIoTset"); X = X.drop(columns=["udp.stream", "tcp.seq", "tcp.ack", "tcp.ack_raw", "tcp.checksum"]); yv = y.to_numpy()
cell = pd.DataFrame(coarsen(X, 1)).groupby(list(range(X.shape[1])), sort=False).ngroup().to_numpy(); nc = cell.max()+1; rnd = []
for s in range(10):
    tr, te = train_test_split(np.arange(len(yv)), test_size=.3, stratify=yv, random_state=s); A = np.bincount(cell[tr], weights=yv[tr], minlength=nc); N = np.bincount(cell[tr], minlength=nc)
    p = np.where(N == 0, A.sum() > N.sum()-A.sum(), A > N-A)[cell[te]]; t = yv[te] == 1; rnd.append(mcc((p & t).sum(), (p & ~t).sum(), (~p & t).sum(), (~p & ~t).sum()))
S = Lookup(X, y, g, 1); h = [S.score(S.draw(np.random.default_rng(s)))[0] for s in range(10000, 11000)]
r = dict(random=100*np.mean(rnd), host=100*np.mean(h)); r["gap"] = r["random"]-r["host"]; print(r); json.dump(r, open("results_edge_session/lookup_reduced.json", "w"))
