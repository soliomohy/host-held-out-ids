"""Summarise impact.py records: impact = planted MCC - base (P0) MCC, paired by (view, split, fold, clf, seed).

Pooled rows first average the classifiers (and loso folds) within a seed, as in the host-grouped experiments; then
mean over seeds with the half-width of a 95 % Student-t interval. "distinguishable" = the interval excludes 0.
For the host-grouped split the change in the controlled gap is also reported:
  gap = MCC(group_ctrl) - MCC(group) per seed;  gap_change = gap(planted) - gap(base).
Records whose split could not be scored (no valid group split, one class on a side) are counted, never averaged.

Usage: python planting/impact_summary.py results_planted/impact_*.jsonl --out results_planted/summary
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

KEY = ["view", "split", "fold", "clf", "seed"]


def ci(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    if len(x) < 2:
        return float("nan")
    return float(stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)))


def summarise(g, col):
    v = g[col].to_numpy(float)
    m, h = float(np.nanmean(v)), ci(v)
    return pd.Series({"n_seeds": int((~np.isnan(v)).sum()), "mean": round(100 * m, 2), "ci95": round(100 * h, 2),
                      "distinguishable": bool(not np.isnan(h) and abs(m) > h)})


def by_groups(df, keys, col):
    """summarise() per group, without groupby.apply (whose arguments differ across pandas versions)."""
    rows = []
    for k, g in df.groupby(keys):
        rows.append(dict(zip(keys, k if isinstance(k, tuple) else (k,)), **summarise(g, col).to_dict()))
    return pd.DataFrame(rows, columns=list(keys) + ["n_seeds", "mean", "ci95", "distinguishable"])


def ref_of(f, files):
    """Reference file for a paired comparison: P5 -> single-session base, P6_k -> its control P6c_k, else P0_base."""
    if f.startswith("P5"):
        p0s = sorted(x for x in files if x.startswith("P0s"))
        return p0s[0] if p0s else "P0_base"
    if f.startswith("P6_"):
        c = f.replace("P6_", "P6c_", 1)
        return c if c in files else "P0_base"
    return "P0_base"


def family_tables(ok, out):
    """Per-family recall (from recall_by_family) per file, view and split: folds pooled by counts within a
    (classifier, seed), classifiers averaged within a seed, then mean and 95 % interval over seeds. 'seeds_unseen' =
    seeds in which the family had no training flow in some fold. Change vs the reference file is paired by
    (view, split, classifier, seed)."""
    if "recall_by_family" not in ok.columns:
        return pd.DataFrame(), pd.DataFrame()
    rows = []
    for _, r in ok.dropna(subset=["recall_by_family"]).iterrows():
        for fam, (n, det, ntr) in r.recall_by_family.items():
            rows.append((r.file, r.problem, r.view, r.split, r.clf, r.seed, fam, n, det, ntr == 0))
    if not rows:
        return pd.DataFrame(), pd.DataFrame()
    L = pd.DataFrame(rows, columns=["file", "problem", "view", "split", "clf", "seed", "family", "n", "det", "unseen"])
    L.to_csv(out / "family_recall_long.csv", index=False)
    c = (L.groupby(["file", "problem", "view", "split", "clf", "seed", "family"])
         .agg(n=("n", "sum"), det=("det", "sum"), unseen=("unseen", "max")).reset_index())
    c["recall"] = c.det / c.n
    s_ = (c.groupby(["file", "problem", "view", "split", "seed", "family"])
          .agg(recall=("recall", "mean"), n=("n", "mean"), unseen=("unseen", "max")).reset_index())
    tab = []
    for k, g in s_.groupby(["file", "problem", "view", "split", "family"]):
        sm = summarise(g, "recall")
        tab.append(dict(zip(["file", "problem", "view", "split", "family"], k), recall_pct=sm["mean"], ci95=sm["ci95"],
                        n_seeds=int(sm["n_seeds"]), test_flows_mean=int(round(g.n.mean())),
                        seeds_unseen=int(g.unseen.sum())))
    tab = pd.DataFrame(tab)
    tab.to_csv(out / "family_recall.csv", index=False)
    files = set(c.file)
    c["ref"] = [ref_of(f, files) for f in c.file]
    refc = c[["file", "view", "split", "clf", "seed", "family", "recall"]].rename(
        columns={"file": "ref", "recall": "recall_ref"})
    q = c[c.file != c.ref].merge(refc, on=["ref", "view", "split", "clf", "seed", "family"])
    q = q[~q.file.str.startswith("P0")]
    chg = []
    if not q.empty:
        q["delta"] = q.recall - q.recall_ref
        qs = q.groupby(["file", "problem", "ref", "view", "split", "seed", "family"]).agg(
            delta=("delta", "mean"), unseen=("unseen", "max")).reset_index()
        for k, g in qs.groupby(["file", "problem", "ref", "view", "split", "family"]):
            sm = summarise(g, "delta")
            chg.append(dict(zip(["file", "problem", "ref", "view", "split", "family"], k), change_pts=sm["mean"],
                            ci95=sm["ci95"], distinguishable=sm["distinguishable"], n_seeds=int(sm["n_seeds"]),
                            seeds_unseen=int(g.unseen.sum())))
    chg = pd.DataFrame(chg)
    chg.to_csv(out / "family_recall_change.csv", index=False)
    return tab, chg


def md(df):
    """Markdown table without the optional 'tabulate' dependency."""
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jsonl", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows, bad = [], 0
    for p in a.jsonl:
        for l in open(p):
            try:
                rows.append(json.loads(l))
            except json.JSONDecodeError:
                bad += 1                                   # e.g. a line written by two processes at once
    d = pd.DataFrame(rows)
    d["fold"] = d["fold"].fillna(-1).astype(int)
    # the same job recorded twice (a stream started twice) gives identical results: keep one
    n0 = len(d)
    d = d.drop_duplicates(subset=["file", "view", "split", "fold", "clf", "seed"], keep="last").reset_index(drop=True)
    if bad or n0 != len(d):
        print(f"note: {bad} unreadable line(s) skipped, {n0 - len(d)} duplicated record(s) dropped")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    status = d.groupby(["file", "view", "split", "status"]).size().rename("records").reset_index()
    status.to_csv(out / "status.csv", index=False)
    bad = status[status.status != "ok"]

    ok = d[d.status == "ok"].copy()
    n_scored = len(ok)
    # reference: the pooled clean base; captured single-session files (P5) use the single-session reference P0s<k>
    p0s = sorted(f for f in ok.file.unique() if f.startswith("P0s"))
    ok["ref"] = np.where((ok.problem == "P5") & bool(p0s), p0s[0] if p0s else "P0_base", "P0_base")
    # P6 (time-confined) is also compared with its size-matched control P6c_k<k>: rows with ref = P6c_k<k>, file
    # renamed "<file> vs control", so that confinement is separated from having fewer attack flows
    p6 = ok[ok.problem == "P6"].copy()
    p6["ref"] = p6.file.str.replace("P6_", "P6c_", regex=False)
    p6["file"] = p6.file + " vs control"
    ok = pd.concat([ok, p6[p6.ref.isin(ok.file)]], ignore_index=True)
    refs = ok[ok.file.str.match(r"^(P0|P6c_k\d+$)")][KEY + ["file", "mcc"]].rename(columns={"file": "ref", "mcc": "mcc_base"})
    if not (refs.ref == "P0_base").any():
        raise SystemExit("no P0_base records: impact cannot be computed")
    pl = ok[~ok.file.str.startswith("P0")].merge(refs, on=KEY + ["ref"], how="left")
    missing = int(pl.mcc_base.isna().sum())
    pl["delta"] = pl.mcc - pl.mcc_base
    if pl.empty:
        print("only reference files scored: no impact table (role and status tables still written)")

    # pooled: average classifiers and folds within a seed, then over seeds
    per_seed = (pl.groupby(["file", "problem", "view", "split", "seed"])
                .agg(delta=("delta", "mean"), mcc=("mcc", "mean"), mcc_base=("mcc_base", "mean"),
                     n_clf=("clf", "nunique")).reset_index())
    pooled = by_groups(per_seed, ["file", "problem", "view", "split"], "delta")
    lv = per_seed.groupby(["file", "view", "split"]).agg(mcc_planted=("mcc", "mean"), mcc_base=("mcc_base", "mean"),
                                                         n_clf=("n_clf", "min")).reset_index()
    pooled = pooled.merge(lv, on=["file", "view", "split"])
    pooled[["mcc_planted", "mcc_base"]] = (100 * pooled[["mcc_planted", "mcc_base"]]).round(2)
    pooled = pooled.rename(columns={"mean": "impact_mean", "ci95": "impact_ci95"})
    pooled.to_csv(out / "impact_pooled.csv", index=False)

    by_clf = by_groups(pl.groupby(["file", "problem", "view", "split", "clf", "seed"]).delta.mean().reset_index(),
                       ["file", "problem", "view", "split", "clf"], "delta")
    by_clf.to_csv(out / "impact_by_clf.csv", index=False)

    # host-grouped split: change of the controlled gap (matched random minus grouped)
    gp = ok[ok.split.isin(["group", "group_ctrl"]) & ~ok.file.str.endswith(" vs control")].pivot_table(index=["file", "view", "clf", "seed"], columns="split",
                                                                values="mcc").dropna().reset_index()
    gap_rows = []
    if not gp.empty:
        gp["gap"] = gp.group_ctrl - gp.group
        p0s = sorted(f for f in gp.file.unique() if f.startswith("P0s"))
        gp["ref"] = [p0s[0] if (f.startswith("P5") and p0s) else "P0_base" for f in gp.file]
        gb = gp[gp.file.str.startswith("P0")][["file", "view", "clf", "seed", "gap"]].rename(
            columns={"file": "ref", "gap": "gap_base"})
        gq = gp[~gp.file.str.startswith("P0")].merge(gb, on=["ref", "view", "clf", "seed"])
        gq["gap_change"] = gq.gap - gq.gap_base
        s = gq.groupby(["file", "view", "seed"]).agg(gap_change=("gap_change", "mean"), gap=("gap", "mean"),
                                                     gap_base=("gap_base", "mean")).reset_index()
        for (f, v), g in s.groupby(["file", "view"]):
            r = summarise(g, "gap_change")
            gap_rows.append({"file": f, "view": v, "gap_planted": round(100 * g.gap.mean(), 2),
                             "gap_base": round(100 * g.gap_base.mean(), 2), "gap_change_mean": r["mean"],
                             "gap_change_ci95": r["ci95"], "distinguishable": r["distinguishable"],
                             "n_seeds": r["n_seeds"]})
    gaps = pd.DataFrame(gap_rows)
    gaps.to_csv(out / "group_gap_change.csv", index=False)

    # role check: benign false alarms by device role on host-grouped test sides, plain vs role-stratified split
    role_rows = []
    rr = d[(d.status == "ok") & d.split.isin(["group", "group_role"])]
    if "fpr_by_role" in rr.columns:
        for _, r in rr.dropna(subset=["fpr_by_role"]).iterrows():
            th, ah = r.get("test_hosts_by_role") or {}, r.get("hosts_by_role") or {}
            for role, (nb, fp) in r.fpr_by_role.items():
                role_rows.append({"file": r.file, "split": r.split, "clf": r.clf, "seed": r.seed, "role": role,
                                  "benign": nb, "false_alarms": fp, "fpr": fp / nb if nb else np.nan,
                                  "role_fully_held_out": bool(ah.get(role) and th.get(role) == ah.get(role))})
    roles_long = pd.DataFrame(role_rows)
    roles_tab = pd.DataFrame()
    if not roles_long.empty:
        roles_long.to_csv(out / "role_fpr_long.csv", index=False)
        ps = roles_long.groupby(["file", "split", "role", "seed"]).agg(fpr=("fpr", "mean"),
                                                                       held=("role_fully_held_out", "max")).reset_index()
        rows2 = []
        for (f, sp, role), g in ps.groupby(["file", "split", "role"]):
            sm = summarise(g, "fpr")
            hv = g[g.held].fpr
            rows2.append({"file": f, "split": sp, "role": role, "seeds_on_test": int(sm["n_seeds"]),
                          "fpr_pct": sm["mean"], "ci95": sm["ci95"], "seeds_role_fully_held_out": int(g.held.sum()),
                          "fpr_pct_when_fully_held_out": round(100 * hv.mean(), 2) if len(hv) else np.nan})
        roles_tab = pd.DataFrame(rows2)
        roles_tab.to_csv(out / "role_fpr.csv", index=False)

    fam_tab, fam_chg = family_tables(d[d.status == "ok"], out)

    with open(out / "summary.md", "w") as fh:
        fh.write("# Impact of planted problems (MCC points, planted minus clean base, pooled over classifiers)\n\n")
        fh.write(f"records: {len(d):,}; scored: {n_scored:,}; planted records without a base match: {missing}\n\n")
        fh.write(md(pooled) + "\n\n")
        if not gaps.empty:
            fh.write("## Host-grouped split: change of the controlled gap\n\n" + md(gaps) + "\n\n")
        if not roles_tab.empty:
            fh.write("## Benign false alarms by device role (host-grouped test sides; % of that role's benign flows)\n\n"
                     + md(roles_tab) + "\n\n")
        if not fam_tab.empty:
            fh.write("## Per-family recall on the clean base (numbers view; % of the family's test flows detected)\n\n"
                     + md(fam_tab[(fam_tab.file == "P0_base") & (fam_tab.view == "num")]) + "\n\n")
        if not fam_chg.empty:
            sel = fam_chg[fam_chg.problem.isin(["P5", "P6"])]
            if not sel.empty:
                fh.write("## Per-family recall change for host- and time-confined attacks (points, vs reference)\n\n"
                         + md(sel) + "\n\n")
        if not bad.empty:
            fh.write("## Splits that could not be scored as intended\n\n" + md(bad) + "\n")
    print((out / "summary.md").read_text())


if __name__ == "__main__":
    main()
