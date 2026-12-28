"""Step 2. DataBadSmells inputs: metadata JSON for the four comparison samples (types inferred from the first 50,000 rows,
identifier columns KEPT as features), the restricted Edge files (20 columns; 50,000-row subsample) and their metadata.
Note: the metadata for the full Edge-raw sample lists text columns from the first 50,000 rows only; that run crashed
(see repro/README.md). Usage: python s2_make_dbs_inputs.py [DATA_DIR] [META_DIR]"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "third_party" / "cmp_data"
M = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "third_party" / "cmp_meta"
M.mkdir(parents=True, exist_ok=True)
SRCD = ROOT / "third_party" / "cmp_data"          # the step-1 samples are read from here
cfg = {"NF-ToN-IoT": ("Attack", "Benign", "L4_DST_PORT", ["Label"]), "NF-UNSW-NB15": ("Attack", "Benign", "L4_DST_PORT", ["Label"]),
       "ToN-raw": ("type", "normal", "dst_port", ["label"]), "Edge-raw": ("Attack_type", "Normal", "tcp.dstport", ["Attack_label"])}
for n, (lab, ben, dp, drop) in cfg.items():
    d = pd.read_csv(SRCD / f"{n}.csv", nrows=50000)
    obj = [c for c in d.columns if not pd.api.types.is_numeric_dtype(d[c]) and c not in [lab] + drop]
    json.dump(dict(drop_fields=drop, unique_fields=obj, label_field=lab, benign_label=ben, dst_port=dp,
                   ignore_ports=[53, 111, 0, 179, 520], control=[],
                   comment=["identifier columns deliberately kept for comparison with idsaudit"]), open(M / f"{n}.json", "w"))
want = ["Attack_type", "Attack_label", "tcp.dstport", "dns.qry.name.len", "mqtt.conack.flags", "mqtt.msg", "mqtt.protoname",
        "mqtt.topic", "ip.src_host", "tcp.srcport", "tcp.len", "tcp.flags", "icmp.checksum", "udp.port", "http.request.method",
        "http.request.version", "http.referer", "tcp.ack", "tcp.seq", "tcp.checksum"]
hdr = pd.read_csv(SRCD / "Edge-raw.csv", nrows=1).columns.tolist()
cols = [c for c in want if c in hdr]
small = pd.read_csv(SRCD / "Edge-raw.csv", usecols=cols, low_memory=False)       # default type inference over the whole sample
small.to_csv(D / "Edge-small.csv", index=False)
def meta(df, comment):
    obj = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c]) and c not in ("Attack_type", "Attack_label")]
    return dict(drop_fields=["Attack_label"], unique_fields=obj, label_field="Attack_type", benign_label="Normal",
                dst_port="tcp.dstport", ignore_ports=[53, 111, 0, 179, 520], control=[], comment=[comment])
json.dump(meta(small, "restricted Edge columns"), open(M / "Edge-small.json", "w"))
s = pd.read_csv(D / "Edge-small.csv", dtype=str, keep_default_na=False)
keep = np.sort(np.random.default_rng(1).choice(len(s), 50000, replace=False))
s.iloc[keep].to_csv(D / "Edge-50k.csv", index=False)
e = pd.read_csv(D / "Edge-50k.csv", low_memory=False)
json.dump(meta(e, "restricted Edge columns, 50k rows"), open(M / "Edge-50k.json", "w"))
print("wrote metadata to", M, "and Edge subsets to", D)
