"""Figure: benign false alarms by device role on host-grouped test sides (Paper 2, 5.9; role-stratified check).

Reads <summary>/role_fpr_long.csv (planting/impact_summary.py). One row pair per device role: the plain host split
(the paper's rule) and the role-stratified host split. One dot per seed (false-alarm rate of that role's benign test
flows, three classifiers averaged), a vertical bar for the mean over seeds; an x marker = a seed in which every host of
that role was on the test side (the role was never seen in training); not drawn for single-host roles (attacker,
servers), for which it is true whenever the host is tested. x axis: % of the role's benign test flows flagged,
symmetric-log scale (linear below 0.01 %), because rates span four orders of magnitude.
Palette: the paper's slots 1 (blue: host split) and 2 (orange: role-stratified split); text and grid in neutral tokens.

Usage: .venv/bin/python planting/fig_role_fpr.py results_planted/summary [--file P0_base] [--out .../fig_role_fpr]
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

S1, S2 = "#2a78d6", "#eb6834"
TEXT, TEXT2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, AXIS = "#e1e0d9", "#c3c2b7"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": AXIS, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "legend.frameon": False, "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 300,
})
SPLITS = [("group", "host split (paper's rule)", S1), ("group_role", "role-stratified host split", S2)]
SINGLE_HOST = {"attacker", "broker", "web", "infra", "other"}   # roles with one address in the testbed
ROLE_NAMES = {"soil": "soil sensors", "air": "air sensors", "pump": "pumps", "cam": "cameras", "dash": "dashboards",
              "gw": "gateways", "attacker": "attacker (also benign)", "broker": "broker", "web": "web server",
              "infra": "infrastructure", "other": "other addresses"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("summary")
    ap.add_argument("--file", default="P0_base")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "paper2_material/figures/fig_role_fpr"))
    a = ap.parse_args()
    L = pd.read_csv(Path(a.summary) / "role_fpr_long.csv")
    L = L[L.file == a.file]
    if L.empty:
        raise SystemExit(f"no role records for {a.file}")
    s = (L.groupby(["split", "role", "seed"])
         .agg(fpr=("fpr", "mean"), held=("role_fully_held_out", "max")).reset_index())
    s["pct"] = 100 * s.fpr
    order = (s[s.split == "group"].groupby("role").pct.mean().sort_values().index.tolist()
             + [r for r in s.role.unique() if r not in set(s[s.split == "group"].role)])
    fig, ax = plt.subplots(figsize=(5.2, 0.42 * len(order) + 0.9))
    rng = np.random.default_rng(0)
    for i, role in enumerate(order):
        for j, (sp, lab, col) in enumerate(SPLITS):
            g = s[(s.split == sp) & (s.role == role)]
            if g.empty:
                continue
            y = i + (0.17 if j == 0 else -0.17)
            jit = rng.uniform(-0.06, 0.06, len(g))
            # a single-host role is trivially "whole role on the test side" whenever it is tested: no x marker
            seen = ~g.held.to_numpy(bool) | (role in SINGLE_HOST)
            ax.scatter(g.pct[seen], y + jit[seen], s=14, color=col, alpha=0.75, edgecolor="white", linewidth=0.4,
                       zorder=3)
            ax.scatter(g.pct[~seen], y + jit[~seen], s=30, marker="X", color=col, edgecolor="white", linewidth=0.5,
                       zorder=4)
            ax.plot([g.pct.mean()] * 2, [y - 0.13, y + 0.13], color=col, lw=2, zorder=5)
    ax.set_xscale("symlog", linthresh=0.01, linscale=0.5)
    ax.set_xlim(-0.002, 100)
    ax.set_xticks([0, 0.01, 0.1, 1, 10, 100], ["0", "0.01", "0.1", "1", "10", "100"])
    ax.set_yticks(range(len(order)), [ROLE_NAMES.get(r, r) for r in order])
    ax.set_ylim(-0.6, len(order) - 0.4)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Benign test flows of that role flagged as attacks (%), host-grouped test side")
    h = [Line2D([], [], marker="o", ls="", color=c, ms=4.5, label=l) for _, l, c in SPLITS]
    h += [Line2D([], [], color=TEXT2, lw=2, label="mean over seeds"),
          Line2D([], [], marker="X", ls="", color=TEXT2, mec="white", ms=6,
                 label="seed in which the whole role was on the test side")]
    ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.42, 1.0), ncol=2, fontsize=6.5, handletextpad=0.3,
              columnspacing=1.0)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out.with_suffix(f".{ext}"), bbox_inches="tight")
    print("wrote", out.with_suffix(".pdf"), "and .png;", len(order), "roles")


if __name__ == "__main__":
    main()
