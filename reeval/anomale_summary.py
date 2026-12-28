"""Summarise Anomal-E re-evaluation grids (amendment A3: report the published procedure AND settings fixed in advance).

Inputs: every `<tag>_s<seed>_grid.jsonl` and `runs.jsonl` under the Mac backup of the four CPU VMs
(backup_runs/anomale_<host>/runs/anomale/<file>/; `.prev` rotations are ignored). One grid row = one detector setting:
detector, view (emb = DGI embeddings, raw = raw edge features), train_on (benign = 0% contamination, all = whole training
side), the detector's own parameter(s), contamination; scores f1 (macro, edge level), mcc, and *_tf on twin-free edges.

Reports (values x100):
  1. Published procedure (setting chosen on the TEST set): per run and detector, the best macro F1 over that detector's
     grid for view=emb, train_on=benign (Table 5's setting) and for view=raw, train_on=benign; also median and worst,
     to show what choosing on test adds.
  2. Reproduction: own runs (own_s13 = the notebook's seed, own_s0-9) against Table 5.
  3. Settings fixed in advance (A3): for seed k, each detector's best setting on own_s<k> (emb, benign), applied
     unchanged to host_s<k> and ctrl_s<k>; and the best-on-test value of each split, for comparison.
  4. Paired host - ctrl per seed under both, on all and on twin-free edges, per detector.
Training-loss collapse (A8 note): best_epoch and best_loss from runs.jsonl are listed; the scored model is the best state.
Usage: .venv/bin/python reeval/anomale_summary.py [--root backup_runs] [--json out.json]
"""
import argparse
import glob
import json
import os
import re
from collections import defaultdict

import numpy as np
from scipy import stats

TABLE5 = {"pca": (94.43, 76.84), "if": (95.39, 81.77), "cblof": (94.44, 87.41), "hbos": (94.51, 86.28)}  # emb, raw
METRIC_KEYS = {"f1", "mcc", "f1_tf", "mcc_tf", "n", "n_tf", "error"}


def ci(v):
    v = np.asarray(v, float)
    if len(v) < 2:
        return float(v.mean()) if len(v) else float("nan"), float("nan")
    return float(v.mean()), float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))


def key(row):
    return tuple(sorted((k, v) for k, v in row.items() if k not in METRIC_KEYS))


def load(root):
    grids, runs = {}, {}
    for d in sorted(glob.glob(os.path.join(root, "anomale_*", "runs", "anomale", "*"))):
        if ".prev" in d.split(os.sep)[-4]:
            continue
        f = os.path.basename(d)
        for g in glob.glob(os.path.join(d, "*_grid.jsonl")):
            tag = re.sub(r"_s\d+_grid\.jsonl$", "", os.path.basename(g))
            rows = [json.loads(l) for l in open(g) if l.strip().startswith("{")]
            grids[(f, tag)] = [r for r in rows if "f1" in r]
        rp = os.path.join(d, "runs.jsonl")
        if os.path.exists(rp):
            for l in open(rp):
                if l.strip().startswith("{"):
                    r = json.loads(l)
                    runs[(f, r["tag"])] = r
    # A grid is written while the detector grid is being scored; only runs with a run record (written when the run
    # finishes) are counted (fix 2026-12-03: a run caught mid-scoring by the backup gave NaN medians).
    partial = sorted(k for k in grids if k not in runs)
    if partial:
        print("not counted (no run record yet, still running when backed up):", ", ".join(f"{f}/{t}" for f, t in partial))
    return {k: v for k, v in grids.items() if k in runs}, runs


def best(rows, det, view, train_on, metric="f1"):
    sel = [r for r in rows if r["detector"] == det and r["view"] == view and r["train_on"] == train_on]
    return max(sel, key=lambda r: r[metric]) if sel else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="backup_runs")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    grids, runs = load(a.root)
    out = {}
    for f in sorted({k[0] for k in grids}):
        G = {t: g for (ff, t), g in grids.items() if ff == f}
        dets = sorted({r["detector"] for g in G.values() for r in g})
        print(f"\n== {f}: {len(G)} grids ({', '.join(sorted(G))})")
        res = out.setdefault(f, {})
        # 1-2. published procedure and reproduction (own runs)
        # mean over own_s0-9 only, as the reproduction table's other rows; the notebook's seed (13) is reported apart
        own = sorted(t for t in G if re.fullmatch(r"own_s\d", t))
        if "own_s13" in G:
            res["own_s13"] = {det: {v: 100 * best(G["own_s13"], det, v, "benign")["f1"] for v in ("emb", "raw")
                                    if best(G["own_s13"], det, v, "benign")} for det in sorted({r["detector"] for r in G["own_s13"]})}
            print("own_s13 (notebook seed, not in the means): " + "; ".join(
                f"{d} emb {x.get('emb', float('nan')):.2f}" for d, x in res["own_s13"].items()))
        print("Published procedure (best on test), own runs; Table 5 in brackets:")
        for det in dets:
            e = [100 * best(G[t], det, "emb", "benign")["f1"] for t in own if best(G[t], det, "emb", "benign")]
            r = [100 * best(G[t], det, "raw", "benign")["f1"] for t in own if best(G[t], det, "raw", "benign")]
            med = [100 * float(np.median([x["f1"] for x in G[t] if x["detector"] == det and x["view"] == "emb"
                                          and x["train_on"] == "benign"])) for t in own]
            res.setdefault("reproduction", {})[det] = {"emb_best": e, "raw_best": r, "emb_median": med}
            pe, pr = TABLE5.get(det, (float("nan"), float("nan")))
            print(f"  {det:6s} emb best {np.mean(e):.2f} [{min(e):.2f}, {max(e):.2f}] (pub {pe}) | median setting "
                  f"{np.mean(med):.2f} | raw best {np.mean(r):.2f} (pub {pr}) | n={len(e)} runs")
        # 3-4. host vs ctrl under both selection rules
        seeds = sorted(int(m.group(1)) for t in G for m in [re.fullmatch(r"host_s(\d+)", t)] if m
                       and f"ctrl_s{m.group(1)}" in G and f"own_s{m.group(1)}" in G)
        print(f"host - ctrl, paired over seeds {seeds} (emb, benign training):")
        for det in dets:
            rows = defaultdict(list)
            for k in seeds:
                ref = best(G[f"own_s{k}"], det, "emb", "benign")
                if ref is None:
                    continue
                kk = key(ref)
                fixed = {s: next((x for x in G[f"{s}_s{k}"] if key(x) == kk), None) for s in ("host", "ctrl")}
                ontest = {s: best(G[f"{s}_s{k}"], det, "emb", "benign") for s in ("host", "ctrl")}
                for rule, pick in (("fixed", fixed), ("best_on_test", ontest)):
                    if pick["host"] is None or pick["ctrl"] is None:
                        rows[f"{rule}.missing"].append(k)
                        continue
                    for m in ("f1", "mcc", "f1_tf", "mcc_tf"):
                        rows[f"{rule}.{m}.host"].append(100 * pick["host"][m])
                        rows[f"{rule}.{m}.ctrl"].append(100 * pick["ctrl"][m])
                        rows[f"{rule}.{m}.diff"].append(100 * (pick["host"][m] - pick["ctrl"][m]))
            res.setdefault("host_minus_ctrl", {})[det] = {k: v for k, v in rows.items()}
            for rule in ("fixed", "best_on_test"):
                if not rows.get(f"{rule}.f1.diff"):
                    print(f"  {det:6s} {rule}: no complete seed" + (f" (missing {rows[rule + '.missing']})"
                                                                     if rows.get(rule + ".missing") else ""))
                    continue
                parts = []
                for m in ("f1", "mcc", "mcc_tf"):
                    mu, hw = ci(rows[f"{rule}.{m}.diff"])
                    low = sum(x < 0 for x in rows[f"{rule}.{m}.diff"])
                    parts.append(f"{m} {mu:+.2f}±{hw:.2f} ({low}/{len(rows[f'{rule}.{m}.diff'])})")
                print(f"  {det:6s} {rule:12s} host F1 {np.mean(rows[f'{rule}.f1.host']):.2f} vs ctrl "
                      f"{np.mean(rows[f'{rule}.f1.ctrl']):.2f} | " + " | ".join(parts))
        # training records
        R = {t: r for (ff, t), r in runs.items() if ff == f}
        print("training: " + "; ".join(f"{t} best_loss {R[t].get('best_loss')} @ {R[t].get('best_epoch')}"
                                       for t in sorted(R)))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
