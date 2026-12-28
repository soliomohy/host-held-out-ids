"""Summarise E-GraphSAGE re-evaluation runs from their run records (runs.jsonl), as done for GraphIDS/FlowTransformer.

Reads every runs.jsonl under a runs folder (default: the Mac backup of the GPU container), keeps the LAST record per (file, tag)
(a rerun replaces an earlier record), and prints:
  1. per protocol (own s0-9, host, ctrl; own_s123 = the notebook's seed): mean, 95% t half-width, [min, max] of
     accuracy, macro F1, MCC, PR-AUC, on all test edges and on twin-free edges;
  2. paired host - ctrl per seed (mean, 95% half-width, seeds with host lower), all and twin-free;
  3. reproduction line against the published accuracy (Table II of the paper: NF-ToN-IoT 99.69, NF-BoT-IoT 93.57).
Scores are edge-level, as published (each flow two directed edges). Values x100.
Usage: .venv/bin/python reeval/egraphsage_summary.py [--runs backup_runs/gpu_ct300/runs/egraphsage] [--json out.json]
"""
import argparse
import glob
import json
import os
import re

import numpy as np
from scipy import stats

PUBLISHED_ACC = {"NF-ToN-IoT": 99.69, "NF-BoT-IoT": 93.57}
METRICS = ["accuracy", "f1_macro", "mcc", "pr_auc"]


def ci(v):
    v = np.asarray(v, float)
    if len(v) < 2:
        return float(v.mean()), float("nan")
    return float(v.mean()), float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))


def load(runs):
    recs = {}
    for p in sorted(glob.glob(os.path.join(runs, "*", "runs.jsonl"))):
        for line in open(p):
            line = line.strip()
            if line.startswith("{"):
                r = json.loads(line)
                recs[(r["file"], r["tag"])] = r
    return recs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="backup_runs/gpu_ct300/runs/egraphsage")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    recs = load(a.runs)
    out = {}
    for f in sorted({k[0] for k in recs}):
        R = {t: r for (ff, t), r in recs.items() if ff == f}
        print(f"\n== {f}: {len(R)} records")
        out[f] = {"n_records": len(R)}
        for proto in ["own_s123", "own", "host", "ctrl"]:
            tags = [t for t in R if (t == proto if proto == "own_s123" else re.fullmatch(rf"{proto}_s\d", t))]
            if not tags:
                continue
            row = {"n": len(tags)}
            for side in ["all", "twin_free"]:
                for m in METRICS:
                    v = [100 * R[t][side][m] for t in tags if m in R[t].get(side, {})]
                    if v:
                        mu, hw = ci(v)
                        row[f"{side}.{m}"] = {"mean": mu, "hw": hw, "min": min(v), "max": max(v)}
            n_att = np.mean([R[t]["all"]["n_attack"] / R[t]["all"]["n"] for t in tags])
            out[f][proto] = row
            print(f"{proto:9s} n={len(tags):2d} attack share {100 * n_att:5.2f}% | " + " | ".join(
                f"{m} {row[f'all.{m}']['mean']:.2f}±{row[f'all.{m}']['hw']:.2f}" for m in METRICS if f"all.{m}" in row)
                + " || twin-free MCC " + (f"{row['twin_free.mcc']['mean']:.2f}" if "twin_free.mcc" in row else "-"))
        ks = [k for k in range(10) if f"host_s{k}" in R and f"ctrl_s{k}" in R]
        if ks:
            pair = {}
            for side in ["all", "twin_free"]:
                for m in METRICS:
                    d = [100 * (R[f"host_s{k}"][side][m] - R[f"ctrl_s{k}"][side][m]) for k in ks]
                    mu, hw = ci(d)
                    pair[f"{side}.{m}"] = {"mean": mu, "hw": hw, "host_lower": int(sum(x < 0 for x in d)), "n": len(d)}
            out[f]["host_minus_ctrl"] = pair
            print(f"host - ctrl, paired over seeds {ks}:")
            for side in ["all", "twin_free"]:
                print(f"  {side:9s} " + " | ".join(f"{m} {pair[f'{side}.{m}']['mean']:+.2f}±{pair[f'{side}.{m}']['hw']:.2f}"
                                               f" ({pair[f'{side}.{m}']['host_lower']}/{len(ks)})" for m in METRICS))
        if f in PUBLISHED_ACC:
            ref = R.get("own_s123")
            own = out[f].get("own", {}).get("all.accuracy")
            msg = f"reproduction: published accuracy {PUBLISHED_ACC[f]:.2f}"
            if ref:
                msg += f"; ours own_s123 {100 * ref['all']['accuracy']:.2f}"
            if own:
                msg += f"; own s0-9 mean {own['mean']:.2f} [{own['min']:.2f}, {own['max']:.2f}]"
            print(msg)
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
