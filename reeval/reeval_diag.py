"""REEVAL diagnostics for GraphIDS (dgl branch), seed-0 check (2026-12-03). READ-ONLY: it records what the supervised
threshold search sees on the validation set, each epoch; it changes nothing in training or in the printed results.
Hooked from utils/trainers.py (epoch_record) and main.py (final_dump), both only when the env var REEVAL_DIAG is set
(its value is the output directory). Needs numpy and scikit-learn only."""
import json
import os

import numpy as np
from sklearn.metrics import f1_score

GRID = 500          # steps of the code's find_threshold(method="supervised")
_best = {"pr": 0.0}


def _np(x):
    """1-D numpy copy (the code's labels can come as (N, 1))."""
    return (x.detach().cpu().numpy() if hasattr(x, "detach") else np.asarray(x)).reshape(-1)


def macro_f1_curve(err, lab, thr):
    """Macro F1 of (err > t) for every t in thr (vectorised; same rule as sklearn f1_score(average='macro', zero_division=0))."""
    order = np.argsort(err, kind="stable")
    e, y = err[order], lab[order].astype(np.int64)
    cum = np.concatenate([[0], np.cumsum(y)])
    n, p = len(e), int(y.sum())
    k = np.searchsorted(e, np.asarray(thr, dtype=err.dtype), side="right")   # k items have err <= t (predicted 0)
    tp = p - cum[k]
    fn = cum[k]
    fp = (n - k) - tp
    tn = k - cum[k]
    with np.errstate(divide="ignore", invalid="ignore"):
        f_pos = np.where(2 * tp + fp + fn > 0, 2 * tp / (2 * tp + fp + fn), 0.0)
        f_neg = np.where(2 * tn + fn + fp > 0, 2 * tn / (2 * tn + fn + fp), 0.0)
    return (f_pos + f_neg) / 2


def _stats(err, lab):
    q = np.quantile(err, [0.5, 0.9, 0.99, 0.999, 0.9999])
    return {
        "n": int(len(err)), "n_pos": int(lab.sum()), "min": float(err.min()), "max": float(err.max()),
        "mean": float(err.mean()), "q50": float(q[0]), "q90": float(q[1]), "q99": float(q[2]),
        "q999": float(q[3]), "q9999": float(q[4]),
        "median_pos": float(np.median(err[lab == 1])) if lab.sum() else None,
        "median_neg": float(np.median(err[lab == 0])) if (lab == 0).sum() else None,
    }


def epoch_record(epoch, val_errors, val_labels, threshold, test_errors, test_labels, test_f1, test_pr_auc, val_pr_auc):
    out = os.environ["REEVAL_DIAG"]
    os.makedirs(out, exist_ok=True)
    ve, vl = _np(val_errors).astype(np.float64), _np(val_labels).astype(np.int64)
    te, tl = _np(test_errors).astype(np.float64), _np(test_labels).astype(np.int64)
    assert len(ve) == len(vl) and len(te) == len(tl), (ve.shape, vl.shape, te.shape, tl.shape)
    lo, hi = float(ve.min()), float(ve.max())
    step = (hi - lo) / (GRID - 1)
    f1_sk = float(f1_score(vl, (ve > threshold).astype(int), average="macro", zero_division=0))
    f1_vec = float(macro_f1_curve(ve, vl, [threshold])[0])
    # a fine grid on the validation errors themselves (quantiles of the errors), for comparison with the code's 500 even steps
    cand = np.unique(np.quantile(ve, np.linspace(0.5, 0.99999, 5000)))
    f1c = macro_f1_curve(ve, vl, cand)
    j = int(np.argmax(f1c))
    t_fine = float(cand[j])
    rec = {
        "epoch": epoch, "val_pr_auc": float(val_pr_auc), "threshold": float(threshold),
        "grid_step": step, "threshold_over_step": (float(threshold) - lo) / step if step > 0 else None,
        "val": _stats(ve, vl), "val_f1_at_threshold": f1_sk, "val_f1_at_threshold_vec": f1_vec,
        "val_frac_pred_pos": float((ve > threshold).mean()),
        "fine_threshold": t_fine, "val_f1_fine": float(f1c[j]),
        "test": _stats(te, tl), "test_f1_code": float(test_f1), "test_pr_auc": float(test_pr_auc),
        "test_f1_at_threshold_vec": float(macro_f1_curve(te, tl, [threshold])[0]),
        "test_frac_pred_pos": float((te > threshold).mean()),
        "test_f1_at_fine_threshold": float(macro_f1_curve(te, tl, [t_fine])[0]),
    }
    with open(os.path.join(out, "val_diag.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    if val_pr_auc >= _best["pr"]:        # same rule as the code's checkpoint saving (>=): this epoch's arrays are the checkpoint's
        _best["pr"] = float(val_pr_auc)
        np.savez_compressed(os.path.join(out, "best_epoch_arrays.npz"), epoch=epoch, threshold=threshold,
                            val_errors=ve.astype(np.float32), val_labels=vl.astype(np.uint8),
                            test_errors=te.astype(np.float32), test_labels=tl.astype(np.uint8))


def final_dump(test_errors, test_labels, threshold):
    out = os.environ["REEVAL_DIAG"]
    os.makedirs(out, exist_ok=True)
    np.savez_compressed(os.path.join(out, "final_test_scores.npz"), errors=_np(test_errors).astype(np.float32),
                        labels=_np(test_labels).astype(np.uint8), threshold=float(threshold))
