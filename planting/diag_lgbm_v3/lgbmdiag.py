"""POST-HOC diagnostic (2026-12-05): why LightGBM fails on v3's time-confined files. Not used for any result.
Usage: .venv/bin/python planting/diag_lgbm_v3/lgbmdiag.py <file> <seed> [variant ...]
variants: default | lr05 | hess1 | nofromavg | maxdelta | balanced"""
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, "planting")
import impact as I
from lightgbm import LGBMClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import matthews_corrcoef, roc_auc_score, log_loss
f, seed = sys.argv[1], int(sys.argv[2]); variants = sys.argv[3:] or ["default"]
d = pd.read_csv(f, dtype=str, keep_default_na=False)
y = (d.Label == "1").astype(int).to_numpy(); X = I.num_view(d, False)
tr, te = train_test_split(np.arange(len(y)), test_size=0.3, stratify=y, random_state=seed)
print(f, "rows", len(y), "attack share train %.4f" % y[tr].mean(), "seed", seed)
EXTRA = {"default": {}, "lr05": {"learning_rate": 0.05}, "hess1": {"min_sum_hessian_in_leaf": 1.0},
         "nofromavg": {"boost_from_average": False}, "maxdelta": {"max_delta_step": 1.0},
         "balanced": {"class_weight": "balanced"}}
for v in variants:
    m = LGBMClassifier(n_estimators=100, n_jobs=-1, random_state=seed, verbose=-1, **EXTRA[v])
    t = time.time(); m.fit(X.iloc[tr], y[tr], eval_set=[(X.iloc[tr], y[tr])], eval_metric="binary_logloss")
    ll = list(m.evals_result_.values())[0]["binary_logloss"]
    s = m.predict_proba(X.iloc[te])[:, 1]; p = (s >= 0.5).astype(int)
    trees = m.booster_.dump_model()["tree_info"]
    def leaves(n):
        return [n["leaf_value"]] if "leaf_value" in n else leaves(n["left_child"]) + leaves(n["right_child"])
    mx = [max(abs(v_) for v_ in leaves(t_["tree_structure"])) for t_ in trees]
    k = int(np.argmin(ll))
    print(f"{v:10s} mcc {matthews_corrcoef(y[te], p):.3f} auc {roc_auc_score(y[te], s):.3f} | train logloss it1 {ll[0]:.4f} "
          f"min {ll[k]:.4f}@{k+1} last {ll[-1]:.4f} | max |leaf| first5 {[round(x,1) for x in mx[:5]]} overall {max(mx):.1f} "
          f"| fit {time.time()-t:.0f}s")
