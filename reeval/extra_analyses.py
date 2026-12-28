"""Extra analyses on saved score dumps (no retraining), answering three review points (2026-11-30):

  1. twins net of class mix: the twin-free test rows (T) are compared with R random subsets of ALL test rows that have
     exactly T's number of attack and benign rows. twin_effect = metric(T) - mean(metric(matched random)). This removes
     the size and class-mix differences between T and the full test side, which affect macro F1 and MCC.
  2. host vs control at equal test size: for host_s<k>, R random subsets of its test rows with exactly ctrl_s<k>'s
     numbers of attack and benign rows; metric(host, ctrl-sized) is compared with metric(ctrl).
  3. threshold decomposition for probability-scored detectors (FlowTransformer): published threshold 0.5 vs the best
     macro-F1 threshold over 500 quantiles of the scores, chosen with test labels (an upper bound, as for GraphIDS).
Decisions use each detector's own rule: GraphIDS error > its saved threshold; FlowTransformer prob > 0.5 (NaN ->
benign, as in its code). PR-AUC uses the raw score (NaN ranked lowest).

Usage (run where the dumps are; prints one JSON line per run):
  GraphIDS (the GPU container):        python extra_analyses.py --kind graphids --runs /opt/reeval/runs/graphids \
                                --splits /opt/reeval/splits/graphids
  FlowTransformer (reeval-4): python extra_analyses.py --kind ft --runs ~/reeval/runs/flowtransformer \
                                --splits ~/reeval/splits/flowtransformer
  E-GraphSAGE (the GPU container, added 2026-12-01): python extra_analyses.py --kind egs --runs /opt/reeval/runs/egraphsage \
                                --splits /opt/reeval/splits/egraphsage
E-GraphSAGE dumps are edge-level (each flow two directed edges, rows repeated): metrics are edge-level, as published;
its decision is the notebook's argmax (stored `pred`), its score the attack probability (`prob`).
"""
import argparse
import glob
import json
import os
import re
import sys
import zlib

import numpy as np
from sklearn.metrics import average_precision_score, f1_score, matthews_corrcoef

R = 20


def metrics(y, score, pred):
    out = {"n": int(len(y)), "n_attack": int(y.sum()),
           "f1_macro": float(f1_score(y, pred, average="macro", zero_division=0)),
           "f1_attack": float(f1_score(y, pred, zero_division=0)),
           "mcc": float(matthews_corrcoef(y, pred))}
    if 0 < y.sum() < len(y):
        out["pr_auc"] = float(average_precision_score(y, np.where(np.isnan(score), -1.0, score)))
    return out


def mean_of(dicts):
    keys = [k for k in dicts[0] if k not in ("n", "n_attack")]
    return {k: float(np.mean([d[k] for d in dicts if k in d])) for k in keys}


def matched(y, score, pred, n_att, n_ben, seed):
    """R random subsets with exactly n_att attack and n_ben benign rows; mean metrics."""
    rng = np.random.default_rng(seed)
    ia, ib = np.flatnonzero(y == 1), np.flatnonzero(y == 0)
    if n_att > len(ia) or n_ben > len(ib):
        return None
    res = []
    for _ in range(R):
        idx = np.concatenate([rng.choice(ia, n_att, replace=False), rng.choice(ib, n_ben, replace=False)])
        res.append(metrics(y[idx], score[idx], pred[idx]))
    return mean_of(res)


def load(kind, path):
    d = np.load(path)
    rows, y = d["rows"], d["labels"].astype(int).ravel()
    if kind == "graphids":
        score = d["errors"].astype(float).ravel()
        thr = float(d["threshold"])
        pred = (score > thr).astype(int)
    elif kind == "egs":
        score = d["prob"].astype(float).ravel()
        thr = float("nan")                            # argmax decision, stored by the runner
        pred = d["pred"].astype(int).ravel()
    else:
        score = d["prob"].astype(float).ravel()
        thr = 0.5
        pred = (score > thr).astype(int)              # NaN > 0.5 is False: benign, as in the code
    return rows, y, score, pred, thr


def split_path(kind, splits, fname, tag):
    if kind == "graphids":
        return os.path.join(splits, fname, f"{tag}.npz")
    return os.path.join(splits, fname, f"{tag.rsplit('_s', 1)[0]}.npz")   # ft: own_last_s0_s3 -> own_last_s0


def macro_f1_counts(y, s, qs):
    """Macro F1 (zero_division=0) of the rule s > t for every t in qs, from confusion counts (vectorised; 2026-11-30:
    replaces 500 sklearn calls per run, same definition, checked against sklearn by oracle_check)."""
    sa, sb = np.sort(s[y == 1]), np.sort(s[y == 0])
    tp = len(sa) - np.searchsorted(sa, qs, side="right")          # attack rows with s > t
    fp = len(sb) - np.searchsorted(sb, qs, side="right")          # benign rows with s > t
    fn, tn = len(sa) - tp, len(sb) - fp

    def f1(a, b, c):                                               # 2tp / (2tp + fp + fn), 0 when undefined
        d = 2 * a + b + c
        return np.where(d > 0, 2 * a / np.maximum(d, 1), 0.0)
    return (f1(tp, fp, fn) + f1(tn, fn, fp)) / 2


def oracle(y, score):
    s = np.where(np.isnan(score), -np.inf, score)
    qs = np.unique(np.quantile(s[np.isfinite(s)], np.linspace(0, 1, 500)))
    f = macro_f1_counts(y, s, qs)
    i = int(np.argmax(f))                                          # first maximum, as the old loop's strict >
    bt = float(qs[i])
    p = (s > bt).astype(int)
    best = f1_score(y, p, average="macro", zero_division=0)        # reported value recomputed with sklearn
    return {"threshold": bt, "f1_macro": float(best), "f1_attack": float(f1_score(y, p, zero_division=0)),
            "mcc": float(matthews_corrcoef(y, p)), "flagged": float(p.mean())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", choices=["graphids", "ft", "egs"], required=True)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--splits", required=True)
    a = ap.parse_args()
    runs, splits = os.path.expanduser(a.runs), os.path.expanduser(a.splits)
    files = sorted(glob.glob(os.path.join(runs, "*", "*_scores.npz")))
    by_tag = {}
    for f in files:
        fname = os.path.basename(os.path.dirname(f))
        tag = os.path.basename(f)[:-len("_scores.npz")]
        by_tag[(fname, tag)] = f
    for (fname, tag), f in sorted(by_tag.items()):
        try:
            rows, y, score, pred, thr = load(a.kind, f)
            z = np.load(split_path(a.kind, splits, fname, tag))
            tf = np.isin(rows, z["test_tf"])
            rec = {"file": fname, "tag": tag, "all": metrics(y, score, pred)}
            seed = zlib.crc32(f"{fname}/{tag}".encode())          # reproducible (hash() is salted per process)
            # 1. twins net of size and class mix
            if 0 < tf.sum() < len(tf):
                rec["twin_free"] = metrics(y[tf], score[tf], pred[tf])
                rec["matched_random_for_tf"] = matched(y, score, pred, int(y[tf].sum()), int((y[tf] == 0).sum()), seed)
            # 2. host at the control's test size and class counts
            m = re.match(r"host_s(\d+)$", tag) if a.kind == "graphids" else re.match(r"host_s(\d+)_s\d+$", tag)
            if m:
                ctag = tag.replace("host_", "ctrl_", 1)
                if (fname, ctag) in by_tag:
                    _, yc, _, _, _ = load(a.kind, by_tag[(fname, ctag)])
                    rec["host_at_ctrl_size"] = matched(y, score, pred, int(yc.sum()), int((yc == 0).sum()), seed + 1)
                    rec["ctrl_counts"] = [int(yc.sum()), int((yc == 0).sum())]
            # 3. threshold decomposition (probability-scored detectors)
            if a.kind in ("ft", "egs"):
                rec["oracle"] = oracle(y, score)
                rec["published_flagged"] = float(pred.mean())
            print(json.dumps(rec), flush=True)
        except Exception as e:                       # report and continue
            print(json.dumps({"file": fname, "tag": tag, "error": str(e)[:200]}), flush=True)
    print(f"done: {len(by_tag)} runs", file=sys.stderr)


if __name__ == "__main__":
    main()
