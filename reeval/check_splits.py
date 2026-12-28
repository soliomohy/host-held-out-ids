"""Check the splits written by prep_splits.py before anything is trained (Paper 2 upgrade, U1).

Reads only splits.jsonl (a few MB), so it runs on the Mac. It needs no .npz file.

Hard checks (FAIL, exit code 1):
  C1  every expected (paper, file, protocol, seed) is present, ok or "not applicable" with a reason; no duplicates
      after keeping the last record per key
  C2  one source file per dataset name (same CSV MD5 everywhere)
  C3  sizes add up: own / host / time / last / random use every sampled row once; ctrl uses no more
  C4  GraphIDS: validation and benign training rows each hold at least one full batch (both loaders drop partial
      batches; the smoke test found that a short validation side gives zero batches)
  C5  host: no test source host occurs in training
  C6  ctrl matches its host split (same seed): same training size and class counts unless capped; the test side
      has the host split's class counts unless capped (then scaled down)
  C7  every test side, and every twin-free test side, holds both classes (else F1/PR-AUC are undefined)
Reported, not failed (WARN or table):
  W1  sampled row counts vs the papers' fractions
  W2  achieved test share vs the paper's share (host splits overshoot by up to one host)
  W3  attack families on the test side that training never saw (host splits; the paper reports these)
  W4  twin share of the test side and size of the twin-free test side, per paper / file / protocol

Usage: python check_splits.py splits.jsonl [--report report.md]
"""
import argparse
import json
import sys
from collections import defaultdict

import numpy as np

SEEDS = list(range(10))
EXPECTED = {  # paper -> file -> protocols (A1 of reeval_protocol.md)
    "graphids": {f: ["own", "host", "ctrl"] + (["time"] if f.endswith("v3") else [])
                 for f in ["NF-UNSW-NB15-v2", "NF-UNSW-NB15-v3", "NF-CSE-CIC-IDS2018-v2", "NF-CSE-CIC-IDS2018-v3"]},
    "anomale": {"NF-CSE-CIC-IDS2018-v2": ["own", "host", "ctrl"]},
    "egraphsage": {"NF-ToN-IoT": ["own", "host", "ctrl"], "NF-BoT-IoT": ["own"]},
    "flowtransformer": {f: ["own_last", "last10", "random10", "host", "ctrl"]
                        for f in ["NF-UNSW-NB15-v2", "NF-CSE-CIC-IDS2018-v2"]},
}
OWN_SEED = {"graphids": 24, "anomale": 13, "egraphsage": 123}
FRAC = {("graphids", "NF-CSE-CIC-IDS2018-v2"): 0.2, ("graphids", "NF-CSE-CIC-IDS2018-v3"): 0.2,
        ("anomale", "NF-CSE-CIC-IDS2018-v2"): 0.1}
TEST_SHARE = {"graphids": 0.1, "anomale": 0.3, "egraphsage": 0.3, "flowtransformer": 0.1}
FT_OWN_SHARE = {"NF-CSE-CIC-IDS2018-v2": 0.01, "NF-UNSW-NB15-v2": 0.025}
BATCH = {"NF-CSE-CIC-IDS2018-v2": 16384, "NF-CSE-CIC-IDS2018-v3": 16384,  # GraphIDS configs at 2feac6a
         "NF-UNSW-NB15-v2": 32768, "NF-UNSW-NB15-v3": 16384}


def expected_seeds(paper, proto):
    if proto in ("own_last", "last10"):
        return [0]
    if proto == "time":
        return SEEDS
    if proto == "own" and paper in OWN_SEED:
        return [OWN_SEED[paper]] + SEEDS
    return SEEDS


def classes(side):
    fam = side.get("families", {})
    ben = fam.get("Benign", fam.get("benign", 0))
    return side.get("n", 0) - ben, ben  # (attack rows, benign rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jsonl")
    ap.add_argument("--report", default=None)
    a = ap.parse_args()
    recs, dup = {}, 0
    for line in open(a.jsonl):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        k = (r["paper"], r["file"], r["protocol"], r["seed"])
        dup += k in recs
        recs[k] = r  # keep the last record per key
    fails, warns, out = [], [], []
    F = lambda code, msg: fails.append(f"{code} {msg}")
    W = lambda code, msg: warns.append(f"{code} {msg}")

    # C1 completeness
    for paper, files in EXPECTED.items():
        for f, protos in files.items():
            for p in protos:
                for s in expected_seeds(paper, p):
                    r = recs.get((paper, f, p, s))
                    if r is None:
                        F("C1", f"missing {paper} {f} {p} s{s}")
                    elif r["status"] != "ok":
                        W("C1", f"{paper} {f} {p} s{s}: {r['status']}")
    extra = [k for k in recs if k[0] in EXPECTED and k[1] not in EXPECTED[k[0]]]
    for k in extra:
        W("C1", f"record for a file outside the plan: {k}")
    if dup:
        W("C1", f"{dup} duplicate records (re-runs); the last one per key is used")

    ok = {k: r for k, r in recs.items() if r["status"] == "ok"}
    # C2 one CSV per dataset name
    md5 = defaultdict(set)
    for (paper, f, p, s), r in recs.items():
        md5[f].add(r["csv_md5"])
    for f, m in md5.items():
        if len(m) > 1:
            F("C2", f"{f}: {len(m)} different source files {sorted(m)}")

    for (paper, f, p, s), r in sorted(ok.items(), key=lambda kv: str(kv[0])):
        tag = f"{paper} {f} {p} s{s}"
        n_tr, n_va, n_te = r["train"]["n"], r["val"]["n"], r["test"]["n"]
        n = r["rows_after_sampling"]
        # C3 sizes
        tot = n_tr + n_va + n_te
        if p == "ctrl":
            if tot > n:
                F("C3", f"{tag}: train+val+test {tot} > sampled rows {n}")
        elif tot != n:
            F("C3", f"{tag}: train+val+test {tot} != sampled rows {n}")
        # W1 sampling fraction
        fr = FRAC.get((paper, f))
        if fr is not None and abs(n / r["rows_in_file"] - fr) > 0.002:
            W("W1", f"{tag}: sampled {n / r['rows_in_file']:.4f} of the file, paper's fraction {fr}")
        if fr is None and n != r["rows_in_file"]:
            F("C3", f"{tag}: {n} sampled rows but the paper uses the whole file ({r['rows_in_file']})")
        # W2 test share
        target = FT_OWN_SHARE[f] if p == "own_last" else TEST_SHARE[paper]
        share = n_te / n
        if p in ("host", "ctrl") and not (target * 0.8 <= share <= target * 1.6):
            W("W2", f"{tag}: test share {share:.3f}, target {target}")
        # C4 GraphIDS batches
        if paper == "graphids":
            b = BATCH[f]
            if n_va < b:
                F("C4", f"{tag}: validation {n_va} rows < batch {b} (zero validation batches)")
            ben_tr = classes(r["train"])[1]
            if ben_tr < b:
                F("C4", f"{tag}: benign training rows {ben_tr} < batch {b}")
        # C5 host disjointness
        if p == "host" and r.get("host_overlap_rows", 0) != 0:
            F("C5", f"{tag}: {r['host_overlap_rows']:.4f} of test rows come from training hosts")
        # C7 both classes on every test side
        for side in ("test", "test_tf"):
            at, be = classes(r[side])
            if at == 0 or be == 0:
                F("C7", f"{tag}: {side} has {at} attack and {be} benign rows")
        # W3 unseen families
        if r.get("test_families_unseen_in_train"):
            W("W3", f"{tag}: test families never seen in training: {r['test_families_unseen_in_train']}")

    # C6 ctrl vs host
    for (paper, f, p, s), r in ok.items():
        if p != "ctrl":
            continue
        h = ok.get((paper, f, "host", s))
        if h is None:
            continue
        tag = f"{paper} {f} s{s}"
        capped = bool(r.get("note", {}).get("capped"))
        # training side before validation was drawn = train + val in both
        h_tr = np.add(classes(h["train"]), classes(h["val"]))
        c_tr = np.add(classes(r["train"]), classes(r["val"]))
        if not capped and not np.array_equal(h_tr, c_tr):
            F("C6", f"{tag}: ctrl training classes {c_tr.tolist()} != host {h_tr.tolist()}")
        h_te, c_te = np.array(classes(h["test"])), np.array(classes(r["test"]))
        if not capped and not np.array_equal(h_te, c_te):
            F("C6", f"{tag}: ctrl test classes {c_te.tolist()} != host {h_te.tolist()}")
        if capped:
            W("C6", f"{tag}: ctrl capped (test {c_te.tolist()} vs host {h_te.tolist()}; "
                    f"train {c_tr.tolist()} vs {h_tr.tolist()})")

    # W4 summary table
    groups = defaultdict(list)
    for (paper, f, p, s), r in ok.items():
        groups[(paper, f, p)].append(r)
    out.append("| paper | file | protocol | splits | test rows (median) | test attack share | twin share of test "
               "(min-max) | twin-free test rows (median) | twin-free attack share | splits with unseen families |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    for (paper, f, p), rs in sorted(groups.items()):
        tw = [x["test_twin_share"] for x in rs]
        out.append(f"| {paper} | {f} | {p} | {len(rs)} | {int(np.median([x['test']['n'] for x in rs])):,} | "
                   f"{np.median([x['test']['attack_share'] for x in rs]):.3f} | {min(tw):.3f}-{max(tw):.3f} | "
                   f"{int(np.median([x['test_tf']['n'] for x in rs])):,} | "
                   f"{np.median([x['test_tf'].get('attack_share', 0) for x in rs]):.3f} | "
                   f"{sum(bool(x.get('test_families_unseen_in_train')) for x in rs)} |")

    lines = [f"# Split check: {a.jsonl}", "", f"{len(recs)} records, {len(ok)} ok.", "",
             f"## Failures ({len(fails)})", *(f"- {x}" for x in fails), "",
             f"## Warnings ({len(warns)})", *(f"- {x}" for x in warns), "", "## Summary", "", *out, ""]
    text = "\n".join(lines)
    print(text)
    if a.report:
        open(a.report, "w").write(text)
    print("RESULT:", "FAIL" if fails else "PASS (see warnings)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
