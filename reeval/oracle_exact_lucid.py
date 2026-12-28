"""Exact oracle for LUCID score dumps (2026-12-02): best macro F1 of `p > t` over every distinct cut point of the test
DDoS probabilities, with the test labels (reeval/oracle_exact.py's exact(), unchanged). Fragment level, as published.
Check per run: exact oracle >= macro F1 of the published decision p > 0.5, which must equal the run record's f1_macro.
Usage: .venv/bin/python reeval/oracle_exact_lucid.py [--runs backup_runs/lucid_reeval4/lucid_runs] > results_reeval/lucid_oracle_exact.jsonl
"""
import argparse
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oracle_exact import exact  # noqa: E402
from oracle_exact_egs import mf1  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="backup_runs/lucid_reeval4/lucid_runs")
    a = ap.parse_args()
    bad = 0
    for p in sorted(glob.glob(os.path.join(a.runs, "*_scores.npz"))):
        tag, trace = os.path.basename(p)[:-len("_scores.npz")].rsplit("_", 1)
        d = np.load(p)
        y, s = d["y"].astype(int), d["p"].astype(np.float64)
        rec = json.load(open(os.path.join(a.runs, tag + ".json")))["test"][trace]["all"]
        pub = mf1(y, (s > 0.5).astype(int))
        o = exact(s, y)
        ok = o["f1"] >= pub - 1e-12 and abs(pub - rec["f1_macro"]) < 1e-9 and len(y) == rec["n"]
        bad += not ok
        print(json.dumps({"tag": tag, "trace": trace, "n": int(len(y)), "published_f1_macro": pub,
                          "record_f1_macro": rec["f1_macro"], "oracle": o, "check_ok": bool(ok)}))
    print(f"checks failed: {bad}", file=sys.stderr)


if __name__ == "__main__":
    main()
