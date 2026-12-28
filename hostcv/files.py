import glob
import numpy as np, pandas as pd
from surrogate import L
NF = {"NF-ToN-IoT": ("data/NF-ToN-IoT.csv", "noid"), "NF-UNSW-NB15": ("data/NF-UNSW-NB15.csv", "noid"),
      "NF-CSE-CIC-IDS2018": ("data/hostcv/NF-CSE-CIC-IDS2018.csv", "noid"), "Edge-IIoTset": ("data/hostcv/Edge-IIoTset.csv", "core")}


def _numeric(d, drop, label, host):
    d = d.drop_duplicates().reset_index(drop=True)
    y = pd.to_numeric(d[label]).astype(int); g = d[host].astype(str).to_numpy()
    d = d.drop(columns=[c for c in drop if c in d.columns])
    X = d.apply(pd.to_numeric, errors="coerce")
    X = X[[c for c in X.columns if X[c].notna().mean() > .5]].fillna(0).astype(float)
    return X, y, g


def load(name):
    if name in NF:
        p, fs = NF[name]; X, y, m = L.load_netflow(p, None, 0, True, with_meta=True)
        return L.feature_set(X, fs), y, m["group"].to_numpy()
    if name == "ToN-raw":
        p = [q for q in glob.glob("data/audit_new/ton/**/*.csv", recursive=True) if "etwork" in q.split("/")[-1]]
        assert len(p) == 1, p
        d = pd.read_csv(p[0], low_memory=False)
        return _numeric(d, ["src_ip", "src_port", "dst_ip", "dst_port", "ts", "label", "type"], "label", "src_ip")
    if name == "UNSW-raw":
        f = pd.read_csv("data/audit_new/unsw/NUSW-NB15_features.csv", encoding="latin-1"); n = [c.strip() for c in f["Name"]]
        d = pd.concat([pd.read_csv(f"data/audit_new/unsw/UNSW-NB15_{i}.csv", header=None, names=n, low_memory=False, encoding="utf-8-sig") for i in range(1, 5)])
        return _numeric(d, ["srcip", "sport", "dstip", "dsport", "Stime", "Ltime", "attack_cat", "Label"], "Label", "srcip")
    d = pd.read_csv(name)      # a captured file (flow schema of the testbeds)
    X = d[["PROTOCOL", "L7_PROTO", "IN_BYTES", "OUT_BYTES", "IN_PKTS", "OUT_PKTS", "TCP_FLAGS", "FLOW_DURATION_MILLISECONDS"]]
    return X.apply(pd.to_numeric).astype(float), d.Label.astype(int), d.IPV4_SRC_ADDR.to_numpy()
