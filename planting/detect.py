"""Detection experiments (Paper 2, planted-artifact validation, Part 3.1): do DataBadSmells, leakdepth and idsaudit
report each planted problem?

  run    run the three tools on every planted file and on the clean base (resumable: finished outputs are skipped)
  score  read the outputs into a long signal table and decide, per file and tool, whether the planted problem was
         reported

Decision rule (same for every tool): a problem counts as DETECTED when the tool's output on the planted file contains
the signal that concerns the planted property AND that signal is absent on the clean base (P0). Signals per problem:
  P1 formatting      idsaudit: C2 flags a planted column.  DataBadSmells: a planted column reaches F1 >= 0.95 for some
                     family (our threshold; the tool reports scores only).  leakdepth: no formatting check.
  P2 identifier      idsaudit: C1 flags IPV4_SRC_ADDR (>= 0.95).  DataBadSmells: IPV4_SRC_ADDR F1 >= 0.95 for some
                     family.  leakdepth: a host-pair validity/confinement finding absent on the base.
  P3 row order       idsaudit: C3 not PASS.  The other tools have no order check.
  P4 twins           leakdepth: duplicate-unit overlap share at least 5 points above the base.  idsaudit: exact-
                     duplicate share at least 5 points above the base.  DataBadSmells: no twin check.
  P5 host-confined   leakdepth: a host-pair confined class absent on the base.  idsaudit: C4 host status worse.
  P6 time-confined   leakdepth: capture-confined class absent on the base.  idsaudit: C4 status worse.  P6c (its
                     size-matched control, attacks thinned in every session) is scored the same way and should not
                     be detected.
  P7 capture enc.    leakdepth: capture-encoding finding on a planted column.  idsaudit: C2 flags a planted column.
  P8 binary-only     idsaudit: C1 flags IPV4_SRC_ADDR.  DataBadSmells: IPV4_SRC_ADDR F1 >= 0.95 for some family.
                     leakdepth: host-pair finding absent on the base.
Every new flag (any finding/column/status that is not on the base) is also listed, so that reports that do not fit
the rule are visible; the clean base itself is reported as the tools' false alarms.

Tools and inputs
  idsaudit 0.1.0 (.venv): full file, label Label, Attack and SESSION dropped, group IPV4_SRC_ADDR, time
      FLOW_START_MILLISECONDS, checks C1-C4 (C4 with --seeds, default 3).
  leakdepth 0.1.3 (third_party/venv_ld, planting/ld_one.py): full file, stratified random 70/30 split (seed 0), SESSION
      as capture unit.
  DataBadSmells (third_party/venv_dbs, commit 88f3278a30ff): SingleFeatureEfficacyTest per attack family against
      benign, on an order-preserving uniform sample (default 100,000 rows; the same row positions in every file with
      the base's row count), identifiers kept, SESSION and FLOW_START_MILLISECONDS dropped, read by the tool itself.

Usage (Mac, project root):
  .venv/bin/python planting/detect.py run   --dir data/testbed_v2/planted --out results_planted/detect [--tools ...]
  .venv/bin/python planting/detect.py score --dir data/testbed_v2/planted --out results_planted/detect
"""
import argparse
import glob
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "third_party"
PY_MAIN = ROOT / ".venv/bin/python"
PY_LD = T / "venv_ld/bin/python"
PY_DBS = T / "venv_dbs/bin/python"
DBS = T / "DataBadSmells/src/netstats.py"
THR = 0.95
P1_COLS = ["OUT_BYTES", "OUT_PKTS", "TCP_FLAGS", "FLOW_DURATION_MILLISECONDS", "L7_PROTO"]


def problem_of(stem):
    return "P0s" if stem.startswith("P0s") else stem.split("_", 1)[0]


def manifest(d, stem):
    p = Path(d) / f"{stem}.manifest.json"
    return json.loads(p.read_text()) if p.exists() else {}


def sh(cmd, log, env=None, cwd=None):
    with open(log, "w") as fh:
        r = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT, env=env, cwd=cwd)
    return r.returncode


# --------------------------------------------------------------------------------------------------------------- run
def run_idsaudit(f, out, seeds):
    o = out / "raw" / f.stem / "idsaudit"
    if (o / "report.json").exists():
        return "skip"
    o.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONPATH=str(ROOT / "idsaudit/src"))
    rc = sh([str(PY_MAIN), "-m", "idsaudit.cli", str(f), "--label", "Label", "--drop", "Attack,SESSION",
             "--group-col", "IPV4_SRC_ADDR", "--time-col", "FLOW_START_MILLISECONDS", "--seeds", str(seeds),
             "--skip", "C5", "--fail-on", "never", "--out", str(o)], o / "run.log", env=env)
    return f"rc={rc}"


def run_leakdepth(f, out):
    o = out / "raw" / f.stem / "leakdepth"
    if (o / "report.json").exists():
        return "skip"
    o.mkdir(parents=True, exist_ok=True)
    rc = sh([str(PY_LD), str(ROOT / "planting/ld_one.py"), str(f), str(o / "report.json")], o / "run.log")
    return f"rc={rc}"


def dbs_sample(f, out, rows, base_n):
    """Order-preserving uniform sample; files with the base's row count get the same row positions (paired)."""
    s = out / "samples" / f"{f.stem}.csv"
    if s.exists():
        return s
    s.parent.mkdir(parents=True, exist_ok=True)
    d = pd.read_csv(f, dtype=str, keep_default_na=False)
    n = len(d)
    seed = 0 if n == base_n else 1
    idx = np.sort(np.random.default_rng(seed).choice(n, min(rows, n), replace=False))
    d.iloc[idx].drop(columns=["SESSION", "FLOW_START_MILLISECONDS"]).to_csv(s, index=False)
    return s


def run_dbs(f, out, rows, base_n, families, jobs):
    o = out / "raw" / f.stem / "dbs"
    o.mkdir(parents=True, exist_ok=True)
    s = dbs_sample(f, out, rows, base_n)
    meta = o / "metadata.json"
    meta.write_text(json.dumps({"drop_fields": ["Label"], "unique_fields": ["IPV4_SRC_ADDR", "IPV4_DST_ADDR"],
                                "label_field": "Attack", "benign_label": "Benign", "dst_port": "L4_DST_PORT",
                                "ignore_ports": [53, 111, 0, 179, 520], "control": [],
                                "comment": ["identifier columns deliberately kept, as in the Paper 2 comparison"]}))
    fams = families or sorted(set(pd.read_csv(s, usecols=["Attack"]).Attack) - {"Benign"})

    def one(fam):
        if glob.glob(str(o / "res" / fam / "tests" / "SingleFeatureEfficacyTest_*.results")):
            return f"{fam}:skip"
        (o / "res").mkdir(exist_ok=True)
        rc = sh([str(PY_DBS), str(DBS), "--metadata", str(meta), "--results", str(o / "res"), "--csv", str(s),
                 "--test", "SingleFeatureEfficacyTest", "--target", fam], o / f"{fam}.log", cwd=str(o))
        return f"{fam}:rc={rc}"
    with ThreadPoolExecutor(jobs) as ex:
        return " ".join(ex.map(one, fams))


def cmd_run(a):
    # absolute paths: DataBadSmells is started inside its output folder, so relative paths would not resolve
    files = sorted(Path(a.dir).resolve().glob("P*.csv"))
    if a.files:
        files = [f for f in files if f.stem in set(a.files.split(","))]
    base = Path(a.dir).resolve() / "P0_base.csv"
    base_n = sum(1 for _ in open(base)) - 1 if base.exists() else -1
    out = Path(a.out).resolve()
    tools = a.tools.split(",")
    fams = a.families.split(",") if a.families else None
    for f in files:
        msg = []
        if "idsaudit" in tools:
            msg.append("idsaudit " + run_idsaudit(f, out, a.seeds))
        if "leakdepth" in tools:
            msg.append("leakdepth " + run_leakdepth(f, out))
        if "dbs" in tools:
            msg.append("dbs " + run_dbs(f, out, a.dbs_rows, base_n, fams, a.jobs))
        print(f"{f.stem:18s} " + " | ".join(msg), flush=True)


# ------------------------------------------------------------------------------------------------------------- score
def read_idsaudit(p):
    r = json.loads(p.read_text())
    out = {"status": {c["id"]: c["status"] for c in r["results"]}, "c1": {}, "c2": set(), "measures": {}}
    for c in r["results"]:
        for e in c.get("evidence", []):
            if c["id"] == "C1" and "column" in e and (e.get("best") or 0) >= THR:
                out["c1"][e["column"]] = e["best"]
            elif c["id"] == "C2" and "column" in e:
                out["c2"].add(e["column"])
            elif "measure" in e:
                out["measures"][f"{c['id']}: {e['measure']}"] = e["value"]
    return out


def read_leakdepth(p):
    r = json.loads(p.read_text())
    res = r["results"]
    return {"overlap": {x["unit"]: x["overlap_share"] for x in res.get("split_overlap", [])},
            "confined": {x["unit"]: set(x.get("confined_classes") or []) for x in res.get("unit_validity", [])},
            "valid": {x["unit"]: x.get("valid") for x in res.get("unit_validity", [])},
            "capture_enc": {x.get("column") for x in res.get("capture_encoding", []) if x.get("column")},
            "findings": {(f["id"], f.get("unit") or (f.get("evidence") or {}).get("class") or "") for f in r["findings"]
                         if f["severity"] in ("WARN", "ERROR")}}


def read_dbs(d):
    """{family: {column: F1}} from the newest results file of each family."""
    out = {}
    for fam_dir in sorted((d / "res").glob("*")) if (d / "res").exists() else []:
        fs = sorted(glob.glob(str(fam_dir / "tests" / "SingleFeatureEfficacyTest_*.results")), key=os.path.getmtime)
        if fs:
            out[fam_dir.name] = json.loads(Path(fs[-1]).read_text())["SingleFeatureEfficacyTest"]["F1Scores"]
    return out


def dbs_strong(f1, cols=None):
    return {c for fam in f1.values() for c, v in fam.items() if v >= THR and (cols is None or c in cols)}


def worse(a, b):
    rank = {"PASS": 0, "INFO": 0, "SKIP": 0, "WARN": 1, "FAIL": 2}
    return rank.get(a, 0) > rank.get(b, 0)


def decide(problem, params, I, I0, L, L0, D, D0):
    """Returns {tool: (detected True/False/None, evidence str)}; None = the tool has no check for this problem."""
    pc = set(params.get("columns", P1_COLS if problem == "P1" else []))
    res = {}
    host_new = lambda: {k for k in L["findings"] if "hostpair" in k[0]} - L0["findings"]
    if I is not None:
        new_c1 = set(I["c1"]) - set(I0["c1"])
        new_c2 = I["c2"] - I0["c2"]
        if problem == "P1":
            res["idsaudit"] = (bool(new_c2 & pc), f"C2 new columns: {sorted(new_c2)}")
        elif problem in ("P2", "P8"):
            res["idsaudit"] = ("IPV4_SRC_ADDR" in new_c1,
                               f"C1 new columns: {sorted(new_c1)}; src best={I['c1'].get('IPV4_SRC_ADDR')}")
        elif problem == "P3":
            res["idsaudit"] = (I["status"].get("C3") != "PASS" and I0["status"].get("C3") == "PASS",
                               f"C3 {I['status'].get('C3')}; runs {I['measures'].get('C3: label runs (observed / expected if shuffled)')}")
        elif problem == "P4":
            k = "C3: rows with an exact duplicate (%)"
            v, v0 = float(I["measures"].get(k, 0)), float(I0["measures"].get(k, 0))
            res["idsaudit"] = (v - v0 >= 5, f"exact-duplicate rows {v:.1f}% (base {v0:.1f}%)")
        elif problem in ("P5", "P6", "P6c"):
            if I["status"].get("C4") == "SKIP":   # check refused the file (e.g. < 5% minority on the test side)
                res["idsaudit"] = (None, f"not assessable (check skipped): C4 SKIP on this file "
                                         f"(base {I0['status'].get('C4')})")
            else:
                res["idsaudit"] = (worse(I["status"].get("C4"), I0["status"].get("C4")),
                                   f"C4 {I['status'].get('C4')} (base {I0['status'].get('C4')})")
        elif problem == "P7":
            res["idsaudit"] = (bool(new_c2 & pc), f"C2 new columns: {sorted(new_c2)}")
    if L is not None:
        if problem == "P4":
            v, v0 = L["overlap"].get("dup", 0), L0["overlap"].get("dup", 0)
            if 1 - v0 < 0.05:   # the pre-specified 5-point margin cannot be reached: report, do not score (2026-11-25)
                res["leakdepth"] = (None, f"not assessable (ceiling): base dup overlap {100 * v0:.1f}% leaves "
                                          f"{100 * (1 - v0):.1f} points; planted {100 * v:.1f}%")
            else:
                res["leakdepth"] = (v - v0 >= 0.05, f"dup overlap {100 * v:.1f}% (base {100 * v0:.1f}%)")
        elif problem == "P7":
            res["leakdepth"] = (bool(L["capture_enc"] & pc), f"capture-encoding columns: {sorted(L['capture_enc'])}")
        elif problem in ("P6", "P6c"):
            # per class, as the rule above states (2026-12-01: the code compared whole findings, which hides newly
            # confined classes when the base already has a capture-confined finding, as on IoT-23)
            new = L["confined"].get("capture", set()) - L0["confined"].get("capture", set())
            res["leakdepth"] = (bool(new), f"new capture-confined classes: {sorted(new)}")
        elif problem in ("P2", "P5", "P8"):
            nc = L["confined"].get("hostpair", set()) - L0["confined"].get("hostpair", set())
            nh = host_new()
            res["leakdepth"] = (bool(nc or nh), f"new hostpair-confined classes {sorted(nc)}; new hostpair findings "
                                                f"{sorted(x[0] for x in nh)}")
        else:
            res["leakdepth"] = (None, "no check for this problem")
    if D is not None and D:
        if problem == "P1":
            new = dbs_strong(D, pc) - dbs_strong(D0, pc)
            res["dbs"] = (bool(new), f"planted columns newly >= {THR}: {sorted(new)}")
        elif problem in ("P2", "P8"):
            best = max((fam.get("IPV4_SRC_ADDR", 0) for fam in D.values()), default=0)
            best0 = max((fam.get("IPV4_SRC_ADDR", 0) for fam in D0.values()), default=0)
            res["dbs"] = (best >= THR and best0 < THR, f"max per-family F1 of IPV4_SRC_ADDR {best:.3f} (base {best0:.3f})")
        else:
            res["dbs"] = (None, "no check for this problem")
    return res


def cmd_score(a):
    out = Path(a.out)
    raw = out / "raw"
    stems = sorted(p.name for p in raw.glob("P*") if p.is_dir())
    if "P0_base" not in stems:
        raise SystemExit("P0_base outputs missing")

    def load(stem):
        b = raw / stem
        I = read_idsaudit(b / "idsaudit/report.json") if (b / "idsaudit/report.json").exists() else None
        L = read_leakdepth(b / "leakdepth/report.json") if (b / "leakdepth/report.json").exists() else None
        D = read_dbs(b / "dbs") if (b / "dbs").exists() else None
        if D is not None and a.dbs_families:     # 2026-12-01, IoT-23 rule fixed before planting: families >= 100 rows
            keep = set(a.dbs_families.split(","))
            D = {fam: cs for fam, cs in D.items() if fam in keep}
        return I, L, D
    I0, L0, D0 = load("P0_base")
    # captured single-session files (P5) are compared with the single-session reference P0s<k>, if it was run
    p0s = sorted(x for x in stems if x.startswith("P0s"))
    S0 = load(p0s[0]) if p0s else (I0, L0, D0)
    rows, sig = [], []
    for stem in stems:
        I, L, D = load(stem)
        params = manifest(a.dir, stem).get("params", {})
        prob = problem_of(stem)
        # signal table (everything the scorer looked at)
        if I:
            sig += [(stem, "idsaudit", f"status {k}", v) for k, v in I["status"].items()]
            sig += [(stem, "idsaudit", f"C1 {k}", v) for k, v in I["c1"].items()]
            sig += [(stem, "idsaudit", "C2 columns", ";".join(sorted(I["c2"])))]
            sig += [(stem, "idsaudit", k, v) for k, v in I["measures"].items()]
        if L:
            sig += [(stem, "leakdepth", f"overlap {k}", round(v, 5)) for k, v in L["overlap"].items()]
            sig += [(stem, "leakdepth", f"valid {k}", v) for k, v in L["valid"].items()]
            sig += [(stem, "leakdepth", f"confined {k}", ";".join(sorted(v))) for k, v in L["confined"].items()]
            sig += [(stem, "leakdepth", "capture-encoding columns", ";".join(sorted(L["capture_enc"])))]
            sig += [(stem, "leakdepth", "findings", ";".join(sorted(f"{i}:{u}" for i, u in L["findings"])))]
        if D:
            sig += [(stem, "dbs", f"F1 {fam} {c}", round(v, 4)) for fam, cs in D.items() for c, v in cs.items()]
        if stem.startswith("P0s"):
            continue
        if stem == "P0_base":
            fa = {"idsaudit": [k for k, v in (I or {}).get("status", {}).items() if v in ("WARN", "FAIL")],
                  "leakdepth": sorted({i for i, _ in (L or {}).get("findings", set())}),
                  "dbs": sorted(dbs_strong(D or {}))}
            for tool, v in fa.items():
                rows.append({"file": stem, "problem": "P0", "params": "{}", "tool": tool, "detected": None,
                             "evidence": "base flags (false alarms if not genuine signal): " + ", ".join(map(str, v)),
                             "new_flags": ""})
            continue
        bI, bL, bD = S0 if prob == "P5" else (I0, L0, D0)
        dec = decide(prob, params, I, bI, L, bL, D, bD)
        newflags = {
            "idsaudit": "; ".join(f"{k}:{v}" for k, v in (I or {}).get("status", {}).items()
                                  if bI and worse(v, bI["status"].get(k))),
            "leakdepth": "; ".join(sorted(f"{i}:{u}" for i, u in ((L or {}).get("findings", set()) - bL["findings"])))
            if L and bL else "",
            "dbs": ";".join(sorted(dbs_strong(D or {}) - dbs_strong(bD or {}))) if D and bD else ""}
        for tool in ("idsaudit", "leakdepth", "dbs"):
            det, ev = dec.get(tool, (None, "not run"))
            rows.append({"file": stem, "problem": prob, "params": json.dumps(params), "tool": tool, "detected": det,
                         "evidence": ev, "new_flags": newflags[tool]})
    dd = pd.DataFrame(rows)
    dd.to_csv(out / "detect_decisions.csv", index=False)
    pd.DataFrame(sig, columns=["file", "tool", "signal", "value"]).to_csv(out / "detect_signals.csv", index=False)
    mat = dd[dd.problem != "P0"].pivot_table(index="file", columns="tool", values="detected", aggfunc="first")
    mat = mat.map(lambda v: "yes" if v is True else ("no" if v is False else "n/a")) if hasattr(mat, "map") else mat
    mat.to_csv(out / "detect_matrix.csv")
    print(mat.to_string())
    print("\nclean-base flags:")
    print(dd[dd.problem == "P0"][["tool", "evidence"]].to_string(index=False))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--dir", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--tools", default="idsaudit,leakdepth,dbs")
    r.add_argument("--files", default="")
    r.add_argument("--seeds", type=int, default=3, help="idsaudit C4 seeds")
    r.add_argument("--dbs-rows", type=int, default=100_000)
    r.add_argument("--families", default="", help="DataBadSmells targets (default: every family in the sample)")
    r.add_argument("--jobs", type=int, default=4, help="parallel DataBadSmells runs")
    s = sub.add_parser("score")
    s.add_argument("--dbs-families", default=None, help="comma list: DataBadSmells families that count (default all)")
    s.add_argument("--dir", required=True)
    s.add_argument("--out", required=True)
    a = ap.parse_args()
    cmd_run(a) if a.cmd == "run" else cmd_score(a)


if __name__ == "__main__":
    sys.exit(main())
