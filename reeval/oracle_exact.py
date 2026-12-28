"""Exact oracle threshold for GraphIDS score dumps (2026-12-01): the best macro F1 of the rule err > t over EVERY
distinct cut point of the test errors (each distinct value, plus 'flag nothing' and 'flag everything'), with the test
labels. An upper bound by construction: no threshold, including the published one, can score higher.

Why: graphids_threshold.py's "oracle" takes the best of GraphIDS's own 500 candidates, evenly spaced between the
smallest and largest test error. With heavy-tailed errors most candidates flag nothing, so that "oracle" fell below
the published threshold in 18 of 144 runs (by up to 31 points: CSE-v3 time_s4), i.e. it was not the upper bound its
docstring and the paper describe. This script replaces it for the paper; the grid values stay in the jsonl as a record.
Macro F1 with zero_division = 0, as GraphIDS/sklearn; MCC at the same threshold.

Usage: .venv/bin/python reeval/oracle_exact.py [--runs backup_runs/gpu_ct300/runs/graphids] > results_reeval/graphids_oracle_exact.jsonl
"""
import argparse
import glob
import json
import os

import numpy as np


def exact(err, lab):
    b, a = np.sort(err[lab == 0]), np.sort(err[lab == 1])
    u = np.unique(err)
    cuts = np.concatenate([[-np.inf], u])                 # rule err > t: t = -inf flags all; t = max flags none
    tp = len(a) - np.searchsorted(a, cuts, side="right")
    fp = len(b) - np.searchsorted(b, cuts, side="right")
    fn, tn = len(a) - tp, len(b) - fp
    tp, fp, fn, tn = (x.astype(float) for x in (tp, fp, fn, tn))
    f = lambda x, y, z: np.where(2 * x + y + z > 0, 2 * x / np.maximum(2 * x + y + z, 1), 0.0)
    mf1 = (f(tp, fp, fn) + f(tn, fn, fp)) / 2
    i = int(np.argmax(mf1))
    den = np.sqrt((tp[i] + fp[i]) * (tp[i] + fn[i]) * (tn[i] + fp[i]) * (tn[i] + fn[i]))
    return {"threshold": float(cuts[i]), "f1": float(mf1[i]),
            "mcc": float((tp[i] * tn[i] - fp[i] * fn[i]) / den) if den > 0 else 0.0,
            "flagged": float((tp[i] + fp[i]) / len(err)), "recall": float(tp[i] / max(len(a), 1)),
            "fpr": float(fp[i] / max(len(b), 1)), "n_cuts": int(len(cuts))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="backup_runs/gpu_ct300/runs/graphids")
    a = ap.parse_args()
    for p in sorted(glob.glob(os.path.join(a.runs, "*", "*_scores.npz"))):
        d = np.load(p)
        err, lab = d["errors"].astype(np.float64).ravel(), d["labels"].astype(int).ravel()
        tag = os.path.basename(os.path.dirname(p)) + "/" + os.path.basename(p)[:-len("_scores.npz")]
        rec = {"tag": tag, "n": int(len(err)), "oracle_exact": exact(err, lab)}
        pub = float(d["threshold"])                       # check: the exact oracle is >= the published threshold's F1
        pa, pb = np.sum((err > pub) & (lab == 1)), np.sum((err > pub) & (lab == 0))
        fa, fb = np.sum(lab == 1) - pa, np.sum(lab == 0) - pb
        f = lambda x, y, z: 2 * x / (2 * x + y + z) if 2 * x + y + z > 0 else 0.0
        rec["published_f1"] = float((f(pa, pb, fa) + f(fb, fa, pb)) / 2)
        rec["check_ge_published"] = bool(rec["oracle_exact"]["f1"] >= rec["published_f1"] - 1e-12)
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
