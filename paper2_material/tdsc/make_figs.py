"""One-column figures of the TDSC version, from the same data as the long paper (summary_l1 = final reruns). Run from the repo root.
fig_tdsc_family: recall per family under the strict splits only. fig_tdsc_threshold: host minus control at each detector's own
decision rule and at the best threshold (values read from tab:reeval-host). Palette and tokens: src/make_figures_paper2.py."""
import re, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt; from matplotlib.lines import Line2D
S1, S2, S3 = "#2a78d6", "#eb6834", "#1baf7a"; TEXT, TEXT2, GRID, AXIS = "#0b0b0b", "#52514e", "#e1e0d9", "#c3c2b7"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.edgecolor": AXIS, "axes.labelcolor": TEXT2, "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.titlesize": 7.5, "axes.titlecolor": TEXT, "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False, "savefig.dpi": 300, "pdf.fonttype": 42})
def save(f, n):
    for e in ("pdf", "png"): f.savefig(f"paper2_material/figures/{n}.{e}", bbox_inches="tight")
t = pd.read_csv("results_planted/summary_l1/family_recall.csv"); t = t[t["view"] == "num"]
nm = {"udpflood": "UDP flood", "synflood": "SYN flood", "ssh_bruteforce": "SSH brute force", "slow_conn": "slow connections", "scan": "scan", "http_probe": "HTTP probing", "mqtt_flood": "MQTT flood", "mqtt_bruteforce": "MQTT brute force", "dns_tunnel": "DNS tunneling", "slow_scan": "slow scan", "mqtt_exfil": "MQTT exfiltration"}
P = [("One device per family,\nhost-grouped split", "group", "P0s1_base", "P5_h1"), ("One session per family,\none session out", "loso", "P6c_k1", "P6_k1")]
o = t[(t.file == "P5_h1") & (t.split == "group")].set_index("family").recall_pct.sort_values().index
assert set(o) == set(nm)
fig, ax = plt.subplots(1, 2, figsize=(3.5, 2.75), sharey=True)
for a, (ti, sp, ref, pl) in zip(ax, P):
    for f, c, d in ((ref, S1, .13), (pl, S2, -.13)):
        s = t[(t.file == f) & (t.split == sp)].set_index("family").loc[o]; e = s.ci95.fillna(0)
        un = ((s.seeds_unseen == s.n_seeds) & (s.n_seeds > 0)); assert un.all() == (f == pl) and (un.any() == (f == pl)), (f, un)
        a.errorbar(s.recall_pct, np.arange(len(o)) + d, xerr=[np.minimum(e, s.recall_pct), np.minimum(e, 100 - s.recall_pct)], fmt="X" if f == pl else "o", ms=5 if f == pl else 3.8, lw=.9, capsize=1.3, color=c, mfc=c if f == pl else "white", mec="white" if f == pl else c, mew=.5 if f == pl else 1, zorder=3)
    a.set_title(ti, loc="left"); a.set_xlim(-4, 104); a.set_xticks([0, 50, 100]); a.grid(axis="y", visible=False)
ax[0].set_yticks(range(len(o)), [nm[f] for f in o]); fig.supxlabel("Recall (% of the family's test flows)", fontsize=7, color=TEXT2, y=.03)
fig.legend(handles=[Line2D([], [], marker="o", ls="", mfc="white", mec=S1, ms=4, label="reference (family in training)"), Line2D([], [], marker="X", ls="", color=S2, mec="white", ms=6, label="confined (family unseen)")], loc="lower center", bbox_to_anchor=(.5, .97), ncol=2, fontsize=6.5, handletextpad=.2, columnspacing=1.2)
fig.tight_layout(w_pad=.8); save(fig, "fig_tdsc_family"); plt.close(fig)
R = open("paper2_material/reevaluation.tex").read(); R = R[R.index("\\label{tab:reeval-host}"):]; R = R[R.index("\\midrule"):R.index("\\bottomrule")]
V = lambda s: [float(x) for x in re.match(r"\$([+-][\d.]+) \\pm ([\d.]+)\$", s.strip()).groups()]; L = []
for l in R.splitlines():
    if "&" not in l: continue
    c = l.split("&"); d = c[0].strip()
    if "Anomal" in d: d = "Anomal-E " + d.split()[-1]; f = "CSE-v2"
    else: d = d.replace(" (PyG)", ""); f = {"NF-UNSW-NB15-v3": "UNSW-v3", "NF-UNSW-NB15-v2": "UNSW-v2", "NF-CSE-CIC-IDS2018-v2": "CSE-v2", "NF-CSE-CIC-IDS2018-v3": "CSE-v3", "NF-ToN-IoT": "ToN-IoT", "CSE-CIC-IDS2018 (DDoS)": "CSE DDoS"}[c[1].strip()]
    L.append((f"{d}, {f}", V(c[2]), V(c[5])))
assert len(L) == 12; fig, a = plt.subplots(figsize=(3.5, 2.7)); a.axvline(0, color=TEXT2, lw=.8)
for k, (n, own, orc) in enumerate(L):
    y = len(L) - 1 - k
    a.errorbar(own[0], y + .15, xerr=own[1], fmt="o", ms=4, lw=.9, capsize=1.3, color=S2, zorder=3); a.errorbar(orc[0], y - .17, xerr=orc[1], fmt="D", ms=3.4, lw=.9, capsize=1.3, color=S1, mfc="white", zorder=4)
a.set_yticks(range(len(L)), [x[0] for x in L][::-1]); a.set_ylim(-.6, len(L) - .4); a.grid(axis="y", visible=False); a.set_xlabel("Host split minus matched control (macro-F1 points)")
fig.legend(handles=[Line2D([], [], marker="o", ls="", color=S2, ms=4, label="published decision rule"), Line2D([], [], marker="D", ls="", mfc="white", mec=S1, ms=3.6, label="best threshold on test labels")], loc="lower center", bbox_to_anchor=(.55, .97), ncol=2, fontsize=6.5, handletextpad=.2, columnspacing=1.2)
fig.tight_layout(); save(fig, "fig_tdsc_threshold")
# fig_tdsc_strength: effect of each strength under the practice that exposes it; filled = some tool reports that strength
I = pd.read_csv("results_planted/summary_l1/impact_pooled.csv").set_index(["file", "view", "split"]); M = pd.read_csv("results_planted/detect/detect_matrix.csv").set_index("file")
G = [("P1 formatting, 5 columns\n(random split)", "str", "random", [("P1_k5_s10", "10%"), ("P1_k5_s50", "50%"), ("P1_k5_s100", "100%")]), ("P2 identifier\n(random split)", "num_id", "random", [("P2_s10", "10%"), ("P2_s40", "40%"), ("P2_s100", "100%")]),
     ("P5 host-confined\n(host-grouped split)", "num", "group", [("P5_h4", "4 devices"), ("P5_h1", "1 device")]), ("P6 time-confined\n(one session out)", "num", "loso", [("P6_k2 vs control", "2 sessions"), ("P6_k1 vs control", "1 session")])]
plt.rcParams["axes.titlesize"] = 6.5
fig, ax = plt.subplots(2, 2, figsize=(3.5, 2.75))
for a, (ti, v, sp, fs) in zip(ax.flat, G):
    for k, (f, lab) in enumerate(fs):
        r = I.loc[(f, v, sp)]; rep = (M.loc[f.split(" ")[0]] == "yes").any(); b = r.impact_mean
        a.bar(k, b, width=.5, color=S1 if rep else "white", edgecolor=S1 if rep else S2, lw=1.1, zorder=3); a.errorbar(k, b, yerr=r.impact_ci95, color=TEXT2, lw=.9, capsize=1.8, zorder=4)
        a.annotate(f"{b:+.1f}", (k, b + np.sign(b)*r.impact_ci95), xytext=(0, 2.5 if b >= 0 else -3.5), textcoords="offset points", ha="center", va="bottom" if b >= 0 else "top", fontsize=6.3, color=TEXT)
    a.axhline(0, color=TEXT2, lw=.8); a.set_title(ti, loc="left"); a.set_xticks(range(len(fs)), [x[1] for x in fs]); a.set_xlim(-.6, len(fs) - .4); a.grid(axis="x", visible=False)
    a.set_ylim(*((0, 8) if sp == "random" else (-98, 25))); a.tick_params(axis="x", length=0)
from matplotlib.patches import Patch
fig.legend(handles=[Patch(fc="white", ec=S2, label="no tool reports it"), Patch(fc=S1, ec=S1, label="at least one tool reports it")], loc="lower center", bbox_to_anchor=(.55, .97), ncol=2, fontsize=6.5)
fig.supylabel("Change in MCC (points)", fontsize=7, color=TEXT2, x=.03); fig.tight_layout(w_pad=.8, h_pad=.8); save(fig, "fig_tdsc_strength")
