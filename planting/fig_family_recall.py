"""Figure: per-family recall, clean reference vs time-confined (P6) and host-confined (P5) attacks (Paper 2, 5.9).

Reads <summary>/family_recall.csv (planting/impact_summary.py). Dot plot: families on the y axis, recall (% of the
family's test flows detected) on one shared x axis; each family's reference and planted values are joined by a thin
line so the change reads as a horizontal gap. Rows = problem, columns = split:
  row "time-confined (P6)": reference P6c_k1 (same attack flows removed, from every session), planted P6_k1 and P6_k2;
                            columns: random split | leave one session out
  row "host-confined (P5)": reference P0s1 (one balanced session), planted P5_h1 and P5_h4;
                            columns: random split | host-grouped split
Rows whose files are missing are left out. Points are means over seeds (three classifiers pooled within a seed);
bars are 95 % intervals. A family that had no training flow in every seed of that panel is marked "not in training".
Palette: the paper's validated categorical slots (make_figures_paper2.py): slot 1 blue = reference, slot 2 orange =
strongest setting, slot 3 aqua = weaker setting; text and grid in neutral tokens; every series also named in the legend.

Usage: .venv/bin/python planting/fig_family_recall.py results_planted/summary [--out paper2_material/figures/fig_family_recall]
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

S1, S2, S3 = "#2a78d6", "#eb6834", "#1baf7a"
TEXT, TEXT2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, AXIS = "#e1e0d9", "#c3c2b7"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": AXIS, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.titlesize": 8.5, "axes.titlecolor": TEXT,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 300,
})

ROWS = [  # (row title, reference file, [(planted file, label, colour)], [(split, column title)])
    ("Time-confined attacks (P6)", "P6c_k1", "same flows removed from every session",
     [("P6_k1", "each family in 1 session", S2), ("P6_k2", "each family in 2 sessions", S3)],
     [("random", "Random split"), ("loso", "Leave one session out")]),
    ("Host-confined attacks (P5)", "P0s1_base", "one balanced session",
     [("P5_h1", "1 device per family", S2), ("P5_h4", "4 devices per family", S3)],
     [("random", "Random split"), ("group", "Host-grouped split")]),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("summary")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "paper2_material/figures/fig_family_recall"))
    ap.add_argument("--view", default="num")
    a = ap.parse_args()
    t = pd.read_csv(Path(a.summary) / "family_recall.csv")
    t = t[t.view == a.view]
    files = set(t.file)
    rows = [r for r in ROWS if r[1] in files and any(p[0] in files for p in r[3])]
    if not rows:
        raise SystemExit("no P5 or P6 files with their reference in family_recall.csv")
    fams = sorted(set(t[t.file.isin({r[1] for r in rows})].family))
    fig, axes = plt.subplots(len(rows), 2, figsize=(7.2, 0.28 * len(fams) * len(rows) + 1.2 * len(rows)),
                             sharex=True, squeeze=False)
    handles = {}
    unseen_any = False
    for i, (title, ref, ref_lab, planted, cols) in enumerate(rows):
        planted = [p for p in planted if p[0] in files]
        unseen_any = False
        # order families by reference recall under the first column's split (hardest at the bottom)
        r0 = t[(t.file == ref) & (t.split == cols[0][0])].set_index("family").recall_pct
        order = sorted(fams, key=lambda f: r0.get(f, -1))
        ypos = {f: j for j, f in enumerate(order)}
        for c, (split, ctitle) in enumerate(cols):
            ax = axes[i, c]
            series = [(ref, ref_lab, S1, "reference")] + [(f, lab, col, "planted") for f, lab, col in planted]
            n = len(series)
            off = {s[0]: (k - (n - 1) / 2) * 0.22 for k, s in enumerate(series)}
            sub = t[t.split == split].set_index(["file", "family"])
            for fam in order:                      # thin connector from reference to each planted value
                if (ref, fam) not in sub.index:
                    continue
                for f, *_ in series[1:]:
                    if (f, fam) in sub.index:
                        ax.plot([sub.loc[(ref, fam), "recall_pct"], sub.loc[(f, fam), "recall_pct"]],
                                [ypos[fam] + off[ref], ypos[fam] + off[f]], color=AXIS, lw=0.8, zorder=1)
            for f, lab, col, kind in series:
                if f not in files:
                    continue
                s = t[(t.file == f) & (t.split == split)]
                y = np.array([ypos[x] + off[f] for x in s.family])
                lo = np.minimum(s.ci95.fillna(0), s.recall_pct)            # recall is bounded: clip at 0 and 100
                hi = np.minimum(s.ci95.fillna(0), 100 - s.recall_pct)
                uns = ((s.seeds_unseen == s.n_seeds) & (s.n_seeds > 0)).to_numpy()
                h = ax.errorbar(s.recall_pct[~uns], y[~uns], xerr=[lo[~uns], hi[~uns]], fmt="o", ms=4.5, lw=1,
                                capsize=1.5, color=col, mfc="white" if kind == "reference" else col, mec=col,
                                zorder=3, label=f"{lab}" + (" (reference)" if kind == "reference" else ""))
                handles.setdefault((i, f), h)
                if uns.any():                       # family had no training flow in any seed: x marker, same colour
                    ax.errorbar(s.recall_pct[uns], y[uns], xerr=[lo[uns], hi[uns]], fmt="X", ms=6, lw=1,
                                capsize=1.5, color=col, mec="white", mew=0.6, zorder=4)
                    unseen_any = True
            ax.set_yticks(range(len(order)), order if c == 0 else [""] * len(order))
            ax.set_ylim(-0.7, len(order) - 0.3)
            ax.set_xlim(-3, 103)
            ax.set_xticks([0, 25, 50, 75, 100])
            ax.grid(axis="y", visible=False)
            ax.set_title(ctitle, loc="left")

        axes[i, 0].set_ylabel(title, fontsize=8, color=TEXT)
        hs = [handles[(i, s)] for s in [ref] + [p[0] for p in planted] if (i, s) in handles]
        labs = [h.get_label() for h in hs]
        if unseen_any:
            from matplotlib.lines import Line2D
            hs.append(Line2D([], [], marker="X", ls="", color=TEXT2, mec="white", ms=6))
            labs.append("family had no training flow\n(in every seed)")
        axes[i, 1].legend(hs, labs, loc="center left", bbox_to_anchor=(1.02, 0.5), fontsize=6.5,
                          handletextpad=0.3)
    fig.supxlabel("Recall (% of the family's test flows detected)", fontsize=8, color=TEXT2)
    fig.tight_layout(h_pad=1.6)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out.with_suffix(f".{ext}"), bbox_inches="tight")
    print("wrote", out.with_suffix(".pdf"), "and .png;", "rows:", [r[0] for r in rows])


if __name__ == "__main__":
    main()
