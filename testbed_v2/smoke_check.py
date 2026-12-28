"""Checks after a session (or the smoke run): volume, labels, sources, control window, and whether the data are
already too easy (a random-split random forest at MCC ~1.000 would leave no room to measure inflation).
Usage: /opt/nf/bin/python smoke_check.py labels/<tag>.csv --control <start_file> <end_file>"""
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import matthews_corrcoef
from sklearn.model_selection import GroupShuffleSplit, train_test_split

ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--control", nargs=2)
a = ap.parse_args()
d = pd.read_csv(a.csv)
t = d.FLOW_START_MILLISECONDS / 1000
hours = (t.max() - t.min()) / 3600
print(f"flows {len(d):,} over {hours:.2f} h ({len(d) / max(hours, 1e-9):,.0f} per hour); attack share {d.Label.mean():.3f}")
print(d.Attack.value_counts().to_string())
src_att = d[d.Label == 1].IPV4_SRC_ADDR.nunique()
print(f"distinct source addresses: all {d.IPV4_SRC_ADDR.nunique()}, attack flows {src_att}")
only_att = [ip for ip, g in d.groupby("IPV4_SRC_ADDR") if g.Label.min() == 1]
print(f"source addresses that send ONLY attack flows (must be 0 in the clean base): {len(only_att)} {only_att[:5]}")
if a.control:
    s, e = (int(open(f).read()) for f in a.control)
    c = d[(t >= s) & (t <= e)]
    print(f"control window flows {len(c):,}; labelled attack inside it (must be 0): {int(c.Label.sum())}")
feats = ["PROTOCOL", "L7_PROTO", "IN_BYTES", "OUT_BYTES", "IN_PKTS", "OUT_PKTS", "TCP_FLAGS", "FLOW_DURATION_MILLISECONDS"]
X, y = d[feats].to_numpy(float), d.Label.to_numpy()
if y.min() == y.max():
    print("only one class: no difficulty check"); raise SystemExit
n = min(len(d), 200_000); idx = np.random.default_rng(0).choice(len(d), n, replace=False)
X, y, g = X[idx], y[idx], d.IPV4_SRC_ADDR.to_numpy()[idx]
tr, te = train_test_split(np.arange(n), test_size=0.3, stratify=y, random_state=0)
m = RandomForestClassifier(100, n_jobs=-1, random_state=0).fit(X[tr], y[tr])
pred = m.predict(X[te])
print(f"difficulty: random-split RF MCC (no identifiers) = {matthews_corrcoef(y[te], pred):.4f}  "
      f"(>= 0.995 means too easy for the inflation measurements)")
att = d.Attack.to_numpy()[idx][te]
print("per-family recall on the random-split test side (share of that family's test flows detected):")
for fam in sorted(set(att) - {"Benign"}):
    k = att == fam
    print(f"   {fam:16s} n={int(k.sum()):6d}  recall={pred[k].mean():.3f}")
print(f"   benign false-positive rate = {pred[att == 'Benign'].mean():.4f}")
if len(np.unique(g)) >= 20:
    gtr, gte = next(GroupShuffleSplit(1, test_size=0.3, random_state=0).split(X, y, g))
    if len(np.unique(y[gte])) == 2:
        m = RandomForestClassifier(100, n_jobs=-1, random_state=0).fit(X[gtr], y[gtr])
        gp = m.predict(X[gte])
        print(f"host-grouped RF MCC = {matthews_corrcoef(y[gte], gp):.4f}  (one draw; meaningful only when every family "
              f"has several source hosts)")
        fa = d.Attack.to_numpy()[idx]
        print("host-grouped split per family: source hosts, test flows, recall, seen in training?")
        for fam in sorted(set(fa) - {"Benign"}):
            k = fa[gte] == fam
            nsrc = len(np.unique(g[fa == fam]))
            seen = (fa[gtr] == fam).any()
            rec = f"{gp[k].mean():.3f}" if k.any() else "  -  "
            print(f"   {fam:16s} hosts={nsrc:3d}  test n={int(k.sum()):6d}  recall={rec}  in training={'yes' if seen else 'NO'}")
        # benign false alarms on unseen hosts, by device role (role read from the generated compose file)
        import re
        from pathlib import Path
        role = {"172.30.0.10": "broker", "172.30.0.11": "web", "172.30.0.12": "infra"}
        comp = Path(__file__).resolve().parent / "docker-compose.yml"
        for line in open(comp):
            mr, mi = re.search(r"NODE_ROLE: (\w+)", line), re.search(r"ipv4_address: ([\d.]+)", line)
            if mr and mi:
                role[mi.group(1)] = "attacker" if "NODE_ID: attacker" in line else mr.group(1)
        ben = fa[gte] == "Benign"
        print(f"host-grouped benign false-positive rate = {gp[ben].mean():.4f} "
              f"(random split: {pred[att == 'Benign'].mean():.4f}); attack share on the test side = {y[gte].mean():.3f}")
        print("host-grouped benign false positives by role of the (unseen) source host:")
        rr = np.array([role.get(ip, "other") for ip in g[gte]])
        for r_ in sorted(set(rr[ben])):
            k = ben & (rr == r_)
            hosts = sorted(set(g[gte][k]))
            print(f"   {r_:8s} test hosts={len(hosts):2d}  benign n={int(k.sum()):7d}  false alarms={int(gp[k].sum()):6d}  "
                  f"rate={gp[k].mean():.4f}")
