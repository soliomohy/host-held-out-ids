"""Amendment A10 verdict: GraphIDS dgl branch (bd87466, unpatched) on NF-CSE-CIC-IDS2018-v3, own split.

Reads the dgl queue's run records (one JSON line per finished run, written by graphids_dgl_queue.sh; the last record
per tag is kept) and prints:
  - own_s24 (the code's default seed) on its own;
  - seeds 0-9: mean, sd, 95% t half-width, [min, max] of test macro F1 and PR-AUC (x100);
  - A10's rule, fixed before any run: reproduced if the mean macro F1 over seeds 0-9 >= 94.47 - 2.13 = 92.34;
  - the main-branch (PyG) own runs of the same seeds beside it, paired per seed number. The two implementations
    draw each seed's sample by different code paths (main through our file split, dgl through its own
    --reload_dataset path); whether they select the same rows was never checked (A10b's own_s0 check would have
    done it, and A10b did not run, 2026-12-03), so the pairing is by seed number only and is not read as a paired
    comparison on identical data.
With fewer than 10 of seeds 0-9 done it prints the partial numbers and says that no verdict is given.
A10b (draft, 2026-12-02; not run: A10 not reproduced, 2026-12-03): if --a10b exists (host/ctrl runs of graphids_dgl_a10b_queue.sh), also prints host - ctrl
paired per seed (macro F1 and PR-AUC as printed by the code; MCC at the code's threshold and the exact-oracle macro F1
from the score dumps, with a check that the dump reproduces the printed macro F1), and the main-branch (PyG)
host - ctrl of the same seeds (same split files) beside it. No twin-free numbers: the dgl test loader shuffles edges
and gives no edge ids, so scores cannot be matched to rows (A10b).
Usage: .venv/bin/python reeval/graphids_dgl_summary.py [--runs backup_runs/gpu_ct300/runs/graphids_dgl/runs.jsonl]
       or, for a pasted line or two: --runs some_file.jsonl
"""
import argparse
import json
import os
import sys

import numpy as np
from scipy import stats

PUB_F1, PUB_SD, PUB_PR = 94.47, 2.13, 88.19
LIMIT = PUB_F1 - max(2.0, PUB_SD)                      # 92.34
C3 = "NF-CSE-CIC-IDS2018-v3"


def describe(v):
    v = np.asarray(v, float)
    if len(v) < 2:
        return f"{v.mean():.2f} (n={len(v)})"
    hw = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))
    return f"{v.mean():.2f} sd {v.std(ddof=1):.2f} +/- {hw:.2f} [{v.min():.2f}, {v.max():.2f}] (n={len(v)})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="backup_runs/gpu_ct300/runs/graphids_dgl/runs.jsonl")
    ap.add_argument("--main", default="results_reeval/graphids_results.jsonl")
    ap.add_argument("--a10b", default="backup_runs/gpu_ct300/runs/graphids_dgl_a10b/runs.jsonl")
    ap.add_argument("--main_oracle", default="results_reeval/graphids_oracle_exact.jsonl")
    a = ap.parse_args()
    R = {}
    for line in open(a.runs):
        if line.strip().startswith("{"):
            r = json.loads(line)
            R[r["tag"]] = r
    commits = {r.get("commit") for r in R.values()}
    print(f"dgl runs: {len(R)} ({', '.join(sorted(R))}); commit(s): {', '.join(sorted(c for c in commits if c))}")
    if "own_s24" in R:
        r = R["own_s24"]
        print(f"own_s24: macro F1 {100 * r['test_macro_f1']:.2f}  PR-AUC {100 * r['test_pr_auc']:.2f}  "
              f"({r.get('seconds', 0) / 3600:.2f} h, peak GPU {r.get('peak_gpu_mb')} MB)")
    seeds = [s for s in range(10) if f"own_s{s}" in R]
    if not seeds:
        print("no run of seeds 0-9 yet: no verdict")
        return
    f1 = [100 * R[f"own_s{s}"]["test_macro_f1"] for s in seeds]
    pr = [100 * R[f"own_s{s}"]["test_pr_auc"] for s in seeds]
    print(f"seeds {seeds}")
    print(f"  macro F1: {describe(f1)}   published {PUB_F1} +/- {PUB_SD}")
    print(f"  PR-AUC:   {describe(pr)}   published {PUB_PR}")
    print(f"  hours per run: {describe([R[f'own_s{s}'].get('seconds', 0) / 3600 for s in seeds])}")
    M = {}
    for line in open(a.main):
        if line.strip().startswith("{"):
            r = json.loads(line)
            M[r["tag"]] = r
    pm = [s for s in seeds if f"{C3}/own_s{s}" in M]
    if pm:
        d = [100 * (R[f"own_s{s}"]["test_macro_f1"] - M[f"{C3}/own_s{s}"]["all"]["f1"]) for s in pm]
        print(f"  dgl - main (PyG), same seed numbers, macro F1: {describe(d)}; dgl higher in "
              f"{sum(x > 0 for x in d)}/{len(d)}")
        print(f"  main (PyG) own, same seeds: {describe([100 * M[f'{C3}/own_s{s}']['all']['f1'] for s in pm])}")
    if len(seeds) < 10:
        print(f"\nA10 verdict: not given ({len(seeds)} of 10 seeds done). Rule: mean macro F1 >= {LIMIT:.2f}.")
        if os.path.exists(a.a10b):
            a10b(a.a10b, M, a.main_oracle)
        return
    m = float(np.mean(f1))
    ok = m >= LIMIT
    print(f"\nA10 verdict: mean macro F1 {m:.2f} {'>=' if ok else '<'} {LIMIT:.2f} -> "
          f"{'REPRODUCED: next, A10b (port the file-split patch to dgl, check it), then host + ctrl s0-9 on CSE-v3'
             if ok else 'NOT REPRODUCED: no further dgl runs; report beside the main-branch result'}")

    if os.path.exists(a.a10b):
        a10b(a.a10b, M, a.main_oracle)


def a10b(path, M, main_oracle):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from oracle_exact import exact
    R = {}
    for line in open(path):
        if line.strip().startswith("{"):
            r = json.loads(line)
            R[r["tag"]] = r
    d = os.path.dirname(path)
    X = {}
    for t in R:
        z = np.load(os.path.join(d, f"{t}_scores.npz"))
        e, y, th = z["errors"].astype(np.float64).ravel(), z["labels"].astype(int).ravel(), float(z["threshold"])
        p = (e > th).astype(int)
        tp, fp, fn, tn = (float(np.sum((p == i) & (y == j))) for i, j in ((1, 1), (1, 0), (0, 1), (0, 0)))
        f = lambda x, u, v: 2 * x / (2 * x + u + v) if 2 * x + u + v else 0.0
        mf1 = (f(tp, fp, fn) + f(tn, fn, fp)) / 2
        den = np.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
        X[t] = {"f1_dump": mf1, "mcc": (tp * tn - fp * fn) / den if den else 0.0, "oracle": exact(e, y)["f1"],
                "check": abs(mf1 - R[t]["test_macro_f1"]) <= 5e-5}
    print(f"\nA10b: {len(R)} of 20 host/ctrl runs; dump reproduces the printed macro F1 in "
          f"{sum(x['check'] for x in X.values())}/{len(X)}")
    seeds = [s for s in range(10) if f"host_s{s}" in R and f"ctrl_s{s}" in R]
    if not seeds:
        return
    MO = {}
    if os.path.exists(main_oracle):
        for line in open(main_oracle):
            if line.strip().startswith("{"):
                r = json.loads(line)
                MO[r["tag"]] = r
    print(f"host - ctrl, paired, seeds {seeds} (x100; mean, sd, 95% half-width, range; host lower in k/n):")
    for k, get in (("macro F1", lambda t: R[t]["test_macro_f1"]), ("PR-AUC", lambda t: R[t]["test_pr_auc"]),
                   ("MCC", lambda t: X[t]["mcc"]), ("macro F1, exact oracle", lambda t: X[t]["oracle"])):
        dd = [100 * (get(f"host_s{s}") - get(f"ctrl_s{s}")) for s in seeds]
        print(f"  dgl  {k:24s} {describe(dd)}; host lower {sum(x < 0 for x in dd)}/{len(dd)}")
    mk = {"macro F1": "f1", "PR-AUC": "pr_auc", "MCC": "mcc"}
    for k, key in mk.items():
        ms = [s for s in seeds if f"{C3}/host_s{s}" in M and f"{C3}/ctrl_s{s}" in M]
        if ms:
            dd = [100 * (M[f"{C3}/host_s{s}"]["all"][key] - M[f"{C3}/ctrl_s{s}"]["all"][key]) for s in ms]
            print(f"  main {k:24s} {describe(dd)}; host lower {sum(x < 0 for x in dd)}/{len(dd)}")
    ms = [s for s in seeds if f"{C3}/host_s{s}" in MO and f"{C3}/ctrl_s{s}" in MO]
    if ms:
        dd = [100 * (MO[f"{C3}/host_s{s}"]["oracle_exact"]["f1"] - MO[f"{C3}/ctrl_s{s}"]["oracle_exact"]["f1"]) for s in ms]
        print(f"  main {'macro F1, exact oracle':24s} {describe(dd)}; host lower {sum(x < 0 for x in dd)}/{len(dd)}")


if __name__ == "__main__":
    main()
