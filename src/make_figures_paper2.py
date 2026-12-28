"""Figures for Paper 2 (code-drawn with matplotlib; no generated images).

Reads: results_ctrl/ctrl_long.csv (host experiments), results_audit/leakdepth/*.json (overlap).
Writes PDF + PNG to paper2_material/figures/.  Run: .venv/bin/python src/make_figures_paper2.py

Palette: reference categorical slots 1-4 (blue, orange, aqua, yellow), validated with the dataviz validator
(light mode: CVD and normal-vision checks pass; aqua and yellow are below 3:1 contrast, so every series is also
labelled in text). Sequential: one blue ramp. Text, grid and axis colours are neutral tokens, never series colours.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "paper2_material" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

S1, S2, S3, S4 = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"        # categorical slots 1-4
TEXT, TEXT2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, AXIS, NEUTRAL = "#e1e0d9", "#c3c2b7", "#f0efec"
BLUE_RAMP = {"250": "#86b6ef", "450": "#2a78d6", "600": "#184f95"}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": AXIS, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.titlesize": 8.5, "axes.titlecolor": TEXT,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 300,
})
DS = ["NF-ToN-IoT", "NF-UNSW-NB15", "NF-CSE-CIC-IDS2018", "Edge-IIoTset"]
CLF = [("rf", "RF"), ("xgb", "XGB"), ("lgbm", "LGBM")]


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}", bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def ci(x):
    x = np.asarray(x, float)
    return stats.t.ppf(.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))


c = pd.read_csv(ROOT / "results_ctrl" / "ctrl_long.csv")
p = c.pivot_table(index=["dataset", "clf", "seed"], columns="pipeline", values="mcc") * 100

# ---------------------------------------------------------------- Fig: per-seed host-grouped MCC (small multiples)
fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.5), sharey=True)
rng = np.random.default_rng(0)
for ax, ds in zip(axes, DS):
    for i, (k, lab) in enumerate(CLF):
        g = p.loc[(ds, k)]
        x = i + rng.uniform(-0.12, 0.12, len(g))
        ax.scatter(x, g.base, s=16, color=S1, edgecolor="white", linewidth=0.6, zorder=3,
                   label="host-grouped (one dot per seed)" if i == 0 else None)
        ax.hlines(g.ctrl_random.mean(), i - 0.32, i + 0.32, color=S2, linewidth=2, zorder=4,
                  label="random split (mean)" if i == 0 else None)
        ax.hlines(g.ctrl_matched.mean(), i - 0.32, i + 0.32, color=S3, linewidth=2, linestyles=(0, (2, 1.2)), zorder=4,
                  label="matched random split (mean)" if i == 0 else None)
    ax.set_xticks(range(3), [l for _, l in CLF])
    ax.set_xlim(-0.6, 2.6)
    ax.set_title(ds)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("MCC (%)")
axes[0].set_ylim(-15, 103)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.08), fontsize=7.5)
save(fig, "fig_host_seeds")

# ---------------------------------------------------------------- Fig: raw vs controlled gap with intervals
rows = []
for ds in DS:
    for k, lab in CLF:
        g = p.loc[(ds, k)]
        raw, ctl = g.ctrl_random - g.base, g.ctrl_matched - g.base
        rows.append((ds, lab, raw.mean(), ci(raw), ctl.mean(), ci(ctl)))
fig, ax = plt.subplots(figsize=(4.6, 3.6))
y = []
pos = 0
ticks, labels, sep = [], [], []
for j, ds in enumerate(DS):
    for r in [r for r in rows if r[0] == ds]:
        ax.errorbar(r[4], pos + 0.15, xerr=r[5], fmt="o", color=S1, ms=4.5, capsize=2, lw=1.2,
                    label="controlled gap (matched - grouped)" if pos == 0 else None, zorder=3)
        ax.errorbar(r[2], pos - 0.15, xerr=r[3], fmt="o", mfc="white", mec=S2, color=S2, ms=4.5, capsize=2, lw=1.2,
                    label="raw gap (random - grouped)" if pos == 0 else None, zorder=3)
        ticks.append(pos); labels.append(f"{ds}  {r[1]}")
        pos += 1
    sep.append(pos - 0.5)
    pos += 0.6
for s in sep[:-1]:
    ax.axhline(s + 0.3, color=GRID, lw=0.8)
ax.axvline(0, color=AXIS, lw=1)
ax.set_yticks(ticks, labels, fontsize=7)
ax.invert_yaxis()
ax.set_xlabel("MCC points (mean over 10 seeds, 95% interval)")
ax.grid(axis="y", visible=False)
ax.legend(loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=2, fontsize=7)
save(fig, "fig_controlled_gap")

# ---------------------------------------------------------------- Fig: twin and unit overlap (leakdepth)
files = [("NF-UNSW-NB15", "NF-UNSW-NB15"), ("ToN-raw", "ToN-IoT (raw)"), ("BotIoT-raw", "Bot-IoT 5%"),
         ("NF-ToN-IoT", "NF-ToN-IoT"), ("UNSW-raw", "UNSW-NB15 (raw)"), ("CIC2017-sample", "CIC-IDS2017"),
         ("Edge-raw", "Edge-IIoTset (raw)")]
units = [("dup", "twin (same features and class)", S1), ("5tuple", "5-tuple", S2),
         ("hostpair", "host pair", S3), ("session:300", "session (300 s)", S4)]
vals = {}
for key, lab in files:
    d = json.load(open(ROOT / "results_audit" / "leakdepth" / f"{key}.json"))
    vals[lab] = {r["unit"]: 100 * r["overlap_share"] for r in d["results"]["split_overlap"]}
fig, ax = plt.subplots(figsize=(4.8, 3.9))
h = 0.19
for i, (_, lab) in enumerate(files):
    for j, (u, ulab, col) in enumerate(units):
        v = vals[lab].get(u)
        yy = i + (j - 1.5) * (h + 0.012)
        if v is None:
            ax.text(1, yy, "n/a (no timestamp)", va="center", fontsize=5.8, color=MUTED)
            continue
        ax.barh(yy, v, height=h, color=col, edgecolor="white", linewidth=0.8)
        if u == "dup":
            ax.text(v + 1, yy, f"{v:.1f}", va="center", fontsize=6.3, color=TEXT2)
ax.set_yticks(range(len(files)), [l for _, l in files])
ax.invert_yaxis()
ax.set_xlim(0, 108)
ax.set_xlabel("Share of random-split test flows sharing a group with training (%)")
ax.grid(axis="y", visible=False)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=col, label=ulab) for _, ulab, col in units], loc="lower center",
          bbox_to_anchor=(0.45, 1.0), ncol=2, fontsize=7)
save(fig, "fig_overlap")

# ---------------------------------------------------------------- Fig: how many splits are needed
fig, ax = plt.subplots(figsize=(4.4, 2.8))
n = np.arange(3, 101)
order = [("NF-ToN-IoT", S1), ("NF-CSE-CIC-IDS2018", S2), ("Edge-IIoTset", S3), ("NF-UNSW-NB15", S4)]
for ds, col in order:
    gm = p.loc[ds].groupby(level="seed").mean()
    sd = (gm.ctrl_matched - gm.base).std(ddof=1)
    hw = stats.t.ppf(.975, n - 1) * sd / np.sqrt(n)
    ax.plot(n, hw, color=col, lw=2, label=ds)
for ref in (5, 10):
    ax.axhline(ref, color=MUTED, lw=0.9, ls=(0, (3, 2)))
    ax.text(97, ref + 0.6, f"±{ref} points", fontsize=6.5, color=MUTED, ha="right")
ax.axvline(10, color=AXIS, lw=0.9)
ax.text(10.8, 33, "10 splits\n(this study)", fontsize=6.5, color=MUTED, va="top")
ax.set_xscale("log")
ax.set_xticks([3, 5, 10, 20, 50, 100], ["3", "5", "10", "20", "50", "100"])
ax.set_xlim(3, 100)
ax.set_ylim(0, 35)
ax.set_xlabel("Number of host-grouped splits")
ax.set_ylabel("Expected 95% half-width (MCC points)")
ax.legend(loc="upper right", fontsize=7)
save(fig, "fig_splits_needed")

# ---------------------------------------------------------------- Fig: tool agreement matrix
props = ["Address or identifier leak", "Strong non-identifier column", "Formatting artifact named as such",
         "File ordered by label", "Twin / split-unit overlap", "Split validity per unit",
         "Capture-dependent missingness", "Classes confined to one capture",
         "Host / time gap with size-and-mix control", "Label noise and data diversity"]
tools = ["DataBadSmells", "leakdepth", "idsaudit"]
M = [["yes", "no", "yes"], ["yes", "no", "yes"], ["partly", "no", "yes"], ["no", "no", "yes"],
     ["no", "yes", "partly"], ["no", "yes", "partly"], ["no", "yes", "no"], ["no", "yes", "no"],
     ["no", "not run here", "yes"], ["not run here", "no", "no"]]
fill = {"yes": BLUE_RAMP["600"], "partly": BLUE_RAMP["250"], "not run here": "white", "no": NEUTRAL}
ink = {"yes": "white", "partly": TEXT, "not run here": TEXT2, "no": MUTED}
fig, ax = plt.subplots(figsize=(4.6, 3.3))
for i, row in enumerate(M):
    for j, v in enumerate(row):
        ax.add_patch(plt.Rectangle((j + 0.03, i + 0.05), 0.94, 0.9, facecolor=fill[v],
                                   edgecolor=AXIS if v == "not run here" else "white", lw=0.8))
        ax.text(j + 0.5, i + 0.5, v, ha="center", va="center", fontsize=6.8, color=ink[v])
ax.set_xlim(0, 3); ax.set_ylim(len(M), 0)
ax.set_xticks([0.5, 1.5, 2.5], tools); ax.xaxis.tick_top()
ax.set_yticks(np.arange(len(M)) + 0.5, props, fontsize=7)
ax.tick_params(length=0)
ax.grid(False)
for s in ax.spines.values():
    s.set_visible(False)
save(fig, "fig_tool_matrix")
