"""Step 3. CIC-IDS2017 external file: common sample (about 12.8% of each day file, day order kept, values as strings,
header names stripped, `ts_fixed` = day-first timestamp with +12 h for clock hours 1-7, `src_file` helper) and the
100,000-row DataBadSmells subsample with its metadata.
Input: data/audit_new/cic2017/TrafficLabelling /*.csv (from GeneratedLabelledFlows.zip, MD5 5ca3f8f69e3514950681615824149973).
Usage: python s3_make_cic2017_sample.py [OUT_DIR]   (default: sample next to the input; subsample in third_party/cmp_data)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[2]
IN = ROOT / "data" / "audit_new" / "cic2017" / "TrafficLabelling "
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else None
sample_path = (OUT or ROOT / "data/audit_new/cic2017") / "cic2017_sample400k.csv"
sub_path = (OUT or ROOT / "third_party/cmp_data") / "CIC2017-100k.csv"
meta_path = (OUT or ROOT / "third_party/cmp_meta") / "CIC2017-100k.json"
for p in (sample_path, sub_path, meta_path):
    p.parent.mkdir(parents=True, exist_ok=True)
order = ["Monday-WorkingHours", "Tuesday-WorkingHours", "Wednesday-workingHours", "Thursday-WorkingHours-Morning-WebAttacks",
         "Thursday-WorkingHours-Afternoon-Infilteration", "Friday-WorkingHours-Morning", "Friday-WorkingHours-Afternoon-PortScan",
         "Friday-WorkingHours-Afternoon-DDos"]
rng = np.random.default_rng(0); parts = []
for n in order:
    d = pd.read_csv(IN / f"{n}.pcap_ISCX.csv", dtype=str, encoding="latin-1", keep_default_na=False)
    d.columns = [c.strip() for c in d.columns]
    d = d[d["Label"].str.strip() != ""]                       # drop the empty trailing rows some files carry
    s = d[rng.random(len(d)) < 400000 / 3119353].copy()
    t = pd.to_datetime(s["Timestamp"], format="mixed", dayfirst=True)
    t = t + pd.to_timedelta(np.where(t.dt.hour.between(1, 7), 12, 0), unit="h")
    s["ts_fixed"] = ((t - pd.Timestamp("1970-01-01")) / pd.Timedelta("1s")).astype("float64")
    s["src_file"] = n
    parts.append(s)
c = pd.concat(parts, ignore_index=True)
c.to_csv(sample_path, index=False)
d = pd.read_csv(sample_path, dtype=str, keep_default_na=False)
keep = np.sort(np.random.default_rng(2).choice(len(d), 100000, replace=False))
d.iloc[keep].to_csv(sub_path, index=False)
e = pd.read_csv(sub_path, low_memory=False)
obj = [x for x in e.columns if not pd.api.types.is_numeric_dtype(e[x]) and x not in ("Label", "Flow ID", "Timestamp", "ts_fixed", "src_file")]
json.dump(dict(drop_fields=["Flow ID", "Timestamp", "ts_fixed", "src_file"], unique_fields=obj, label_field="Label",
               benign_label="BENIGN", dst_port="Destination Port", ignore_ports=[53, 111, 0, 179, 520], control=[],
               comment=["identifier columns Source IP/Destination IP kept; Flow ID/Timestamp dropped (very high cardinality); helper columns dropped"]),
          open(meta_path, "w"))
print("wrote", sample_path, sub_path, meta_path, len(c), "rows")
