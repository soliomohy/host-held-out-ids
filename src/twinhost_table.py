"""Host-grouped controlled gap with and without feature-vector twins (Paper 2). Reads results_ctrl/ctrl_long.csv and
results_twinhost/twinhost_long.csv; writes paper2_material/tab_twinhost.tex. Run: .venv/bin/python src/twinhost_table.py"""
import numpy as np, pandas as pd
from scipy import stats
o = pd.read_csv("results_ctrl/ctrl_long.csv"); o["mcc"] *= 100
t = pd.read_csv("results_twinhost/twinhost_long.csv")
def ci(x): x = np.asarray(x, float); return stats.t.ppf(.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
L = [r"\begin{table}[t]\centering\scriptsize\setlength{\tabcolsep}{3pt}",
     r"\caption{Host-grouped split with and without feature-vector twins (rows whose non-identifier columns and label repeat another row), strict baseline, pooled over the three classifiers, 10 seeds; MCC in \%. Rows kept = share of rows left after removing twins. Controlled gap = matched random minus grouped, mean $\pm$ 95\% $t$-interval; last column: seeds with a positive gap.}",
     r"\label{tab:twinhost}", r"\begin{tabular}{llrrrrrc}\toprule",
     r"File & Data & Rows kept & Grouped & Random & Matched & Controlled gap & $>0$ \\\midrule"]
for ds in ["NF-ToN-IoT", "NF-UNSW-NB15", "NF-CSE-CIC-IDS2018", "Edge-IIoTset"]:
    n = {}
    for name, d in (("original", o), ("twin-free", t)):
        n[name] = d[(d.dataset == ds) & (d.pipeline == "ctrl_random")].n_test.iloc[0] / 0.3
    for name, d in (("original", o), ("twin-free", t)):
        p = d[d.dataset == ds].pivot_table(index=["clf", "seed"], columns="pipeline", values="mcc")
        gm = p.groupby(level="seed").mean(); g = gm.ctrl_matched - gm.base
        kept = "100\\%" if name == "original" else f"{100 * n['twin-free'] / n['original']:.0f}\\%"
        L.append(f"{ds if name == 'original' else ''} & {name} & {kept} & {gm.base.mean():.1f} & {gm.ctrl_random.mean():.1f} & "
                 f"{gm.ctrl_matched.mean():.1f} & ${g.mean():+.1f} \\pm {ci(g):.1f}$ & {int((g > 0).sum())}/10 \\\\")
    L.append(r"\midrule" if ds != "Edge-IIoTset" else r"\bottomrule")
L += [r"\end{tabular}", r"\end{table}"]
open("paper2_material/tab_twinhost.tex", "w").write("\n".join(L) + "\n")
print("\n".join(L[5:-2]))
