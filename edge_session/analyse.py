import glob, numpy as np, pandas as pd; from scipy import stats
D = pd.concat([pd.read_json(f, lines=True) for f in glob.glob("results_edge_session/*_*.jsonl")]); assert len(D) == 120 and not D.duplicated(["fs", "seed", "clf", "arm"]).any()
ci = lambda v: f"{np.mean(v):+.1f} ± {stats.t.ppf(.975, len(v)-1)*np.std(v, ddof=1)/np.sqrt(len(v)):.1f}"
for m in ("mcc", "bal_acc", "auc"):
    P = 100*D.pivot_table(index=["seed", "clf"], columns=["fs", "arm"], values=m); G = pd.DataFrame({f: P[f].matched - P[f].host for f in ("full", "reduced")})
    g = G.groupby("seed").mean(); print(f"\n== {m}: means\n", P.groupby("clf").mean().round(1).to_string()); print("pooled means", P.mean().round(1).to_dict())
    print("pooled gap full", ci(g.full), "| reduced", ci(g.reduced), "| change", ci(g.reduced-g.full), "| reduced>0 in", (g.reduced > 0).sum(), "seeds")
    if m == "mcc": print({c: (ci(x.full), ci(x.reduced)) for c, x in G.groupby("clf")}); print("per seed\n", g.round(1).T.to_string())
R = pd.concat([pd.read_json(f"results_ctrl/A_ctrl_{c}_Edge-IIoTset.jsonl", lines=True).query("pipeline=='base'").assign(clf=c)[["seed", "clf", "mcc"]] for c in ("rf", "lgbm", "xgb")]).set_index(["seed", "clf"]).mcc
N = D[(D.fs == "full") & (D.arm == "host")].set_index(["seed", "clf"]).mcc; print("\nmax |here - recorded| full host:", (N-R).abs().groupby("clf").max().round(6).to_dict())
print(D.drop_duplicates("seed").sort_values("seed")[["seed", "top_benign_hosts_on_test", "test_attack"]].to_string(index=False))
