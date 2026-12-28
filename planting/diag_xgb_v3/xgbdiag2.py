import sys, numpy as np, pandas as pd
sys.path.insert(0, "planting")
import impact as I
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import matthews_corrcoef, roc_auc_score
d = pd.read_csv("data/testbed_v3/planted_nfstream/P0_base.csv", dtype=str, keep_default_na=False)
y = (d.Label == "1").astype(int).to_numpy(); X = I.num_view(d, False)
seed = 7
tr, te = train_test_split(np.arange(len(y)), test_size=0.3, stratify=y, random_state=seed)
def run(name, **kw):
    p = dict(n_estimators=100, n_jobs=-1, random_state=seed, verbosity=0); p.update(kw)
    m = XGBClassifier(**p).fit(X.iloc[tr], y[tr], eval_set=[(X.iloc[tr], y[tr])], verbose=False)
    ll = m.evals_result()["validation_0"]["logloss"]
    s = m.predict_proba(X.iloc[te])[:, 1]
    print(f"{name:28s} test auc {roc_auc_score(y[te], s):.3f} mcc {matthews_corrcoef(y[te], s>0.5):.3f} | train logloss it1 {ll[0]:.4f} it10 {ll[9]:.4f} it50 {ll[49]:.4f} last {ll[-1]:.4f} min {min(ll):.4f}@{int(np.argmin(ll))}")
run("default (impact.py)")
run("default again")
run("n_jobs=1", n_jobs=1)
run("tree_method=exact", tree_method="exact")
run("max_bin=1024", max_bin=1024)
run("float64 input -> same", )
run("base_score=0.5", base_score=0.5)
run("learning_rate=0.1", learning_rate=0.1)
