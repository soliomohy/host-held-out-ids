"""Split preparation for the re-evaluation of published detectors (Paper 2 upgrade, U1).

Implements amendment A1 of paper2_material/upgrade/reeval_protocol.md. For each paper and file, it writes the row
indices of every protocol and seed, so that the GPU side trains on exactly these rows. It trains no model.

Row index = 0-based data row of the CSV as released. One .npz per (paper, file, protocol, seed) holds the arrays
train, val (may be empty), test and test_tf (the test rows whose non-identifier columns + Label do not occur in
train). One JSON line per split goes to <out>/splits.jsonl: sizes, attack share and source hosts per side, test
families never seen in training, twin share, and the MD5 of the .npz.

group_split and matched_idx are copied unchanged from planting/impact.py (= src/ids_lf.py), the rule Paper 2 uses.

Usage (on ids-reeval):
  ~/reeval/.venv/bin/python prep_splits.py --paper graphids --csv ~/reeval/nf/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv \
      --name NF-UNSW-NB15-v2 --out ~/reeval/splits
  (--seeds 0-9 by default; the paper's own seed is always added for the "own" protocol.)
"""
import argparse
import hashlib
import io
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

ID_COLS = ["IPV4_SRC_ADDR", "IPV4_DST_ADDR", "L4_SRC_PORT", "L4_DST_PORT",
           "FLOW_START_MILLISECONDS", "FLOW_END_MILLISECONDS"]
TS = "FLOW_START_MILLISECONDS"

# test / validation shares and seeds from each paper's code (reeval_protocol.md, A1)
PAPERS = {
    "graphids": dict(test=0.1, val=0.1, own_seed=24, protocols=["own", "host", "ctrl", "time"],
                     frac={"NF-CSE-CIC-IDS2018-v2": 0.2, "NF-CSE-CIC-IDS2018-v3": 0.2}, frac_seed="run"),
    "anomale": dict(test=0.3, val=0.0, own_seed=13, protocols=["own", "host", "ctrl"],
                    frac={"NF-CSE-CIC-IDS2018-v2": 0.1}, frac_seed=13),
    "egraphsage": dict(test=0.3, val=0.0, own_seed=123, protocols=["own", "host", "ctrl"], frac={}, frac_seed=None),
    "flowtransformer": dict(test=0.1, val=0.0, own_seed=None,
                            protocols=["own_last", "last10", "random10", "host", "ctrl"],
                            own_share={"NF-CSE-CIC-IDS2018-v2": 0.01, "NF-UNSW-NB15-v2": 0.025},
                            frac={}, frac_seed=None),
}


# ------------------------------------------------------------------ Paper 2 rules (copied unchanged)
def group_split(y, g, seed, test_size=0.3):
    """Same rule as src/ids_lf.py split_idx('group')."""
    n = len(y)
    rng = np.random.default_rng(seed)
    ug, inv = np.unique(g, return_inverse=True)
    if len(ug) < 20:
        raise ValueError(f"only {len(ug)} source hosts")
    cnt = np.bincount(inv)
    atk = np.bincount(inv, weights=y)
    tot_a, tot_b = atk.sum(), (cnt - atk).sum()
    for _ in range(200):
        te_g = np.zeros(len(ug), bool)
        tot = 0
        for i in rng.permutation(len(ug)):
            if tot >= test_size * n:
                break
            te_g[i] = True
            tot += cnt[i]
        ta, tb = atk[te_g].sum(), (cnt[te_g] - atk[te_g]).sum()
        if min(ta, tot_a - ta) >= 0.05 * tot_a and min(tb, tot_b - tb) >= 0.05 * tot_b:
            m = te_g[inv]
            return np.flatnonzero(~m), np.flatnonzero(m)
    raise ValueError("no acceptable grouped split in 200 draws")


def matched_idx(y, tr_g, te_g, seed, test_size=0.3):
    """Same as src/ids_lf.py run_matched_random: returns (train, test, capped)."""
    ptr, pte = train_test_split(np.arange(len(y)), test_size=test_size, stratify=y, random_state=seed)
    rng = np.random.default_rng(seed)
    capped, tr_take = False, []
    for c in (0, 1):
        pool = ptr[y[ptr] == c]
        k = int((y[tr_g] == c).sum())
        if k > len(pool):
            capped, k = True, len(pool)
        tr_take.append(rng.choice(pool, size=k, replace=False))
    need = {c: int((y[te_g] == c).sum()) for c in (0, 1)}
    avail = {c: int((y[pte] == c).sum()) for c in (0, 1)}
    scale = min([1.0] + [avail[c] / need[c] for c in (0, 1) if need[c] > 0])
    capped = capped or scale < 1.0
    te_take = [rng.choice(pte[y[pte] == c], size=int(need[c] * scale), replace=False) for c in (0, 1)]
    return np.sort(np.concatenate(tr_take)), np.sort(np.concatenate(te_take)), capped


# ------------------------------------------------------------------ helpers
def val_split(tr, strat, val_share, seed):
    """Split training rows into (train, val) with val = val_share of tr, stratified by strat[tr]."""
    if val_share <= 0:
        return tr, np.array([], dtype=np.int64), "none"
    try:
        a, b = train_test_split(tr, test_size=val_share, random_state=seed, stratify=strat[tr])
        return np.sort(a), np.sort(b), "Attack"
    except ValueError:
        a, b = train_test_split(tr, test_size=val_share, random_state=seed)
        return np.sort(a), np.sort(b), "unstratified (a class has one row)"


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def side_stats(idx, y, attack, g):
    if len(idx) == 0:
        return {"n": 0}
    return {"n": int(len(idx)), "attack_share": round(float(y[idx].mean()), 6),
            "hosts": int(len(np.unique(g[idx]))),
            "families": {str(k): int(v) for k, v in zip(*np.unique(attack[idx], return_counts=True))}}


# ------------------------------------------------------------------ protocols
def make_splits(paper, name, cfg, y, attack, g, ts, seed, proto):
    """Returns dict(train, val, test, note) with positions into the (sampled) frame."""
    n = len(y)
    test = cfg["test"]
    note = {}
    if paper == "graphids" and proto == "own":
        # GraphIDS _split_stratified: 80 / (10 val, 10 test), stratify=Attack, random_state=seed
        tr, vt = train_test_split(np.arange(n), test_size=0.2, random_state=seed, stratify=attack)
        va, te = train_test_split(vt, test_size=0.5, random_state=seed, stratify=attack[vt])
        return dict(train=np.sort(tr), val=np.sort(va), test=np.sort(te), note=note)
    if paper == "graphids" and proto == "time":
        if ts is None:
            raise ValueError("no timestamps (v2 file)")
        # GraphIDS _split_temporal -> _split_by_fraction: sorted by FLOW_START_MILLISECONDS, 80/10/10
        order = np.argsort(ts, kind="stable")
        a, b = int(0.8 * n), int(0.9 * n)
        # cut points as in GraphIDS _split_by_fraction (checked at 2feac6a); GraphIDS sorts with pandas' default
        # (not stable) sort, so rows with equal timestamps at a cut point may fall on the other side there
        note["ties_at_cuts"] = int(np.sum(ts[order[a - 1]] == ts[order[a:]]) + np.sum(ts[order[b - 1]] == ts[order[b:]]))
        return dict(train=np.sort(order[:a]), val=np.sort(order[a:b]), test=np.sort(order[b:]), note=note)
    if paper == "anomale" and proto == "own":
        strat = np.char.add(np.char.add(attack.astype(str), " "), y.astype(str))  # stratify=[Attack, Label]
        tr, te = train_test_split(np.arange(n), test_size=0.3, random_state=seed, stratify=strat)
        return dict(train=np.sort(tr), val=np.array([], dtype=np.int64), test=np.sort(te), note=note)
    if paper == "egraphsage" and proto == "own":
        tr, te = train_test_split(np.arange(n), test_size=0.3, random_state=seed, stratify=y)
        return dict(train=np.sort(tr), val=np.array([], dtype=np.int64), test=np.sort(te), note=note)
    if paper == "flowtransformer" and proto in ("own_last", "last10"):
        share = cfg["own_share"][name] if proto == "own_last" else 0.10
        k = int(n * share)  # FlowTransformer: eval_n = int(len(dataset) * evaluation_percent); last eval_n rows
        return dict(train=np.arange(n - k), val=np.array([], dtype=np.int64), test=np.arange(n - k, n), note=note)
    if paper == "flowtransformer" and proto == "random10":
        rng = np.random.default_rng(seed)
        te = np.sort(rng.choice(n, size=int(n * 0.10), replace=False))
        tr = np.setdiff1d(np.arange(n), te)
        return dict(train=tr, val=np.array([], dtype=np.int64), test=te, note=note)
    if proto in ("host", "ctrl"):
        tr_g, te_g = group_split(y, g, seed, test_size=test)
        if proto == "host":
            tr, te = tr_g, te_g
        else:
            tr, te, capped = matched_idx(y, tr_g, te_g, seed, test_size=test)
            note["capped"] = bool(capped)
        val_share = cfg["val"] / (1.0 - test) if cfg["val"] > 0 else 0.0  # GraphIDS: 10% of all = 1/9 of non-test
        tr, va, how = val_split(tr, attack, val_share, seed)
        note["val_stratified_by"] = how
        return dict(train=tr, val=va, test=np.sort(te), note=note)
    raise ValueError(f"protocol {proto} not defined for {paper}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", required=True, choices=sorted(PAPERS))
    ap.add_argument("--csv", required=True)
    ap.add_argument("--name", required=True, help="dataset name as the paper's code calls it")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", default="0-9")
    ap.add_argument("--protocols", default=None, help="comma list; default: all of the paper's")
    a = ap.parse_args()
    cfg = PAPERS[a.paper]
    lo, _, hi = a.seeds.partition("-")
    seeds = list(range(int(lo), int(hi or lo) + 1))
    protocols = a.protocols.split(",") if a.protocols else cfg["protocols"]
    out = Path(a.out) / a.paper / a.name
    out.mkdir(parents=True, exist_ok=True)

    t0 = time.time()
    df = pd.read_csv(a.csv, engine="pyarrow")
    df.columns = [c.strip() for c in df.columns]
    n_all = len(df)
    print(f"read {a.csv}: {n_all} rows, {df.shape[1]} columns, {time.time() - t0:.0f} s", flush=True)
    feat = [c for c in df.columns if c not in ID_COLS and c != "Attack"]  # includes Label
    h_all = pd.util.hash_pandas_object(df[feat], index=False).to_numpy()
    y_all = df["Label"].astype(int).to_numpy()
    atk_all = df["Attack"].astype(str).to_numpy()
    g_all = pd.factorize(df["IPV4_SRC_ADDR"].astype(str))[0]
    ts_all = df[TS].to_numpy() if TS in df.columns else None
    csv_md5 = md5_of(a.csv)
    frac = cfg["frac"].get(a.name)
    log = open(Path(a.out) / "splits.jsonl", "a")

    def sample_rows(seed):
        if frac is None:
            return np.arange(n_all)
        rs = seed if cfg["frac_seed"] == "run" else cfg["frac_seed"]
        s = df[["Attack"]].groupby(by="Attack").sample(frac=frac, random_state=rs)  # the papers' own call
        return s.index.to_numpy()  # row order as the papers' frame has it after sampling

    for proto in protocols:
        run_seeds = list(seeds)
        if proto.startswith("own") and cfg["own_seed"] is not None and cfg["own_seed"] not in run_seeds:
            run_seeds = [cfg["own_seed"]] + run_seeds
        if proto in ("own_last", "last10"):
            run_seeds = [0]  # deterministic
        for seed in run_seeds:
            rows = sample_rows(seed)
            y, atk, g = y_all[rows], atk_all[rows], g_all[rows]
            ts = None if ts_all is None else ts_all[rows]
            rec = dict(paper=a.paper, file=a.name, protocol=proto, seed=seed, csv_md5=csv_md5,
                       rows_in_file=n_all, rows_after_sampling=int(len(rows)))
            try:
                s = make_splits(a.paper, a.name, cfg, y, atk, g, ts, seed, proto)
            except ValueError as e:
                rec["status"] = f"not applicable: {e}"
                log.write(json.dumps(rec) + "\n"); log.flush()
                print(proto, seed, rec["status"], flush=True)
                continue
            # positions in the sampled frame -> row indices of the CSV
            tr, va, te = rows[s["train"]], rows[s["val"]], rows[s["test"]]
            tf_mask = ~np.isin(h_all[te], h_all[tr])
            te_tf = te[tf_mask]
            fam_tr = set(np.unique(atk_all[tr]))
            unseen = sorted(set(np.unique(atk_all[te])) - fam_tr)
            path = out / f"{proto}_s{seed}.npz"
            buf = io.BytesIO()
            np.savez_compressed(buf, train=tr.astype(np.int64), val=va.astype(np.int64),
                                test=te.astype(np.int64), test_tf=te_tf.astype(np.int64))
            path.write_bytes(buf.getvalue())
            rec.update(status="ok", npz=str(path), npz_md5=md5_of(path), note=s["note"],
                       train=side_stats(tr, y_all, atk_all, g_all), val=side_stats(va, y_all, atk_all, g_all),
                       test=side_stats(te, y_all, atk_all, g_all),
                       test_twin_share=round(float(1 - tf_mask.mean()), 6) if len(te) else None,
                       test_tf=side_stats(te_tf, y_all, atk_all, g_all),
                       test_families_unseen_in_train=unseen,
                       host_overlap_rows=round(float(np.isin(g_all[te], g_all[tr]).mean()), 6) if len(te) else None)
            log.write(json.dumps(rec) + "\n"); log.flush()
            print(f"{proto} s{seed}: train {len(tr)} val {len(va)} test {len(te)} twin {rec['test_twin_share']} "
                  f"unseen {len(unseen)} ({time.time() - t0:.0f} s)", flush=True)
    log.close()
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
