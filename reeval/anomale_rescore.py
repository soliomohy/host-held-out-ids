"""Amendment A11: re-score one finished Anomal-E run from its saved best-loss encoder, writing per-edge predictions,
then compute twins net of class mix (as reeval/extra_analyses.py does for the other detectors).

No training. Phase 1 (replay) reproduces the run's post-training section of anomale_reeval.py exactly: same load(),
same encoder state, same random state at the start of the grid, same grid order. Every replayed row is compared with
the saved grid row (the gate). Phase 2 (analysis) uses only the saved predictions and a local default_rng.

Usage (on the VM that ran it, in ~/reeval, with the Anomal-E venv):
  python anomale_rescore.py --csv data/NF-CSE-CIC-IDS2018-v2.csv \
      --split splits/anomale/NF-CSE-CIC-IDS2018-v2/own_s0.npz --seed 0 \
      --runs runs/anomale/NF-CSE-CIC-IDS2018-v2 --out runs/anomale_rescore/NF-CSE-CIC-IDS2018-v2
  python anomale_rescore.py --analyse-only ...   (phase 2 again from the saved predictions)
"""
import argparse
import gc
import itertools
import json
import os
import sys
import time
import zlib
from pathlib import Path

import numpy as np

R = 20                      # as extra_analyses.py
KEYS = ("f1", "mcc", "f1_tf", "mcc_tf")


# ------------------------------------------------------------------ metrics from confusion counts
def counts(y, p):
    """tp, fp, fn, tn for binary y, p (int arrays)."""
    tp = int(np.sum((y == 1) & (p == 1))); fp = int(np.sum((y == 0) & (p == 1)))
    fn = int(np.sum((y == 1) & (p == 0))); tn = len(y) - tp - fp - fn
    return tp, fp, fn, tn


def f1_mcc(tp, fp, fn, tn):
    """Macro F1 (zero_division=0) and MCC, the definitions of sklearn's f1_score(average='macro') and
    matthews_corrcoef for two classes (checked against sklearn in test_anomale_rescore.py)."""
    def f1(a, b, c):
        d = 2 * a + b + c
        return 2 * a / d if d else 0.0
    present = [c for c, n in ((1, tp + fn + fp), (0, tn + fp + fn)) if n]   # labels in y or pred
    f = {1: f1(tp, fp, fn), 0: f1(tn, fn, fp)}
    macro = float(np.mean([f[c] for c in present])) if present else 0.0
    den = (tp + fp) * (tp + fn) * (tn + fp) * (tn + fn)
    mcc = (tp * tn - fp * fn) / np.sqrt(float(den)) if den else 0.0
    return macro, float(mcc)


def subsets(y, n_att, n_ben, seed):
    """R index arrays with exactly n_att attack and n_ben benign rows, drawn as extra_analyses.matched draws them."""
    rng = np.random.default_rng(seed)
    ia, ib = np.flatnonzero(y == 1), np.flatnonzero(y == 0)
    if n_att > len(ia) or n_ben > len(ib):
        return None
    return [np.concatenate([rng.choice(ia, n_att, replace=False), rng.choice(ib, n_ben, replace=False)])
            for _ in range(R)]


def twin_effect(y, p, tf, subs):
    """Twin-free metrics, mean over matched subsets, and their difference (metric(T) - mean(matched))."""
    f_t, m_t = f1_mcc(*counts(y[tf], p[tf]))
    fm = [f1_mcc(*counts(y[i], p[i])) for i in subs]
    f_m, m_m = float(np.mean([a for a, _ in fm])), float(np.mean([b for _, b in fm]))
    return {"f1_tf": f_t, "mcc_tf": m_t, "f1_matched": f_m, "mcc_matched": m_m,
            "twin_f1": f_t - f_m, "twin_mcc": m_t - m_m}


def same_row(new, old):
    """Gate: identical setting, identical scores to the saved 6 decimals, or the same error."""
    setting = {k: v for k, v in old.items() if k not in KEYS + ("n", "n_tf", "error")}
    if any(new.get(k) != v for k, v in setting.items()):
        return False
    if "error" in old or "error" in new:
        return old.get("error") == new.get("error")
    return all(new.get(k) == old.get(k) for k in KEYS) and new.get("n") == old.get("n") and new.get("n_tf") == old.get("n_tf")


# ------------------------------------------------------------------ phase 1: replay (needs torch/dgl)
def replay(a, tag, saved_rows, out):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import random
    import torch
    import torch.nn.functional as F
    import anomale_reeval as ar                                     # the runner's own code (A3/A8), not a copy
    import pandas as pd

    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)   # as the runner
    if a.threads:
        torch.set_num_threads(a.threads)
    t0 = time.time()
    train_g, test_g, lab_enc, raw_tr, raw_te, tf_rows = ar.load(a.csv, a.split)
    runs = Path(a.runs)
    post_p = runs / f"{tag}_s{a.seed}_posttrain.pt"
    if post_p.exists():                                             # A8: state right after training (27 runs)
        post = torch.load(post_p, weights_only=False)
        best_state = post["best_state"]
        torch.set_rng_state(post["rng"]["torch"]); np.random.set_state(post["rng"]["numpy"])
        random.setstate(post["rng"]["python"])
        start = "posttrain"
    else:                                                           # 4 runs: state left by load() (A8 check C)
        best_state = torch.load(runs / f"{tag}_s{a.seed}_dgi.pt", weights_only=False)
        start = "after load()"
    dgi_state = torch.load(runs / f"{tag}_s{a.seed}_dgi.pt", weights_only=False)
    same_state = all(torch.equal(best_state[k], dgi_state[k]) for k in dgi_state)
    ndim_in, edim = train_g.ndata['h'].shape[2], train_g.edata['h'].shape[2]
    dgi = ar.DGI(ndim_in, 128, edim, F.relu).to(a.device)
    dgi.load_state_dict(best_state)
    dgi.eval()
    tg = train_g.to(a.device)
    with torch.no_grad():                                           # runner lines 314-317
        training_emb = dgi.encoder(tg, tg.ndata['h'], tg.edata['h'])[1].detach().cpu().numpy()
        sg = test_g.to(a.device)
        testing_emb = dgi.encoder(sg, sg.ndata['h'], sg.edata['h'])[1].detach().cpu().numpy()
    df_train = pd.DataFrame(training_emb); df_train["Label"] = train_g.edata['Label'].numpy()
    df_test = pd.DataFrame(testing_emb); df_test["Label"] = test_g.edata['Label'].numpy()
    te_rows_edges = test_g.edata['row'].numpy()
    views = {
        "emb": (df_train[df_train.Label == 0].drop(columns=["Label"]), df_train.drop(columns=["Label"]),
                df_test.drop(columns=["Label"]), df_test["Label"].to_numpy(), te_rows_edges),
        "raw": (raw_tr[raw_tr.Label == 0].drop(columns=["Label", "Attack"]), raw_tr.drop(columns=["Label", "Attack"]),
                raw_te.drop(columns=["Label", "Attack"]), raw_te["Label"].to_numpy(), raw_te.index.to_numpy()),
    }
    print(f"{tag}: loaded and embedded in {round(time.time() - t0)} s; grid start state: {start}; "
          f"posttrain best_state == dgi.pt: {same_state}", flush=True)

    i, mism, preds = 0, [], {}
    with open(out / f"{tag}_s{a.seed}_replay.jsonl", "w") as gf:
        for det, (pname, pvals, make, is_if) in ar.detector_grids(a.detectors.split(",")).items():
            for view, (Xb, Xa, Xt, yt, rows) in views.items():
                tf_mask = np.isin(rows, tf_rows)
                if view not in preds:
                    preds[view] = {"y": yt.astype(np.int8), "rows": rows, "tf": tf_mask, "bits": [], "idx": []}
                for train_on, Xtr in (("benign", Xb), ("all", Xa)):
                    for k, c in itertools.product(pvals, ar.CONT):
                        r = {"detector": det, "view": view, "train_on": train_on, pname: k, "contamination": c}
                        try:
                            clf = make(k, c)
                            Xf, Xp = (Xtr.to_numpy(), Xt.to_numpy()) if is_if else (Xtr, Xt)
                            clf.fit(Xf)
                            p = clf.predict(Xp)
                            p = np.where(p == 1, 0, 1) if is_if else np.asarray(p)
                            r.update(ar.scores(yt, p, tf_mask), n=int(len(yt)), n_tf=int(tf_mask.sum()))
                            preds[view]["bits"].append(np.packbits(p.astype(bool)))
                            preds[view]["idx"].append(i)
                        except ValueError as e:                     # as the runner
                            r["error"] = str(e)[:200]
                        ok = i < len(saved_rows) and same_row(r, saved_rows[i])
                        r["grid_index"], r["gate"] = i, ok
                        if not ok:
                            mism.append(i)
                        gf.write(json.dumps(r) + "\n"); gf.flush()
                        i += 1
                        gc.collect()
                print(f"{det} {view} done ({round(time.time() - t0)} s, mismatches so far {len(mism)})", flush=True)
    for view, d in preds.items():
        np.savez_compressed(out / f"{tag}_s{a.seed}_preds_{view}.npz", y=d["y"], rows=d["rows"], tf=d["tf"],
                            bits=np.stack(d["bits"]) if d["bits"] else np.zeros((0, 0), np.uint8),
                            idx=np.array(d["idx"], int))
    rec = {"tag": tag, "seed": a.seed, "start_state": start, "posttrain_equals_dgi": same_state,
           "rows_replayed": i, "rows_saved": len(saved_rows), "mismatches": len(mism), "mismatch_index": mism[:50],
           "gate": i == len(saved_rows) and not mism, "t_s": round(time.time() - t0)}
    return rec


# ------------------------------------------------------------------ phase 2: analysis (numpy only)
def analyse(a, tag, saved_rows, out, fname):
    seed = zlib.crc32(f"{fname}/{tag}".encode())                     # as extra_analyses.py
    res = []
    for view in ("emb", "raw"):
        f = out / f"{tag}_s{a.seed}_preds_{view}.npz"
        if not f.exists():
            continue
        d = np.load(f)
        y, tf, bits, idx = d["y"].astype(int), d["tf"].astype(bool), d["bits"], d["idx"]
        if not (0 < tf.sum() < len(tf)):
            continue
        subs = subsets(y, int(y[tf].sum()), int((y[tf] == 0).sum()), seed)
        for b, gi in zip(bits, idx):
            p = np.unpackbits(b)[:len(y)].astype(int)
            setting = {k: v for k, v in saved_rows[gi].items() if k not in KEYS + ("n", "n_tf")}
            f_all, m_all = f1_mcc(*counts(y, p))
            row = {"grid_index": int(gi), **setting, "f1": f_all, "mcc": m_all, "n_tf": int(tf.sum()),
                   "n_attack_tf": int(y[tf].sum())}
            if subs is not None:
                row.update(twin_effect(y, p, tf, subs))
            res.append(row)
    with open(out / f"{tag}_s{a.seed}_twins.jsonl", "w") as fh:
        for r in res:
            fh.write(json.dumps(r) + "\n")
    return len(res)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--runs", required=True, help="the original run directory (dgi.pt, posttrain.pt, grid.jsonl)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--detectors", default="cblof,hbos,pca,if")    # the runner's default, same order
    ap.add_argument("--threads", type=int, default=0)
    ap.add_argument("--analyse-only", action="store_true")
    a = ap.parse_args()
    tag = Path(a.split).stem
    fname = Path(a.runs).name
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    saved_rows = [json.loads(l) for l in open(Path(a.runs) / f"{tag}_s{a.seed}_grid.jsonl")]
    if not a.analyse_only:
        rec = replay(a, tag, saved_rows, out)
        with open(out / "rescore_runs.jsonl", "a") as fh:
            fh.write(json.dumps(rec) + "\n")
        print("GATE", "PASS" if rec["gate"] else "FAIL", json.dumps(rec), flush=True)
        if not rec["gate"]:
            return                                                   # A11: a failed run's predictions are not used
    n = analyse(a, tag, saved_rows, out, fname)
    print(f"ANALYSIS {tag}: {n} settings", flush=True)


if __name__ == "__main__":
    main()
