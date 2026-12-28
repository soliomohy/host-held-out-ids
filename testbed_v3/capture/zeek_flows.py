"""Second flow exporter for testbed v3: Zeek conn.log (JSON) -> the same columns as capture/flows.py (nfstream).

  IPV4_SRC_ADDR L4_SRC_PORT IPV4_DST_ADDR L4_DST_PORT PROTOCOL L7_PROTO IN_BYTES OUT_BYTES IN_PKTS OUT_PKTS TCP_FLAGS
  FLOW_DURATION_MILLISECONDS FIRST_SEEN_MS APP_NAME
Mapping (documented approximations, BUILD_PLAN.md):
  IN_BYTES / OUT_BYTES  = orig_ip_bytes / resp_ip_bytes (IP-level bytes, as NetFlow counts them)
  IN_PKTS / OUT_PKTS    = orig_pkts / resp_pkts
  PROTOCOL              = 6 tcp, 17 udp, 1 icmp
  L7_PROTO              = stable pseudo-id of Zeek's `service` (crc32 % 1024, as flows.py does for nDPI names);
                          not comparable to nfstream's or nProbe's ids
  TCP_FLAGS             = OR over Zeek's `history` letters, either direction: S/s SYN 2, H/h SYN+ACK 18, A/a ACK 16,
                          D/d data -> PSH 8, F/f FIN 1, R/r RST 4 (Zeek does not log the exact flag bytes)
                          TCP flows only; 0 for UDP/ICMP, as nfstream and the NF datasets (fixed 2026-12-02: before,
                          UDP flows got 8 from their D/d history letters)
  FLOW_DURATION_MILLISECONDS = duration x 1000 (0 when Zeek gives none); FIRST_SEEN_MS = ts x 1000
Usage: zeek_flows.py <conn.log> <out.csv>
"""
import csv
import json
import sys
import zlib

COLS = ["IPV4_SRC_ADDR", "L4_SRC_PORT", "IPV4_DST_ADDR", "L4_DST_PORT", "PROTOCOL", "L7_PROTO", "IN_BYTES", "OUT_BYTES",
        "IN_PKTS", "OUT_PKTS", "TCP_FLAGS", "FLOW_DURATION_MILLISECONDS", "FIRST_SEEN_MS", "APP_NAME"]
PROTO = {"tcp": 6, "udp": 17, "icmp": 1}
FLAG = {"s": 2, "h": 18, "a": 16, "d": 8, "f": 1, "r": 4}


def flags(history):
    v = 0
    for ch in history or "":
        v |= FLAG.get(ch.lower(), 0)
    return v


def main():
    src, out = sys.argv[1], sys.argv[2]
    n = skipped = 0
    with open(src) as fh, open(out, "w", newline="") as fo:
        w = csv.writer(fo)
        w.writerow(COLS)
        for line in fh:
            if not line.startswith("{"):
                continue
            r = json.loads(line)
            if ":" in r.get("id.orig_h", ""):            # IPv6 (none expected in the lab): not a NetFlow-v4 row
                skipped += 1
                continue
            svc = r.get("service") or "-"
            w.writerow([r["id.orig_h"], r["id.orig_p"], r["id.resp_h"], r["id.resp_p"], PROTO.get(r.get("proto"), 0),
                        zlib.crc32(svc.encode()) % 1024, r.get("orig_ip_bytes", 0), r.get("resp_ip_bytes", 0),
                        r.get("orig_pkts", 0), r.get("resp_pkts", 0),
                        flags(r.get("history")) if r.get("proto") == "tcp" else 0,   # 2026-12-02: 0 for non-TCP
                        int(round(float(r.get("duration") or 0) * 1000)), int(round(float(r["ts"]) * 1000)), svc])
            n += 1
    print(f"zeek flows written: {n} (skipped non-IPv4: {skipped})")


if __name__ == "__main__":
    main()
