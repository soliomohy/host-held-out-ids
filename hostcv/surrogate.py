"""Cheap surrogates for the host-held-out MCC of a detector (exploration started 2026-12-23).

A surrogate is a majority-label lookup on coarsened feature vectors, aggregated to (host, cell) counts, so scoring one
host split needs two bincounts and no model training. Cells unseen in training get the training majority label."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import ids_lf as L


def mcc(tp, fp, fn, tn):
    d = np.sqrt(float(tp + fp) * float(tp + fn) * float(tn + fp) * float(tn + fn))
    return (float(tp) * tn - float(fp) * fn) / d if d > 0 else 0.0


def coarsen(X, bins):
    """bins=None: exact values. Otherwise signed log2 with `bins` steps per octave."""
    A = X.to_numpy(float)
    return A if bins is None else np.floor(np.sign(A) * np.log2(1 + np.abs(A)) * bins)


class Lookup:
    def __init__(self, X, y, g, bins):
        import pandas as pd
        cell = pd.DataFrame(coarsen(X, bins)).groupby(list(range(X.shape[1])), sort=False).ngroup().to_numpy()
        self.ug, h = np.unique(np.asarray(g), return_inverse=True)
        self.nc = int(cell.max()) + 1
        yv = np.asarray(y).astype(int)
        key = h.astype(np.int64) * self.nc + cell
        u, inv = np.unique(key, return_inverse=True)
        self.h, self.c = u // self.nc, u % self.nc
        self.a = np.bincount(inv, weights=yv)
        self.b = np.bincount(inv) - self.a
        self.ha = np.bincount(self.h, weights=self.a, minlength=len(self.ug))
        self.hb = np.bincount(self.h, weights=self.b, minlength=len(self.ug))
        self.n = len(yv)

    def score(self, te_host):
        """te_host: bool per host. Returns the lookup's MCC and the share of test flows in cells unseen in training."""
        t = te_host[self.h]
        A = np.bincount(self.c[~t], weights=self.a[~t], minlength=self.nc)
        B = np.bincount(self.c[~t], weights=self.b[~t], minlength=self.nc)
        maj = A.sum() > B.sum()
        p = np.where(A + B == 0, maj, A > B)[self.c[t]]
        a, b = self.a[t], self.b[t]
        un = (A + B == 0)[self.c[t]]
        return mcc(a[p].sum(), b[p].sum(), a[~p].sum(), b[~p].sum()), float((a + b)[un].sum() / (a + b).sum())

    def draw(self, rng, test_size=0.3):
        """One accepted host draw, same rule and random stream as ids_lf.split_idx(mode='group')."""
        cnt = self.ha + self.hb
        for _ in range(200):
            te = np.zeros(len(self.ug), bool); tot = 0
            for i in rng.permutation(len(self.ug)):
                if tot >= test_size * self.n:
                    break
                te[i] = True; tot += cnt[i]
            ta, tb = self.ha[te].sum(), self.hb[te].sum()
            A, B = self.ha.sum(), self.hb.sum()
            if min(ta, A - ta) >= .05 * A and min(tb, B - tb) >= .05 * B:
                return te
        raise ValueError("no acceptable draw")
