"""Exact oracle for E-GraphSAGE score dumps (2026-12-02): best macro F1 of `prob > t` over every distinct cut point
of the test attack probabilities, with the test labels (reeval/oracle_exact.py's exact(), unchanged). Edge level, as
published. Why: extra_analyses.py's oracle uses 500 quantiles of the scores and fell below the published decision
(argmax, stored `pred`) in 10 of 42 runs (all NF-ToN-IoT, by at most 0.05 points), so it is not an upper bound.
Check per run: exact oracle >= macro F1 of the stored `pred`.
Usage: .venv/bin/python reeval/oracle_exact_egs.py [--runs backup_runs/gpu_ct300/runs/egraphsage] > results_reeval/egraphsage_oracle_exact.jsonl
"""
import argparse
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oracle_exact import exact  # noqa: E402


def mf1(y, p):
    f = lambda x, a, b: 2 * x / (2 * x + a + b) if 2 * x + a + b > 0 else 0.0
    tp, fp = np.sum((p == 1) & (y == 1)), np.sum((p == 1) & (y == 0))
    fn, tn = np.sum((p == 0) & (y == 1)), np.sum((p == 0) & (y == 0))
    return float((f(tp, fp, fn) + f(tn, fn, fp)) / 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="backup_runs/gpu_ct300/runs/egraphsage")
    a = ap.parse_args()
    for p in sorted(glob.glob(os.path.join(a.runs, "*", "*_scores.npz"))):
        d = np.load(p)
        prob, lab = d["prob"].astype(np.float64).ravel(), d["labels"].astype(int).ravel()
        tag = os.path.basename(os.path.dirname(p)) + "/" + os.path.basename(p)[:-len("_scores.npz")]
        rec = {"tag": tag, "n": int(len(prob)), "oracle_exact": exact(prob, lab),
               "published_f1": mf1(lab, d["pred"].astype(int).ravel())}
        rec["check_ge_published"] = bool(rec["oracle_exact"]["f1"] >= rec["published_f1"] - 1e-12)
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
