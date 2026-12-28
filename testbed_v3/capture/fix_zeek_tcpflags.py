"""Apply the 2026-12-02 Zeek TCP_FLAGS fix to an already labelled Zeek CSV: TCP_FLAGS = 0 for non-TCP rows (PROTOCOL
!= 6); every other byte unchanged. Equivalent to re-running zeek_flows.py (fixed) and label_flows.py, because the fix
depends only on the protocol and labelling does not read TCP_FLAGS. Lines are edited as text (no re-formatting).
Usage: python fix_zeek_tcpflags.py <in.zeek.csv> <out.csv>"""
import sys

src, out = sys.argv[1], sys.argv[2]
n = changed = 0
with open(src) as fh, open(out, "w") as fo:
    head = fh.readline()
    cols = head.rstrip("\n").split(",")
    ip, it = cols.index("PROTOCOL"), cols.index("TCP_FLAGS")
    fo.write(head)
    for line in fh:
        f = line.rstrip("\n").split(",")
        assert len(f) == len(cols), line
        n += 1
        if f[ip] != "6" and f[it] != "0":
            f[it] = "0"
            changed += 1
        fo.write(",".join(f) + "\n")
print(f"{src}: {n} rows, TCP_FLAGS set to 0 on {changed} non-TCP rows")
