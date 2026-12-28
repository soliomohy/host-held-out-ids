"""Controlled host-grouped table (Paper 2): grouped baseline vs random vs size/class-mix matched random, 10 seeds, paired.
Reads results_ctrl/ctrl_long.csv; writes paper2_material/tab_group10_ctrl.tex.  Run: .venv/bin/python src/group10_ctrl_table.py"""
import numpy as np, pandas as pd
from scipy import stats
c = pd.read_csv('results_ctrl/ctrl_long.csv')
p = c.pivot_table(index=['dataset', 'clf', 'seed'], columns='pipeline', values='mcc') * 100
def ci(x):
    x = np.asarray(x, float); return stats.t.ppf(.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
def cell(x, plus=True):
    m, h = np.mean(x), ci(x); s = f"{m:+.1f}\\,$\\pm$\\,{h:.1f}"
    return f"\\textbf{{{s}}}" if abs(m) > h else s
L = [r"\begin{table}[t]\centering\scriptsize\setlength{\tabcolsep}{3.5pt}",
     r"\caption{Control for the host-grouped result: does the drop come from smaller training sets or a different class mix? Strict baseline MCC in \% (mean over 10 seeds). \emph{Matched} = random split whose training sample has the grouped training side's size and class counts, scored on a random test sample with the grouped test side's class mix. Raw gap = random $-$ grouped; controlled gap = matched $-$ grouped (paired by seed, mean $\pm$ 95\% $t$-interval half-width; bold = interval excludes 0).}",
     r"\label{tab:group10ctrl}", r"\begin{tabular}{llccccc}\toprule",
     r"Dataset & Clf & Grouped & Random & Matched & Raw gap & Controlled gap \\\midrule"]
for ds in ['NF-ToN-IoT', 'NF-UNSW-NB15', 'NF-CSE-CIC-IDS2018', 'Edge-IIoTset']:
    for clf, lab in [('rf', 'RF'), ('xgb', 'XGB'), ('lgbm', 'LGBM')]:
        g = p.loc[(ds, clf)]
        L.append(f"{ds} & {lab} & {g.base.mean():.1f} & {g.ctrl_random.mean():.1f} & {g.ctrl_matched.mean():.1f} & "
                 f"{cell(g.ctrl_random - g.base)} & {cell(g.ctrl_matched - g.base)} \\\\")
    L.append(r"\midrule" if ds != 'Edge-IIoTset' else r"\bottomrule")
L += [r"\end{tabular}", r"\end{table}"]
open('paper2_material/tab_group10_ctrl.tex', 'w').write("\n".join(L) + "\n")
print("\n".join(L))
