"""Writes paper2_material/tab_hostwarn.tex from results_hostcv/T2.csv."""
import pandas as pd
O = pd.read_csv("results_hostcv/T2.csv").set_index("case"); W = pd.read_json("results_hostcv/warn.jsonl", lines=True).set_index("case")
A = [("Edge-IIoTset", "Edge-IIoTset"), ("NF-ToN-IoT", "NF-ToN-IoT"), ("ToN-raw", "ToN-IoT (raw)"), ("NF-CSE-CIC-IDS2018", "NF-CSE-CIC-IDS2018"), ("UNSW-raw", "UNSW-NB15 (raw)"), ("NF-UNSW-NB15", "NF-UNSW-NB15")]
B = [(f"{c}:{f}", f"{n}, {t}") for c, n in (("first", "First capture"), ("nfstream", "Second capture, nfstream"), ("zeek", "Second capture, Zeek"))
     for f, t in (("P5_h1", "one device per family"), ("P5_h4", "four devices per family"), ("P0s1_base", "clean session"))]
def row(k, n):
    r = O.loc[k]; h = f"{int(W.loc[k, 'hosts']):,}".replace(",", "{,}")
    v = " & ".join(f"${x:.1f}$" for x in (r.trained_random, r.trained_host, r.trained_gap, r.surrogate_gap)).replace("$-0.0$", "$0.0$")
    return f"{n} & {h} & {v} & {'yes' if r.warn else 'no'} & {'yes' if r.costly else 'no'} \\\\"
t = [r"\begin{table}[!tbp]\centering\scriptsize\setlength{\tabcolsep}{3.5pt}",
     r"\caption{Warning of the unseen-host cost without training. MCC in \%, pooled over the three classifiers; gaps are random minus host-grouped, in points. Warning: the lookup's gap is at least 10 points; costly: the trained gap is at least 10 points. Host-grouped means: 50 new draws on the public files, 10 seeds on the captures (Section~\ref{sec:planted-scores}).}",
     r"\label{tab:hostwarn}", r"\begin{tabular}{l r r r r r c c}\toprule",
     r"Case & Hosts & Random & Host & Trained gap & Lookup gap & Warning & Costly \\\midrule"] + [row(*a) for a in A] + [r"\midrule"] + [row(*b) for b in B] + [r"\bottomrule", r"\end{tabular}", r"\end{table}"]
open("paper2_material/tab_hostwarn.tex", "w").write("\n".join(t) + "\n")
