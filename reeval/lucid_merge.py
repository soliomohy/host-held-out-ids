"""Merge the step-1 outputs of split parsing into one flow list (A9 note, 2026-12-01).

Each input .data file is the code's pickled list of (5-tuple, {window start: packet matrix, 'label': 0/1}). The same
connection can appear in several pieces, keyed in either direction (the parser keys a flow by its first packet's
direction within a piece). Entries are merged on the connection (5-tuple or its reverse): window dicts are united,
the first-seen orientation is kept. Labels come from address pairs in both directions, so they must agree; any
disagreement is counted and reported (the merge stops if there is any, since it would mean a labelling problem).
A window start seen twice for one connection (impossible for non-overlapping pieces) is also counted and stops it.

Usage: python lucid_merge.py --out 100t-100n-DOS2018-preprocess.data batch_*/100t-100n-*-preprocess.data
"""
import argparse
import pickle
import sys


def rev(k):
    return (k[2], k[3], k[0], k[1], k[4])


def merge(lists):
    flows, index = [], {}                       # index: canonical key -> position in flows
    stats = {"entries_in": 0, "merged": 0, "label_conflicts": 0, "window_clashes": 0}
    for L in lists:
        for key, d in L:
            stats["entries_in"] += 1
            pos = index.get(key, index.get(rev(key)))
            if pos is None:
                index[key] = len(flows)
                flows.append((key, dict(d)))
                continue
            stats["merged"] += 1
            tgt = flows[pos][1]
            if tgt["label"] != d["label"]:
                stats["label_conflicts"] += 1
            for w, m in d.items():
                if w == "label":
                    continue
                if w in tgt:
                    stats["window_clashes"] += 1
                else:
                    tgt[w] = m
    return flows, stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("inputs", nargs="+")
    a = ap.parse_args()
    lists = []
    for p in sorted(a.inputs):
        with open(p, "rb") as f:
            lists.append(pickle.load(f))
        print(f"{p}: {len(lists[-1])} entries", flush=True)
    flows, st = merge(lists)
    n_frag = sum(len(d) - 1 for _, d in flows)
    n_ddos = sum(1 for _, d in flows if d["label"] > 0)
    print(f"merged: {st}; flows out {len(flows)} (DDoS {n_ddos}, benign {len(flows) - n_ddos}); fragments {n_frag}")
    if st["label_conflicts"] or st["window_clashes"]:
        sys.exit("label conflicts or window clashes: not written")
    with open(a.out, "wb") as f:
        pickle.dump(flows, f)
    print(f"written {a.out}")


if __name__ == "__main__":
    main()
