"""T2 (PROTOCOL.md, amendment 1): surrogate gap against trained gap, all 15 cases, threshold 10 points for both."""
import glob, pandas as pd
W = pd.read_json("results_hostcv/warn.jsonl", lines=True).set_index("case")
C = ["rf", "xgb", "lgbm"]; T = {}
D = pd.concat([pd.read_json(f, lines=True) for f in glob.glob("results_hostcv/draws_*.jsonl")]); D = D[D.status == "ok"]
R = pd.read_json("results_hostcv/random_side.jsonl", lines=True)
assert not R.duplicated(["file", "seed"]).any() and (R.groupby("file").seed.nunique() == 3).all() and R.file.nunique() == 6
assert (D.groupby("file").seed.nunique() == 50).all()
for f in R.file.unique(): T[f] = (100*R[R.file == f][C].mean(axis=1).mean(), 100*D[D.file == f][C].mean(axis=1).mean())
for k, p in dict(first="results_planted", nfstream="results_planted_v3/nfstream/impact", zeek="results_planted_v3/zeek/impact").items():
    I = pd.read_csv(p + "/summary_l1/impact_pooled.csv"); I = I[I.view == "num"].set_index(["file", "split"])
    for f in ("P5_h1", "P5_h4"): T[f"{k}:{f}"] = tuple(I.loc[(f, s), "mcc_planted"] for s in ("random", "group"))
    T[f"{k}:P0s1_base"] = tuple(I.loc[("P5_h1", s), "mcc_base"] for s in ("random", "group"))
assert set(T) == set(W.index)
O = pd.DataFrame(T, index=["trained_random", "trained_host"]).T; O["trained_gap"] = O.trained_random - O.trained_host
O["surrogate_gap"] = W.gap; O["warn"] = O.surrogate_gap >= 10; O["costly"] = O.trained_gap >= 10
O["result"] = [{(1, 1): "hit", (0, 0): "correct silence", (1, 0): "FALSE WARNING", (0, 1): "MISS"}[int(w), int(c)] for w, c in zip(O.warn, O.costly)]
O.to_csv("results_hostcv/T2.csv", index_label="case"); print(O.round(2).to_string())
P = O[~O.index.str.contains(":")]; print("\npublic:", P.result.value_counts().to_dict(), "| captures:", O.drop(P.index).result.value_counts().to_dict())
