"""Label exported flows from the orchestrator's ground-truth log (testbed v2).

Same rule as v1: a flow is ATTACK iff it starts inside an attack window (+slack), connects the session's source IP to
its target IP (either direction), AND its client port is in the reserved marker range 20000-29999 (set by
node/attack.py); benign flows of a compromised device in the same window stay benign. Marker ports are then
re-randomised to the kernel ephemeral range so they are not a feature.
v2 additions: keeps the flow start time as FLOW_START_MILLISECONDS (needed for chronological splits) and adds SESSION
(capture session number). Both are metadata, not model features. APP_NAME is dropped.
"""
import argparse
import json

import numpy as np
import pandas as pd

MARK_LO, MARK_HI = 20000, 29999


def in_mark(p):
    return (p >= MARK_LO) & (p <= MARK_HI)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--flows", required=True)
    ap.add_argument("--attacks", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--session", type=int, required=True)
    ap.add_argument("--slack", type=float, default=2.0)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    df = pd.read_csv(a.flows)
    att = [json.loads(l) for l in open(a.attacks)] if a.attacks and open(a.attacks).read().strip() else []
    att = [s for s in att if s.get("session", a.session) == a.session]
    df["Label"], df["Attack"] = 0, "Benign"
    t = df["FIRST_SEEN_MS"] / 1000.0
    benign_in_window = 0
    for s in att:
        in_win = (t >= s["start"] - a.slack) & (t <= s["end"] + a.slack)
        fwd = (df.IPV4_SRC_ADDR == s["src_ip"]) & (df.IPV4_DST_ADDR == s["dst_ip"]) & in_mark(df.L4_SRC_PORT)
        rev = (df.IPV4_SRC_ADDR == s["dst_ip"]) & (df.IPV4_DST_ADDR == s["src_ip"]) & in_mark(df.L4_DST_PORT)
        m = in_win & (fwd | rev)
        pair = in_win & (((df.IPV4_SRC_ADDR == s["src_ip"]) & (df.IPV4_DST_ADDR == s["dst_ip"])) |
                         ((df.IPV4_SRC_ADDR == s["dst_ip"]) & (df.IPV4_DST_ADDR == s["src_ip"])))
        benign_in_window += int((pair & ~m & (df.Label == 0)).sum())
        df.loc[m, "Label"] = 1
        df.loc[m, "Attack"] = s["type"]
    stray = int(((in_mark(df.L4_SRC_PORT) | in_mark(df.L4_DST_PORT)) & (df.Label == 0)).sum())
    rng = np.random.default_rng(a.seed * 1000 + a.session)
    for c in ("L4_SRC_PORT", "L4_DST_PORT"):
        m = in_mark(df[c])
        df.loc[m, c] = rng.integers(32768, 61000, int(m.sum()))
    df = df.rename(columns={"FIRST_SEEN_MS": "FLOW_START_MILLISECONDS"})
    df["SESSION"] = a.session
    out = df.drop(columns=["APP_NAME"], errors="ignore")
    out = out[[c for c in out.columns if c not in ("Label", "Attack")] + ["Label", "Attack"]]
    out.to_csv(a.out, index=False)
    print(df["Attack"].value_counts().to_string())
    print(f"session={a.session} benign={int((df.Label==0).sum())} attack={int((df.Label==1).sum())}")
    print(f"benign flows of the same IP pair inside attack windows (kept benign): {benign_in_window}")
    print(f"marker-range ports on flows labelled benign (should be 0): {stray}")


if __name__ == "__main__":
    main()
