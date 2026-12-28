"""T1 (PROTOCOL.md) and the T2 table."""
import glob, json, sys; import numpy as np, pandas as pd
from scipy import stats
D = pd.concat([pd.read_json(f, lines=True) for f in glob.glob("results_hostcv/draws_*.jsonl")]); out = []
def est(M, S, idx, mu):
    m, s = M[idx], S[idx]; n = idx.shape[1]; mb, sb = m.mean(1), s.mean(1); dm, ds = m - mb[:, None], s - sb[:, None]
    ss = (ds**2).sum(1); b = np.where(ss > 0, (dm*ds).sum(1)/np.where(ss > 0, ss, 1), 0); e = mb - b*(sb - mu); f = 1 - n/len(M)
    res = ((dm - b[:, None]*ds)**2).sum(1)/(n-2); se = np.sqrt(f*res*(1/n + np.where(ss > 0, (sb-mu)**2/np.where(ss > 0, ss, 1), 0)))
    return mb, e, stats.t.ppf(.975, n-1)*np.sqrt(f*m.var(1, ddof=1)/n), stats.t.ppf(.975, n-2)*se
for f, d in D.groupby("file"):
    ok = d[d.status == "ok"].sort_values("seed"); M = 100*ok[["rf", "xgb", "lgbm"]].mean(axis=1).to_numpy(); N = len(M)
    rng = np.random.default_rng(1); T = M.mean(); row = dict(file=f, draws=N, invalid=len(d)-N, mean=T, sd=M.std(ddof=1), lo=M.min(), hi=M.max())
    for tag, S in (("sur", 100*ok.surrogate.to_numpy()), ("share", 100*ok.attack_share.to_numpy())):
        bs = [np.corrcoef(M[i], S[i])[0, 1] for i in rng.integers(0, N, (2000, N))]
        row[tag+"_r"] = np.corrcoef(M, S)[0, 1]
        if tag == "sur": row["r_lo"], row["r_hi"] = np.nanpercentile(bs, [2.5, 97.5])
        for n in (5, 10, 20):
            idx = np.argsort(rng.random((5000, N)), 1)[:, :n]; p, a, hp, ha = est(M, S, idx, S.mean())
            row[f"{tag}_ratio{n}"] = np.sqrt(((a-T)**2).mean()/((p-T)**2).mean())
            if n == 10 and tag == "sur": row.update(cov_plain=(abs(p-T) <= hp).mean(), cov_adj=(abs(a-T) <= ha).mean(), hw_plain=np.median(hp), hw_adj=np.median(ha))
    q = row["sur_ratio10"]; row["verdict"] = "helps" if q <= .71 else "hurts" if q >= 1 else "small gain"; out.append(row)
R = pd.DataFrame(out).set_index("file"); R.to_csv("results_hostcv/T1.csv"); print(R.T.round(3).to_string())
