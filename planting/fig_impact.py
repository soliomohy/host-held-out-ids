"""Figure: how much each planted problem changes MCC, by strength and split (Paper 2, 5.9).

Reads <summary>/impact_pooled.csv and status.csv (planting/impact_summary.py). Forest plot: one row per derived file,
grouped under problem headings and ordered weak to strong; x = impact in MCC points (planted minus reference; mean over
seeds, three classifiers pooled within a seed) with 95 % intervals, on one shared axis around a zero line. Marker
colour = split; filled = the practice that exposes the problem, hollow = its negative check (should sit on zero).
P5 is drawn against one balanced session, P6 against its size-matched control ("vs control" rows). Matched-control
splits (group_ctrl, group_role_ctrl) and the role-stratified split are not drawn. Splits that could not be scored
(no valid host split; one class on a side) are written into the row instead of a value.
Palette: the paper's validated categorical slots in fixed order (random = slot 1 blue, host-grouped = slot 2 orange,
leave one session out = slot 3 aqua, file order = slot 4 yellow); slots 3-4 are below 3:1 contrast on white, so the
legend names every split and every value is also listed in impact_pooled.csv.

Usage: .venv/bin/python planting/fig_impact.py results_planted/summary [--out paper2_material/figures/fig_impact]
"""
import argparse
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

S1, S2, S3, S4 = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
TEXT, TEXT2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, AXIS = "#e1e0d9", "#c3c2b7"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 7, "axes.edgecolor": AXIS, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "legend.frameon": False, "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 300,
})
SPLITS = [("random", "random split", S1), ("group", "host-grouped split", S2), ("loso", "leave one session out", S3),
          ("position", "first 70% of file", S4)]
VIEW_LAB = {"num": "numbers", "num_id": "with addresses", "str": "raw strings"}
NAMES = {"P1": "P1 formatting", "P2": "P2 identifier", "P3": "P3 row order", "P4": "P4 twins",
         "P5": "P5 host-confined (vs one session)", "P6": "P6 time-confined (vs control)",
         "P7": "P7 capture encoding", "P8": "P8 binary-only"}
EXPOSING = {"P1": "str", "P2": "num_id", "P8": "num_id"}           # other problems: the numbers view exposes them
NEG_SPLIT = {"P3": "random", "P7": "random"}                       # negative check by split instead of view
UNSCORED = {"no_valid_split": "no valid split", "one_class_side": "one class missing on a side"}


def describe(f):
    """(problem, row label, sort key) from the file name."""
    m = re.match(r"(P\d)_?(\w*?)(?: vs control)?$", f)
    p, rest = m.group(1), m.group(2)
    if p == "P1":
        k, s = re.match(r"k(\d+)_s(\d+)", rest).groups()
        return p, f"k={k}, {s}% of attack rows", (int(k), int(s))
    if p == "P2":
        s = int(re.match(r"s(\d+)", rest).group(1))
        return p, f"{s}% of attack flows", (s,)
    if p == "P3":
        return p, {"shuffled": "shuffled", "blocks20": "20 label blocks", "sorted": "fully sorted"}[rest], \
            ({"shuffled": 0, "blocks20": 1, "sorted": 2}[rest],)
    if p == "P4":
        t = int(re.match(r"t(\d+)", rest).group(1))
        return p, f"+{t}% copies", (t,)
    if p == "P5":
        h = int(re.match(r"h(\d+)", rest).group(1))
        return p, f"{h} device{'s' if h != 1 else ''} per family", (-h,)
    if p == "P6":
        k = int(re.match(r"k(\d+)", rest).group(1))
        return p, f"{k} session{'s' if k != 1 else ''} per family", (-k,)
    if p == "P7":
        c = int(re.match(r"c(\d+)", rest).group(1))
        return p, f"{c} column{'s' if c != 1 else ''}", (c,)
    return p, "one setting", (0,)


def is_negative(problem, view, split):
    if problem in EXPOSING:
        return view != EXPOSING[problem]
    return NEG_SPLIT.get(problem) == split


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("summary")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "paper2_material/figures/fig_impact"))
    a = ap.parse_args()
    S = Path(a.summary)
    t = pd.read_csv(S / "impact_pooled.csv")
    t = t[t.split.isin([s for s, _, _ in SPLITS])]
    # P6: draw only the comparison with its control; drop P6c and P6-vs-base rows
    t = t[~t.file.str.startswith("P6c") & ~(t.file.str.match(r"^P6_k\d+$"))]
    st = pd.read_csv(S / "status.csv") if (S / "status.csv").exists() else pd.DataFrame()
    st = st[(st.status != "ok") & st.split.isin([s for s, _, _ in SPLITS])] if len(st) else st

    files = sorted(set(t.file) | set(st.file if len(st) else []) - {"P0_base"})
    files = [f for f in files if not f.startswith(("P0", "P6c")) and not re.match(r"^P6_k\d+$", f)]
    rows = sorted((describe(f) + (f,) for f in files), key=lambda r: (r[0], r[2]))
    combos = {}                                                 # (problem) -> ordered list of (view, split)
    for p, *_ in rows:
        sub = t[t.problem == p]
        combos[p] = sorted({(v, s) for v, s in zip(sub.view, sub.split)},
                           key=lambda vs: (is_negative(p, *vs), [x[0] for x in SPLITS].index(vs[1]), vs[0]))
    n_groups = len({r[0] for r in rows})
    fig, ax = plt.subplots(figsize=(6.4, 0.26 * len(rows) + 0.22 * n_groups + 1.0))
    y, ys, heads = 0.0, [], []
    for i, (p, lab, _, f) in enumerate(rows):
        if not i or p != rows[i - 1][0]:
            y += 0.3 if i else 0
            heads.append((NAMES[p], y))
            y += 0.9
        ys.append(y)
        cs = combos.get(p, [])
        offs = np.linspace(-0.28, 0.28, len(cs)) if len(cs) > 1 else [0.0]
        noted = set()                                       # one note per split, even if several views failed
        for (view, split), o in zip(cs, offs):
            r = t[(t.file == f) & (t.view == view) & (t.split == split)]
            col = dict((s, c) for s, _, c in SPLITS)[split]
            neg = is_negative(p, view, split)
            if len(r):
                r = r.iloc[0]
                ax.errorbar(r.impact_mean, y + o, xerr=0 if np.isnan(r.impact_ci95) else r.impact_ci95, fmt="o",
                            ms=4.2, lw=1, capsize=1.5, color=col, mfc="white" if neg else col, mec=col, zorder=3)
            elif len(st):
                why = st[(st.file == f) & (st.view == view) & (st.split == split)]
                if len(why) and split not in noted:
                    noted.add(split)
                    ax.text(0, y + o, f"  {dict((s, l) for s, l, _ in SPLITS)[split]}: "
                            f"{UNSCORED.get(why.status.iloc[0], why.status.iloc[0])}",
                            fontsize=5.6, color=MUTED, va="center", ha="left")
        y += 1
    ax.axvline(0, color=TEXT2, lw=0.8, zorder=2)
    ax.set_yticks(np.array(ys), [r[1] for r in rows], fontsize=6.5)
    for name, hy in heads:
        ax.text(-0.01, hy + 0.35, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=7,
                fontweight="bold", color=TEXT)
    ax.set_ylim(y - 0.3, -0.3)
    lim = max(10, np.nanmax(np.abs(np.r_[t.impact_mean + t.impact_ci95.fillna(0),
                                          t.impact_mean - t.impact_ci95.fillna(0)])) * 1.08)
    ax.set_xlim(-lim, lim)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Change in MCC (points): planted file minus reference, mean over seeds, 95% interval")
    used = {s for cs in combos.values() for _, s in cs}
    h = [Line2D([], [], marker="o", ls="", color=c, ms=4.5, label=l) for s, l, c in SPLITS if s in used]
    h += [Line2D([], [], marker="o", ls="", color=TEXT2, mfc=TEXT2, ms=4.5, label="practice that exposes the problem"),
          Line2D([], [], marker="o", ls="", color=TEXT2, mfc="white", ms=4.5,
                 label="negative check (should be 0)")]
    ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=3, fontsize=6.3, handletextpad=0.2,
              columnspacing=1.0)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out.with_suffix(f".{ext}"), bbox_inches="tight")
    print("wrote", out.with_suffix(".pdf"), "and .png;", len(rows), "rows")


if __name__ == "__main__":
    main()
