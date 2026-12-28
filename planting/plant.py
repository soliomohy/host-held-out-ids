"""Plant known evaluation problems into the clean testbed base file (Paper 2, planted-artifact validation).

Each derived file contains ONE problem at ONE strength, made by post-processing the clean base, and comes with a manifest
(JSON) that records exactly what was changed, plus a compressed index file of the changed rows. Every file is checked
against the base after writing (only the cells/rows the manifest names may differ); the result is stored as
"verified" in the manifest. P5 (host-confined) is captured, not planted: its two captured files are copied unchanged. P6 (time-confined) and its
control P6c are planted here from the balanced base (p6()).

Problems (plan: paper2_material/PLAN_planted_artifacts.md)
  P0  clean base, written by the same reader/writer (negative control)
  P1  formatting artifact: "writer B" spells integers in float notation (123 -> 123.0) in k columns, for a share of the
      ATTACK rows only (Edge-IIoTset "0" vs "0.0"). Values are numerically unchanged.            k = 1, 3, 5 x 10/50/100 %
  P2  identifier leak: source address of a share of attack flows rewritten to one fixed, otherwise unused address
      (dedicated attacker machine).                                                              10, 40, 100 % of attacks
  P3  row order: rows fully sorted by label (benign first, then families); or 20 alternating label blocks; or a random
      shuffle (control). Rows themselves unchanged.                                              sorted, blocks20, shuffled
  P4  feature-vector twins: copies of random rows with a new source address (another lab host), a new ephemeral source
      port and a start time 1-60 s later; same session, features and label (NF-UNSW-NB15).       +10, +30, +60 % rows
  P6  time-confined attacks: each family keeps its attack flows in k sessions only (k = 1, 2); benign untouched.
      Paired control P6c_k: the same number of attack flows per family removed from any session.   k = 1, 2
  P7  capture-dependent encoding: in the last session only, "0" is written as an empty field in 1 or 3 columns
      (UNSW-NB15 blank vs 0).                                                                    1, 3 columns
  P8  leak visible only for the binary label: all attack flows and a computed number of benign flows get one of four
      tag addresses, so that at every tag address all attacks together outnumber benign flows but every single family
      is outnumbered by them (NF-UNSW-NB15 per-class case). A per-family screen sees nothing; a binary screen does.

Usage (Mac, project venv):
  .venv/bin/python planting/plant.py --base data/testbed_v2/balanced_s1.csv data/testbed_v2/balanced_s2.csv \
      data/testbed_v2/balanced_s3.csv --out data/testbed_v2/planted [--only P1,P4] [--seed 0]
"""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

ID_COLS = ["IPV4_SRC_ADDR", "L4_SRC_PORT", "IPV4_DST_ADDR", "L4_DST_PORT"]
FEATS = ["PROTOCOL", "L7_PROTO", "IN_BYTES", "OUT_BYTES", "IN_PKTS", "OUT_PKTS", "TCP_FLAGS",
         "FLOW_DURATION_MILLISECONDS"]
META = ["FLOW_START_MILLISECONDS", "SESSION"]
REQUIRED = ID_COLS + FEATS + META + ["Label", "Attack"]
P1_COLS = ["OUT_BYTES", "OUT_PKTS", "TCP_FLAGS", "FLOW_DURATION_MILLISECONDS", "L7_PROTO"]   # k = first k
P7_COLS = ["OUT_BYTES", "OUT_PKTS", "TCP_FLAGS"]                                            # 1 or 3 = first n
P2_ADDR = "172.30.0.250"                                   # inside the lab subnet, never assigned to a container
P8_ADDRS = ["172.30.0.240", "172.30.0.241", "172.30.0.242", "172.30.0.243"]
DEVICE_RE = re.compile(r"^172\.30\.0\.(\d+)$")
INT_RE = re.compile(r"^-?\d+$")


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def load_base(paths):
    parts = [pd.read_csv(p, dtype=str, keep_default_na=False) for p in paths]
    for p, d in zip(paths, parts):
        miss = [c for c in REQUIRED if c not in d.columns]
        if miss:
            raise SystemExit(f"{p}: missing columns {miss}")
    d = pd.concat(parts, ignore_index=True)[REQUIRED]
    order = np.lexsort((d.FLOW_START_MILLISECONDS.astype(np.int64), d.SESSION.astype(int)))
    return d.iloc[order].reset_index(drop=True)


DEVICE_OVERRIDE = None    # --device-re (A-lite, 2026-12-01): donor-address regex for other bases; default = lab rule
P7_SESSION = None         # --p7-session (A-lite): session that gets the P7 encoding; default = the last session
P6_WITHIN = False         # --p6-within (A-lite): keep k of the sessions in which each family OCCURS (families in <= k
                          # sessions untouched); default = round-robin over all sessions (balanced base, every family
                          # in every session)


def device_addrs(d):
    """Lab device addresses seen as sources (benign devices + attacker, 172.30.0.20-60), or, with --device-re, every
    source address that matches that regex (e.g. the private device addresses of a public capture)."""
    if DEVICE_OVERRIDE is not None:
        return sorted(a for a in d.IPV4_SRC_ADDR.unique() if DEVICE_OVERRIDE.fullmatch(a))
    out = []
    for a in d.IPV4_SRC_ADDR.unique():
        m = DEVICE_RE.match(a)
        if m and 20 <= int(m.group(1)) <= 60:
            out.append(a)
    return sorted(out, key=lambda s: int(s.rsplit(".", 1)[1]))


def twin_share(d):
    """Share of rows whose non-identifier features and label repeat another row (keep=False)."""
    return float(d.duplicated(FEATS + ["Label"], keep=False).mean())


class Writer:
    def __init__(self, base, base_paths, out, seed):
        self.base, self.out, self.seed = base, Path(out), seed
        self.out.mkdir(parents=True, exist_ok=True)
        self.base_info = [{"path": str(p), "md5": md5(p)} for p in base_paths]
        self.index = []

    def write(self, name, df, problem, params, changed, extra=None, check=None):
        csv = self.out / f"{name}.csv"
        df.to_csv(csv, index=False)
        np.savez_compressed(self.out / f"{name}.changes.npz", **changed)
        ok, msg = check(df) if check else (True, "no cell-level check for this problem")
        man = {"file": csv.name, "md5": md5(csv), "problem": problem, "params": params, "seed": self.seed,
               "rows": len(df), "attack_share": round(float((df.Label == "1").mean()), 5),
               "twin_share": round(twin_share(df), 5), "base": self.base_info, "base_rows": len(self.base),
               "verified": ok, "verification": msg, "changes_file": f"{name}.changes.npz",
               "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        man.update(extra or {})
        (self.out / f"{name}.manifest.json").write_text(json.dumps(man, indent=2))
        self.index.append({k: man[k] for k in ("file", "problem", "rows", "attack_share", "twin_share", "verified")}
                          | {"params": json.dumps(params)})
        print(f"{'OK ' if ok else 'FAIL'} {name:22s} rows={len(df):>9,}  {msg}")
        if not ok:
            raise SystemExit(f"verification failed for {name}")


def aligned_check(base, cols, rows):
    """Only cells in (rows x cols) may differ from the base, and each of those rows must differ somewhere."""
    rows = np.asarray(rows, dtype=np.int64)

    def check(df):
        if len(df) != len(base) or list(df.columns) != list(base.columns):
            return False, "shape or columns changed"
        diff = df.to_numpy() != base.to_numpy()
        allowed = np.zeros_like(diff)
        ci = [base.columns.get_loc(c) for c in cols]
        allowed[np.ix_(rows, ci)] = True
        stray = int((diff & ~allowed).sum())
        changed_rows = int(diff.any(axis=1).sum())
        if stray:
            return False, f"{stray} cells changed outside the manifest"
        if changed_rows != len(rows):
            return False, f"{changed_rows} rows differ, manifest lists {len(rows)}"
        return True, f"{int(diff.sum()):,} cells in {changed_rows:,} rows changed, all inside the manifest"
    return check


# ---------------------------------------------------------------------------------------------------------------- P0-P8
def p0(w):
    base = w.base
    w.write("P0_base", base.copy(), "P0", {}, {"rows": np.array([], np.int64)},
            check=aligned_check(base, [], []))


def p0_session(w):
    """Single-session reference for captured files (P5 is one 4-h session; comparing it with the three pooled sessions
    would mix the problem with the amount of data). Uses the first balanced session."""
    base = w.base
    first = str(base.SESSION.astype(int).min())
    df = base[base.SESSION == first].reset_index(drop=True)
    rows = np.flatnonzero((base.SESSION == first).to_numpy())

    def check(out):
        return out.equals(base.iloc[rows].reset_index(drop=True)), f"rows of session {first} only, unchanged"
    w.write(f"P0s{first}_base", df, "P0s", {"session": int(first)}, {"rows": rows}, check=check)


def captured(w, specs):
    """Captured problem files (P5 host-confined, P6 time-confined): copied through the same reader/writer, with a
    manifest. spec: NAME=PATH[:key=value,...], e.g. P5_h1=labels/host_confined_s4.csv:hosts_per_family=1"""
    for spec in specs:
        name, rest = spec.split("=", 1)
        path, _, kv = rest.partition(":")
        params = {k: (int(v) if v.isdigit() else v) for k, v in (p.split("=") for p in kv.split(",") if p)}
        d = pd.read_csv(path, dtype=str, keep_default_na=False)
        miss = [c for c in REQUIRED if c not in d.columns]
        if miss:
            raise SystemExit(f"{path}: missing columns {miss}")
        d = d[REQUIRED]
        src = pd.read_csv(path, dtype=str, keep_default_na=False)[REQUIRED]

        def check(out, src=src):
            return out.equals(src), "captured file copied unchanged (columns in the base order)"
        w.write(name, d, name.split("_", 1)[0], dict(params, source=str(path), source_md5=md5(path)),
                {"rows": np.array([], np.int64)}, check=check,
                extra={"note": "captured, not planted; compare with the single-session reference P0s<k>_base"})


def p1(w, rng):
    base = w.base
    att = np.flatnonzero(base.Label.to_numpy() == "1")
    for k in (1, 3, 5):
        cols = P1_COLS[:k]
        for share in (0.10, 0.50, 1.00):
            rows = np.sort(rng.choice(att, int(round(share * len(att))), replace=False))
            df = base.copy()
            touched = np.zeros(len(df), bool)
            for c in cols:
                v = df[c].to_numpy(dtype=object)
                sub = v[rows]
                isint = np.array([bool(INT_RE.match(s)) for s in sub])
                sub[isint] = [s + ".0" for s in sub[isint]]
                v[rows] = sub
                df[c] = v
                touched[rows[isint]] = True
            changed = np.flatnonzero(touched)
            w.write(f"P1_k{k}_s{int(share * 100)}", df, "P1", {"columns": cols, "attack_row_share": share},
                    {"rows": changed}, check=aligned_check(base, cols, changed),
                    extra={"note": "integers in float notation in the listed columns, attack rows only; numeric values "
                                   "unchanged, so a pipeline that parses numbers is unaffected; a string/categorical "
                                   "encoder is not"})


def p2(w, rng):
    base = w.base
    if (base.IPV4_SRC_ADDR == P2_ADDR).any() or (base.IPV4_DST_ADDR == P2_ADDR).any():
        raise SystemExit(f"{P2_ADDR} already occurs in the base")
    att = np.flatnonzero(base.Label.to_numpy() == "1")
    for share in (0.10, 0.40, 1.00):
        rows = np.sort(rng.choice(att, int(round(share * len(att))), replace=False))
        df = base.copy()
        df.loc[rows, "IPV4_SRC_ADDR"] = P2_ADDR
        w.write(f"P2_s{int(share * 100)}", df, "P2", {"address": P2_ADDR, "attack_row_share": share}, {"rows": rows},
                check=aligned_check(base, ["IPV4_SRC_ADDR"], rows))


def p3(w, rng):
    base = w.base
    lab = base.Label.to_numpy()

    def multiset_check(df):
        a = pd.util.hash_pandas_object(base, index=False).sort_values().to_numpy()
        b = pd.util.hash_pandas_object(df, index=False).sort_values().to_numpy()
        return (len(a) == len(b) and bool((a == b).all())), "same rows as the base, order changed only"

    def runs(perm):
        l = lab[perm]
        return int((l[1:] != l[:-1]).sum()) + 1

    # fully sorted: benign first, then attack families alphabetically; stable, so time order is kept inside each group
    key = np.where(lab == "0", "", base.Attack.to_numpy())
    perm = np.argsort(key, kind="stable")
    # 20 alternating blocks: benign and attack rows (each in time order) cut into 10 chunks each, interleaved B A B A ...
    ben, att = np.flatnonzero(lab == "0"), np.flatnonzero(lab == "1")
    blocks = [x for pair in zip(np.array_split(ben, 10), np.array_split(att, 10)) for x in pair]
    perms = {"sorted": perm, "blocks20": np.concatenate(blocks), "shuffled": rng.permutation(len(base))}
    for name, pm in perms.items():
        w.write(f"P3_{name}", base.iloc[pm].reset_index(drop=True), "P3", {"order": name},
                {"permutation": pm.astype(np.int64)}, check=multiset_check,
                extra={"label_runs": runs(pm), "label_runs_base": runs(np.arange(len(base)))})


def p4(w, rng):
    base = w.base
    devs = device_addrs(base)
    if len(devs) < 2:
        raise SystemExit("P4 needs at least two lab source addresses")
    n = len(base)
    for frac in (0.10, 0.30, 0.60):
        m = int(round(frac * n))
        src = np.sort(rng.choice(n, m, replace=False))
        cp = base.iloc[src].copy()
        orig = cp.IPV4_SRC_ADDR.to_numpy()
        new = rng.choice(devs, m)
        clash = new == orig
        while clash.any():                                    # never keep the original source address
            new[clash] = rng.choice(devs, int(clash.sum()))
            clash = new == orig
        cp["IPV4_SRC_ADDR"] = new
        cp["L4_SRC_PORT"] = rng.integers(32768, 61000, m).astype(str)
        cp["FLOW_START_MILLISECONDS"] = (cp.FLOW_START_MILLISECONDS.astype(np.int64)
                                         + rng.integers(1000, 60001, m)).astype(str)
        df = pd.concat([base, cp], ignore_index=True)
        is_copy = np.r_[np.zeros(n, bool), np.ones(m, bool)]
        order = np.lexsort((df.FLOW_START_MILLISECONDS.astype(np.int64), df.SESSION.astype(int)))
        df, is_copy = df.iloc[order].reset_index(drop=True), is_copy[order]
        src_of = np.r_[np.arange(n), src][order]           # base row each output row comes from

        def check(out, is_copy=is_copy, src_of=src_of):
            orig_rows = out[~is_copy].reset_index(drop=True)
            ok1 = orig_rows.equals(base)
            fixed = FEATS + ["IPV4_DST_ADDR", "L4_DST_PORT", "SESSION", "Label", "Attack"]
            ok2 = out.loc[is_copy, fixed].reset_index(drop=True).equals(
                base.iloc[src_of[is_copy]][fixed].reset_index(drop=True))
            return ok1 and ok2, (f"base rows unchanged and in order; {int(is_copy.sum()):,} copies match their source "
                                 f"row on features, destination, session and label")
        w.write(f"P4_t{int(frac * 100)}", df, "P4", {"copies_share_of_base": frac, "copies": m},
                {"is_copy": is_copy, "source_row": src_of.astype(np.int64)}, check=check,
                extra={"twin_share_base": round(twin_share(base), 5)})


def p6(w, rng):
    """Time-confined attacks, planted from the balanced base: each family keeps its attack flows in k of the sessions
    only (k = 1: one session per family, as CIC-IDS2017's day-confined classes; k = 2: dropped from one session).
    Benign flows are untouched. The paired control P6c_k<k> drops the SAME number of attack flows per family, chosen
    uniformly at random over all sessions, so that confinement can be separated from having fewer attack flows."""
    base = w.base
    sess = base.SESSION.astype(int).to_numpy()
    ss = sorted(np.unique(sess))
    if len(ss) < 2:
        raise SystemExit("P6 needs a base with at least two sessions")
    fam = base.Attack.to_numpy()
    fams = sorted(set(fam) - {"Benign"})
    order = list(rng.permutation(fams))
    for k in (1, 2):
        if k >= len(ss):
            continue
        keep_s = {}
        for i, f in enumerate(order):                     # round-robin, so every session gets about as many families
            if P6_WITHIN:
                occ = sorted(np.unique(sess[fam == f]))
                keep_s[f] = occ if len(occ) <= k else sorted(occ[(i + j) % len(occ)] for j in range(k))
                continue
            first = i % len(ss)
            keep_s[f] = sorted(ss[(first + j) % len(ss)] for j in range(k))
        drop = np.zeros(len(base), bool)
        for f, kept in keep_s.items():
            drop |= (fam == f) & ~np.isin(sess, kept)
        drop_rows = np.flatnonzero(drop)
        df = base[~drop].reset_index(drop=True)
        cdrop = np.zeros(len(base), bool)                 # control: same count per family, any session
        for f in fams:
            n = int(((fam == f) & drop).sum())
            cdrop[rng.choice(np.flatnonzero(fam == f), n, replace=False)] = True
        cdrop_rows = np.flatnonzero(cdrop)
        dfc = base[~cdrop].reset_index(drop=True)

        def check(out, dr=drop, kk=k, conf=True):
            ok1 = out.equals(base[~dr].reset_index(drop=True))
            o_f, o_s = out.Attack.to_numpy(), out.SESSION.astype(int).to_numpy()
            per = {f: len(np.unique(o_s[o_f == f])) for f in fams}
            if P6_WITHIN:                                 # families already in <= k sessions keep their own count
                occ_n = {f: len(np.unique(sess[fam == f])) for f in fams}
                ok2 = all(v == min(kk, occ_n[f]) for f, v in per.items()) if conf else True
            else:
                ok2 = all(v == kk for v in per.values()) if conf else True
            return ok1 and ok2, (f"base minus {int(dr.sum()):,} attack rows; sessions per family: "
                                 f"{sorted(set(per.values()))}")
        w.write(f"P6_k{k}", df, "P6", {"sessions_per_family": k, "kept_sessions": {f: [int(s) for s in v] for f, v in
                                                                                    keep_s.items()}},
                {"dropped_rows": drop_rows}, check=check)
        w.write(f"P6c_k{k}", dfc, "P6c", {"sessions_per_family": "all", "dropped_like": f"P6_k{k}"},
                {"dropped_rows": cdrop_rows}, check=lambda out, dr=cdrop: check(out, dr, conf=False),
                extra={"note": "size-matched control for P6: same attack rows removed per family, from any session"})


def p7(w):
    base = w.base
    last = str(P7_SESSION if P7_SESSION is not None else base.SESSION.astype(int).max())
    if base.SESSION.nunique() < 2:
        raise SystemExit("P7 needs a base with at least two sessions")
    for k in (1, 3):
        cols = P7_COLS[:k]
        df = base.copy()
        touched = np.zeros(len(df), bool)
        in_s = (df.SESSION == last).to_numpy()
        for c in cols:
            m = in_s & (df[c] == "0").to_numpy()
            df.loc[m, c] = ""
            touched |= m
        rows = np.flatnonzero(touched)
        w.write(f"P7_c{k}", df, "P7", {"columns": cols, "session": int(last), "zero_written_as": ""},
                {"rows": rows}, check=aligned_check(base, cols, rows))


def p8(w, rng):
    base = w.base
    for a in P8_ADDRS:
        if (base.IPV4_SRC_ADDR == a).any() or (base.IPV4_DST_ADDR == a).any():
            raise SystemExit(f"{a} already occurs in the base")
    lab, fam = base.Label.to_numpy(), base.Attack.to_numpy()
    att = np.flatnonzero(lab == "1")
    tag = rng.integers(0, len(P8_ADDRS), len(att))            # every attack row gets one of the tag addresses
    ben_pool = rng.permutation(np.flatnonzero(lab == "0"))
    used, ben_rows, ben_tag, rep = 0, [], [], []
    for t in range(len(P8_ADDRS)):
        rows_t = att[tag == t]
        cnt = pd.Series(fam[rows_t]).value_counts()
        a_tot, a_max = int(cnt.sum()), int(cnt.max())
        b = (a_tot + a_max) // 2                             # a_max < b < a_tot
        if not a_max < b < a_tot:
            raise SystemExit(f"P8: cannot place benign count for tag {t} (max family {a_max}, all attacks {a_tot})")
        ben_rows.append(ben_pool[used:used + b]); ben_tag += [t] * b; used += b
        rep.append({"address": P8_ADDRS[t], "attacks": a_tot, "largest_family": a_max, "benign": b})
    ben_rows = np.concatenate(ben_rows)
    df = base.copy()
    v = df.IPV4_SRC_ADDR.to_numpy(dtype=object)
    v[att] = np.array(P8_ADDRS, dtype=object)[tag]
    v[ben_rows] = np.array(P8_ADDRS, dtype=object)[np.array(ben_tag)]
    df["IPV4_SRC_ADDR"] = v
    rows = np.sort(np.r_[att, ben_rows])
    w.write("P8_binary_only", df, "P8", {"addresses": P8_ADDRS, "benign_rows_tagged": int(len(ben_rows))},
            {"rows": rows, "attack_tag": tag.astype(np.int8)}, check=aligned_check(base, ["IPV4_SRC_ADDR"], rows),
            extra={"per_address": rep,
                   "note": "at each tag address: largest family < benign < all attacks, so a value lookup predicts "
                           "attack for the binary label and benign for every single family"})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", nargs="+", required=True, help="labelled session files, pooled in time order")
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", default="P0,P0s,P1,P2,P3,P4,P6,P7,P8")
    ap.add_argument("--captured", nargs="*", default=[],
                    help="captured files NAME=PATH[:key=value,...], e.g. P5_h1=balanced/host_confined_s4.csv:hosts_per_family=1")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device-re", default=None, help="regex for P4 donor (device) source addresses; default: lab rule")
    ap.add_argument("--p7-session", type=int, default=None, help="session that gets the P7 encoding; default: last")
    ap.add_argument("--p6-within", action="store_true", help="P6 keeps k of the sessions in which each family occurs")
    ap.add_argument("--p2-addr", default=None, help="P2 planted source address (testbed v3, 2026-12-02); default: v2's")
    ap.add_argument("--p8-addrs", default=None, help="P8 tag addresses, comma-separated (testbed v3); default: v2's")
    a = ap.parse_args()
    global DEVICE_OVERRIDE, P7_SESSION, P6_WITHIN, P2_ADDR, P8_ADDRS
    if a.p2_addr:
        P2_ADDR = a.p2_addr
    if a.p8_addrs:
        P8_ADDRS = a.p8_addrs.split(",")
    P6_WITHIN = a.p6_within
    DEVICE_OVERRIDE = re.compile(a.device_re) if a.device_re else None
    P7_SESSION = a.p7_session
    base = load_base(a.base)
    print(f"base: {len(base):,} rows from {len(a.base)} file(s); sessions {sorted(base.SESSION.unique())}; "
          f"attack share {(base.Label == '1').mean():.4f}; twin share {twin_share(base):.4f}")
    w = Writer(base, a.base, a.out, a.seed)
    only = set(a.only.split(","))
    steps = [("P0", lambda: p0(w)), ("P0s", lambda: p0_session(w)), ("P1", lambda: p1(w, np.random.default_rng([a.seed, 1]))),
             ("P2", lambda: p2(w, np.random.default_rng([a.seed, 2]))),
             ("P3", lambda: p3(w, np.random.default_rng([a.seed, 3]))),
             ("P4", lambda: p4(w, np.random.default_rng([a.seed, 4]))),
             ("P6", lambda: p6(w, np.random.default_rng([a.seed, 6]))), ("P7", lambda: p7(w)),
             ("P8", lambda: p8(w, np.random.default_rng([a.seed, 8])))]
    for pid, fn in steps:
        if pid in only:
            fn()
    if a.captured:
        captured(w, a.captured)
    idx = pd.DataFrame(w.index)
    p = Path(a.out) / "index.csv"
    if p.exists():                                            # keep entries from earlier partial runs
        old = pd.read_csv(p)
        idx = pd.concat([old[~old.file.isin(idx.file)], idx], ignore_index=True)
    idx.sort_values("file").to_csv(p, index=False)
    print(f"index: {p} ({len(idx)} files)")


if __name__ == "__main__":
    main()
