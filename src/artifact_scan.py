"""Single-column artifact scan for intrusion-detection datasets (Paper 2, screening step of the audit protocol).

For every column of a labelled CSV the scan asks: how well does this ONE column alone predict the label on held-out rows?
A column that does so near-perfectly is a candidate artifact (identifier, file-order, formatting, or provenance leak) and
is reported with its kind.  The file is read as raw strings so that formatting differences ("0" versus "0.0",
"" versus "NaN") are visible; each column is evaluated twice, on the raw spelling and on a canonical form where numerically
equal strings and missing-value tokens are merged.  A column that predicts the label from the raw spelling but not from the
canonical form is a *spelling artifact* (the Edge-IIoTset case).

Evaluation per column (50/50 stratified split, seed-controlled; metric = balanced accuracy on ALL test rows):
  lookup  : value -> majority training label; values unseen in training get the training majority class, so
            high-cardinality columns (unique values, timestamps) cannot score well by memorising.
  tree    : for columns that parse as numbers, a depth-4 decision tree on the numeric value (min leaf 50).
  order   : the row position (20 equal bins) as a pseudo-column, measuring whether file order is sorted by label.
Nothing here uses the other columns; combinations of weak columns are out of scope (the paper's classifiers cover that).

Usage:
  python src/artifact_scan.py --data NAME=path.csv[:LabelCol[:drop1,drop2]] ... --out results/artifact_scan
                              [--sample-frac 0.2] [--seed 0]
Writes <out>/<NAME>.csv (one row per column) and <out>/summary.json."""
import argparse, json, re, time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

MISSING = {"", "nan", "none", "null", "na", "n/a", "-", "?", "inf", "-inf"}
ID_PAT = re.compile(r"(^|[._ ])(ip|addr|address|port|srcport|dstport|time|timestamp|seq|id|mac|host)([._ ]|$)|ipv4|l4_(src|dst)|frame\.time", re.I)
PERFECT, STRONG, SPELL_GAP = 0.999, 0.95, 0.05


def read(path, sample_frac, seed):
    rng = np.random.default_rng(seed)
    skip = None
    if sample_frac < 1:
        skip = lambda i: i > 0 and rng.random() > sample_frac
    return pd.read_csv(path, dtype=str, keep_default_na=False, skiprows=skip)


def canon_codes(s: pd.Series) -> np.ndarray:
    """Integer code per row; numerically equal strings share a code, missing tokens share one code."""
    t = s.str.strip()
    low = t.str.lower()
    num = pd.to_numeric(t, errors="coerce")
    miss = low.isin(MISSING).to_numpy()
    isnum = num.notna().to_numpy() & ~miss
    out = np.empty(len(s), dtype=np.int64)
    cn = pd.factorize(num[isnum].round(12))[0] if isnum.any() else np.array([], dtype=np.int64)
    out[isnum] = cn
    base = (cn.max() + 1) if len(cn) else 0
    rest = ~isnum & ~miss
    if rest.any():
        out[rest] = base + pd.factorize(low[rest])[0]
        base = out[rest].max() + 1
    out[miss] = base
    return out


def lookup_bacc(codes, y, tr, te):
    """balanced accuracy on te of 'value -> majority training label'; unseen values get the training majority class."""
    k = codes.max() + 1
    pos = np.bincount(codes[tr], weights=y[tr], minlength=k)
    cnt = np.bincount(codes[tr], minlength=k)
    maj = int(y[tr].mean() >= 0.5)
    pred_tab = np.where(cnt > 0, (pos / np.maximum(cnt, 1) >= 0.5).astype(int), maj)
    pred = pred_tab[codes[te]]
    seen = (cnt[codes[te]] > 0)
    return balanced_accuracy_score(y[te], pred), float(seen.mean())


def scan(name, path, label, drop, sample_frac, seed):
    t0 = time.time()
    d = read(path, sample_frac, seed)
    d.columns = [c.strip() for c in d.columns]
    y = pd.to_numeric(d[label], errors="coerce").fillna(0).astype(int).to_numpy()
    drop = set(drop) | {label, "Attack", "Attack_type", "Attack_label", "Dataset"}
    cols = [c for c in d.columns if c not in drop]
    n = len(d)
    idx = np.arange(n)
    tr, te = train_test_split(idx, test_size=0.5, stratify=y, random_state=seed)
    rows = []
    # file-order pseudo column
    order = np.minimum((idx * 20) // n, 19)
    ob, _ = lookup_bacc(order, y, tr, te)
    rows.append(dict(column="<row order, 20 bins>", kind="file-order", n_distinct=20, numeric_share=1.0, coverage=1.0,
                     bacc_raw=ob, bacc_canon=ob, bacc_tree=np.nan, best=ob))
    for c in cols:
        s = d[c]
        raw_codes = pd.factorize(s)[0]
        cc = canon_codes(s)
        b_raw, cov = lookup_bacc(raw_codes, y, tr, te)
        b_can, _ = lookup_bacc(cc, y, tr, te)
        num = pd.to_numeric(s.str.strip(), errors="coerce")
        share = float(num.notna().mean())
        b_tree = np.nan
        if share >= 0.95 and num.nunique() > 1:
            x = num.fillna(0).to_numpy(dtype=float).reshape(-1, 1)
            x = np.nan_to_num(x, posinf=1e18, neginf=-1e18)
            m = DecisionTreeClassifier(max_depth=4, min_samples_leaf=50, random_state=seed).fit(x[tr], y[tr])
            b_tree = balanced_accuracy_score(y[te], m.predict(x[te]))
        best = np.nanmax([b_can, b_tree]) if not np.isnan(b_tree) else b_can
        kind = "identifier-like" if ID_PAT.search(c) else "feature"
        rows.append(dict(column=c, kind=kind, n_distinct=int(cc.max() + 1), numeric_share=share, coverage=cov,
                         bacc_raw=b_raw, bacc_canon=b_can, bacc_tree=b_tree, best=best))
    r = pd.DataFrame(rows)
    spell = (r.bacc_raw >= STRONG) & (r.bacc_raw - r.bacc_canon >= SPELL_GAP)
    r["flag"] = np.where(spell, "spelling", np.where(r.best >= PERFECT, "perfect", np.where(r.best >= STRONG, "strong", "")))
    r.loc[r.kind == "file-order", "flag"] = np.where(r.loc[r.kind == "file-order", "best"] >= 0.8, "order-sorted", "")
    r = r.sort_values("best", ascending=False)
    r.insert(0, "dataset", name)
    info = dict(dataset=name, rows=n, label_share=float(y.mean()), columns=len(cols), seconds=round(time.time() - t0, 1),
                perfect=int((r.flag == "perfect").sum()), strong=int((r.flag == "strong").sum()),
                spelling=int((r.flag == "spelling").sum()), order_sorted=bool((r.flag == "order-sorted").any()),
                identifier_strong=int(((r.kind == "identifier-like") & (r.best >= STRONG)).sum()))
    return r, info


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", nargs="+", required=True, help="NAME=path[:LabelCol[:drop1,drop2]]")
    ap.add_argument("--out", default="results/artifact_scan")
    ap.add_argument("--sample-frac", type=float, default=1.0)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    summary = []
    for item in a.data:
        name, _, rest = item.partition("=")
        path, *opt = rest.split(":")
        label = opt[0] if opt else "Label"
        drop = opt[1].split(",") if len(opt) > 1 else []
        r, info = scan(name, path, label, drop, a.sample_frac, a.seed)
        r.to_csv(out / f"{name}.csv", index=False)
        summary.append(info)
        print(json.dumps(info), flush=True)
        print(r[r.flag != ""][["column", "kind", "bacc_raw", "bacc_canon", "bacc_tree", "best", "flag"]].round(4).to_string(index=False), flush=True)
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
