"""Score a GraphIDS run from its score dump: all test edges and the twin-free subset (protocol A1/A2).

Uses GraphIDS's own threshold (chosen on validation) and its own metrics: macro F1 on errors > threshold,
PR-AUC = average_precision_score(labels, errors). MCC is added. Nothing is retrained or re-thresholded.

    python graphids_score.py --scores own_s24_scores.npz --split own_s24.npz --tag NF-UNSW-NB15-v3/own_s24 \
        --out results.jsonl
"""
import argparse
import json
import time

import numpy as np
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef


def metrics(labels, errors, thr):
    pred = (errors > thr).astype(int)
    return {"n": int(len(labels)), "n_attack": int(labels.sum()),
            "f1": float(f1_score(labels, pred, average="macro", zero_division=0)),
            "pr_auc": float(average_precision_score(labels, errors)) if 0 < labels.sum() < len(labels) else None,
            "mcc": float(matthews_corrcoef(labels, pred))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    d, z = np.load(a.scores), np.load(a.split)
    rows, err, lab, thr = d["rows"], d["errors"].astype(float), d["labels"].astype(int).ravel(), float(d["threshold"])
    test, tf = np.sort(z["test"]), z["test_tf"]

    checks = {"every test row scored once": len(rows) == len(test) and np.array_equal(np.sort(rows), test),
              "twin-free rows are test rows": bool(np.isin(tf, test).all())}
    allm = metrics(lab, err, thr)
    checks["F1 equals GraphIDS's own"] = abs(allm["f1"] - float(d["test_f1"])) < 1e-6
    checks["PR-AUC equals GraphIDS's own"] = abs(allm["pr_auc"] - float(d["test_pr_auc"])) < 1e-6

    m = np.isin(rows, tf)
    rec = {"tag": a.tag, "seed": int(d["seed"]), "threshold": thr, "all": allm, "twin_free": metrics(lab[m], err[m], thr),
           "twins": metrics(lab[~m], err[~m], thr), "checks": checks,
           "scored_at": time.strftime("%Y-%m-%d %H:%M:%S")}
    with open(a.out, "a") as f:
        f.write(json.dumps(rec) + "\n")
    for k, v in checks.items():
        print("OK  " if v else "FAIL", k)
    for part in ("all", "twin_free", "twins"):
        r = rec[part]
        print(f"{part:9s} n={r['n']:>7d} attacks={r['n_attack']:>6d} F1={r['f1']:.4f} "
              f"PR-AUC={r['pr_auc'] if r['pr_auc'] is None else round(r['pr_auc'], 4)} MCC={r['mcc']:.4f}")


if __name__ == "__main__":
    main()
