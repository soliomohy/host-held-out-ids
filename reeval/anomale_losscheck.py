"""Anomal-E training-loss check (descriptive; changes nothing): did a run's DGI loss rise late, and which state is scored?

Anomal-E scores the BEST state (lowest training loss over the 4000 epochs; notebook cell 23, kept in A3), so a loss
that rises after its minimum does not change what is scored, unless the minimum itself is early or high.
Per run, from its log (a loss line every 50 epochs) and its run record (runs.jsonl, written when the run finishes):
  best logged loss and epoch; last logged loss; highest loss after the best; the run record's best_loss/best_epoch
  (exact, every epoch; missing for runs finished before A8); whether the run has finished.
Flag "late rise" = last logged loss more than twice the best logged loss (a description for the text, not a rule:
no run is excluded or changed by it).
Usage: .venv/bin/python reeval/anomale_losscheck.py [--root backup_runs] [--csv out.csv]
"""
import argparse
import csv
import glob
import json
import os
import re

LINE = re.compile(r"^Epoch (\d+) \| Time\(s\) [\d.]+ \| Loss ([\d.]+)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="backup_runs")
    ap.add_argument("--csv", default=None)
    a = ap.parse_args()
    recs = {}
    for p in glob.glob(os.path.join(a.root, "anomale_*", "runs", "anomale", "*", "runs.jsonl")):
        if ".prev" in p:
            continue
        vm = p.split(os.sep)[-5].replace("anomale_", "")
        for line in open(p):
            if line.strip().startswith("{"):
                r = json.loads(line)
                recs[(vm, r["tag"])] = r
    rows = []
    for p in sorted(glob.glob(os.path.join(a.root, "anomale_*", "runs", "anomale", "*", "*.log"))):
        if ".prev" in p or os.path.basename(p) == "queue.log":
            continue
        vm, tag = p.split(os.sep)[-5].replace("anomale_", ""), os.path.basename(p)[:-4]
        ep = [(int(m.group(1)), float(m.group(2))) for m in map(LINE.match, open(p, errors="replace")) if m]
        if not ep:
            continue
        be, bl = min(ep, key=lambda x: x[1])
        after = [l for e, l in ep if e > be]
        r = recs.get((vm, tag), {})
        rows.append({"vm": vm, "tag": tag, "finished": os.path.exists(p[:-4] + ".done"), "last_epoch": ep[-1][0],
                     "best_logged_loss": bl, "best_logged_epoch": be, "last_loss": ep[-1][1],
                     "max_after_best": max(after) if after else None,
                     "rec_best_loss": r.get("best_loss"), "rec_best_epoch": r.get("best_epoch"),
                     "late_rise": ep[-1][1] > 2 * bl})
    rows.sort(key=lambda x: (x["tag"].split("_")[0], int(x["tag"].split("_s")[1]) if "_s" in x["tag"] else 0))
    hdr = f"{'run':10s} {'vm':10s} {'state':9s} {'best(log)':>9s} {'@ep':>5s} {'last':>7s} {'max>best':>8s} " \
          f"{'best(rec)':>9s} {'@ep':>5s}  late rise"
    print(hdr)
    for x in rows:
        f = lambda v, d=4: "-" if v is None else (f"{v:.{d}f}" if isinstance(v, float) else str(v))
        st = "done" if x["finished"] else f"ep {x['last_epoch']}"
        print(f"{x['tag']:10s} {x['vm']:10s} {st:9s} {x['best_logged_loss']:9.4f} {x['best_logged_epoch']:5d} "
              f"{x['last_loss']:7.4f} {f(x['max_after_best']):>8s} {f(x['rec_best_loss']):>9s} "
              f"{f(x['rec_best_epoch']):>5s}  {'YES' if x['late_rise'] else ''}")
    lr = [x for x in rows if x["late_rise"]]
    print(f"\n{len(rows)} runs; late rise in {len(lr)}: {', '.join(x['tag'] for x in lr) or 'none'}")
    if a.csv:
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
