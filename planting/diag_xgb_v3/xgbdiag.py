import sys, time, numpy as np, pandas as pd
sys.path.insert(0, "planting")
import impact as I
from sklearn.model_selection import train_test_split
from sklearn.metrics import matthews_corrcoef, roc_auc_score
d = pd.read_csv("data/testbed_v3/planted_nfstream/P0_base.csv", dtype=str, keep_default_na=False)
y = (d.Label == "1").astype(int).to_numpy()
X = I.num_view(d, False)
print(X.shape, "nan cells", int(X.isna().sum().sum()), "max abs", float(np.nanmax(np.abs(X.to_numpy(float)))))
print(X.describe().T[["min","max"]].to_string())
for seed in [int(s) for s in sys.argv[1:]]:
    tr, te = train_test_split(np.arange(len(y)), test_size=0.3, stratify=y, random_state=seed)
    t = time.time(); m = I.make_clf("xgb", seed).fit(X.iloc[tr], y[tr]); p = m.predict(X.iloc[te]); s = m.predict_proba(X.iloc[te])[:, 1]
    b = m.get_booster(); dump = b.get_dump()
    print(f"seed {seed} mcc {matthews_corrcoef(y[te], p):.3f} auc {roc_auc_score(y[te], s):.3f} fit {time.time()-t:.1f}s trees {len(dump)} "
          f"leaves in tree0 {dump[0].count('leaf=')} base_score {b.save_config().split('base_score')[1][:30]}")
