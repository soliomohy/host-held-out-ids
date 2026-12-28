"""Command line: idsaudit data.csv --label Label [--group-col IPV4_SRC_ADDR] [--out audit_out]"""
from __future__ import annotations
import argparse, sys
from .audit import run_audit
from .checks import Config
from .io import read_names
from .report import to_markdown, write


def main(argv=None):
    ap = argparse.ArgumentParser(prog="idsaudit", description="Screening audit for intrusion-detection datasets and evaluation protocols.")
    ap.add_argument("csv", nargs="+", help="one or more CSV files (concatenated in the given order)")
    ap.add_argument("--label", default="Label", help="label column (numeric: nonzero = attack; text: anything not benign = attack)")
    ap.add_argument("--benign", default=None, help="benign value for a text label (default: benign/normal/0/false)")
    ap.add_argument("--group-col", default=None, help="host/group column for check C4 (e.g. source address)")
    ap.add_argument("--time-col", default=None, help="timestamp column (epoch number or date string) for the chronological split in C4")
    ap.add_argument("--names", default=None, help="features file giving column names for CSVs without a header row (column 'Name', or one name per line)")
    ap.add_argument("--sep", default=",")
    ap.add_argument("--drop", default="", help="comma-separated columns to ignore")
    ap.add_argument("--max-rows", type=int, default=0, help="uniform row subsample for big files (0 = all)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seeds", type=int, default=3, help="repetitions for C4 and C5")
    ap.add_argument("--skip", default="", help="comma-separated checks to skip, e.g. C4,C5")
    ap.add_argument("--keep-flagged", action="store_true", help="keep flagged/identifier columns as model features in C4 and C5")
    ap.add_argument("--out", default=None, help="directory for report.md and report.json")
    ap.add_argument("--fail-on", default="FAIL", choices=["FAIL", "WARN", "never"], help="exit non-zero at this overall status")
    a = ap.parse_args(argv)
    cfg = Config(seed=a.seed, seeds=a.seeds, keep_flagged=a.keep_flagged, drop={c for c in a.drop.split(",") if c})
    rep = run_audit(a.csv if len(a.csv) > 1 else a.csv[0], a.label, a.group_col, a.sep, a.max_rows, a.benign, {c for c in a.skip.split(",") if c}, cfg, a.time_col, read_names(a.names) if a.names else None)
    print(to_markdown(rep))
    if a.out:
        print(f"written to {write(rep, a.out)}", file=sys.stderr)
    bad = {"FAIL": {"FAIL"}, "WARN": {"FAIL", "WARN"}, "never": set()}[a.fail_on]
    return 1 if rep["overall"] in bad else 0


if __name__ == "__main__":
    sys.exit(main())
