"""Export NetFlow-style flows from the testbed bridge (run on the host, root).

Produces CSV with the same 12 base NetFlow-v1 columns as the public NF-*
datasets (+ first-seen timestamp used only for labelling, dropped later):
  IPV4_SRC_ADDR L4_SRC_PORT IPV4_DST_ADDR L4_DST_PORT PROTOCOL L7_PROTO
  IN_BYTES OUT_BYTES IN_PKTS OUT_PKTS TCP_FLAGS FLOW_DURATION_MILLISECONDS
"""
import argparse
import csv
import zlib

from nfstream import NFStreamer

def l7_code(name):
    """nfstream (nDPI) gives a protocol NAME, not a numeric id. Use a stable
    pseudo-id; it is NOT comparable to the nProbe ids of the public NF-* sets,
    so drop L7_PROTO in train-on-public / test-on-testbed experiments."""
    return zlib.crc32(str(name).encode()) % 1024


COLS = ["IPV4_SRC_ADDR", "L4_SRC_PORT", "IPV4_DST_ADDR", "L4_DST_PORT", "PROTOCOL",
        "L7_PROTO", "IN_BYTES", "OUT_BYTES", "IN_PKTS", "OUT_PKTS", "TCP_FLAGS",
        "FLOW_DURATION_MILLISECONDS"]


def tcp_flags(f):
    """OR of flags seen in either direction (FIN=1 SYN=2 RST=4 PSH=8 ACK=16 URG=32)."""
    v = 0
    for bit, name in [(1, "fin"), (2, "syn"), (4, "rst"), (8, "psh"), (16, "ack"), (32, "urg")]:
        if getattr(f, f"src2dst_{name}_packets", 0) or getattr(f, f"dst2src_{name}_packets", 0):
            v |= bit
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--iface", default="idsbr0")
    ap.add_argument("--pcap", help="read a pcap instead of live capture")
    ap.add_argument("--out", default="../labels/flows_raw.csv")
    ap.add_argument("--idle", type=int, default=15)
    ap.add_argument("--active", type=int, default=120)
    a = ap.parse_args()
    s = NFStreamer(source=a.pcap or a.iface, statistical_analysis=True,
                   idle_timeout=a.idle, active_timeout=a.active, n_dissections=20)
    with open(a.out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(COLS + ["FIRST_SEEN_MS", "APP_NAME"])
        for f in s:
            w.writerow([f.src_ip, f.src_port, f.dst_ip, f.dst_port, f.protocol,
                        l7_code(f.application_name), f.src2dst_bytes, f.dst2src_bytes,
                        f.src2dst_packets, f.dst2src_packets, tcp_flags(f),
                        f.bidirectional_duration_ms, f.bidirectional_first_seen_ms,
                        f.application_name])
            fh.flush()


if __name__ == "__main__":
    main()
