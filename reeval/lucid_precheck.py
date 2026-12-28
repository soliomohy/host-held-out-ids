"""LUCID pre-run check (A9, 2026-12-01). Describes the step-1 data and which protocols A9's rules allow; trains nothing.

For each trace: flows and fragments by label, distinct flow-key sources (all / attack / benign) and the sources
holding most benign fragments, the first-fragment time range, and what the code's balance_dataset keeps.
Then, with the runner's own rules and seeds 0-9 (no model):
  host/ctrl  the code's balance + Paper 2's group_split on the host trace: applicable or not, with the reason
  time       per trace: DDoS share of the training and test sides after the time cut (>= 5% on both, A9)
Gate (a stop-and-look rule for the queue, not a scoring rule): precheck.json gets "ok": true only if every trace has
both classes and at least MIN_FRAG fragments per class after balancing. If not, nothing is trained; we decide (by a
dated amendment) before any run.

Usage (on the VM, lucid env):
  python lucid_precheck.py --lucid ~/reeval/lucid-ddos --trace CIC2017=... --trace CSE2018=... --host-trace CSE2018 \
      --out ~/lucid_runs/precheck.json
"""
import argparse
import collections
import json
import os
import pickle
import random
import sys

import numpy as np

MIN_FRAG = 1000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lucid", required=True)
    ap.add_argument("--trace", action="append", required=True)
    ap.add_argument("--host-trace", default="CSE2018")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", type=int, default=10)
    a = ap.parse_args()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.expanduser(a.lucid))
    import lucid_dataset_parser as P
    from lucid_reeval import first_time, frag_count, group_split

    rep = {"min_frag": MIN_FRAG, "traces": {}, "ok": True, "problems": []}
    for t in a.trace:
        name, path = t.split("=", 1)
        with open(os.path.expanduser(path), "rb") as f:
            flows = pickle.load(f)
        lab = np.array([int(fl[1]["label"] > 0) for fl in flows])
        nfr = np.array([len(fl[1]) - 1 for fl in flows])
        src = np.array([fl[0][0] for fl in flows])
        ben_by_src = collections.Counter()
        for s, l, n in zip(src, lab, nfr):
            if l == 0:
                ben_by_src[s] += int(n)
        tb = sum(ben_by_src.values())
        times = [first_time(fl) for fl in flows]
        R = {"flows": int(len(flows)), "flows_ddos": int(lab.sum()), "flows_benign": int((lab == 0).sum()),
             "frag_ddos": int(nfr[lab == 1].sum()), "frag_benign": int(nfr[lab == 0].sum()),
             "sources": int(len(set(src))), "sources_attack": int(len(set(src[lab == 1]))),
             "sources_benign": int(len(set(src[lab == 0]))),
             "top_benign_sources": [[str(s), n, round(n / max(tb, 1), 4)] for s, n in ben_by_src.most_common(5)],
             "first_time_range": [float(min(times)), float(max(times))] if times else None}
        random.seed(0)
        bal, nb, nd = P.balance_dataset(list(flows))
        R["balanced_seed0"] = {"flows": len(bal), "frag_benign": nb, "frag_ddos": nd}
        if min(nb, nd) < MIN_FRAG:
            rep["ok"] = False
            rep["problems"].append(f"{name}: after balancing {nb} benign / {nd} DDoS fragments (< {MIN_FRAG})")

        time_sh = []
        for k in range(a.seeds):                        # the runner's time cut, after the code's balance with seed k
            random.seed(k)
            b, _, _ = P.balance_dataset(list(flows))
            b.sort(key=first_time)
            tot, acc, cut = frag_count(b), 0, len(b)
            for i in range(len(b) - 1, -1, -1):
                acc += len(b[i][1]) - 1
                if acc >= 0.1 * tot:
                    cut = i
                    break
            rest, te = b[:cut], b[cut:]
            tot2, acc, cut2 = frag_count(rest), 0, len(rest)
            for i in range(len(rest) - 1, -1, -1):
                acc += len(rest[i][1]) - 1
                if acc >= 0.1 * tot2:
                    cut2 = i
                    break
            tr = rest[:cut2]
            sh = lambda fl: sum(len(f[1]) - 1 for f in fl if f[1]["label"] > 0) / max(frag_count(fl), 1)
            time_sh.append([round(sh(tr), 4), round(sh(te), 4)])
        R["time_ddos_share_train_test"] = time_sh
        R["time_applicable_seeds"] = int(sum(min(x) >= 0.05 for x in time_sh))

        if name == a.host_trace:
            host = []
            for k in range(a.seeds):
                random.seed(k)
                b, _, _ = P.balance_dataset(list(flows))
                y = np.array([int(f[1]["label"] > 0) for f in b])
                g = np.array([f[0][0] for f in b])
                try:
                    tr_g, te_g, n_src = group_split(y, g, k, test_size=0.1)
                    host.append({"seed": k, "applicable": True, "sources": n_src,
                                 "test_flows": int(len(te_g)), "test_ddos_share": round(float(y[te_g].mean()), 4)})
                except ValueError as e:
                    host.append({"seed": k, "applicable": False, "reason": str(e),
                                 "attack_sources": int(len(set(g[y == 1]))), "sources": int(len(set(g)))})
            R["host"] = host
        rep["traces"][name] = R
        print(f"== {name}: {R['flows']} flows ({R['flows_ddos']} DDoS), fragments {R['frag_benign']} benign / "
              f"{R['frag_ddos']} DDoS; sources {R['sources']} (attack {R['sources_attack']}, benign "
              f"{R['sources_benign']}); balanced (seed 0): {nb} / {nd}")
        print(f"   top benign sources (fragments, share): {R['top_benign_sources']}")
        print(f"   time: applicable in {R['time_applicable_seeds']}/{a.seeds} seeds; DDoS share train/test seed 0 "
              f"{time_sh[0]}")
        if "host" in R:
            n_ok = sum(h["applicable"] for h in R["host"])
            print(f"   host/ctrl: applicable in {n_ok}/{a.seeds} seeds" +
                  ("" if n_ok == a.seeds else f"; e.g. {next(h for h in R['host'] if not h['applicable'])}"))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(rep, open(a.out, "w"), indent=1)
    print(("OK" if rep["ok"] else "STOP: " + "; ".join(rep["problems"])) + f" -> {a.out}")


if __name__ == "__main__":
    main()
