"""Fill the numbers of Paper 2's planted-artifact section (5.9) from the experiment outputs.

Writes LaTeX into paper2_material/generated/ (never edits the hand-written .tex files):
  planted_macros.tex       \\newcommand values used in results_planted.tex (clean base, base scores, base flags)
  tab_planted_detect.tex   rows of Table tab:planted-detect (strengths at which each tool reports each problem)
  tab_planted_impact.tex   rows of Table tab:planted-impact (impact at full strength, with negative checks)
results_planted.tex loads them with \\IfFileExists, so the draft compiles with \\todo placeholders until they exist.
Only numbers are filled; every interpretive sentence stays a \\todo to be written from these numbers.

Inputs: --planted (P0_base.csv + manifests), --detect (detect_decisions.csv), --summary (impact_pooled.csv,
status.csv, family_recall.csv, group_gap_change.csv as written by impact_summary.py). Any missing input leaves its
outputs out; the script says which.

Usage: .venv/bin/python planting/fill_results.py --planted data/testbed_v2/planted --detect results_planted/detect \
           --summary results_planted/summary
"""
import argparse
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FULL = {  # problem -> (file at full strength, rows: (features label, view, split label, split, negative check?))
    "P1": ("P1_k5_s100", "formatting ($k{=}5$, 100\\%)",
           [("raw strings", "str", "random", "random", False), ("raw strings", "str", "host-grouped", "group", False),
            ("numbers", "num", "random", "random", True)]),
    "P2": ("P2_s100", "identifier (100\\%)",
           [("with addresses", "num_id", "random", "random", False),
            ("with addresses", "num_id", "host-grouped", "group", False), ("numbers", "num", "random", "random", True)]),
    "P3": ("P3_sorted", "row order (fully sorted)",
           [("numbers", "num", "first 70\\% of file", "position", False), ("numbers", "num", "random", "random", True)]),
    "P4": ("P4_t60", "twins (+60\\%)",
           [("numbers", "num", "random", "random", False), ("numbers", "num", "host-grouped", "group", False)]),
    "P5": ("P5_h1", "host-confined (1 device; vs one session)",
           [("numbers", "num", "random", "random", False), ("numbers", "num", "host-grouped", "group", False)]),
    "P6": ("P6_k1 vs control", "time-confined (1 session; vs control)",
           [("numbers", "num", "random", "random", False), ("numbers", "num", "host-grouped", "group", False),
            ("numbers", "num", "one session out", "loso", False)]),
    "P7": ("P7_c3", "capture encoding (3 columns)",
           [("numbers", "num", "one session out", "loso", False), ("numbers", "num", "random", "random", True)]),
    "P8": ("P8_binary_only", "binary-only",
           [("with addresses", "num_id", "random", "random", False),
            ("with addresses", "num_id", "host-grouped", "group", False), ("numbers", "num", "random", "random", True)]),
}
UNSCORED = {"no_valid_split": "no valid split", "one_class_side": "one class missing on a side"}
DET_TOOLS = ["dbs", "leakdepth", "idsaudit"]
DET_ROWS = [("P1", "P1 formatting"), ("P2", "P2 identifier"), ("P3", "P3 row order"), ("P4", "P4 twins"),
            ("P5", "P5 host-confined"), ("P6", "P6 time-confined"), ("P6c", "P6 control (thinned everywhere)"),
            ("P7", "P7 capture encoding"), ("P8", "P8 binary-only")]


def num(x, d=0):
    """LaTeX number with thin thousands separators."""
    s = f"{x:,.{d}f}"
    return s.replace(",", "{,}")


def macro(name, value):
    return f"\\newcommand{{\\{name}}}{{{value}}}\n"


def strength(problem, p, f):
    if problem == "P1":
        return f"$k{{=}}{len(p['columns'])}$, {round(100 * p['attack_row_share'])}\\%", (len(p["columns"]), p["attack_row_share"])
    if problem == "P2":
        return f"{round(100 * p['attack_row_share'])}\\%", (p["attack_row_share"],)
    if problem == "P3":
        o = p["order"]
        return {"shuffled": "shuffled", "blocks20": "20 blocks", "sorted": "sorted"}[o], ({"shuffled": 0, "blocks20": 1, "sorted": 2}[o],)
    if problem == "P4":
        return f"+{round(100 * p['copies_share_of_base'])}\\%", (p["copies_share_of_base"],)
    if problem == "P5":
        return f"{p['hosts_per_family']} dev.", (-p["hosts_per_family"],)
    if problem in ("P6", "P6c"):
        k = int(re.search(r"k(\d+)", f).group(1))
        return f"{k} sess.", (-k,)
    if problem == "P7":
        return f"{len(p['columns'])} col.", (len(p["columns"]),)
    return "one setting", (0,)


def compress_p1(files, tool):
    """P1 has k x share strengths: report detected shares as '100\\%, every $k$' or list the (k, share) pairs."""
    det = {(k[0], k[1]): str(v.get(tool)) in ("True", "true", "1") for k, _, v in files}
    ks, shares = sorted({k for k, _ in det}), sorted({s for _, s in det})
    if not any(det.values()):
        return "no"
    if all(det.values()):
        return "all"
    parts = []
    for sh in shares:
        got = [k for k in ks if det.get((k, sh))]
        if got:
            parts.append(f"{round(100 * sh)}\\%, " + ("every $k$" if len(got) == len(ks) else
                                                       "$k{=}" + ",".join(map(str, got)) + "$"))
    return "; ".join(parts)


def detect_rows(d):
    out = []
    for prob, name in DET_ROWS:
        g = d[d.problem == prob]
        if g.empty:
            continue
        files = []
        for f, gf in g.groupby("file"):
            p = json.loads(gf.params.iloc[0]) if isinstance(gf.params.iloc[0], str) else {}
            lab, key = strength(prob, p, f)
            files.append((key, lab, {r.tool: ("ceiling" if str(r.evidence).startswith("not assessable") else r.detected)
                                     for r in gf.itertuples()}))
        files.sort()
        cells = []
        if prob == "P1":
            ks = sorted({k[0] for k, _, _ in files}); sh = sorted({k[1] for k, _, _ in files})
            strengths = f"$k{{=}}{','.join(map(str, ks))}$ $\\times$ " + ", ".join(str(round(100 * x)) for x in sh) + "\\%"
            for t in DET_TOOLS:
                v = [x[2].get(t) for x in files]
                cells.append("--" if all(y is None or (isinstance(y, float) and np.isnan(y)) for y in v)
                             else compress_p1(files, t))
            out.append(f"{name} & {strengths} & " + " & ".join(cells) + " \\\\\n")
            continue
        for t in DET_TOOLS:
            vals = [(lab, v.get(t)) for _, lab, v in files]
            if vals and all(v == "ceiling" for _, v in vals):
                cells.append("n/a$^{\\dagger}$")
                continue
            known = [(lab, v) for lab, v in vals if v is not None and v != "ceiling"
                     and not (isinstance(v, float) and np.isnan(v))]
            if not known:
                cells.append("--")
                continue
            yes = [lab for lab, v in known if str(v) in ("True", "true", "1")]
            if not yes:
                cells.append("no")
            elif len(yes) == len(known):
                cells.append("all" if len(known) > 1 else "yes")
            else:
                cells.append("; ".join(yes))
        out.append(f"{name} & {', '.join(lab for _, lab, _ in files)} & " + " & ".join(cells) + " \\\\\n")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--planted", default=str(ROOT / "data/testbed_v2/planted"))
    ap.add_argument("--detect", default=str(ROOT / "results_planted/detect"))
    ap.add_argument("--summary", default=str(ROOT / "results_planted/summary"))
    ap.add_argument("--out", default=str(ROOT / "paper2_material/generated"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    mac, notes = [], []

    # ---- clean base, from the file itself
    base = Path(a.planted) / "P0_base.csv"
    if base.exists():
        b = pd.read_csv(base, dtype=str, keep_default_na=False)
        lab = b.Label == "1"
        src = b.IPV4_SRC_ADDR
        per_fam = b[lab].groupby("Attack").IPV4_SRC_ADDR.nunique()
        only_att = int((b.groupby("IPV4_SRC_ADDR").Label.apply(lambda s: (s == "1").all())).sum())
        mac += [macro("PbaseFlows", num(len(b))), macro("PbaseAttackFlows", num(int(lab.sum()))),
                macro("PbaseAttackPct", f"{100 * lab.mean():.1f}"), macro("PbaseSessions", str(b.SESSION.nunique())),
                macro("PbaseSources", str(src.nunique())), macro("PbaseAttackSources", str(src[lab].nunique())),
                macro("PbaseHostsPerFamilyMin", str(int(per_fam.min()))),
                macro("PbaseHostsPerFamilyMax", str(int(per_fam.max()))),
                macro("PbaseFamilies", str(int(per_fam.size))), macro("PbaseAttackOnlySources", str(only_att))]
    else:
        notes.append(f"no {base}: clean-base macros left as \\todo")

    # ---- impact summary: base scores, gap, per-family recall range, impact table
    S = Path(a.summary)
    if (S / "impact_pooled.csv").exists():
        t = pd.read_csv(S / "impact_pooled.csv")
        st = pd.read_csv(S / "status.csv") if (S / "status.csv").exists() else pd.DataFrame(columns=["file", "view", "split", "status"])
        onbase = t[~t.problem.isin(["P5", "P6"]) & (t.view == "num")]     # rows whose reference is P0_base
        b0 = onbase.drop_duplicates(["split"]).set_index("split").mcc_base   # base MCC per split
        for sp, name in (("random", "Random"), ("group", "Group"), ("loso", "Loso")):
            if sp in b0.index:
                mac.append(macro(f"PbaseMCC{name}", f"{b0[sp] / 100:.3f}"))
        if (S / "group_gap_change.csv").exists():
            pass  # gap of the base itself is reported via impact_pooled group/group_ctrl means below
        bg = onbase[onbase.split.isin(["group", "group_ctrl"])].drop_duplicates("split").set_index("split").mcc_base
        if {"group", "group_ctrl"} <= set(bg.index):
            mac.append(macro("PbaseGapControlled", f"{bg['group_ctrl'] - bg['group']:.1f}"))
        rows = []
        for prob, (f, title, specs) in FULL.items():
            first = True
            for feat, view, slab, split, neg in specs:
                r = t[(t.file == f) & (t.view == view) & (t.split == split)]
                if len(r):
                    r = r.iloc[0]
                    ci = "" if np.isnan(r.impact_ci95) else f" $\\pm$ {r.impact_ci95:.1f}"
                    cell = f"{r.impact_mean:+.1f}{ci}" + ("" if r.distinguishable else "$^{\\circ}$")
                    basec = f"{r.mcc_base:.1f}"
                else:
                    w = st[(st.file == f.replace(" vs control", "")) & (st.view == view) & (st.split == split) & (st.status != "ok")]
                    if not len(w):
                        continue
                    cell, basec = f"\\multicolumn{{1}}{{l}}{{{UNSCORED.get(w.status.iloc[0], w.status.iloc[0])}}}", "--"
                name = (f"{prob} {title}" if first else "") + (" \\emph{(negative check)}" if neg else "")
                rows.append(f"{name} & {feat} & {slab} & {basec} & {cell} \\\\\n")
                first = False
            if not first:
                rows.append("\\addlinespace[2pt]\n")
        (out / "tab_planted_impact.tex").write_text("% generated by planting/fill_results.py - do not edit\n" + "".join(rows))
        # every pooled impact as a macro \imp{file}{view}{split} (and \impref{...} for the reference MCC), so the
        # results text can cite any cell; names: spaces in "P6_k1 vs control" become "-vs-control"
        cells = []
        for r in t.itertuples():
            key = f"{r.file.replace(' vs control', '-vs-control')}@{r.view}@{r.split}"
            ci = "" if np.isnan(r.impact_ci95) else f" $\\pm$ {r.impact_ci95:.1f}"
            val = f"{r.impact_mean:+.1f}{ci}" + ("" if r.distinguishable else "$^{\\circ}$")
            cells.append(f"\\expandafter\\def\\csname imp@{key}\\endcsname{{{val}}}"
                         f"\\expandafter\\def\\csname impref@{key}\\endcsname{{{r.mcc_base / 100:.3f}}}\n")
        for r in st[st.status != "ok"].itertuples():
            key = f"{r.file}@{r.view}@{r.split}"
            cells.append(f"\\expandafter\\def\\csname imp@{key}\\endcsname{{({UNSCORED.get(r.status, r.status)})}}\n")
        mac.extend(cells)
    else:
        notes.append(f"no {S / 'impact_pooled.csv'}: impact table and base scores left as \\todo")
    if (S / "family_recall.csv").exists():
        fa = pd.read_csv(S / "family_recall.csv")
        tag = lambda f: f.replace(" vs control", "-vs-control")
        for r in fa.itertuples():   # \famrec{file}{view}{split}{family}: recall in % with interval
            ci = "" if np.isnan(r.ci95) else f" $\\pm$ {r.ci95:.0f}"
            mac.append(f"\\expandafter\\def\\csname famrec@{tag(r.file)}@{r.view}@{r.split}@{r.family}\\endcsname"
                       f"{{{r.recall_pct:.0f}{ci}\\%}}\n")
        # summaries per comparison: families never in training (all seeds), mean recall over families
        for f, v, sp, nm in (("P6_k1", "num", "loso", "PsixLoso"), ("P6c_k1", "num", "loso", "PsixCtlLoso"),
                             ("P6_k1", "num", "random", "PsixRandom"), ("P5_h1", "num", "group", "PfiveGroup"),
                             ("P5_h4", "num", "group", "PfiveFourGroup"), ("P0s1_base", "num", "group", "PzeroSGroup"),
                             ("P0_base", "num", "group", "PbaseGroupFam"), ("P0_base", "num", "loso", "PbaseLosoFam")):
            g = fa[(fa.file == f) & (fa.view == v) & (fa.split == sp)]
            if len(g):
                mac += [macro(f"Fam{nm}UnseenPct", f"{100 * (g.seeds_unseen / g.n_seeds).mean():.0f}"),
                        macro(f"Fam{nm}Mean", f"{g.recall_pct.mean():.0f}"),
                        macro(f"Fam{nm}Unseen", str(int((g.seeds_unseen == g.n_seeds).sum()))),
                        macro(f"Fam{nm}N", str(len(g)))]
    if (S / "family_recall_change.csv").exists():
        fc = pd.read_csv(S / "family_recall_change.csv")
        for r in fc.itertuples():   # \famchg{file}{view}{split}{family}: change in points vs its reference
            ci = "" if np.isnan(r.ci95) else f" $\\pm$ {r.ci95:.0f}"
            mac.append(f"\\expandafter\\def\\csname famchg@{r.file.replace(' vs control', '-vs-control')}@{r.view}@"
                       f"{r.split}@{r.family}\\endcsname{{{r.change_pts:+.0f}{ci}}}\n")
    if (S / "family_recall.csv").exists():
        fr = pd.read_csv(S / "family_recall.csv")
        fr = fr[(fr.file == "P0_base") & (fr.view == "num") & (fr.split == "random")]
        if len(fr):
            lo, hi = fr.loc[fr.recall_pct.idxmin()], fr.loc[fr.recall_pct.idxmax()]
            mac += [macro("PbaseRecallMin", f"{lo.recall_pct:.0f}"), macro("PbaseRecallMinFamily", lo.family.replace("_", "\\_")),
                    macro("PbaseRecallMax", f"{hi.recall_pct:.0f}"), macro("PbaseRecallMaxFamily", hi.family.replace("_", "\\_"))]

    # ---- detection
    D = Path(a.detect) / "detect_decisions.csv"
    if D.exists():
        d = pd.read_csv(D)
        (out / "tab_planted_detect.tex").write_text("% generated by planting/fill_results.py - do not edit\n"
                                                    + "".join(detect_rows(d)))
        # \det{file}{tool}: the detection decision as a word, for the results text
        for r in d[d.problem != "P0"].itertuples():
            ev = str(r.evidence)
            word = ("not assessable" if ev.startswith("not assessable") else
                    "no check" if ev.startswith("no check") else
                    "reported" if str(r.detected) in ("True", "true", "1") else "not reported")
            mac.append(f"\\expandafter\\def\\csname det@{r.file}@{r.tool}\\endcsname{{{word}}}\n")
        bz = d[d.problem == "P0"]
        for t_, nm in (("dbs", "Dbs"), ("leakdepth", "Leakdepth"), ("idsaudit", "Idsaudit")):
            ev = bz[bz.tool == t_].evidence
            items = [x.strip() for x in str(ev.iloc[0]).split(":", 1)[-1].split(",") if x.strip()] if len(ev) else []
            mac.append(macro(f"PbaseFlags{nm}", ", ".join(i.replace("_", "\\_") for i in items) if items else "nothing"))
    else:
        notes.append(f"no {D}: detection table left as \\todo")

    (out / "planted_macros.tex").write_text("% generated by planting/fill_results.py - do not edit\n" + "".join(mac))
    print(f"wrote {len(mac)} macros and {sum((out / x).exists() for x in ('tab_planted_detect.tex', 'tab_planted_impact.tex'))} "
          f"table files to {out}")
    for n in notes:
        print("note:", n)


if __name__ == "__main__":
    main()
