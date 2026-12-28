"""Leakage-free evaluation of feature selection + outlier removal for NetFlow IDS.

Compares two evaluation protocols on identical data and seeds:

  naive   : selector and outlier filter are fit on the WHOLE dataset (labels
            included for the selector) and the test split is the filtered data.
            This is the naive pipeline.
  strict  : split first; selector and outlier filter see the TRAIN split only;
            the test split is never filtered or used for selection.

Pipelines (applied to the chosen feature set):
  base        classifier on all features, no engineering
  sel         crowd-wisdom feature selection
  out         outlier removal (Isolation Forest or One-Class SVM)
  sel_out     selection, then outlier removal
  out_sel     outlier removal, then selection

Feature sets:
  all         every feature (incl. IPs and ports)
  noid        identifiers removed (IPs, ports)

Everything is deterministic given the seed.
"""
from __future__ import annotations

import argparse
import ipaddress
import json
import math
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import (AdaBoostClassifier, ExtraTreesClassifier,
                              IsolationForest, RandomForestClassifier)
from sklearn.metrics import (balanced_accuracy_score, f1_score,
                             matthews_corrcoef, roc_auc_score)
from sklearn.model_selection import train_test_split
from sklearn.svm import OneClassSVM
from lightgbm import LGBMClassifier
from xgboost import XGBClassifier

ID_COLS = ["IPV4_SRC_ADDR", "IPV4_DST_ADDR", "L4_SRC_PORT", "L4_DST_PORT",
           "UDP_PORT", "ARP_SRC_IP", "ARP_DST_IP", "FRAME_TIME"]   # last four: Edge-IIoTset packet-level conversion
PAYLOAD_PREFIX = "PAYLOAD_"  # string-valued payload fields (Edge-IIoTset), dropped by feature set core
LABEL_COL = "Label"
CONTAMINATION = 0.05   # outlier fraction; overridden by --contamination
CROSS_CALIB = 0.0     # fraction of the target set used to tune the decision threshold (control); --cross-calib
CLF = "rf"             # classifier name; overridden by --clf (rf|xgb|lgbm|mlp)


# ----------------------------------------------------------------- data
def _ip_to_int(s: pd.Series) -> pd.Series:
    cache = {}

    def conv(x):
        v = cache.get(x)
        if v is None:
            try:
                v = int(ipaddress.ip_address(str(x)))
            except ValueError:
                v = -1
            cache[x] = v
        return v

    return s.map(conv).astype("int64")


def load_netflow(path: str | Path, max_rows: int | None = None,
                 seed: int = 0, dedup: bool = True, with_meta: bool = False, twin_free: bool = False):
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    if dedup:  # exact duplicate flows would otherwise sit in both train and test
        df = df.drop_duplicates().reset_index(drop=True)
    if twin_free:  # also drop flows whose non-identifier features and class repeat another flow (feature-vector twins)
        feat = [c for c in df.columns if c not in ID_COLS and c not in ("Attack", "Dataset")]
        df = df.drop_duplicates(subset=feat).reset_index(drop=True)
    if LABEL_COL not in df.columns:
        raise ValueError(f"{path}: no '{LABEL_COL}' column; got {list(df.columns)}")
    y = df[LABEL_COL].astype(int)
    meta = {"attack": df["Attack"].astype(str).reset_index(drop=True) if "Attack" in df.columns else None,
            "group": df["IPV4_SRC_ADDR"].reset_index(drop=True) if "IPV4_SRC_ADDR" in df.columns else None}
    drop = [c for c in [LABEL_COL, "Attack", "Dataset"] if c in df.columns]
    X = df.drop(columns=drop)
    for c in ("IPV4_SRC_ADDR", "IPV4_DST_ADDR"):
        if c in X.columns:
            X[c] = _ip_to_int(X[c])
    X = X.apply(pd.to_numeric, errors="coerce").fillna(0).astype("float64")
    if max_rows and len(X) > max_rows:
        X, _, y, _ = train_test_split(X, y, train_size=max_rows,
                                      stratify=y, random_state=seed)
    if with_meta:   # same rows as X/y (X keeps its original index after the optional subsample)
        meta = {k: (None if v is None else v.loc[X.index].reset_index(drop=True)) for k, v in meta.items()}
        if meta["group"] is not None:
            meta["group"] = _ip_to_int(meta["group"])
        return X.reset_index(drop=True), y.reset_index(drop=True), meta
    return X.reset_index(drop=True), y.reset_index(drop=True)


def feature_set(X: pd.DataFrame, name: str) -> pd.DataFrame:
    if name == "all":
        return X
    if name == "noid":
        return X.drop(columns=[c for c in ID_COLS if c in X.columns])
    if name == "core":   # no identifiers and no L7_PROTO (its numeric coding differs between exporters)
        return X.drop(columns=[c for c in X.columns if c in ID_COLS or c == "L7_PROTO"
                               or c.startswith(PAYLOAD_PREFIX)])
    raise ValueError(name)


# ------------------------------------------------------------ selection
def _rankers(seed: int):
    return {
        "RF": RandomForestClassifier(n_estimators=60, n_jobs=-1, random_state=seed),
        "ET": ExtraTreesClassifier(n_estimators=60, n_jobs=-1, random_state=seed),
        "ADA": AdaBoostClassifier(n_estimators=60, random_state=seed),
        "XGB": XGBClassifier(n_estimators=60, n_jobs=-1, random_state=seed,
                             verbosity=0),
        "LGBM": LGBMClassifier(n_estimators=60, n_jobs=-1, random_state=seed,
                               verbose=-1),
    }


def crowd_select(X: pd.DataFrame, y: pd.Series, seed: int,
                 k: int | None = None, min_votes: int = 3,
                 fit_rows: int = 200_000) -> list[str]:
    """Each tree ensemble nominates its top-k features; keep those with
    at least `min_votes` nominations. Fit on at most `fit_rows` rows."""
    if len(X) > fit_rows:
        Xs, _, ys, _ = train_test_split(X, y, train_size=fit_rows,
                                        stratify=y, random_state=seed)
    else:
        Xs, ys = X, y
    k = k or max(2, math.ceil(X.shape[1] / 2))
    votes = pd.Series(0, index=X.columns, dtype=int)
    for name, m in _rankers(seed).items():
        m.fit(Xs, ys)
        top = pd.Series(m.feature_importances_, index=X.columns).nlargest(k).index
        votes[top] += 1
    chosen = votes[votes >= min_votes].index.tolist()
    if not chosen:  # never return an empty set
        chosen = votes.nlargest(k).index.tolist()
    return chosen


# -------------------------------------------------------------- outliers
def outlier_mask(X: pd.DataFrame, method: str, seed: int,
                 contamination: float | None = None) -> np.ndarray:
    """Return boolean mask of rows to KEEP (unsupervised: no labels)."""
    contamination = CONTAMINATION if contamination is None else contamination
    if method == "if":
        m = IsolationForest(n_estimators=100, contamination=contamination,
                            n_jobs=-1, random_state=seed).fit(X)
        return m.predict(X) == 1
    if method == "ocsvm":
        mu, sd = X.mean(), X.std().replace(0, 1)
        Z = ((X - mu) / sd).to_numpy()
        rng = np.random.default_rng(seed)
        idx = rng.choice(len(Z), size=min(10_000, len(Z)), replace=False)
        m = OneClassSVM(nu=contamination, kernel="rbf", gamma="scale").fit(Z[idx])
        keep = np.empty(len(Z), dtype=bool)
        for s in range(0, len(Z), 50_000):
            keep[s:s + 50_000] = m.predict(Z[s:s + 50_000]) == 1
        return keep
    raise ValueError(method)


def majority_outlier_mask(X, y, method, seed):
    """Outlier filter fitted and applied on the MAJORITY class only (train-time labels);
    minority-class flows are never removed. Returns boolean KEEP mask."""
    yv = np.asarray(y)
    maj = pd.Series(yv).value_counts().idxmax()
    idx = np.where(yv == maj)[0]
    keep = np.ones(len(X), dtype=bool)
    m = outlier_mask(X.iloc[idx], method, seed)
    keep[idx[~m]] = False
    return keep


def stable_select(X, y, seed, n_boot=5, min_freq=3, fit_rows=50_000):
    """Stability selection: crowd selection on bootstrap subsamples of the training set;
    keep features selected in >= min_freq of n_boot rounds."""
    rng = np.random.default_rng(seed)
    cnt = pd.Series(0, index=X.columns, dtype=int)
    for b in range(n_boot):
        idx = rng.choice(len(X), size=min(len(X), fit_rows), replace=True)
        Xb, yb = X.iloc[idx].reset_index(drop=True), y.iloc[idx].reset_index(drop=True)
        cnt[crowd_select(Xb, yb, seed + 1000 * (b + 1), fit_rows=fit_rows)] += 1
    chosen = cnt[cnt >= min_freq].index.tolist()
    return chosen or cnt.nlargest(max(2, X.shape[1] // 2)).index.tolist()


# ------------------------------------------------------------ evaluation
def make_clf(seed: int):
    if CLF == "rf":
        return RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=seed)
    if CLF == "xgb":
        return XGBClassifier(n_estimators=100, n_jobs=-1, random_state=seed, verbosity=0)
    if CLF == "lgbm":
        return LGBMClassifier(n_estimators=100, n_jobs=-1, random_state=seed, verbose=-1)
    if CLF == "mlp":   # scale-sensitive on purpose: log1p of non-negative fields, then standardise
        from sklearn.neural_network import MLPClassifier
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import FunctionTransformer, StandardScaler
        return make_pipeline(
            FunctionTransformer(lambda a: np.sign(a) * np.log1p(np.abs(a))),
            StandardScaler(),
            MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=40, early_stopping=True,
                          random_state=seed))
    raise ValueError(CLF)


def metrics(y_true, y_pred, y_score) -> dict:
    yt = np.asarray(y_true)
    yp = np.asarray(y_pred)
    ben = yt == 0
    atk = yt == 1
    out = {
        "mcc": matthews_corrcoef(yt, yp),
        "f1": f1_score(yt, yp, zero_division=0),
        "bal_acc": balanced_accuracy_score(yt, yp),
        "tnr": float((yp[ben] == 0).mean()) if ben.any() else float("nan"),
        "tpr": float((yp[atk] == 1).mean()) if atk.any() else float("nan"),
        "n_test": int(len(yt)),
        "n_test_benign": int(ben.sum()),
    }
    out["fpr"] = 1 - out["tnr"] if ben.any() else float("nan")
    try:
        out["auc"] = roc_auc_score(yt, y_score)
    except ValueError:
        out["auc"] = float("nan")
    return out


def _run_pipeline(Xtr, ytr, pipeline: str, outlier: str, seed: int):
    """Fit selector / outlier filter on (Xtr, ytr). Returns the transformed
    training set, the selected columns and the keep-mask applied to it."""
    cols = list(Xtr.columns)
    keep = np.ones(len(Xtr), dtype=bool)
    if pipeline == "base":
        pass
    elif pipeline == "sel":
        cols = crowd_select(Xtr, ytr, seed)
    elif pipeline == "out":
        keep = outlier_mask(Xtr, outlier, seed)
    elif pipeline == "sel_out":
        cols = crowd_select(Xtr, ytr, seed)
        keep = outlier_mask(Xtr[cols], outlier, seed)
    elif pipeline == "maj_out":
        keep = majority_outlier_mask(Xtr, ytr, outlier, seed)
    elif pipeline == "stab":
        cols = stable_select(Xtr, ytr, seed)
    elif pipeline == "stab_maj":
        cols = stable_select(Xtr, ytr, seed)
        keep = majority_outlier_mask(Xtr[cols], ytr, outlier, seed)
    elif pipeline == "out_sel":
        keep = outlier_mask(Xtr, outlier, seed)
        cols = crowd_select(Xtr[keep], ytr[keep], seed)
    else:
        raise ValueError(pipeline)
    return Xtr.loc[keep, cols], ytr[keep], cols, keep


def _fit_eval(Xtr, ytr, Xte, yte, seed, held=None, calib=0.0):
    clf = make_clf(seed).fit(Xtr, ytr)
    t0 = time.perf_counter()
    pred = clf.predict(Xte)
    dt = time.perf_counter() - t0
    score = clf.predict_proba(Xte)[:, 1] if len(clf.classes_) == 2 else pred
    r = metrics(yte, pred, score)
    if held is not None and len(held) == len(pred) and held.any():
        r["tpr_held"] = float((pred[held] == 1).mean())    # recall on the held-out attack category only
        r["n_held"] = int(held.sum())
    if calib > 0:   # oracle-light control: threshold tuned on a small labelled target sample, scored on the rest
        yt = np.asarray(yte)
        rng = np.random.default_rng(seed)
        pick = np.zeros(len(yt), bool)
        for c in (0, 1):
            ix = np.where(yt == c)[0]
            if len(ix):
                pick[rng.choice(ix, max(1, int(calib * len(ix))), replace=False)] = True
        best, thr = -2.0, 0.5
        for t in np.unique(np.quantile(score[pick], np.linspace(0.02, 0.98, 49))):
            m = matthews_corrcoef(yt[pick], (score[pick] >= t).astype(int))
            if m > best:
                best, thr = m, t
        r["mcc_cal"] = float(matthews_corrcoef(yt[~pick], (score[~pick] >= thr).astype(int)))
        r["thr_cal"] = float(thr)
    r["predict_s"] = dt
    r["us_per_flow"] = 1e6 * dt / max(1, len(Xte))
    return r, clf


# ------------------------------------------------- Step-2 splits and controls
FAMILIES = [("flood", ("ddos", "dos")), ("scan", ("scan", "recon", "fingerprint")), ("backdoor", ("backdoor",)),
            ("bruteforce", ("password", "brute")), ("injection", ("inject", "sql")), ("xss", ("xss",)),
            ("mitm", ("mitm",)), ("ransom", ("ransom",))]


def family_of(name: str) -> str | None:
    n = str(name).lower()
    if n in ("benign", "normal"):
        return "benign"
    for fam, keys in FAMILIES:
        if any(k in n for k in keys):
            return fam
    return None


def split_idx(mode, y, meta, seed, test_size=0.3, held=None):
    """Row indices (train, test) over the whole dataset.  random = stratified; group = whole source hosts on
    one side; loco = every row of attack category `held` goes to test (benign split 70/30, other attacks train)."""
    yv = np.asarray(y)
    n = len(yv)
    rng = np.random.default_rng(seed)
    if mode == "random":
        tr, te = train_test_split(np.arange(n), test_size=test_size, stratify=yv, random_state=seed)
        return np.sort(tr), np.sort(te)
    if mode == "loco":
        atk = meta["attack"].to_numpy() if meta["attack"] is not None else None
        ben = np.where(yv == 0)[0]
        btr, bte = train_test_split(ben, test_size=test_size, random_state=seed)
        hold = np.where(atk == held)[0]
        rest = np.where((yv == 1) & (atk != held))[0]
        return np.sort(np.concatenate([btr, rest])), np.sort(np.concatenate([bte, hold]))
    if mode == "group":
        g = meta["group"].to_numpy()
        ug, inv = np.unique(g, return_inverse=True)
        if len(ug) < 20:
            raise ValueError(f"only {len(ug)} source hosts: grouped split is degenerate")
        cnt = np.bincount(inv)
        atk_cnt = np.bincount(inv, weights=yv)
        for _ in range(200):
            order = rng.permutation(len(ug))
            te_g = np.zeros(len(ug), bool)
            tot = 0
            for i in order:
                if tot >= test_size * n:
                    break
                te_g[i] = True
                tot += cnt[i]
            ta, tb = atk_cnt[te_g].sum(), (cnt[te_g] - atk_cnt[te_g]).sum()
            tot_a, tot_b = atk_cnt.sum(), (cnt - atk_cnt).sum()
            # both classes must be present on both sides with at least 5 % of their rows
            if min(ta, tot_a - ta) >= 0.05 * tot_a and min(tb, tot_b - tb) >= 0.05 * tot_b:
                m = te_g[inv]
                return np.where(~m)[0], np.where(m)[0]
        raise ValueError("no acceptable grouped split found")
    raise ValueError(mode)


def _apply_idx(X, y, tr, te):
    return (X.iloc[tr].reset_index(drop=True), X.iloc[te].reset_index(drop=True),
            y.iloc[tr].reset_index(drop=True), y.iloc[te].reset_index(drop=True))



def run_strict(X, y, pipeline, outlier, seed, test_size=0.3, idx=None, held_mask=None):
    if idx is None:
        Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=test_size,
                                              stratify=y, random_state=seed)
        Xtr, Xte = Xtr.reset_index(drop=True), Xte.reset_index(drop=True)
        ytr, yte = ytr.reset_index(drop=True), yte.reset_index(drop=True)
        held = None
    else:
        Xtr, Xte, ytr, yte = _apply_idx(X, y, *idx)
        held = None if held_mask is None else held_mask[idx[1]]
    Xf, yf, cols, keep = _run_pipeline(Xtr, ytr, pipeline, outlier, seed)
    r, clf = _fit_eval(Xf, yf, Xte[cols], yte, seed, held=held)
    r.update(protocol="strict", pipeline=pipeline, n_features=len(cols),
             features=cols, train_removed=int((~keep).sum()),
             train_benign_removed=int(((~keep) & (ytr == 0)).sum()))
    return r


def run_matched_random(X, y, idx, seed, test_size=0.3):
    """Control for the grouped split (like leakdepth's C_train/C_full): a RANDOM split whose training sample has the same size and
    class counts as the grouped training side, scored on a random test sample with the grouped test side's class mix.  Separates the
    effect of unseen hosts from smaller training sets and a different class mix.  Counts are capped by the random pool."""
    yv = y.to_numpy()
    tr_g, te_g = idx
    ptr, pte = train_test_split(np.arange(len(yv)), test_size=test_size, stratify=yv, random_state=seed)
    rng = np.random.default_rng(seed)
    capped = False
    tr_take = []
    for c in (0, 1):
        pool = ptr[yv[ptr] == c]
        k = int((yv[tr_g] == c).sum())
        if k > len(pool):
            capped, k = True, len(pool)
        tr_take.append(rng.choice(pool, size=k, replace=False))
    need = {c: int((yv[te_g] == c).sum()) for c in (0, 1)}
    avail = {c: int((yv[pte] == c).sum()) for c in (0, 1)}
    scale = min([1.0] + [avail[c] / need[c] for c in (0, 1) if need[c] > 0])
    if scale < 1.0:
        capped = True
    te_take = [rng.choice(pte[yv[pte] == c], size=int(need[c] * scale), replace=False) for c in (0, 1)]
    tri, tei = np.sort(np.concatenate(tr_take)), np.sort(np.concatenate(te_take))
    Xtr, Xte, ytr, yte = _apply_idx(X, y, tri, tei)
    r, _ = _fit_eval(Xtr, ytr, Xte, yte, seed)
    r.update(protocol="strict", pipeline="ctrl_matched", n_features=X.shape[1], features=list(X.columns), train_removed=0,
             train_benign_removed=0, capped=bool(capped), n_train=int(len(tri)), n_test=int(len(tei)),
             test_attack_share=float(yte.mean()))
    return r


def run_naive(X, y, pipeline, outlier, seed, test_size=0.3, idx=None, held_mask=None):
    """Whole-dataset selection/filtering, then split (the leaky protocol).  With `idx` the same
    train/test rows as the strict run are used, restricted to the rows the whole-dataset filter kept."""
    Xf, yf, cols, keep = _run_pipeline(X, y, pipeline, outlier, seed)
    if idx is None:
        Xf, yf = Xf.reset_index(drop=True), yf.reset_index(drop=True)
        Xtr, Xte, ytr, yte = train_test_split(Xf, yf, test_size=test_size,
                                              stratify=yf, random_state=seed)
        held = None
    else:
        tr = idx[0][keep[idx[0]]]; te = idx[1][keep[idx[1]]]
        Xf = Xf.copy() if len(cols) < X.shape[1] else Xf
        Xtr, Xte, ytr, yte = (X[cols].iloc[tr].reset_index(drop=True), X[cols].iloc[te].reset_index(drop=True),
                              y.iloc[tr].reset_index(drop=True), y.iloc[te].reset_index(drop=True))
        held = None if held_mask is None else held_mask[te]
    r, clf = _fit_eval(Xtr, ytr, Xte, yte, seed, held=held)
    r.update(protocol="naive", pipeline=pipeline, n_features=len(cols),
             features=cols, train_removed=int((~keep).sum()),
             train_benign_removed=int(((~keep) & (y == 0)).sum()))
    return r


def run_cross(Xa, ya, Xb, yb, pipeline, outlier, seed):
    """Train on dataset A (strict pipeline), test on untouched dataset B.
    Only columns shared by A and B are used."""
    common = [c for c in Xa.columns if c in Xb.columns]
    Xa, Xb = Xa[common], Xb[common]
    Xf, yf, cols, keep = _run_pipeline(Xa, ya, pipeline, outlier, seed)
    r, _ = _fit_eval(Xf, yf, Xb[cols], yb, seed, calib=CROSS_CALIB)
    r.update(protocol="cross", pipeline=pipeline, n_features=len(cols),
             features=cols, train_removed=int((~keep).sum()),
             train_benign_removed=int(((~keep) & (ya == 0)).sum()))
    return r


def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else 1.0


# ------------------------------------------------------------------ CLI
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", nargs="+", required=True,
                    help="NetFlow CSV files (name=path or path)")
    ap.add_argument("--out", default="results/run.jsonl")
    ap.add_argument("--seeds", type=int, default=5)
    ap.add_argument("--group-control", action="store_true",
                    help="with --split group: also record a random-split baseline (ctrl_random) and a size/class-mix matched random baseline (ctrl_matched)")
    ap.add_argument("--seed-start", type=int, default=0, help="first seed (runs seed-start .. seeds-1)")
    ap.add_argument("--max-rows", type=int, default=300_000)
    ap.add_argument("--outlier", default="if", choices=["if", "ocsvm"])
    ap.add_argument("--no-dedup", action="store_true")
    ap.add_argument("--twin-free", action="store_true", help="also drop flows whose non-identifier features and label repeat another flow")
    ap.add_argument("--contamination", type=float, default=0.05)
    ap.add_argument("--clf", default="rf", choices=["rf", "xgb", "lgbm", "mlp"])
    ap.add_argument("--pipelines", nargs="+",
                    default=["base", "sel", "out", "sel_out", "out_sel"])
    ap.add_argument("--featsets", nargs="+", default=["all", "noid"])
    ap.add_argument("--protocols", nargs="+", default=["strict", "naive"],
                    choices=["strict", "naive"])
    ap.add_argument("--cross-only", action="store_true",
                    help="with --cross: skip the in-dataset runs")
    ap.add_argument("--cross-involving", default=None,
                    help="with --cross/--cross-only: only pairs that include this dataset")
    ap.add_argument("--split", default="random", choices=["random", "group", "loco"],
                    help="random = stratified flow split (default); group = whole source hosts held out; "
                         "loco = leave one attack category out (each category >= --loco-min rows in turn)")
    ap.add_argument("--loco-min", type=int, default=2000)
    ap.add_argument("--cross-family", action="store_true",
                    help="cross-dataset: keep only benign + attack families present in BOTH datasets")
    ap.add_argument("--cross-calib", type=float, default=0.0,
                    help="cross-dataset: also report MCC after tuning the threshold on this fraction of the target")
    ap.add_argument("--cross", action="store_true",
                    help="also run train-on-A / test-on-B for every ordered pair")
    a = ap.parse_args()
    global CONTAMINATION, CLF, CROSS_CALIB
    CONTAMINATION = a.contamination
    CROSS_CALIB = a.cross_calib
    CLF = a.clf

    named = {}
    for item in a.data:
        name, _, p = item.partition("=")
        if not p:
            name, p = Path(item).stem, item
        named[name] = p
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    def emit(rec):
        with out.open("a") as f:
            f.write(json.dumps(rec, default=float) + "\n")
        print(f"{rec.get('dataset','?'):>14} {rec['protocol']:>6} {rec['featset']:>4} "
              f"{rec['pipeline']:>8} seed={rec['seed']} MCC={rec['mcc']:.4f} "
              f"TNR={rec['tnr']:.4f} nf={rec['n_features']}"
              + (f" held={rec['held']} TPRheld={rec['tpr_held']:.3f}" if rec.get('tpr_held') is not None else "")
              + (f" MCCcal={rec['mcc_cal']:.3f}" if rec.get('mcc_cal') is not None else ""), flush=True)

    for seed in range(a.seed_start, a.seeds):
        loaded = {n: load_netflow(p, a.max_rows, seed, not a.no_dedup, with_meta=True, twin_free=a.twin_free) for n, p in named.items()}
        data = {n: (v[0], v[1]) for n, v in loaded.items()}
        meta = {n: v[2] for n, v in loaded.items()}
        for n, (X, y) in ([] if a.cross_only else data.items()):
            if a.split == "random":
                plans = [(None, None, None)]
            else:
                need = "group" if a.split == "group" else "attack"
                if meta[n][need] is None:
                    print(f"skip {n}: no {need} column for --split {a.split}", flush=True)
                    continue
                if a.split == "group":
                    plans = [("all", None, None)]
                else:
                    vc = meta[n]["attack"][y.to_numpy() == 1].value_counts()
                    plans = [(c, c, None) for c in vc[vc >= a.loco_min].index]
            for tag, held, _ in plans:
                try:
                    idx = None if a.split == "random" else split_idx(a.split, y, meta[n], seed, held=held)
                except ValueError as e:
                    print(f"skip {n} seed={seed}: {e}", flush=True)
                    continue
                hm = None if held is None else (meta[n]["attack"].to_numpy() == held)
                for fs in a.featsets:
                    Xf = feature_set(X, fs)
                    for pl in a.pipelines:
                        for pr in a.protocols:
                            fn = run_strict if pr == "strict" else run_naive
                            r = fn(Xf, y, pl, a.outlier, seed) if idx is None else fn(Xf, y, pl, a.outlier, seed, idx=idx, held_mask=hm)
                            if idx is not None:
                                r["test_attack_share"] = float(y.to_numpy()[idx[1]].mean())
                            r.update(dataset=n, featset=fs, seed=seed, split=a.split, held=held,
                                     outlier=a.outlier, contamination=a.contamination, clf=a.clf)
                            emit(r)
                    if a.group_control and a.split == "group" and idx is not None:
                        for nm in ("ctrl_random", "ctrl_matched"):
                            r = (run_strict(Xf, y, "base", a.outlier, seed) if nm == "ctrl_random"
                                 else run_matched_random(Xf, y, idx, seed))
                            r["pipeline"] = nm
                            r.update(dataset=n, featset=fs, seed=seed, split=a.split, held=held,
                                     outlier=a.outlier, contamination=a.contamination, clf=a.clf)
                            emit(r)
        if a.cross or a.cross_only:
            for na, (Xa, ya) in data.items():
                for nb, (Xb, yb) in data.items():
                    if na == nb or (a.cross_involving and a.cross_involving not in (na, nb)):
                        continue
                    fams = None
                    if a.cross_family:
                        if meta[na]["attack"] is None or meta[nb]["attack"] is None:
                            continue
                        fa = meta[na]["attack"].map(family_of); fb = meta[nb]["attack"].map(family_of)
                        fams = sorted((set(fa.dropna()) & set(fb.dropna())) - {"benign"})
                        if not fams:
                            print(f"skip {na}->{nb}: no shared attack family", flush=True)
                            continue
                        ka = fa.isin(fams + ["benign"]).to_numpy(); kb = fb.isin(fams + ["benign"]).to_numpy()
                        XA, yA, XB, yB = Xa[ka].reset_index(drop=True), ya[ka].reset_index(drop=True), Xb[kb].reset_index(drop=True), yb[kb].reset_index(drop=True)
                    else:
                        XA, yA, XB, yB = Xa, ya, Xb, yb
                    for fs in a.featsets:
                        for pl in a.pipelines:
                            r = run_cross(feature_set(XA, fs), yA, feature_set(XB, fs), yB, pl, a.outlier, seed)
                            r.update(dataset=f"{na}->{nb}", featset=fs, seed=seed, outlier=a.outlier,
                                     clf=a.clf, families=fams, n_train_rows=int(len(yA)), n_test_rows=int(len(yB)))
                            emit(r)


if __name__ == "__main__":
    main()
