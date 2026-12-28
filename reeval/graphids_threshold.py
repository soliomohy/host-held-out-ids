"""Threshold transfer analysis of GraphIDS runs, from the score dumps only (no retraining).

For each run, on all test flows, three thresholds on the same anomaly scores:
  published : the run's own threshold, chosen by GraphIDS on validation (macro F1 over 500 candidates);
  label-free: GraphIDS's own unsupervised rule (trainers.find_threshold, method "unsupervised":
              median + 10 x 1.4826 x MAD of the errors), applied to the test errors; uses no labels;
  oracle    : the best macro F1 over GraphIDS's 500 candidates (linspace min..max) on the test errors, chosen
              WITH test labels. An upper bound, not a usable procedure.
PR-AUC does not depend on the threshold and is reported once. Also: the share of test flows flagged by the
published threshold, and the published threshold's quantile among the benign test errors.

Runs inside the GPU container (numpy + sklearn of /opt/venv-graphids):
  ssh the GPU host 'pct exec 300 -- /opt/venv-graphids/bin/python - /opt/reeval/runs/graphids' < reeval/graphids_threshold.py
Prints one JSON line per run.
"""
import glob
import json
import os
import sys

import numpy as np
from sklearn.metrics import average_precision_score


def counts(err_sorted_benign, err_sorted_attack, thr):
    """Confusion counts for prediction = err > thr (vectorised over thr)."""
    fp = len(err_sorted_benign) - np.searchsorted(err_sorted_benign, thr, side="right")
    tp = len(err_sorted_attack) - np.searchsorted(err_sorted_attack, thr, side="right")
    fn = len(err_sorted_attack) - tp
    tn = len(err_sorted_benign) - fp
    return tp.astype(float), fp.astype(float), fn.astype(float), tn.astype(float)


def macro_f1(tp, fp, fn, tn):
    with np.errstate(divide="ignore", invalid="ignore"):
        f1_pos = np.where(2 * tp + fp + fn > 0, 2 * tp / (2 * tp + fp + fn), 0.0)
        f1_neg = np.where(2 * tn + fn + fp > 0, 2 * tn / (2 * tn + fn + fp), 0.0)
    return (f1_pos + f1_neg) / 2


def mcc(tp, fp, fn, tn):
    den = np.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, (tp * tn - fp * fn) / den, 0.0)


def main(root):
    for path in sorted(glob.glob(os.path.join(root, "*", "*_scores.npz"))):
        d = np.load(path)
        err = d["errors"].astype(np.float64).ravel()
        lab = d["labels"].astype(int).ravel()
        b, a = np.sort(err[lab == 0]), np.sort(err[lab == 1])
        thr_pub = float(d["threshold"])
        med = np.median(err)
        thr_free = float(med + 10.0 * 1.4826 * np.median(np.abs(err - med)))
        cand = np.linspace(err.min(), err.max(), 500).astype(np.float32).astype(np.float64)  # torch.linspace in float32
        c = counts(b, a, cand)
        f1s = macro_f1(*c)
        best = int(np.argmax(f1s))
        rec = {"tag": os.path.basename(os.path.dirname(path)) + "/" + os.path.basename(path)[:-len("_scores.npz")],
               "n": int(len(err)), "n_attack": int(len(a)),
               "pr_auc": float(average_precision_score(lab, err)) if 0 < len(a) < len(err) else None}
        for name, t in (("published", thr_pub), ("label_free", thr_free), ("oracle", float(cand[best]))):
            tp, fp, fn, tn = counts(b, a, np.array([t]))
            rec[name] = {"threshold": t, "f1": float(macro_f1(tp, fp, fn, tn)[0]), "mcc": float(mcc(tp, fp, fn, tn)[0]),
                         "flagged": float((tp[0] + fp[0]) / len(err)), "recall": float(tp[0] / max(len(a), 1)),
                         "fpr": float(fp[0] / max(len(b), 1))}
        rec["published"]["benign_quantile"] = float(np.searchsorted(b, thr_pub, side="right") / max(len(b), 1))
        f1_check = abs(rec["published"]["f1"] - float(d["test_f1"])) < 1e-6
        rec["published_f1_matches_dump"] = bool(f1_check)
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
