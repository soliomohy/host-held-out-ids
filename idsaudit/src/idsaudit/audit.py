"""Orchestration: load, run the checks, return a report dict."""
from __future__ import annotations
import time
from . import checks as C
from .io import read_raw, label_vector, feature_columns

CHECKS = {"C1": C.check_identifiers, "C2": C.check_spelling, "C3": C.check_order, "C4": C.check_group, "C5": C.check_protocol}


def run_audit(path, label="Label", group_col=None, sep=",", max_rows=0, benign=None, skip=(), cfg=None, time_col=None, names=None):
    cfg = cfg or C.Config()
    t0 = time.time()
    d = read_raw(path, sep=sep, max_rows=max_rows, seed=cfg.seed, names=names)
    if label not in d.columns:
        raise SystemExit(f"label column '{label}' not found; columns: {list(d.columns)[:20]}")
    y = label_vector(d, label, benign)
    if y.min() == y.max():
        raise SystemExit("label column has a single class")
    fcols = feature_columns(d, set(cfg.drop) | {label})
    ctx = dict(cfg=cfg, d=d, y=y, feature_cols=fcols, group_col=group_col, time_col=time_col)
    ctx["table"] = C.single_column_table(d, y, fcols, cfg)
    notes = []
    nmin = int(min(y.sum(), len(y) - y.sum()))
    if nmin < 500:
        notes.append(f"The minority class has only {nmin} rows" + (" in this sample; use a larger sample (--max-rows 0)." if max_rows else " in the file.") + " Balanced accuracy and MCC are noisy, and single-column flags can occur by chance; read them with that in mind.")
    results = [fn(ctx) for cid, fn in CHECKS.items() if cid not in set(skip)]
    order = {"FAIL": 3, "WARN": 2, "PASS": 1, "SKIP": 0}
    overall = max((r["status"] for r in results), key=lambda s: order[s], default="SKIP")
    return dict(tool="idsaudit", file=(str(path) if isinstance(path, (str, bytes)) or hasattr(path, "__fspath__") else ", ".join(map(str, path))), rows=len(d), columns=len(fcols), label=label, attack_share=round(float(y.mean()), 4),
                group_col=group_col, time_col=time_col, seed=cfg.seed, overall=overall, results=results, notes=notes, seconds=round(time.time() - t0, 1),
                note="Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.")
