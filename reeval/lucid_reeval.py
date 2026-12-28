"""LUCID re-evaluation runner (amendment A9, 2026-12-01). Imports the released code (960ef78) and changes only the split.

Input: the code's step-1 output per trace (`<t>t-<n>n-<id>-preprocess.data`: a pickled list of (5-tuple, {window
start: packet matrix, 'label': 0/1})), produced by lucid_dataset_parser.py unchanged.

Per run (protocol, seed k):
  own   per trace: the code's balance_dataset -> its per-flow train_test_split 90/10 -> 90/10 for validation;
        traces combined with equal proportions (each part cut, by whole flows, to the smallest trace's fragment count)
  host  2018 trace only: Paper 2's group_split by the flow key's source address (10% of flows), validation 10% of the
        training flows; the CIC2017 own train/val parts added (equal proportions); test = held-out 2018 sources
  ctrl  as host with Paper 2's matched_idx (host's training size and class mix)
  time  per trace: flows by first fragment time; last 10% of fragments = test, last 10% of the rest = validation;
        a trace is used only if train and test each hold >= 5% DDoS fragments
Model: the code's Conv2DModel with the paper's configuration (k=64, h=3, lr 0.01, batch 2048), early stopping on
val_loss with patience 25, up to 1000 epochs; the final model is scored (the code keeps GridSearchCV's refit model).
Scores per test set (per trace and combined): accuracy, attack F1 (the paper's), macro F1, MCC, PR-AUC, TPR, FPR, on
all and on twin-free fragments (matrix + label not in training, by hash).

Usage:
  python lucid_reeval.py --lucid ~/lucid-ddos --trace CIC2017=/data/lucid/cic2017/100t-100n-DOS2017-preprocess.data \
      --trace CSE2018=/data/lucid/cse2018/100t-100n-DOS2018-preprocess.data --host-trace CSE2018 \
      --proto own --seed 0 --out ~/lucid_runs
  --smoke caps every trace at 2,000 flows and 3 epochs (pipeline test only; results not used).
"""
import argparse
import hashlib
import json
import os
import pickle
import random
import sys
import time

import numpy as np

T_WINDOW, N_PKTS = 100, 100
CFG = dict(kernels=64, kernel_rows=3, learning_rate=0.01, batch_size=2048, patience=25, epochs=1000)


def seed_all(k):
    os.environ["PYTHONHASHSEED"] = str(k)
    random.seed(k)
    np.random.seed(k)
    import tensorflow as tf
    tf.random.set_seed(k)


def frag_count(flows):
    return sum(len(f[1]) - 1 for f in flows)


def cut_to(flows, n_frag, rng):
    """Random whole flows until n_frag fragments (equal proportions across traces)."""
    if frag_count(flows) <= n_frag:
        return list(flows)
    out, c = [], 0
    for i in rng.permutation(len(flows)):
        if c >= n_frag:
            break
        out.append(flows[i])
        c += len(flows[i][1]) - 1
    return out


def first_time(flow):
    return min(k for k in flow[1] if k != "label")


def group_split(y, g, seed, test_size):
    """Paper 2's group_split (src/ids_lf.py split_idx, mode='group'), unchanged."""
    ug, inv = np.unique(g, return_inverse=True)
    if len(ug) < 20:
        raise ValueError(f"only {len(ug)} source hosts: grouped split is degenerate")
    rng = np.random.default_rng(seed)
    n, cnt, atk_cnt = len(y), np.bincount(inv), np.bincount(inv, weights=y)
    for _ in range(200):
        order = rng.permutation(len(ug))
        te_g, tot = np.zeros(len(ug), bool), 0
        for i in order:
            if tot >= test_size * n:
                break
            te_g[i] = True
            tot += cnt[i]
        ta, tb = atk_cnt[te_g].sum(), (cnt[te_g] - atk_cnt[te_g]).sum()
        tot_a, tot_b = atk_cnt.sum(), (cnt - atk_cnt).sum()
        if min(ta, tot_a - ta) >= 0.05 * tot_a and min(tb, tot_b - tb) >= 0.05 * tot_b:
            m = te_g[inv]
            return np.where(~m)[0], np.where(m)[0], int(len(ug))
    raise ValueError("no acceptable grouped split found")


def matched_idx(y, tr_g, te_g, seed, test_size):
    """Paper 2's matched random control (reeval/prep_splits.py matched_idx), unchanged."""
    from sklearn.model_selection import train_test_split as tts
    ptr, pte = tts(np.arange(len(y)), test_size=test_size, stratify=y, random_state=seed)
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


def to_arrays(L, flows):
    X, y, _ = L.dataset_to_list_of_fragments(flows)
    mins, maxs = L.static_min_max(time_window=T_WINDOW)
    Xn = np.array(L.normalize_and_padding(X, mins, maxs, N_PKTS), dtype=np.float64)
    return Xn.reshape(Xn.shape + (1,)), np.array(y, dtype=int)


def row_hashes(X, y):
    return np.array([hashlib.blake2b(X[i].tobytes() + bytes([y[i]]), digest_size=8).hexdigest() for i in range(len(y))])


def scores(y, p):
    from sklearn.metrics import accuracy_score, average_precision_score, f1_score, matthews_corrcoef
    pred = (p > 0.5).astype(int)
    tp, fn = int(((pred == 1) & (y == 1)).sum()), int(((pred == 0) & (y == 1)).sum())
    fp, tn = int(((pred == 1) & (y == 0)).sum()), int(((pred == 0) & (y == 0)).sum())
    out = {"n": int(len(y)), "n_attack": int(y.sum()), "accuracy": float(accuracy_score(y, pred)),
           "f1": float(f1_score(y, pred, zero_division=0)),
           "f1_macro": float(f1_score(y, pred, average="macro", zero_division=0)),
           "mcc": float(matthews_corrcoef(y, pred)), "tpr": tp / max(tp + fn, 1), "fpr": fp / max(fp + tn, 1)}
    if 0 < y.sum() < len(y):
        out["pr_auc"] = float(average_precision_score(y, p))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lucid", required=True)
    ap.add_argument("--trace", action="append", required=True, help="NAME=path to the step-1 .data file")
    ap.add_argument("--host-trace", default="CSE2018")
    ap.add_argument("--proto", choices=["own", "host", "ctrl", "time"], required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    tag = f"{a.proto}_s{a.seed}"
    os.makedirs(a.out, exist_ok=True)
    done = os.path.join(a.out, f"{tag}.done")
    if os.path.exists(done):
        print(f"{tag}: already done")
        return
    sys.path.insert(0, os.path.expanduser(a.lucid))
    import lucid_dataset_parser as P                       # the code's own functions (module seeds itself on import)
    import util_functions as U
    from lucid_cnn import Conv2DModel
    import tensorflow as tf

    class L:                                               # the code's functions used here
        balance_dataset, train_test_split = P.balance_dataset, P.train_test_split
        dataset_to_list_of_fragments = P.dataset_to_list_of_fragments
        normalize_and_padding, static_min_max = U.normalize_and_padding, U.static_min_max
    assert abs(U.TRAIN_SIZE - 0.9) < 1e-9

    seed_all(a.seed)                                       # after the imports, which seed with the code's SEED = 1
    rng = np.random.default_rng(a.seed)
    traces = {}
    for t in a.trace:
        name, path = t.split("=", 1)
        with open(os.path.expanduser(path), "rb") as f:
            flows = pickle.load(f)
        if a.smoke:
            flows = flows[:1000] + flows[-1000:]
        traces[name] = flows
    rec = {"tag": tag, "proto": a.proto, "seed": a.seed, "cfg": CFG, "smoke": a.smoke, "traces": {}, "notes": []}

    parts = {}                                             # name -> (train, val, test) lists of flows
    for name, flows in traces.items():
        bal, nb, nd = L.balance_dataset(list(flows))       # the code's balancing (random.shuffle, seeded)
        rec["traces"][name] = {"flows_raw": len(flows), "flows_balanced": len(bal), "frag_benign": nb, "frag_ddos": nd}
        if a.proto == "time":
            bal.sort(key=first_time)
            tot, acc, cut = frag_count(bal), 0, len(bal)
            for i in range(len(bal) - 1, -1, -1):          # last 10% of fragments -> test
                acc += len(bal[i][1]) - 1
                if acc >= 0.1 * tot:
                    cut = i
                    break
            rest, te = bal[:cut], bal[cut:]
            tot2, acc, cut2 = frag_count(rest), 0, len(rest)
            for i in range(len(rest) - 1, -1, -1):
                acc += len(rest[i][1]) - 1
                if acc >= 0.1 * tot2:
                    cut2 = i
                    break
            tr, va = rest[:cut2], rest[cut2:]

            def ddos_share(fl):
                fr = frag_count(fl)
                return sum(len(f[1]) - 1 for f in fl if f[1]["label"] > 0) / max(fr, 1)
            sh = {"train": ddos_share(tr), "test": ddos_share(te)}
            rec["traces"][name]["time_ddos_share"] = sh
            if min(sh.values()) < 0.05:
                rec["notes"].append(f"time not applicable on {name}: DDoS share {sh}")
                continue
            parts[name] = (tr, va, te)
        elif a.proto in ("host", "ctrl") and name == a.host_trace:
            y = np.array([int(f[1]["label"] > 0) for f in bal])
            g = np.array([f[0][0] for f in bal])           # source address of the flow key
            try:
                tr_g, te_g, n_src = group_split(y, g, a.seed, test_size=0.1)
            except ValueError as e:                        # A9: report as not applicable, with the reason
                rec["notes"].append(f"{a.proto} not applicable on {name}: {e} "
                                    f"(attack sources {len(set(g[y == 1]))})")
                rec["status"] = "not applicable"
                json.dump(rec, open(os.path.join(a.out, f"{tag}.json"), "w"), indent=1)
                print("NOT APPLICABLE " + json.dumps(rec["notes"]))
                return
            rec["traces"][name].update(n_sources=n_src, n_attack_sources=int(len(set(g[y == 1]))))
            if a.proto == "ctrl":
                tr_i, te_i, capped = matched_idx(y, tr_g, te_g, a.seed, test_size=0.1)
                rec["traces"][name]["capped"] = bool(capped)
            else:
                tr_i, te_i = tr_g, te_g
            rec["traces"][name]["test_sources"] = sorted(set(g[te_i]))[:50]
            perm = rng.permutation(tr_i)
            n_val = int(round(0.1 * len(perm)))
            parts[name] = ([bal[i] for i in perm[n_val:]], [bal[i] for i in perm[:n_val]], [bal[i] for i in te_i])
        else:
            tr, te = L.train_test_split(bal, train_size=U.TRAIN_SIZE, shuffle=True)   # per flow, the code's
            tr, va = L.train_test_split(tr, train_size=U.TRAIN_SIZE, shuffle=True)
            parts[name] = (tr, va, te)
    if not parts:
        rec["status"] = "not applicable"
        json.dump(rec, open(os.path.join(a.out, f"{tag}.json"), "w"), indent=1)
        print(json.dumps(rec))
        return

    # equal proportions: train and val cut to the smallest trace's fragment count (test kept per trace, cut likewise
    # for own; host/ctrl/time tests are kept whole: they are the protocol's test sides)
    names = sorted(parts)
    eq = {j: min(frag_count(parts[n][j]) for n in names) for j in (0, 1, 2)}
    for n in names:
        tr, va, te = parts[n]
        te_keep = cut_to(te, eq[2], rng) if a.proto == "own" else te
        if a.proto in ("host", "ctrl") and n != a.host_trace:
            te_keep = []                                   # CIC2017's own test is not a host/ctrl test side
        parts[n] = (cut_to(tr, eq[0], rng), cut_to(va, eq[1], rng), te_keep)
        rec["traces"][n].update(frag_train=frag_count(parts[n][0]), frag_val=frag_count(parts[n][1]),
                                frag_test=frag_count(parts[n][2]))

    Xtr, ytr = to_arrays(L, [f for n in names for f in parts[n][0]])
    Xva, yva = to_arrays(L, [f for n in names for f in parts[n][1]])
    perm = np.random.default_rng(a.seed).permutation(len(ytr))
    Xtr, ytr = Xtr[perm], ytr[perm]
    train_hash = set(row_hashes(Xtr, ytr))
    rec["n_train"], rec["n_val"] = int(len(ytr)), int(len(yva))

    t0 = time.time()
    model = Conv2DModel("LUCID-reeval", Xtr.shape[1:], Xtr.shape[2], kernels=CFG["kernels"],
                        kernel_rows=CFG["kernel_rows"], learning_rate=CFG["learning_rate"])
    es = tf.keras.callbacks.EarlyStopping(monitor="val_loss", mode="min", verbose=1, patience=CFG["patience"])
    hist = model.fit(Xtr, ytr, batch_size=CFG["batch_size"], epochs=3 if a.smoke else CFG["epochs"],
                     validation_data=(Xva, yva), callbacks=[es], verbose=2)
    rec["epochs_run"], rec["train_seconds"] = len(hist.history["loss"]), round(time.time() - t0, 1)
    rec["final_val_loss"] = float(hist.history["val_loss"][-1])

    rec["test"] = {}
    tests = {n: parts[n][2] for n in names if parts[n][2]}
    allX, ally, allp = [], [], []
    for n, fl in tests.items():
        X, y = to_arrays(L, fl)
        p = model.predict(X, batch_size=2048).ravel()
        tf_mask = ~np.isin(row_hashes(X, y), list(train_hash))
        rec["test"][n] = {"all": scores(y, p), "twin_free": scores(y[tf_mask], p[tf_mask]) if tf_mask.any() else None,
                          "twin_share": float(1 - tf_mask.mean())}
        allX.append(tf_mask), ally.append(y), allp.append(p)
        np.savez_compressed(os.path.join(a.out, f"{tag}_{n}_scores.npz"), y=y, p=p, twin_free=tf_mask)
    if len(tests) > 1:
        y, p, m = np.concatenate(ally), np.concatenate(allp), np.concatenate(allX)
        rec["test"]["combined"] = {"all": scores(y, p), "twin_free": scores(y[m], p[m]), "twin_share": float(1 - m.mean())}
    rec["status"] = "done"
    json.dump(rec, open(os.path.join(a.out, f"{tag}.json"), "w"), indent=1)
    with open(os.path.join(a.out, "runs.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    if not a.smoke:
        open(done, "w").close()
    print("DONE " + json.dumps({k: rec[k] for k in ("tag", "epochs_run", "train_seconds")}) + " " +
          " | ".join(f"{n} F1 {v['all']['f1']:.4f} MCC {v['all']['mcc']:.4f}" for n, v in rec["test"].items()))


if __name__ == "__main__":
    main()
