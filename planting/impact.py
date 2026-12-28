"""Impact of each planted problem on the score of a plain classifier (Paper 2, planted-artifact validation, Part 3.2).

For every derived file and for the clean base (P0) the same models are trained under the same splits and seeds; the
impact of a problem is the planted file's MCC minus the base's MCC, paired by (view, split, fold, classifier, seed)
(see impact_summary.py). Records are appended as JSON lines; a rerun skips records already present (resume).

A problem can only change a score under an evaluation practice that exposes it, so each problem is run under the
feature view(s) and split(s) that match it (PLAN below); the base is run under all of them.

Feature views (built from the file read as strings)
  num     the eight NetFlow features parsed as numbers; an empty field becomes NaN (strict practice)
  num_id  num + source/destination address (as integer) and ports (common naive practice; exposes P2, P8)
  str     the eight features label-encoded from their RAW strings (sorted), fitted on the training side, unseen = -1
          (categorical encoding of exported values, as in the Edge-IIoTset recipe; exposes P1)
Splits
  random    stratified 70/30, redrawn per seed
  group     whole source hosts to the test side until >= 30 % of rows, each class >= 5 % of its rows on each side,
            up to 200 draws, >= 20 hosts (same rule as src/ids_lf.py split_idx 'group'); "no valid split" is recorded
  group_ctrl  matched random control for that group split: random training sample with the group training side's
            size and class counts, random test sample with its class mix (same as src/ids_lf.py run_matched_random)
  loso      leave one session out: train on the other sessions, test on the held one (one record per held session)
  group_role  sensitivity check: host split stratified by device role (testbed_roles.json), so no role is entirely
            unseen in training; + group_role_ctrl (matched control). Run for P0, P0s and P5, numbers only. Group splits
            also record benign false alarms by role of the source host (fpr_by_role).
  position  first 70 % of rows in FILE ORDER for training, last 30 % for testing (train_test_split(shuffle=False);
            exposes P3)
Every record also stores recall_by_family = {family: [test flows, detected, training flows]} (per-family recall and
whether the family was seen in training), summarised by impact_summary.py into family_recall.csv.
Classifiers: random forest, XGBoost, LightGBM, 100 trees, otherwise defaults (as in the host-grouped experiments).

Usage
  python planting/impact.py --dir data/testbed_v2/planted --out results_planted/impact_rf.jsonl --clf rf --seeds 10
  options: --files P0_base,P2_s100 (subset)  --seed-start 0  --plan-only (print the work list and exit)
"""
import argparse
import json
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import balanced_accuracy_score, f1_score, matthews_corrcoef, roc_auc_score
from sklearn.model_selection import train_test_split

FEATS = ["PROTOCOL", "L7_PROTO", "IN_BYTES", "OUT_BYTES", "IN_PKTS", "OUT_PKTS", "TCP_FLAGS",
         "FLOW_DURATION_MILLISECONDS"]
IDS = ["IPV4_SRC_ADDR", "L4_SRC_PORT", "IPV4_DST_ADDR", "L4_DST_PORT"]
ALL_SPLITS = ["random", "group", "loso", "position"]          # group also emits group_ctrl
# problem -> (views, splits). Each planted file is compared with P0 under exactly these.
PLAN = {
    "P0": (["num", "num_id", "str"], ALL_SPLITS),
    "P1": (["str", "num"], ["random", "group"]),           # num: values unchanged, impact expected ~0 (negative check)
    "P2": (["num_id", "num"], ["random", "group"]),        # num: addresses not used, impact expected ~0
    "P3": (["num"], ["position", "random"]),               # random: order not used, impact expected ~0
    "P4": (["num"], ["random", "group"]),
    "P0s": (["num"], ["random", "group"]),                 # single-session reference for the captured P5 files
    "P5": (["num"], ["random", "group"]),                  # captured host_confined session (one session: no loso)
    "P6": (["num"], ["random", "group", "loso"]),          # time-confined, planted from the base
    "P6c": (["num"], ["random", "group", "loso"]),         # its size-matched control (same attack rows removed)
    "P7": (["num"], ["loso", "random"]),
    "P8": (["num_id", "num"], ["random", "group"]),
}
# extra (view, split) pairs: the role-stratified host split (sensitivity check for unseen device types), numbers only
EXTRA = {"P0": [("num", "group_role")], "P0s": [("num", "group_role")], "P5": [("num", "group_role")]}
ROLES_FILE = Path(__file__).resolve().parent / "testbed_roles.json"


def load_roles(path=None):
    """address -> device role (testbed compose file); addresses not in the lab map (planted tags) -> 'other'."""
    f = Path(path) if path else ROLES_FILE
    return json.loads(f.read_text())["roles"] if f.exists() else {}


def role_split(y, g, roles, seed, test_frac=0.3):
    """Role-stratified host split: within every device role, round(30 %) of its hosts (at least 1, at most all but 1)
    go to the test side, so that no role is entirely unseen in training. Roles with one host (servers, attacker,
    unknown addresses) are put on either side at random. Same class constraint as group_split (each class >= 5 % of
    its rows on each side), up to 200 draws. Returns train, test and the number of test hosts per role."""
    rng = np.random.default_rng(seed)
    ug, inv = np.unique(g, return_inverse=True)
    r_of = np.array([roles.get(h, "other") for h in ug])
    cnt = np.bincount(inv)
    atk = np.bincount(inv, weights=y)
    tot_a, tot_b = atk.sum(), (cnt - atk).sum()
    for _ in range(200):
        te_g = np.zeros(len(ug), bool)
        for r in np.unique(r_of):
            hs = np.flatnonzero(r_of == r)
            if len(hs) == 1:
                te_g[hs] = rng.random() < test_frac
                continue
            k = min(max(1, int(round(test_frac * len(hs)))), len(hs) - 1)
            te_g[rng.choice(hs, k, replace=False)] = True
        ta, tb = atk[te_g].sum(), (cnt[te_g] - atk[te_g]).sum()
        if min(ta, tot_a - ta) >= 0.05 * tot_a and min(tb, tot_b - tb) >= 0.05 * tot_b:
            m = te_g[inv]
            per = {r: int(te_g[r_of == r].sum()) for r in np.unique(r_of)}
            return np.flatnonzero(~m), np.flatnonzero(m), per
    raise ValueError("no acceptable role-stratified split in 200 draws")


def hosts_by_role(hosts, roles):
    from collections import Counter
    return dict(Counter(roles.get(h, "other") for h in hosts))


def role_fpr(pred, yte, g_te, roles):
    """Benign false alarms on the test side by device role of the source host: {role: [benign flows, false alarms]}."""
    out = {}
    r = np.array([roles.get(h, "other") for h in g_te])
    for k in np.unique(r):
        m = (r == k) & (yte == 0)
        if m.any():
            out[str(k)] = [int(m.sum()), int(pred[m].sum())]
    return out


def ip_int(s):
    p = s.str.split(".", expand=True).astype(np.int64).to_numpy()
    return (p[:, 0] << 24) | (p[:, 1] << 16) | (p[:, 2] << 8) | p[:, 3]


def problem_of(name):
    return "P0s" if name.startswith("P0s") else name.split("_", 1)[0]


XGB_BASE_SCORE = None   # Amendment X1 (2026-12-05): --xgb-base-score 0.5; None = the old behaviour (xgboost's default)
LGBM_NO_BFA = False     # Amendment L1 (2026-12-05): --lgbm-no-boost-from-average; False = the old behaviour


def make_clf(clf, seed):
    if clf == "rf":
        from sklearn.ensemble import RandomForestClassifier
        return RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=seed)
    if clf == "xgb":
        from xgboost import XGBClassifier
        kw = {} if XGB_BASE_SCORE is None else {"base_score": XGB_BASE_SCORE}
        return XGBClassifier(n_estimators=100, n_jobs=-1, random_state=seed, verbosity=0, **kw)
    if clf == "lgbm":
        from lightgbm import LGBMClassifier
        kw = {"boost_from_average": False} if LGBM_NO_BFA else {}
        return LGBMClassifier(n_estimators=100, n_jobs=-1, random_state=seed, verbose=-1, **kw)
    raise ValueError(clf)


def num_view(d, with_ids):
    X = pd.DataFrame({c: pd.to_numeric(d[c].replace("", np.nan), errors="coerce") for c in FEATS})
    if with_ids:
        X["IPV4_SRC_ADDR"], X["IPV4_DST_ADDR"] = ip_int(d.IPV4_SRC_ADDR), ip_int(d.IPV4_DST_ADDR)
        X["L4_SRC_PORT"], X["L4_DST_PORT"] = d.L4_SRC_PORT.astype(np.int64), d.L4_DST_PORT.astype(np.int64)
    return X


def str_codes(d, tr, te):
    """Label-encoder codes of the raw strings (sorted unique strings, as sklearn's LabelEncoder), fitted on the training
    rows only; unseen strings -> -1."""
    Xtr, Xte = {}, {}
    for c in FEATS:
        cats = pd.Index(np.sort(pd.unique(d[c].to_numpy()[tr])))
        Xtr[c] = cats.get_indexer(d[c].to_numpy()[tr])
        Xte[c] = cats.get_indexer(d[c].to_numpy()[te])
    return pd.DataFrame(Xtr), pd.DataFrame(Xte)


def group_split(y, g, seed, test_size=0.3):
    """Same rule as src/ids_lf.py split_idx('group')."""
    n = len(y)
    rng = np.random.default_rng(seed)
    ug, inv = np.unique(g, return_inverse=True)
    if len(ug) < 20:
        raise ValueError(f"only {len(ug)} source hosts")
    cnt = np.bincount(inv)
    atk = np.bincount(inv, weights=y)
    tot_a, tot_b = atk.sum(), (cnt - atk).sum()
    for _ in range(200):
        te_g = np.zeros(len(ug), bool)
        tot = 0
        for i in rng.permutation(len(ug)):
            if tot >= test_size * n:
                break
            te_g[i] = True
            tot += cnt[i]
        ta, tb = atk[te_g].sum(), (cnt[te_g] - atk[te_g]).sum()
        if min(ta, tot_a - ta) >= 0.05 * tot_a and min(tb, tot_b - tb) >= 0.05 * tot_b:
            m = te_g[inv]
            return np.flatnonzero(~m), np.flatnonzero(m)
    raise ValueError("no acceptable grouped split in 200 draws")


def matched_idx(y, tr_g, te_g, seed, test_size=0.3):
    """Same as src/ids_lf.py run_matched_random: returns (train, test, capped)."""
    ptr, pte = train_test_split(np.arange(len(y)), test_size=test_size, stratify=y, random_state=seed)
    rng = np.random.default_rng(seed)
    capped, tr_take = False, []
    for c in (0, 1):
        pool = ptr[y[ptr] == c]
        k = int((y[tr_g] == c).sum())
        if k > len(pool):
            capped, k = True, len(pool)
        tr_take.append(rng.choice(pool, size=k, replace=False))
    need = {c: int((y[te_g] == c).sum()) for c in (0, 1)}
    avail = {c: int((y[pte] == c).sum()) for c in (0, 1)}
    scale = min([1.0] + [avail[c] / need[c] for c in (0, 1) if need[c] > 0])
    capped = capped or scale < 1.0
    te_take = [rng.choice(pte[y[pte] == c], size=int(need[c] * scale), replace=False) for c in (0, 1)]
    return np.sort(np.concatenate(tr_take)), np.sort(np.concatenate(te_take)), capped


def family_recall(pred, fam_te, fam_tr):
    """{family: [test flows, detected, training flows]} for every attack family on the test side."""
    out = {}
    tr_counts = pd.Series(fam_tr).value_counts()
    for f in np.unique(fam_te):
        if f == "Benign":
            continue
        m = fam_te == f
        out[str(f)] = [int(m.sum()), int(pred[m].sum()), int(tr_counts.get(f, 0))]
    return out


def fit_score(clf, seed, Xtr, ytr, Xte, yte, g_te=None, roles=None, fam_te=None, fam_tr=None):
    r = {"n_train": int(len(ytr)), "n_test": int(len(yte)), "train_attack_share": float(ytr.mean()),
         "test_attack_share": float(yte.mean())}
    if len(np.unique(ytr)) < 2 or len(np.unique(yte)) < 2:
        # a split with one class on a side cannot be scored as intended (e.g. a label-sorted file under 'position')
        only = int(ytr[0]) if len(np.unique(ytr)) == 1 else None
        pred = np.full(len(yte), only if only is not None else 0)
        r.update(status="one_class_side", mcc=float(matthews_corrcoef(yte, pred)) if len(np.unique(yte)) == 2 else 0.0,
                 tpr=float((pred[yte == 1] == 1).mean()) if (yte == 1).any() else float("nan"),
                 fpr=float((pred[yte == 0] == 1).mean()) if (yte == 0).any() else float("nan"))
        if fam_te is not None:
            r["recall_by_family"] = family_recall(pred, fam_te, fam_tr)
        return r
    t0 = time.perf_counter()
    m = make_clf(clf, seed).fit(Xtr, ytr)
    pred = m.predict(Xte)
    score = m.predict_proba(Xte)[:, 1]
    r.update(status="ok", fit_s=round(time.perf_counter() - t0, 2), mcc=float(matthews_corrcoef(yte, pred)),
             f1=float(f1_score(yte, pred, zero_division=0)), bal_acc=float(balanced_accuracy_score(yte, pred)),
             tpr=float((pred[yte == 1] == 1).mean()), fpr=float((pred[yte == 0] == 1).mean()),
             auc=float(roc_auc_score(yte, score)))
    if g_te is not None and roles:
        r["fpr_by_role"] = role_fpr(pred, yte, g_te, roles)
    if fam_te is not None:
        r["recall_by_family"] = family_recall(pred, fam_te, fam_tr)
    return r


def work_list(files, seeds):
    for f in files:
        views, splits = PLAN[problem_of(f.stem)]
        pairs = [(v, s) for v in views for s in splits] + EXTRA.get(problem_of(f.stem), [])
        for v, s in pairs:
            for seed in seeds:
                yield f, v, s, seed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="folder with P*.csv (planted files, and captured P5_*/P6_* files)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--clf", default="rf", choices=["rf", "xgb", "lgbm"])
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--seed-start", type=int, default=0)
    ap.add_argument("--files", default="", help="comma-separated stems, e.g. P0_base,P2_s100 (default: all P*.csv)")
    ap.add_argument("--plan-only", action="store_true")
    ap.add_argument("--roles", default=None, help="address-to-role JSON (default: testbed_roles.json, testbed v2)")
    ap.add_argument("--xgb-base-score", type=float, default=None, help="Amendment X1: xgb base_score (0.5); default unset")
    ap.add_argument("--lgbm-no-boost-from-average", action="store_true", help="Amendment L1: lgbm boost_from_average=False")
    a = ap.parse_args()
    global XGB_BASE_SCORE, LGBM_NO_BFA
    XGB_BASE_SCORE = a.xgb_base_score
    LGBM_NO_BFA = a.lgbm_no_boost_from_average
    files = sorted(Path(a.dir).glob("P*.csv"))
    if a.files:
        want = set(a.files.split(","))
        files = [f for f in files if f.stem in want]
    files = [f for f in files if problem_of(f.stem) in PLAN]
    if not any(f.stem == "P0_base" for f in files) and not a.files:
        raise SystemExit("P0_base.csv missing: every impact is measured against it")
    seeds = list(range(a.seed_start, a.seed_start + a.seeds))
    todo = list(work_list(files, seeds))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        for line in open(out):
            r = json.loads(line)
            done.add((r["file"], r["view"], r["split_family"], r["seed"]))
    todo = [t for t in todo if (t[0].stem, t[1], t[2], t[3]) not in done]
    print(f"{len(files)} files, {len(todo)} (file, view, split, seed) jobs to do for clf={a.clf}; {len(done)} already done",
          flush=True)
    if a.plan_only:
        from collections import Counter
        for k, n in sorted(Counter((t[0].stem, t[1], t[2]) for t in todo).items()):
            print("  ", *k, n)
        return
    cache = {}
    roles = load_roles(a.roles)
    for f, view, split, seed in todo:
        if f not in cache:
            cache.clear()
            d = pd.read_csv(f, dtype=str, keep_default_na=False)
            cache[f] = (d, d.Label.astype(int).to_numpy(), {})
        d, y, views = cache[f]
        man = Path(str(f).replace(".csv", ".manifest.json"))
        params = json.loads(man.read_text()).get("params", {}) if man.exists() else {}
        if view != "str" and view not in views:
            views[view] = num_view(d, view == "num_id")
        recs = []
        base = {"file": f.stem, "problem": problem_of(f.stem), "params": params, "view": view, "split_family": split,
                "clf": a.clf, "seed": seed, "rows": int(len(d))}
        if a.clf == "xgb" and a.xgb_base_score is not None:
            base["xgb_base_score"] = a.xgb_base_score
        if a.clf == "lgbm" and a.lgbm_no_boost_from_average:
            base["lgbm_boost_from_average"] = False

        def run(split_name, tr, te, fold=None, extra=None, by_role=False):
            if view == "str":
                Xtr, Xte = str_codes(d, tr, te)
            else:
                X = views[view]
                Xtr, Xte = X.iloc[tr].reset_index(drop=True), X.iloc[te].reset_index(drop=True)
            g_te = d.IPV4_SRC_ADDR.to_numpy()[te] if by_role else None
            att = d.Attack.to_numpy()
            r = dict(base, split=split_name, fold=fold, **fit_score(a.clf, seed, Xtr, y[tr], Xte, y[te], g_te, roles,
                                                                    att[te], att[tr]))
            r.update(extra or {})
            recs.append(r)

        if split == "random":
            tr, te = train_test_split(np.arange(len(y)), test_size=0.3, stratify=y, random_state=seed)
            run("random", np.sort(tr), np.sort(te))
        elif split == "position":
            k = int(round(0.7 * len(y)))
            run("position", np.arange(k), np.arange(k, len(y)))
        elif split == "group":
            try:
                tr, te = group_split(y, d.IPV4_SRC_ADDR.to_numpy(), seed)
            except ValueError as e:
                recs.append(dict(base, split="group", fold=None, status="no_valid_split", reason=str(e)))
            else:
                gsrc = d.IPV4_SRC_ADDR.to_numpy()
                ex = {"test_hosts": int(d.IPV4_SRC_ADDR.iloc[te].nunique())}
                if roles:
                    ex.update(test_hosts_by_role=hosts_by_role(np.unique(gsrc[te]), roles),
                              hosts_by_role=hosts_by_role(np.unique(gsrc), roles))
                run("group", tr, te, extra=ex, by_role=True)
                mtr, mte, capped = matched_idx(y, tr, te, seed)
                run("group_ctrl", mtr, mte, extra={"capped": bool(capped)})
        elif split == "group_role":
            if not roles:
                recs.append(dict(base, split="group_role", fold=None, status="no_valid_split",
                                 reason="testbed_roles.json missing"))
            else:
                try:
                    tr, te, per = role_split(y, d.IPV4_SRC_ADDR.to_numpy(), roles, seed)
                except ValueError as e:
                    recs.append(dict(base, split="group_role", fold=None, status="no_valid_split", reason=str(e)))
                else:
                    run("group_role", tr, te, by_role=True,
                        extra={"test_hosts_by_role": per,
                               "hosts_by_role": hosts_by_role(np.unique(d.IPV4_SRC_ADDR.to_numpy()), roles)})
                    mtr, mte, capped = matched_idx(y, tr, te, seed)
                    run("group_role_ctrl", mtr, mte, extra={"capped": bool(capped)})
        elif split == "loso":
            sess = d.SESSION.to_numpy()
            if len(np.unique(sess)) < 2:
                recs.append(dict(base, split="loso", fold=None, status="no_valid_split", reason="one session"))
            for s in np.unique(sess) if len(np.unique(sess)) >= 2 else []:
                run("loso", np.flatnonzero(sess != s), np.flatnonzero(sess == s), fold=int(s))
        with open(out, "a") as fh:
            for r in recs:
                fh.write(json.dumps(r) + "\n")
        msg = " ".join(f"{r['split']}{'' if r.get('fold') is None else r['fold']}="
                       f"{r['mcc']:.4f}" if "mcc" in r else f"{r['split']}:{r['status']}" for r in recs)
        print(f"{f.stem:18s} {view:6s} seed={seed} {msg}", flush=True)
    print("DONE", a.clf, flush=True)


if __name__ == "__main__":
    os.environ.setdefault("PYTHONHASHSEED", "0")
    main()
