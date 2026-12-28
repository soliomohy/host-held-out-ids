"""Figure: which tool reports which planted problem, at which strength (Paper 2, 5.9).

Reads <detect>/detect_decisions.csv (planting/detect.py score). Matrix: one row per derived file, grouped by problem
and ordered by strength (weak to strong), one column per tool. Cell = yes (the planted property is reported on the
derived file and not on the clean base), no, or "no check" (the tool has no check for this problem). The clean base is
the first row and shows how many flags each tool raises on it. Control rows (P3 shuffled, P6 controls) should be "no";
a "yes" there is drawn as a false alarm.
Fills follow the paper's tool-agreement matrix (make_figures_paper2.py): yes = blue 600 with white text, no = neutral
with muted text, no check = white with a hairline border; false alarm = slot-2 orange. Every cell carries its word, so
colour is never the only cue.

Usage: .venv/bin/python planting/fig_detection.py results_planted/detect [--out paper2_material/figures/fig_detection]
"""
import argparse
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

TEXT, TEXT2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, AXIS, NEUTRAL = "#e1e0d9", "#c3c2b7", "#f0efec"
BLUE600, ORANGE = "#184f95", "#eb6834"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "figure.facecolor": "white", "savefig.dpi": 300})

TOOLS = [("dbs", "DataBadSmells"), ("leakdepth", "leakdepth"), ("idsaudit", "idsaudit")]
NAMES = {"P1": "P1 formatting", "P2": "P2 identifier", "P3": "P3 row order", "P4": "P4 twins",
         "P5": "P5 host-confined", "P6": "P6 time-confined", "P7": "P7 capture encoding", "P8": "P8 binary-only"}


def label_and_key(f, problem, p):
    """Row label (strength in words) and a sort key (weak to strong); controls first within their problem."""
    if problem == "P1":
        return f"k={len(p['columns'])}, {round(100 * p['attack_row_share'])}% of attack rows", (len(p["columns"]), p["attack_row_share"])
    if problem == "P2":
        return f"{round(100 * p['attack_row_share'])}% of attack flows", (p["attack_row_share"],)
    if problem == "P3":
        o = p["order"]
        return {"shuffled": "shuffled (control)", "blocks20": "20 label blocks", "sorted": "fully sorted"}[o], \
            ({"shuffled": 0, "blocks20": 1, "sorted": 2}[o],)
    if problem == "P4":
        return f"+{round(100 * p['copies_share_of_base'])}% copies", (p["copies_share_of_base"],)
    if problem == "P5":
        h = p["hosts_per_family"]
        return f"{h} device{'s' if h != 1 else ''} per family", (-h,)
    if problem == "P6":
        k = p["sessions_per_family"]
        return f"{k} session{'s' if k != 1 else ''} per family", (1, -k)
    if problem == "P6c":
        k = re.search(r"k(\d+)", f).group(1)
        return f"control for {k} session{'s' if k != '1' else ''}: thinned everywhere", (0, -int(k))
    if problem == "P7":
        n = len(p["columns"])
        return f"{n} column{'s' if n != 1 else ''}", (n,)
    if problem == "P8":
        return "one setting", (0,)
    return f, (0,)


def is_control(problem, p):
    return problem == "P6c" or (problem == "P3" and p.get("order") == "shuffled")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("detect")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "paper2_material/figures/fig_detection"))
    a = ap.parse_args()
    d = pd.read_csv(Path(a.detect) / "detect_decisions.csv")
    rows = []                                                 # (group, label, {tool: cell}, control)
    base = d[d.problem == "P0"]
    if not base.empty:
        cells = {}
        for t, _ in TOOLS:
            ev = base[base.tool == t].evidence
            items = [x for x in str(ev.iloc[0]).split(":", 1)[-1].split(",") if x.strip()] if len(ev) else []
            cells[t] = ("base", f"{len(items)} flag{'s' if len(items) != 1 else ''}" if items else "none")
        rows.append(("P0 clean base", "", cells, False, (0,)))
    for (f, prob), g in d[d.problem != "P0"].groupby(["file", "problem"]):
        p = json.loads(g.params.iloc[0]) if isinstance(g.params.iloc[0], str) else {}
        lab, key = label_and_key(f, prob, p)
        ctl = is_control(prob, p)
        cells = {}
        for t, _ in TOOLS:
            r = g[g.tool == t]
            v = r.detected.iloc[0] if len(r) else None
            v = None if (v is None or (isinstance(v, float) and np.isnan(v))) else str(v) in ("True", "true", "1")
            ceil = len(r) and str(r.evidence.iloc[0]).startswith("not assessable")
            cells[t] = ("na", "not assessable") if (v is None and ceil) else ("na", "no check") if v is None else (("fa", "yes (false alarm)") if (v and ctl) else
                                                             (("yes", "yes") if v else ("no", "no")))
        grp = NAMES.get("P6" if prob == "P6c" else prob, prob)
        rows.append((grp, lab, cells, ctl, key))
    order = list(dict.fromkeys(["P0 clean base"] + list(NAMES.values())))
    rows.sort(key=lambda r: (order.index(r[0]) if r[0] in order else 99, r[4]))

    fill = {"yes": BLUE600, "no": NEUTRAL, "na": "white", "fa": ORANGE, "base": "white"}
    ink = {"yes": "white", "no": MUTED, "na": MUTED, "fa": "white", "base": TEXT2}
    n = len(rows)
    n_groups = len(dict.fromkeys(r[0] for r in rows))
    fig, ax = plt.subplots(figsize=(5.2, 0.19 * n + 0.2 * n_groups + 0.6))
    y, ys, groups = 0.0, [], []
    for i, (grp, lab, cells, ctl, _) in enumerate(rows):
        if grp == "P0 clean base":
            groups.append((grp, y, True))                      # heading and row share one line
        elif not i or grp != rows[i - 1][0]:
            y += 0.25
            groups.append((grp, y, False))                     # heading on its own line above the rows
            y += 0.95
        ys.append(y)
        for j, (t, _) in enumerate(TOOLS):
            kind, word = cells[t]
            ax.add_patch(plt.Rectangle((j + 0.03, y + 0.06), 0.94, 0.88, facecolor=fill[kind],
                                       edgecolor=AXIS if kind in ("na", "base") else "white", lw=0.6))
            ax.text(j + 0.5, y + 0.5, word, ha="center", va="center", fontsize=6.3, color=ink[kind])
        y += 1
    ax.set_xlim(0, len(TOOLS))
    ax.set_ylim(y, 0)
    ax.set_xticks(np.arange(len(TOOLS)) + 0.5, [l for _, l in TOOLS], fontsize=7.5, color=TEXT)
    ax.xaxis.tick_top()
    ax.set_yticks(np.array(ys) + 0.5, [r[1] for r in rows], fontsize=6.5, color=TEXT2)
    for grp, gy, inline in groups:                            # problem headings, right-aligned with the row labels
        ax.text(-0.04, gy + 0.5 if inline else gy + 0.62, grp, ha="right", va="center", fontsize=7, color=TEXT,
                fontweight="bold", clip_on=False)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out.with_suffix(f".{ext}"), bbox_inches="tight")
    print("wrote", out.with_suffix(".pdf"), "and .png;", n, "rows")


if __name__ == "__main__":
    main()
