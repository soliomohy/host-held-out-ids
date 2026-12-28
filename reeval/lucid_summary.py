"""Summarise LUCID re-evaluation runs (A9, D2) from their per-run records (<tag>.json), as for the other detectors.

Prints, per protocol (own, time, host, ctrl; seeds 0-9) and per test set (CIC2017, CSE2018, combined):
mean, 95% t half-width and [min, max] of attack F1 (the paper's score), accuracy, macro F1, MCC, PR-AUC, TPR, FPR,
plus twin-free F1 / MCC and the twin share. Then:
  - reproduction against Table VI (F1 x100: CIC2017 99.66, CSECIC2018 99.87), 2-point margin on the own mean;
    own_s1 (the code's SEED = 1) shown separately;
  - host - ctrl paired per seed on the CSE2018 test (all and twin-free), with seeds where host is lower;
  - time - own paired per seed and trace;
  - runs recorded as not applicable, with their notes; epochs run and training time.
Smoke records are ignored. Values x100.
Usage: .venv/bin/python reeval/lucid_summary.py [--runs backup_runs/lucid_reeval4/lucid_runs] [--json out.json]
"""
import argparse
import glob
import json
import os
import re

import numpy as np
from scipy import stats

PUBLISHED_F1 = {"CIC2017": 99.66, "CSE2018": 99.87}     # Table VI, LUCID paper (TNSM 2020)
MARGIN = 2.0
METRICS = ["f1", "accuracy", "f1_macro", "mcc", "pr_auc", "tpr", "fpr"]
PROTOS = ["own", "time", "host", "ctrl"]


def ci(v):
    v = np.asarray(v, float)
    if len(v) < 2:
        return float(v.mean()), float("nan")
    return float(v.mean()), float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))


def load(runs):
    recs = {}
    for p in sorted(glob.glob(os.path.join(runs, "*.json"))):
        if os.path.basename(p) == "precheck.json":
            continue
        r = json.load(open(p))
        if r.get("smoke") or not re.fullmatch(r"(own|time|host|ctrl)_s\d+", r.get("tag", "")):
            continue
        recs[r["tag"]] = r
    return recs


def val(r, test, side, m):
    t = r.get("test", {}).get(test)
    if not t or not t.get(side) or m not in t[side]:
        return None
    return 100 * t[side][m]


def paired(R, a_proto, b_proto, test, side, m):
    ks = [k for k in range(10) if all(val(R.get(f"{p}_s{k}", {}), test, side, m) is not None for p in (a_proto, b_proto))]
    d = [val(R[f"{a_proto}_s{k}"], test, side, m) - val(R[f"{b_proto}_s{k}"], test, side, m) for k in ks]
    if not d:
        return None
    mu, hw = ci(d)
    return {"mean": mu, "hw": hw, "a_lower": int(sum(x < 0 for x in d)), "n": len(d), "seeds": ks}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="backup_runs/lucid_reeval4/lucid_runs")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    R = load(a.runs)
    done = {t: r for t, r in R.items() if r.get("status") == "done"}
    na = {t: r for t, r in R.items() if r.get("status") != "done"}
    print(f"{len(done)} runs done, {len(na)} recorded as not applicable (of 40)")
    out = {"n_done": len(done), "n_not_applicable": len(na), "protocols": {}}

    for proto in PROTOS:
        tags = sorted((t for t in done if t.startswith(proto + "_s")), key=lambda t: int(t.split("_s")[1]))
        if not tags:
            continue
        out["protocols"][proto] = {}
        tests = sorted({n for t in tags for n in done[t]["test"]})
        print(f"\n== {proto}: seeds {[int(t.split('_s')[1]) for t in tags]}")
        for test in tests:
            row = {}
            for side in ("all", "twin_free"):
                for m in METRICS:
                    v = [x for x in (val(done[t], test, side, m) for t in tags) if x is not None]
                    if v:
                        mu, hw = ci(v)
                        row[f"{side}.{m}"] = {"mean": mu, "hw": hw, "min": min(v), "max": max(v), "n": len(v)}
            tw = [100 * done[t]["test"][test]["twin_share"] for t in tags if test in done[t]["test"]]
            row["twin_share"] = ci(tw)[0] if tw else None
            nt = [done[t]["test"][test]["all"]["n"] for t in tags if test in done[t]["test"]]
            out["protocols"][proto][test] = row
            f1 = row.get("all.f1")
            print(f"  {test:8s} n_test~{int(np.mean(nt)):>7d} | " + " | ".join(
                f"{m} {row[f'all.{m}']['mean']:.2f}±{row[f'all.{m}']['hw']:.2f}" for m in METRICS if f"all.{m}" in row))
            if f1:
                print(f"  {'':8s} F1 range [{f1['min']:.2f}, {f1['max']:.2f}]; twin share {row['twin_share']:.1f}%; "
                      f"twin-free F1 " + (f"{row['twin_free.f1']['mean']:.2f}" if "twin_free.f1" in row else "-") +
                      " MCC " + (f"{row['twin_free.mcc']['mean']:.2f}" if "twin_free.mcc" in row else "-"))
        ep = [done[t]["epochs_run"] for t in tags]
        sec = [done[t]["train_seconds"] for t in tags]
        print(f"  epochs run {min(ep)}-{max(ep)} (median {int(np.median(ep))}); training {np.median(sec) / 60:.0f} min median")

    print("\n== reproduction (Table VI attack F1, margin 2 points on the own mean)")
    out["reproduction"] = {}
    for test, pub in PUBLISHED_F1.items():
        row = out["protocols"].get("own", {}).get(test, {}).get("all.f1")
        s1 = val(done.get("own_s1", {}), test, "all", "f1")
        if not row:
            print(f"  {test}: no own runs")
            continue
        ok = row["mean"] >= pub - MARGIN
        out["reproduction"][test] = {"published": pub, "own_mean": row["mean"], "own_hw": row["hw"], "own_s1": s1,
                                     "reproduced": bool(ok), "diff": row["mean"] - pub}
        print(f"  {test}: published {pub:.2f}; own {row['mean']:.2f}±{row['hw']:.2f} [{row['min']:.2f}, {row['max']:.2f}]"
              f"; own_s1 {s1 if s1 is None else round(s1, 2)} -> {'yes' if ok else 'no'} ({row['mean'] - pub:+.2f})")

    print("\n== host - ctrl, paired, CSE2018 test")
    out["host_minus_ctrl"] = {}
    for side in ("all", "twin_free"):
        for m in ("f1", "mcc", "pr_auc", "f1_macro"):
            d = paired(done, "host", "ctrl", "CSE2018", side, m)
            if d:
                out["host_minus_ctrl"][f"{side}.{m}"] = d
                print(f"  {side:9s} {m:8s} {d['mean']:+.2f}±{d['hw']:.2f} (host lower {d['a_lower']}/{d['n']})")

    print("\n== time - own, paired, per trace")
    out["time_minus_own"] = {}
    for test in PUBLISHED_F1:
        for m in ("f1", "mcc"):
            d = paired(done, "time", "own", test, "all", m)
            if d:
                out["time_minus_own"][f"{test}.{m}"] = d
                print(f"  {test:8s} {m:4s} {d['mean']:+.2f}±{d['hw']:.2f} (time lower {d['a_lower']}/{d['n']})")

    if na:
        print("\n== not applicable")
        for t in sorted(na):
            print(f"  {t}: {' / '.join(na[t].get('notes', [])) or na[t].get('status')}")
    out["not_applicable"] = {t: na[t].get("notes", []) for t in na}
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
