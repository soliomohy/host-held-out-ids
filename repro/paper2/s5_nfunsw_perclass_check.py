"""Step 5. Explains the NF-UNSW-NB15 disagreement between DataBadSmells (per class, macro-F1) and idsaudit (binary label):
address lookup for Exploits vs Benign and for all attacks vs Benign on the comparison sample, plus per-attacker-IP counts.
Usage: python s5_nfunsw_perclass_check.py"""
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score, f1_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[2]
d = pd.read_csv(ROOT / "third_party/cmp_data/NF-UNSW-NB15.csv", dtype=str, keep_default_na=False)
def lookup(sub, c, seed=100):
    y = (sub.Attack != "Benign").astype(int).to_numpy() if sub.Attack.nunique() > 2 else (sub.Attack == "Exploits").astype(int).to_numpy()
    tr, te = train_test_split(np.arange(len(sub)), test_size=0.2, random_state=seed, stratify=y)
    codes = pd.factorize(sub[c])[0]; k = codes.max() + 1
    pos = np.bincount(codes[tr], weights=y[tr], minlength=k); cnt = np.bincount(codes[tr], minlength=k)
    tab = np.where(cnt > 0, (pos / np.maximum(cnt, 1) >= .5).astype(int), int(y[tr].mean() >= .5)); p = tab[codes[te]]
    return round(balanced_accuracy_score(y[te], p), 4), round(f1_score(y[te], p, average="macro"), 4)
ex = d[d.Attack.isin(["Benign", "Exploits"])]
for c in ["IPV4_SRC_ADDR", "IPV4_DST_ADDR"]:
    print(c, "Exploits vs Benign (bacc, macro-F1):", lookup(ex, c), "| all attacks vs Benign:", lookup(d, c))
c = "IPV4_SRC_ADDR"
t = pd.DataFrame({"benign": d[d.Attack == "Benign"][c].value_counts(), "exploits": d[d.Attack == "Exploits"][c].value_counts(),
                  "all_attacks": d[d.Attack != "Benign"][c].value_counts()}).fillna(0).astype(int)
print(t.loc[d[d.Attack != "Benign"][c].value_counts().head(4).index])
sub = ex.copy(); y = (sub.Attack == "Exploits").astype(int)
m = {v: i for i, v in enumerate(sub[c].unique())}; X = sub[[c]].replace({c: m}).astype(int)
tr, te, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=100)
pred = RandomForestClassifier(n_estimators=20, random_state=100).fit(tr, ytr).predict(te)
print("emulated DataBadSmells RF on codes: macro-F1", round(f1_score(yte, pred, average="macro"), 4), "| predicted positives", int(pred.sum()))
