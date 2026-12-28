import sys, numpy as np, pandas as pd
sys.path.insert(0, "planting")
import impact as I
from sklearn.model_selection import train_test_split
from sklearn.metrics import matthews_corrcoef
for path in sys.argv[1:]:
    d = pd.read_csv(path, dtype=str, keep_default_na=False)
    y = (d.Label == "1").astype(int).to_numpy(); X = I.num_view(d, False)
    out = []
    for seed in range(10):
        tr, te = train_test_split(np.arange(len(y)), test_size=0.3, stratify=y, random_state=seed)
        m = I.make_clf("xgb", seed).fit(X.iloc[tr], y[tr])
        out.append(round(matthews_corrcoef(y[te], m.predict(X.iloc[te])), 3))
    print(path, "attack share %.4f" % y.mean(), out)
