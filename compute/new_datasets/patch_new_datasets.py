"""Idempotent patch of src/ids_lf.py (run from the bundle root):  python3 patch_new_datasets.py src/ids_lf.py
 - ID_COLS also lists Edge-IIoTset packet-level identifiers; feature set 'core' (no identifiers, no L7_PROTO,
   no PAYLOAD_* string fields) is added or extended; --cross-involving NAME restricts cross-dataset pairs."""
import re, sys
p = sys.argv[1]
s = open(p).read()
if "PAYLOAD_PREFIX" not in s:
    old = 'ID_COLS = ["IPV4_SRC_ADDR", "IPV4_DST_ADDR", "L4_SRC_PORT", "L4_DST_PORT"]'
    assert s.count(old) == 1, "ID_COLS anchor"
    s = s.replace(old, 'ID_COLS = ["IPV4_SRC_ADDR", "IPV4_DST_ADDR", "L4_SRC_PORT", "L4_DST_PORT",\n'
                       '           "UDP_PORT", "ARP_SRC_IP", "ARP_DST_IP", "FRAME_TIME"]   # last four: Edge-IIoTset conversion\n'
                       'PAYLOAD_PREFIX = "PAYLOAD_"  # string-valued payload fields, dropped by feature set core')
CORE = ('    if name == "core":   # no identifiers, no L7_PROTO, no string payload fields\n'
        '        return X.drop(columns=[c for c in X.columns if c in ID_COLS or c == "L7_PROTO"\n'
        '                               or c.startswith(PAYLOAD_PREFIX)])\n')
if "c.startswith(PAYLOAD_PREFIX)" not in s:
    m = re.search(r'    if name == "core":.*?\n        return X\.drop\(columns=\[c for c in ID_COLS \+ \["L7_PROTO"\] if c in X\.columns\]\)\n', s, re.S)
    if m:
        s = s[:m.start()] + CORE + s[m.end():]
    else:
        assert "def feature_set" in s and s.count("    raise ValueError(name)\n") == 1, "feature_set anchor"
        s = s.replace("    raise ValueError(name)\n", CORE + "    raise ValueError(name)\n")
if "--cross-involving" not in s:
    a = '    ap.add_argument("--cross", action="store_true",'
    assert s.count(a) == 1, "--cross anchor"
    s = s.replace(a, '    ap.add_argument("--cross-involving", default=None,\n'
                     '                    help="with --cross/--cross-only: only pairs that include this dataset")\n' + a)
if "a.cross_involving and" not in s:
    s, n = re.subn(r"if na == nb:\n(\s+)continue\n",
                   r"if na == nb or (a.cross_involving and a.cross_involving not in (na, nb)):\n\1continue\n", s)
    assert n == 1, "cross loop anchor"
compile(s, p, "exec")
open(p, "w").write(s)
print("patched", p)
