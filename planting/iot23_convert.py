"""Convert IoT-23 labelled Zeek conn.log files into planting/plant.py's columns (A-lite external base, 2026-12-01).

Input: one or more `<capture>.conn.log.labeled` files (Zeek ASCII, tab-separated; IoT-23 appends its last three columns
`tunnel_parents label detailed-label` separated by spaces, not tabs, so the last tab field is split on whitespace).
Feature mapping = testbed_v3/capture/zeek_flows.py (the v3 second exporter), imported, so both use one definition:
  IN_BYTES/OUT_BYTES = orig_ip_bytes/resp_ip_bytes; IN_PKTS/OUT_PKTS = orig_pkts/resp_pkts; PROTOCOL 6/17/1;
  L7_PROTO = crc32(service) % 1024; TCP_FLAGS = OR over the history letters; FLOW_DURATION_MILLISECONDS = duration x 1000;
  FLOW_START_MILLISECONDS = ts x 1000.
Labels: Label = 0 for IoT-23 label "Benign", else 1. Attack = "Benign" for benign rows, else the detailed label
(e.g. PartOfAHorizontalPortScan, C&C-HeartBeat, DDoS, Okiru); a malicious row whose detailed label is "-" gets "Malicious".
SESSION = 1..n in the order the files are given (one capture = one session). Rows sorted by (SESSION, start).
Integers are written as plain integers (one writer, so no formatting artifact). IPv6 rows are dropped and counted.

Usage: .venv/bin/python planting/iot23_convert.py --out data/iot23/iot23_base.csv data/iot23/raw/<c1> <c2> ...
"""
import argparse
import csv
import json
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "testbed_v3" / "capture"))
from zeek_flows import PROTO, flags  # noqa: E402  (same mapping as the v3 Zeek exporter)

COLS = ["IPV4_SRC_ADDR", "L4_SRC_PORT", "IPV4_DST_ADDR", "L4_DST_PORT", "PROTOCOL", "L7_PROTO", "IN_BYTES", "OUT_BYTES",
        "IN_PKTS", "OUT_PKTS", "TCP_FLAGS", "FLOW_DURATION_MILLISECONDS", "FLOW_START_MILLISECONDS", "SESSION", "Label",
        "Attack"]


def num(v, default=0):
    return default if v in ("-", "", "(empty)") else v


def read(path, session):
    fields, rows, stats = None, [], {"file": Path(path).name, "session": session, "ipv6": 0, "bad": 0}
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("#fields"):
                head = line.split("\t")[1:]
                fields = head[:-1] + head[-1].split()          # last tab field holds 3 space-separated names
                fields = ["detailed-label" if f == "det_label" else f for f in fields]   # 34-1: all tabs, det_label
                continue
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            parts = parts[:-1] + parts[-1].split()
            if len(parts) != len(fields):
                stats["bad"] += 1
                continue
            r = dict(zip(fields, parts))
            if ":" in r["id.orig_h"] or ":" in r["id.resp_h"]:
                stats["ipv6"] += 1
                continue
            mal = r["label"].lower() != "benign"
            det = r["detailed-label"]
            svc = r["service"] if r["service"] != "-" else "-"
            rows.append([r["id.orig_h"], r["id.orig_p"], r["id.resp_h"], r["id.resp_p"], PROTO.get(r["proto"], 0),
                         zlib.crc32(svc.encode()) % 1024, int(num(r["orig_ip_bytes"])), int(num(r["resp_ip_bytes"])),
                         int(num(r["orig_pkts"])), int(num(r["resp_pkts"])), flags(r["history"] if r["history"] != "-" else ""),
                         int(round(float(num(r["duration"])) * 1000)), int(round(float(r["ts"]) * 1000)), session,
                         int(mal), (det if det != "-" else "Malicious") if mal else "Benign"])
    stats["rows"] = len(rows)
    return rows, stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    allrows, log = [], []
    for i, f in enumerate(a.files, 1):
        rows, st = read(f, i)
        allrows += rows
        log.append(st)
        print(json.dumps(st))
    allrows.sort(key=lambda r: (r[13], r[12]))
    with open(a.out, "w", newline="") as fo:
        w = csv.writer(fo)
        w.writerow(COLS)
        w.writerows(allrows)
    Path(a.out).with_suffix(".sessions.json").write_text(json.dumps(log, indent=1))
    print(f"written {len(allrows)} rows -> {a.out}")


if __name__ == "__main__":
    main()
