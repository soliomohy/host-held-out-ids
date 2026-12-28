"""Protocol step 4 for Anomal-E (2026-12-05): does the paper's ranking against its raw-feature baseline (Table 5: each
detector on DGI embeddings vs on raw edge features, benign training) hold under own / host / ctrl?
Same grids as anomale_summary.py (finished runs only). Per split, seed and detector: macro F1 (and MCC) of emb minus raw,
(a) each view's best setting on that split's test labels (the published procedure), and (b) each view's best setting
on own_s<k>, applied unchanged to host_s<k> / ctrl_s<k> (for own, (b) equals (a)). Mean +/- 95% t half-width over seeds
0-9, with the number of seeds in which emb is NOT better (emb <= raw). Values x100.
Usage: .venv/bin/python reeval/anomale_emb_vs_raw.py [--json out.json]
"""
import argparse, json, re, sys
import numpy as np
sys.path.insert(0, "reeval")
from anomale_summary import load, best, key, ci

ap = argparse.ArgumentParser(); ap.add_argument("--root", default="backup_runs"); ap.add_argument("--json")
a = ap.parse_args()
grids, _ = load(a.root)
G = {t: g for (f, t), g in grids.items() if f == "NF-CSE-CIC-IDS2018-v2"}
out = {}
for det in ("pca", "if", "cblof", "hbos"):
    for split in ("own", "host", "ctrl"):
        for rule in ("best_on_test", "fixed"):
            if split == "own" and rule == "fixed":
                continue
            d = {"f1": [], "mcc": []}; miss = []
            for k in range(10):
                t = f"{split}_s{k}"
                if t not in G or f"own_s{k}" not in G:
                    miss.append(k); continue
                pick = {}
                for view in ("emb", "raw"):
                    if rule == "best_on_test":
                        pick[view] = best(G[t], det, view, "benign")
                    else:
                        ref = best(G[f"own_s{k}"], det, view, "benign")
                        pick[view] = next((x for x in G[t] if ref and key(x) == key(ref)), None)
                if pick["emb"] is None or pick["raw"] is None:
                    miss.append(k); continue
                for m in d:
                    d[m].append(100 * (pick["emb"][m] - pick["raw"][m]))
            r = {m: (*ci(v), sum(x <= 0 for x in v), len(v)) for m, v in d.items()}
            out[f"{det}/{split}/{rule}"] = {"diff": d, "missing": miss}
            f1 = r["f1"]; mc = r["mcc"]
            print(f"{det:5s} {split:4s} {rule:12s} emb-raw macro F1 {f1[0]:+6.2f} ± {f1[1]:5.2f} (emb not better {f1[2]}/{f1[3]}) | "
                  f"MCC {mc[0]:+6.2f} ± {mc[1]:5.2f} ({mc[2]}/{mc[3]})" + (f"  missing {miss}" if miss else ""))
if a.json:
    json.dump(out, open(a.json, "w"), indent=1)
