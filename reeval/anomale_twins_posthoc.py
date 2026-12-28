"""A12 (POST HOC; see reeval_protocol.md): Anomal-E twins net of class mix from the replayed predictions, beside
A11's fallback (raw twin-free difference from the saved grids). Numpy/scipy only; runs on the Mac.

Inputs
  --grids   backup of the original runs: <grids>/anomale_<vm>/runs/anomale/<file>/<tag>_s<seed>_grid.jsonl (+ runs.jsonl)
  --rescore copy of the re-scoring outputs: <rescore>/<file>/<tag>_s<seed>_{replay.jsonl,preds_emb.npz[,twins.jsonl]}
If a run's twins.jsonl is missing, A11's phase 2 (anomale_rescore.analyse, unchanged) is run first on the copy.

Settings (A11/A12), embeddings and benign training, chosen from the SAVED grids:
  best_on_test: each split's best macro F1 per detector;  fixed: own_s<k>'s best, applied to host_s<k> and ctrl_s<k>.
Sensitivity (A12): a run is excluded for a detector if any of that detector's (emb, benign) replayed rows failed the gate.
Usage: .venv/bin/python reeval/anomale_twins_posthoc.py --rescore backup_runs/anomale_rescore [--json out.json]
"""
import argparse
import glob
import json
import os
import re
import sys
from argparse import Namespace
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anomale_rescore as rs                                         # phase 2, unchanged
from anomale_summary import ci, key                                  # same interval and setting key as the paper

SPLITS = ("own", "host", "ctrl")


def raw_grid(grids, f, tag):
    """All lines of the saved grid (error rows included: grid_index counts them), and the run record exists."""
    hits = [g for g in glob.glob(os.path.join(grids, "anomale_*", "runs", "anomale", f, f"{tag}_grid.jsonl"))
            if ".prev" not in g.split(os.sep)[-5]]
    if len(hits) != 1:
        return None
    return [json.loads(l) for l in open(hits[0]) if l.strip().startswith("{")]


def best_idx(rows, det):
    sel = [i for i, r in enumerate(rows) if r.get("detector") == det and r.get("view") == "emb"
           and r.get("train_on") == "benign" and "f1" in r]
    return max(sel, key=lambda i: rows[i]["f1"]) if sel else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grids", default="backup_runs")
    ap.add_argument("--rescore", required=True)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    out_all = {}
    for fdir in sorted(Path(a.rescore).iterdir()):
        if not fdir.is_dir():
            continue
        f = fdir.name
        runs = {}                                                    # tag -> (seed, saved rows, twins by idx, gate)
        for rp in sorted(fdir.glob("*_replay.jsonl")):
            m = re.fullmatch(r"(.+)_s(\d+)_replay\.jsonl", rp.name)
            tag, seed = m.group(1), int(m.group(2))
            saved = raw_grid(a.grids, f, f"{tag}_s{seed}")
            replay = [json.loads(l) for l in open(rp)]
            if saved is None or len(replay) != len(saved):
                print(f"skip {tag}: saved grid missing or replay incomplete ({len(replay)} rows)")
                continue
            tw = fdir / f"{tag}_s{seed}_twins.jsonl"
            if not tw.exists():
                rs.analyse(Namespace(seed=seed), tag, saved, fdir, f)
            twins = {r["grid_index"]: r for r in map(json.loads, open(tw))}
            bad = defaultdict(bool)
            for r in replay:
                if r["view"] == "emb" and r["train_on"] == "benign" and not r["gate"]:
                    bad[r["detector"]] = True
            runs[tag] = (seed, saved, twins, bad)
        dets = sorted({r["detector"] for _, s, _, _ in runs.values() for r in s if "detector" in r})
        res = out_all.setdefault(f, {})
        print(f"\n== {f}: {len(runs)} runs; twin effect = metric(twin-free) - mean(20 class-matched subsets), x100;"
              f" raw = twin-free - all (saved grid, A11 fallback). POST HOC (A12).")
        for rule in ("best_on_test", "fixed"):
            for det in dets:
                for split in SPLITS:
                    acc = {"all": defaultdict(list), "gate_clean": defaultdict(list)}
                    for tag, (seed, saved, twins, bad) in sorted(runs.items()):
                        if not re.fullmatch(rf"{split}_s\d", tag):    # own_s13 apart, as the paper
                            continue
                        if rule == "best_on_test" or split == "own":
                            gi = best_idx(saved, det)
                        else:
                            own = runs.get(f"own_s{seed}")
                            if own is None:
                                continue
                            oi = best_idx(own[1], det)
                            kk = key(own[1][oi]) if oi is not None else None
                            gi = next((i for i, r in enumerate(saved) if "f1" in r and key(r) == kk), None)
                        if gi is None or gi not in twins or "twin_mcc" not in twins[gi]:
                            continue
                        t, s = twins[gi], saved[gi]
                        vals = {"twin_mcc": 100 * t["twin_mcc"], "twin_f1": 100 * t["twin_f1"],
                                "raw_mcc": 100 * (s["mcc_tf"] - s["mcc"]), "raw_f1": 100 * (s["f1_tf"] - s["f1"])}
                        for group in ("all", "gate_clean"):
                            if group == "gate_clean" and bad[det]:
                                continue
                            for k, v in vals.items():
                                acc[group][k].append(v)
                            acc[group]["seeds"].append(seed)
                    res.setdefault(rule, {}).setdefault(det, {})[split] = {g: dict(v) for g, v in acc.items()}
                    parts = []
                    for group in ("all", "gate_clean"):
                        v = acc[group]
                        if not v["twin_mcc"]:
                            parts.append(f"{group}: none")
                            continue
                        mu, hw = ci(v["twin_mcc"]); mf, hf = ci(v["twin_f1"]); mr, hr = ci(v["raw_mcc"])
                        neg = sum(x < 0 for x in v["twin_mcc"])
                        parts.append(f"{group} n={len(v['twin_mcc'])}: MCC {mu:+.2f}±{hw:.2f} ({neg} <0), "
                                     f"F1 {mf:+.2f}±{hf:.2f}, raw MCC {mr:+.2f}±{hr:.2f}")
                    print(f"  {rule:12s} {det:6s} {split:4s} | " + " | ".join(parts))
    if a.json:
        json.dump(out_all, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
