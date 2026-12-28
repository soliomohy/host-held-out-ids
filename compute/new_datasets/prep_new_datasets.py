"""Convert the three extra public datasets to the runner's input format (Label 0/1 + Attack + numeric features).

  python3 prep_new_datasets.py nfcse  IN.csv                 OUT.csv [--n 2000000]
  python3 prep_new_datasets.py edge   IN.csv                 OUT.csv
  python3 prep_new_datasets.py ciciot CSV.zip                OUT.csv [--cap 40000]

nfcse : NF-CSE-CIC-IDS2018-v2 -> the 12 NetFlow-v1 fields (same schema as NF-BoT-IoT/ToN-IoT/UNSW), exact
        duplicates dropped, stratified sample of --n flows.  (v2 has 43 columns; only the v1 subset is kept.)
edge  : Edge-IIoTset DNN packet-level file -> identifiers renamed to the runner's ID names
        (ip.src_host->IPV4_SRC_ADDR, ip.dst_host->IPV4_DST_ADDR, tcp.srcport->L4_SRC_PORT, tcp.dstport->L4_DST_PORT,
        udp.port->UDP_PORT, arp IPs->ARP_*_IP, frame.time->FRAME_TIME [time of day in s: the file's date part is garbled]);
        string-valued payload fields are integer-coded (consistent dictionary over the whole file) as PAYLOAD_<name>.
ciciot: CIC-IoT-2023 per-class CSV folders -> all Benign rows + at most --cap rows per attack class
        (spread evenly over the class's files). Label = folder != Benign_Final. No IPs/ports exist in this dataset.
Every step logs its counts; nothing is imputed except numeric parse failures -> 0 (counted).
"""
import argparse, ipaddress, re, sys, zipfile
import numpy as np
import pandas as pd

V1 = ["IPV4_SRC_ADDR", "L4_SRC_PORT", "IPV4_DST_ADDR", "L4_DST_PORT", "PROTOCOL", "L7_PROTO", "IN_BYTES",
      "OUT_BYTES", "IN_PKTS", "OUT_PKTS", "TCP_FLAGS", "FLOW_DURATION_MILLISECONDS", "Label", "Attack"]


def nfcse(a):
    parts, tot = [], 0
    for ch in pd.read_csv(a.inp, usecols=V1, chunksize=1_000_000, dtype={"Attack": "category"}):
        tot += len(ch)
        parts.append(ch.drop_duplicates())
        print(f"read {tot:,}", flush=True)
    df = pd.concat(parts, ignore_index=True)
    del parts
    df["Attack"] = df["Attack"].astype(str)
    df = df.drop_duplicates().reset_index(drop=True)
    print(f"rows {tot:,} -> after exact-duplicate removal {len(df):,}; attack share {df.Label.mean():.4f}")
    if a.n and len(df) > a.n:
        df = df.groupby("Label", group_keys=False).sample(frac=a.n / len(df), random_state=0).reset_index(drop=True)
    print(f"written {len(df):,} rows, attack share {df.Label.mean():.4f}")
    df[V1].to_csv(a.out, index=False)


FORCE_STR = ["http.file_data", "http.request.uri.query", "http.request.method", "http.referer",
             "http.request.full_uri", "http.request.version", "tcp.options", "tcp.payload", "dns.qry.name",
             "mqtt.msg", "mqtt.msg_decoded_as", "mqtt.protoname", "mqtt.topic"]
RENAME = {"ip.src_host": "IPV4_SRC_ADDR", "ip.dst_host": "IPV4_DST_ADDR", "tcp.srcport": "L4_SRC_PORT",
          "tcp.dstport": "L4_DST_PORT", "udp.port": "UDP_PORT", "arp.src.proto_ipv4": "ARP_SRC_IP",
          "arp.dst.proto_ipv4": "ARP_DST_IP"}


def _ipint(v):
    try:
        return int(ipaddress.ip_address(str(v).strip()))
    except ValueError:
        return 0 if str(v).strip() in ("0", "0.0", "") else -1


def edge(a):
    head = pd.read_csv(a.inp, nrows=300_000, dtype=str)
    auto = [c for c in head.columns if c not in ("frame.time", "ip.src_host", "ip.dst_host", "Attack_type")
            and c not in RENAME and pd.to_numeric(head[c].dropna(), errors="coerce").isna().any()]
    strcols = sorted(set(FORCE_STR) | set(auto))
    print("string-valued columns coded as PAYLOAD_*:", strcols)
    dicts = {c: {} for c in strcols}
    coerced, first, n = 0, True, 0
    for ch in pd.read_csv(a.inp, chunksize=500_000, dtype=str, keep_default_na=False):
        n += len(ch)
        out = pd.DataFrame(index=ch.index)
        t = ch["frame.time"].str.extract(r"(\d+):(\d+):(\d+(?:\.\d+)?)").astype(float)
        out["FRAME_TIME"] = t[0] * 3600 + t[1] * 60 + t[2]
        out["IPV4_SRC_ADDR"] = ch["ip.src_host"].str.strip()
        out["IPV4_DST_ADDR"] = ch["ip.dst_host"].str.strip()
        for c in ch.columns:
            if c in ("frame.time", "ip.src_host", "ip.dst_host", "Attack_label", "Attack_type"):
                continue
            if c in ("arp.src.proto_ipv4", "arp.dst.proto_ipv4"):
                out[RENAME[c]] = ch[c].map(_ipint)
            elif c in strcols:
                d = dicts[c]
                out["PAYLOAD_" + c.replace(".", "_")] = ch[c].map(lambda v: d.setdefault(v, len(d)))
            else:
                v = pd.to_numeric(ch[c], errors="coerce")
                coerced += int(v.isna().sum())
                out[RENAME.get(c, c)] = v.fillna(0)
        out["Label"] = pd.to_numeric(ch["Attack_label"]).astype(int)
        out["Attack"] = ch["Attack_type"].str.strip()
        out.to_csv(a.out, mode="w" if first else "a", header=first, index=False)
        first = False
        print(f"rows {n:,}", flush=True)
    print(f"done: {n:,} rows; numeric parse failures set to 0: {coerced:,}; distinct strings per coded column:",
          {c: len(d) for c, d in dicts.items()})


def ciciot(a):
    rng = np.random.RandomState(0)
    zf = zipfile.ZipFile(a.inp)
    names = [x for x in zf.namelist() if x.endswith(".csv")]
    byclass = {}
    for x in names:
        byclass.setdefault(x.split("/")[1], []).append(x)
    frames, summary = [], {}
    for cls, files in sorted(byclass.items()):
        per = None if cls == "Benign_Final" else int(np.ceil(a.cap / len(files)))
        got, seen = [], 0
        for x in sorted(files):
            d = pd.read_csv(zf.open(x))
            seen += len(d)
            if per is not None and len(d) > per:
                d = d.iloc[rng.choice(len(d), per, replace=False)]
            got.append(d)
        d = pd.concat(got, ignore_index=True)
        if per is not None and len(d) > a.cap:
            d = d.iloc[rng.choice(len(d), a.cap, replace=False)]
        d["Label"] = 0 if cls == "Benign_Final" else 1
        d["Attack"] = "Benign" if cls == "Benign_Final" else cls
        frames.append(d)
        summary[cls] = (seen, len(d))
        print(f"{cls:28s} files={len(files):3d} rows={seen:>10,} kept={len(d):>8,}", flush=True)
    df = pd.concat(frames, ignore_index=True)
    df.columns = [c.strip() for c in df.columns]
    num = df.columns.difference(["Label", "Attack"])
    ninf = int(np.isinf(df[num].to_numpy(dtype=float)).sum())
    df[num] = df[num].replace([np.inf, -np.inf], np.nan)   # ratio features divide by zero; the runner then fills NaN with 0
    print(f"infinite values -> missing: {ninf}; missing cells in total: {int(df[num].isna().sum().sum())}")
    print(f"written {len(df):,} rows, attack share {df.Label.mean():.4f}")
    df.to_csv(a.out, index=False)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["nfcse", "edge", "ciciot"])
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--n", type=int, default=2_000_000)
    ap.add_argument("--cap", type=int, default=40_000)
    a = ap.parse_args()
    {"nfcse": nfcse, "edge": edge, "ciciot": ciciot}[a.kind](a)
