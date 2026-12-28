"""The five checks. Each returns a dict: id, title, status (PASS|WARN|FAIL|SKIP), summary, evidence (list of rows), advice.
All checks are *screens*: a flag is a reason to look, not proof of a defect, and a pass is not a proof of validity."""
from __future__ import annotations
from dataclasses import dataclass, field
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.feature_selection import mutual_info_classif
from sklearn.metrics import balanced_accuracy_score, matthews_corrcoef
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.tree import DecisionTreeClassifier

from .io import MISSING, ID_PAT, numeric_matrix


@dataclass
class Config:
    seed: int = 0
    seeds: int = 3                    # repetitions for checks 4 and 5
    perfect: float = 0.999            # single-column held-out balanced accuracy -> FAIL
    strong: float = 0.95              # -> WARN
    spell_gap: float = 0.05           # raw minus canonical balanced accuracy
    order_thr: float = 0.80           # file-order balanced accuracy -> FAIL (sorted by label)
    min_groups: int = 20              # check 4 needs at least this many groups
    min_minority_rows: int = 300      # check 5: minimum minority-class rows in the modelling sample
    min_minority: float = 0.05        # check 4: minimum minority share in the grouped test side
    gap_warn: float = 0.10            # check 4: MCC(random) - MCC(grouped)
    gap_fail: float = 0.25
    proto_warn: float = 0.02          # check 5: MCC(naive) - MCC(strict)
    proto_fail: float = 0.05
    contamination: float = 0.05
    model_rows: int = 100_000         # subsample size for the model-based checks (4, 5)
    trees: int = 100
    keep_flagged: bool = False        # keep flagged columns as model features in checks 4 and 5
    drop: set = field(default_factory=set)


def _res(cid, title, status, summary, evidence=None, advice=""):
    return dict(id=cid, title=title, status=status, summary=summary, evidence=evidence or [], advice=advice)


# ------------------------------------------------------------------ shared single-column machinery
def canon_codes(s: pd.Series) -> np.ndarray:
    """Integer code per row; numerically equal strings share a code and all missing tokens share one code."""
    t = s.str.strip(); low = t.str.lower()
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
    """Held-out balanced accuracy of 'value -> majority training label'; values unseen in training get the training
    majority class, so high-cardinality columns cannot score well by memorising."""
    k = codes.max() + 1
    pos = np.bincount(codes[tr], weights=y[tr], minlength=k)
    cnt = np.bincount(codes[tr], minlength=k)
    maj = int(y[tr].mean() >= 0.5)
    tab = np.where(cnt > 0, (pos / np.maximum(cnt, 1) >= 0.5).astype(int), maj)
    return balanced_accuracy_score(y[te], tab[codes[te]])


def single_column_table(d: pd.DataFrame, y: np.ndarray, cols: list[str], cfg: Config) -> pd.DataFrame:
    n = len(d); idx = np.arange(n)
    tr, te = train_test_split(idx, test_size=0.5, stratify=y, random_state=cfg.seed)
    rows = []
    for c in cols:
        s = d[c]
        raw = lookup_bacc(pd.factorize(s)[0], y, tr, te)
        can = lookup_bacc(canon_codes(s), y, tr, te)
        num = pd.to_numeric(s.str.strip(), errors="coerce")
        tree = np.nan
        if num.notna().mean() >= 0.95 and num.nunique() > 1:
            x = np.clip(np.nan_to_num(num.fillna(0).to_numpy(float), posinf=1e18, neginf=-1e18), -1e18, 1e18).reshape(-1, 1)
            m = DecisionTreeClassifier(max_depth=4, min_samples_leaf=50, random_state=cfg.seed).fit(x[tr], y[tr])
            tree = balanced_accuracy_score(y[te], m.predict(x[te]))
        best = max(can, tree) if not np.isnan(tree) else can
        rows.append(dict(column=c, identifier_like=bool(ID_PAT.search(c)), bacc_raw=raw, bacc_canon=can, bacc_tree=tree, best=best))
    return pd.DataFrame(rows)


def flagged_columns(tab: pd.DataFrame, cfg: Config) -> set:
    spell = (tab.bacc_raw >= cfg.strong) & (tab.bacc_raw - tab.bacc_canon >= cfg.spell_gap)
    return set(tab.column[spell | (tab.best >= cfg.strong)])


def _evid(df):
    return [{k: (None if (isinstance(v, float) and np.isnan(v)) else (round(v, 4) if isinstance(v, float) else v))
             for k, v in r.items()} for r in df.to_dict("records")]


# ------------------------------------------------------------------ check 1: identifiers and single-column leakage
def check_identifiers(ctx):
    cfg, tab = ctx["cfg"], ctx["table"]
    perfect = tab[tab.best >= cfg.perfect]
    strong = tab[(tab.best >= cfg.strong) & (tab.best < cfg.perfect)]
    ids = tab[(tab.identifier_like) & (tab.best >= cfg.strong)]
    show = tab[tab.best >= cfg.strong].sort_values("best", ascending=False).head(15)
    if len(perfect):
        st = "FAIL"
    elif len(strong):
        st = "WARN"
    else:
        st = "PASS"
    msg = (f"{len(perfect)} column(s) alone reach >= {cfg.perfect:.3f} held-out balanced accuracy, {len(strong)} more reach "
           f">= {cfg.strong:.2f}; {len(ids)} of the strong ones look like identifiers by name.")
    adv = ("Remove or justify each flagged column, rerun without them, and report both results. Identifier columns "
           "(addresses, ports, timestamps) describe the capture setup rather than the traffic.") if st != "PASS" else ""
    return _res("C1", "Identifiers and single-column leakage", st, msg, _evid(show[["column", "identifier_like", "bacc_canon", "bacc_tree", "best"]]), adv)


# ------------------------------------------------------------------ check 2: formatting / spelling artifacts
def check_spelling(ctx):
    cfg, tab = ctx["cfg"], ctx["table"]
    sp = tab[(tab.bacc_raw >= cfg.strong) & (tab.bacc_raw - tab.bacc_canon >= cfg.spell_gap)].sort_values("bacc_raw", ascending=False)
    if len(sp):
        st = "FAIL"
        msg = (f"{len(sp)} column(s) predict the label from how values are written (raw spelling) but not from what they mean "
               f"(canonical value): e.g. '0' vs '0.0', '' vs 'NaN'.")
        adv = ("The label can be read off a formatting convention of the export, not off the traffic. Normalise value formats "
               "before training; report results after normalisation.")
    else:
        st, msg, adv = "PASS", "No column predicts the label from spelling alone.", ""
    return _res("C2", "Formatting and spelling artifacts", st, msg, _evid(sp[["column", "bacc_raw", "bacc_canon"]].head(15)), adv)


# ------------------------------------------------------------------ check 3: row order and duplication
def check_order(ctx):
    cfg, d, y = ctx["cfg"], ctx["d"], ctx["y"]
    n = len(y); idx = np.arange(n)
    tr, te = train_test_split(idx, test_size=0.5, stratify=y, random_state=cfg.seed)
    order = np.minimum((idx * 20) // n, 19)
    ob = lookup_bacc(order, y, tr, te)
    runs = 1 + int(np.count_nonzero(np.diff(y)))
    exp_runs = 1 + 2 * n * y.mean() * (1 - y.mean())          # expected number of runs if order were random
    feat = ctx["feature_cols"]
    key = pd.util.hash_pandas_object(d[feat], index=False) if feat else pd.Series(np.arange(n))
    dup_share = float(key.duplicated(keep=False).mean())
    # duplicates whose copies carry different labels are label noise; duplicates across a random split leak
    lab_conflict = float(pd.DataFrame({"k": key, "y": y}).groupby("k").y.nunique().gt(1).mean())
    clustered = runs <= min(20, 0.1 * exp_runs)          # a handful of label blocks; catches files whose minority class is tiny
    sorted_ = bool(ob >= cfg.order_thr or clustered)
    if sorted_:
        st = "FAIL"
    elif dup_share >= 0.20:
        st = "WARN"
    else:
        st = "PASS"
    msg = (f"File position alone gives balanced accuracy {ob:.3f} ({'sorted' if sorted_ else 'not sorted'} by label; label runs "
           f"{runs} vs ~{exp_runs:.0f} expected if shuffled). {dup_share*100:.1f}% of rows have an exact duplicate "
           f"(feature-wise); {lab_conflict*100:.2f}% of duplicate groups carry conflicting labels.")
    adv = ""
    if sorted_:
        adv = "Never use contiguous or head/tail splits on this file; shuffle (or use grouped/time splits) before any split."
    if dup_share >= 0.20:
        adv += (" " if adv else "") + "Many exact duplicates will fall on both sides of a random split; deduplicate first or report it."
    ev = [dict(measure="file-order balanced accuracy", value=round(float(ob), 4)),
          dict(measure="label runs (observed / expected if shuffled)", value=f"{runs} / {exp_runs:.0f}"),
          dict(measure="rows with an exact duplicate (%)", value=round(dup_share * 100, 2)),
          dict(measure="duplicate groups with conflicting labels (%)", value=round(lab_conflict * 100, 3))]
    return _res("C3", "Row order and duplication", st, msg, ev, adv)


# ------------------------------------------------------------------ model helpers
def _rf(cfg, seed):
    return RandomForestClassifier(n_estimators=cfg.trees, n_jobs=-1, random_state=seed, min_samples_leaf=1)


def _subsample(n, k, y, seed):
    if n <= k:
        return np.arange(n)
    sel, _ = train_test_split(np.arange(n), train_size=k, stratify=y, random_state=seed)
    return np.sort(sel)


def _model_matrix(ctx):
    """Numeric features for the model checks: identifier-like and flagged columns are excluded (unless keep_flagged)."""
    cfg, d = ctx["cfg"], ctx["d"]
    excl = set(cfg.drop) | {c for c in (ctx.get("group_col"), ctx.get("time_col")) if c}
    if not cfg.keep_flagged:
        excl |= flagged_columns(ctx["table"], cfg)
        excl |= {c for c in ctx["feature_cols"] if ID_PAT.search(c)}
    cols = [c for c in ctx["feature_cols"] if c not in excl]
    X, kept, _ = numeric_matrix(d, cols)
    return X, kept, sorted(excl & set(ctx["feature_cols"]))


# ------------------------------------------------------------------ controls for check 4 (training size and class mix)
def _matched_random_mcc(X, y, tr_counts, te_counts, seed, cfg):
    """MCC of a model trained on a RANDOM training sample whose size and class counts match a harder split's training side
    (C_train), scored on a random test sample whose class mix matches that split's test side (C_full). Without this control a
    grouped/chronological gap mixes the effect of unseen hosts/periods with smaller training sets and different class mix.
    Counts are capped by what the random pool offers; `capped` reports whether that happened."""
    idx = np.arange(len(y))
    ptr, pte = train_test_split(idx, test_size=0.3, stratify=y, random_state=seed)
    rng = np.random.default_rng(seed)
    capped = False
    take_tr = []
    for c in (0, 1):
        pool = ptr[y[ptr] == c]
        k = int(tr_counts.get(c, 0))
        if k > len(pool): capped = True; k = len(pool)
        take_tr.append(rng.choice(pool, size=k, replace=False))
    need = {c: int(te_counts.get(c, 0)) for c in (0, 1)}
    avail = {c: int((y[pte] == c).sum()) for c in (0, 1)}
    scale = min([1.0] + [avail[c] / need[c] for c in (0, 1) if need[c] > 0])
    if scale < 1.0: capped = True
    take_te = [rng.choice(pte[y[pte] == c], size=int(need[c] * scale), replace=False) for c in (0, 1)]
    tri, tei = np.concatenate(take_tr), np.concatenate(take_te)
    if len(np.unique(y[tri])) < 2 or len(np.unique(y[tei])) < 2:
        return np.nan, True
    return matthews_corrcoef(y[tei], _rf(cfg, seed).fit(X[tri], y[tri]).predict(X[tei])), capped


def _counts(yv):
    return {0: int((yv == 0).sum()), 1: int((yv == 1).sum())}


def _gap_summary(rows, what, cfg):
    """rows: (mcc_random, mcc_random_matched, mcc_hard) per valid seed. Returns (status, summary text, evidence rows, controlled gap, ci)."""
    A = np.array(rows, float)
    A = A[~np.isnan(A).any(axis=1)]
    mr, mc, mh = A.mean(axis=0)
    raw = mr - mh
    d, dci = _mean_ci(A[:, 1] - A[:, 2])            # controlled gap: matched random minus hard split, paired by seed
    significant = dci is None or abs(d) > dci
    eff = d if (significant and d > 0) else 0.0
    st = "FAIL" if eff >= cfg.gap_fail else ("WARN" if eff >= cfg.gap_warn else "PASS")
    share = (mr - mc) / raw if raw > 0.01 else float("nan")
    fmt = lambda m, c: f"{m:+.3f}" + (f" \u00b1 {c:.3f}" if c is not None else "")
    txt = (f"MCC {mr:.3f} (random split) -> {mc:.3f} (random split with the same training size and class mix as the {what} split) -> {mh:.3f} ({what} split). "
           f"Raw gap {raw:+.3f}; controlled gap (matched random minus {what}) {fmt(d, dci)} over {len(A)} paired seeds"
           + ("" if significant else " [interval includes 0]")
           + ("" if np.isnan(share) else f"; {share*100:.0f}% of the raw gap is explained by training size and class mix alone")
           + ".")
    ev = [dict(measure=f"{what}: MCC random split", value=round(float(mr), 4)),
          dict(measure=f"{what}: MCC random split, size and class mix matched", value=round(float(mc), 4)),
          dict(measure=f"{what}: MCC {what} split", value=round(float(mh), 4)),
          dict(measure=f"{what}: raw gap", value=round(float(raw), 4)),
          dict(measure=f"{what}: controlled gap (mean)", value=round(float(d), 4)),
          dict(measure=f"{what}: controlled gap (95% half-width)", value=None if dci is None else round(dci, 4)),
          dict(measure=f"{what}: seeds used", value=len(A))]
    return st, txt, ev, d, dci


# ------------------------------------------------------------------ check 4: host (group) generalisation
def _group_part(ctx):
    cfg, d, y = ctx["cfg"], ctx["d"], ctx["y"]
    gcol = ctx.get("group_col")
    if not gcol:
        return _res("C4", "Host-grouped generalisation", "SKIP", "No group column given or detected (use --group-col, e.g. the source address).",
                    advice="Without a host column, performance on unseen hosts cannot be assessed; say so as a limitation.")
    if gcol not in d.columns:
        return _res("C4", "Host-grouped generalisation", "SKIP", f"Group column '{gcol}' not found.")
    g = pd.factorize(d[gcol])[0]
    ng = int(g.max() + 1)
    if ng < cfg.min_groups:
        return _res("C4", "Host-grouped generalisation", "SKIP", f"Only {ng} distinct values in '{gcol}' (< {cfg.min_groups}); a grouped split would be unstable.")
    X, kept, excluded = _model_matrix(ctx)
    if X.shape[1] == 0:
        return _res("C4", "Host-grouped generalisation", "SKIP", "No usable numeric features after excluding identifiers.")
    sel = _subsample(len(y), cfg.model_rows, y, cfg.seed)
    X, yy, gg = X[sel], y[sel], g[sel]
    rows, skipped = [], 0
    for s in range(cfg.seeds):
        seed = cfg.seed + s
        tr, te = train_test_split(np.arange(len(yy)), test_size=0.3, stratify=yy, random_state=seed)
        mr = matthews_corrcoef(yy[te], _rf(cfg, seed).fit(X[tr], yy[tr]).predict(X[te]))
        gtr, gte = next(GroupShuffleSplit(n_splits=1, test_size=0.3, random_state=seed).split(X, yy, gg))
        ok = len(np.unique(yy[gtr])) == 2 and len(np.unique(yy[gte])) == 2 and min(yy[gte].mean(), 1 - yy[gte].mean()) >= cfg.min_minority
        if not ok:
            skipped += 1
            continue
        mg = matthews_corrcoef(yy[gte], _rf(cfg, seed).fit(X[gtr], yy[gtr]).predict(X[gte]))
        mc, _cap = _matched_random_mcc(X, yy, _counts(yy[gtr]), _counts(yy[gte]), seed, cfg)
        rows.append((mr, mc, mg))
    if not rows:
        return _res("C4", "Host-grouped generalisation", "SKIP", f"No valid grouped split in {cfg.seeds} seeds (a test side lacked a class or had < {cfg.min_minority:.0%} minority).",
                    advice="Increase --seeds or use a dataset with more hosts per class.")
    st, txt, ev, d, dci = _gap_summary(rows, "host-grouped", cfg)
    msg = f"Whole hosts ('{gcol}', {ng} groups) held out. " + txt + (f" {skipped} seed(s) skipped (invalid split)." if skipped else "")
    adv = ("Report a host-grouped (or time-aware) result next to the random one, over many splits; random-split scores overstate performance on new hosts."
           if st != "PASS" else "")
    ev += [dict(measure="groups", value=ng), dict(measure="features used", value=len(kept)),
           dict(measure="columns excluded (identifiers/flagged)", value=", ".join(excluded[:12]) + (" ..." if len(excluded) > 12 else ""))]
    return _res("C4", "Host-grouped generalisation", st, msg, ev, adv)


# ------------------------------------------------------------------ time-aware part of check 4
def _parse_time(series: pd.Series):
    """Sortable float per row, or None if the column is not a usable timestamp (numeric epoch or a parsable date string)."""
    t = series.str.strip()
    num = pd.to_numeric(t, errors="coerce")
    if num.notna().mean() >= 0.95:
        return num.to_numpy(float)
    dt = pd.to_datetime(t, errors="coerce", format="mixed")
    if dt.notna().mean() >= 0.95:
        return (dt.astype("int64") / 1e9).where(dt.notna()).to_numpy(float)
    return None


def _time_part(ctx):
    cfg, d, y = ctx["cfg"], ctx["d"], ctx["y"]
    tcol = ctx.get("time_col")
    T = "Time-aware generalisation"
    if not tcol:
        return _res("C4", T, "SKIP", "No time column given (use --time-col).")
    if tcol not in d.columns:
        return _res("C4", T, "SKIP", f"Time column '{tcol}' not found.")
    tv = _parse_time(d[tcol])
    if tv is None:
        return _res("C4", T, "SKIP", f"Time column '{tcol}' is not a usable timestamp (< 95% parse as numbers or dates).")
    ok_rows = np.flatnonzero(~np.isnan(tv))
    if np.unique(tv[ok_rows]).size < 100:
        return _res("C4", T, "SKIP", f"Time column '{tcol}' has fewer than 100 distinct values; a chronological split would be meaningless.")
    X, kept, excluded = _model_matrix(ctx)
    if X.shape[1] == 0:
        return _res("C4", T, "SKIP", "No usable numeric features after excluding identifiers.")
    sub = _subsample(len(ok_rows), cfg.model_rows, y[ok_rows], cfg.seed)
    idx = ok_rows[sub]
    idx = idx[np.argsort(tv[idx], kind="stable")]           # chronological order
    Xs, ys = X[idx], y[idx]
    n = len(ys)
    cuts = [(a / 10, a / 10 + 0.1) for a in (4, 5, 6, 7, 8, 9)]   # expanding window: train on everything before, test on the next 10%
    rows = []
    for k, (a, b) in enumerate(cuts):
        tr = np.arange(int(round(a * n))); te = np.arange(int(round(a * n)), int(round(b * n)))
        if len(np.unique(ys[tr])) < 2 or len(np.unique(ys[te])) < 2 or min(ys[te].mean(), 1 - ys[te].mean()) < cfg.min_minority:
            continue
        seed = cfg.seed + k
        mt = matthews_corrcoef(ys[te], _rf(cfg, seed).fit(Xs[tr], ys[tr]).predict(Xs[te]))
        rtr, rte = train_test_split(np.arange(n), test_size=len(te) / n, stratify=ys, random_state=seed)
        mr = matthews_corrcoef(ys[rte], _rf(cfg, seed).fit(Xs[rtr], ys[rtr]).predict(Xs[rte]))
        mc, _cap = _matched_random_mcc(Xs, ys, _counts(ys[tr]), _counts(ys[te]), seed, cfg)
        rows.append((mr, mc, mt))
    if not rows:
        return _res("C4", T, "SKIP", "No chronological window had both classes (>= min minority share) on both sides; "
                    "attacks are probably confined to a few time windows.",
                    advice="State that temporal generalisation could not be assessed on this file.")
    st, txt, ev, d, dci = _gap_summary(rows, "chronological", cfg)
    msg = f"Time column '{tcol}', {len(rows)} of {len(cuts)} expanding windows valid. " + txt
    adv = "Report a chronological result next to the random one; random splits let the model see the future." if st != "PASS" else ""
    return _res("C4", T, st, msg, ev, adv)


def check_group(ctx):
    """Check 4: generalisation to unseen hosts and unseen periods. Status is the worst of the parts that could run."""
    parts = [("host", _group_part(ctx)), ("time", _time_part(ctx))]
    live = [(n, p) for n, p in parts if p["status"] != "SKIP"]
    title = "Generalisation to unseen hosts and periods"
    if not live:
        return _res("C4", title, "SKIP", " ".join(f"[{n}] {p['summary']}" for n, p in parts),
                    advice="Without a host or time column, generalisation beyond random flow-level splits cannot be assessed; state this as a limitation.")
    order = {"FAIL": 3, "WARN": 2, "PASS": 1}
    st = max((p["status"] for _, p in live), key=lambda s: order[s])
    msg = " ".join(f"[{n}] {p['summary']}" for n, p in parts)
    ev = [dict(r, measure=f"{n}: {r['measure']}") for n, p in live for r in p["evidence"]]
    adv = " ".join(p["advice"] for _, p in live if p["advice"])
    return _res("C4", title, st, msg, ev, adv)


# ------------------------------------------------------------------ check 5: train-only fitting (naive vs strict protocol)
def _select_k(Xf, yf, k, seed):
    m = _subsample(len(yf), 20_000, yf, seed)
    mi = mutual_info_classif(Xf[m], yf[m], random_state=seed)
    return np.sort(np.argsort(-mi)[:k])


def _iforest_keep(X, cfg, seed):
    f = IsolationForest(n_estimators=100, contamination=cfg.contamination, random_state=seed, n_jobs=-1).fit(X)
    return f.predict(X) == 1


def _mean_ci(x):
    """mean and 95% t-interval half-width (None if fewer than 3 values)."""
    x = np.asarray(x, float); m = float(x.mean())
    if len(x) < 3:
        return m, None
    from scipy import stats
    return m, float(stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)))


def check_protocol(ctx):
    cfg, y = ctx["cfg"], ctx["y"]
    Xall, kept, _ = _model_matrix(ctx)
    T = "Train-only fitting (naive vs strict)"
    if Xall.shape[1] < 4:
        return _res("C5", T, "SKIP", "Fewer than 4 usable numeric features.")
    sel0 = _subsample(len(y), cfg.model_rows, y, cfg.seed)
    nmin = int(min(y[sel0].sum(), len(sel0) - y[sel0].sum()))
    if nmin < cfg.min_minority_rows:
        return _res("C5", T, "SKIP",
                    f"The minority class has only {nmin} rows in the {len(sel0):,}-row modelling sample (< {cfg.min_minority_rows}); the classifier "
                    "degenerates to the majority class, so MCC would be 0 under both protocols and say nothing.",
                    advice="Use a dataset or sample with a usable minority class, or state that this check could not be run.")
    k = max(2, Xall.shape[1] // 2)
    rows = []
    for s in range(cfg.seeds):
        seed = cfg.seed + s
        sel = _subsample(len(y), cfg.model_rows, y, seed)          # a fresh modelling sample per seed: intervals include sampling variation
        X, yy = Xall[sel], y[sel]
        # naive: selector (uses labels) and outlier filter fitted on ALL rows; the test side is filtered data
        cols = _select_k(X, yy, k, seed)
        keep = _iforest_keep(X[:, cols], cfg, seed)
        Xn, yn = X[keep][:, cols], yy[keep]
        tr, te = train_test_split(np.arange(len(yn)), test_size=0.3, stratify=yn, random_state=seed)
        naive = matthews_corrcoef(yn[te], _rf(cfg, seed).fit(Xn[tr], yn[tr]).predict(Xn[te]))
        # strict: split first, fit selector and filter on the training side only, never touch the test side
        tr, te = train_test_split(np.arange(len(yy)), test_size=0.3, stratify=yy, random_state=seed)
        cols = _select_k(X[tr], yy[tr], k, seed)
        keep = _iforest_keep(X[tr][:, cols], cfg, seed)
        Xt, yt = X[tr][keep][:, cols], yy[tr][keep]
        strict = matthews_corrcoef(yy[te], _rf(cfg, seed).fit(Xt, yt).predict(X[te][:, cols]))
        base = matthews_corrcoef(yy[te], _rf(cfg, seed).fit(X[tr], yy[tr]).predict(X[te]))
        rows.append((naive, strict, base))
    A = np.array(rows)
    mn, ms, mb = A.mean(axis=0)
    gap, gci = _mean_ci(A[:, 0] - A[:, 1])
    sb, sbci = _mean_ci(A[:, 1] - A[:, 2])
    significant = gci is None or abs(gap) > gci            # interval excludes 0 (or too few seeds to say)
    eff = abs(gap) if significant else 0.0
    st = "FAIL" if eff >= cfg.proto_fail else ("WARN" if eff >= cfg.proto_warn else "PASS")
    fmt = lambda m, c: f"{m:+.3f}" + (f" \u00b1 {c:.3f}" if c is not None else "")
    msg = (f"Selection (mutual information, top {k} of {Xall.shape[1]}) + Isolation Forest (c={cfg.contamination}) scores MCC {mn:.3f} when fitted "
           f"on all data with a filtered test side (naive) vs {ms:.3f} fitted on training data only (strict); plain baseline {mb:.3f}. "
           f"Protocol effect (naive minus strict, mean \u00b1 95% interval over {len(rows)} paired seeds) {fmt(gap, gci)}"
           + ("" if significant else " [interval includes 0: not distinguishable from no effect]")
           + f"; strict minus baseline {fmt(sb, sbci)}.")
    adv = ("Fit every data-dependent step (selection, scaling, outlier filter, resampling) after the split, on training rows only, and never filter the test set."
           if st != "PASS" else "A small or uncertain protocol effect here does not clear other pipelines; this probes one selector and one filter.")
    ev = [dict(measure="MCC naive", value=round(float(mn), 4)), dict(measure="MCC strict", value=round(float(ms), 4)),
          dict(measure="MCC baseline (no engineering)", value=round(float(mb), 4)),
          dict(measure="naive minus strict (mean)", value=round(float(gap), 4)),
          dict(measure="naive minus strict (95% half-width)", value=None if gci is None else round(gci, 4)),
          dict(measure="strict minus baseline (mean)", value=round(float(sb), 4)),
          dict(measure="strict minus baseline (95% half-width)", value=None if sbci is None else round(sbci, 4)),
          dict(measure="seeds (naive higher than strict in)", value=f"{len(rows)} ({int((A[:, 0] > A[:, 1]).sum())})"),
          dict(measure="features kept / total", value=f"{k} / {Xall.shape[1]}")]
    out = _res("C5", T, st, msg, ev, adv)
    out["per_seed"] = [dict(naive=float(a), strict=float(b), baseline=float(c)) for a, b, c in rows]
    return out
