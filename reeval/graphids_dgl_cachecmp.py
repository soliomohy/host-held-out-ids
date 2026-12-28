"""A10b check (draft, 2026-12-02): does the patched file mode build the same data as the dgl code's own split?
Compares two dgl caches (<dir>/graph_data/<name>_0_2/{train_benign,val,test}): per part, the number of nodes and
edges, and the multiset of (edge feature row, label) (rows sorted the same way on both sides, then compared exactly),
and the sorted degree sequences. Row order and node numbering are not compared: the split file lists rows in CSV
order, so rows with equal FLOW_START_MILLISECONDS may come out of the code's (unstable) time sort in another order,
which also renumbers nodes. Exit 0 only if every part matches.
Usage: python graphids_dgl_cachecmp.py /opt/reeval/dgl_data/s0 /opt/reeval/dgl_data/check_own_s0
"""
import os
import sys

import re

import numpy as np

NAME = "NF-CSE-CIC-IDS2018-v3_0_2"


def load(d, part):
    p = os.path.join(d, "graph_data", NAME, part)
    meta = open(os.path.join(p, "metadata.yaml")).read()  # save_graph's own text: "nodes:\n    - num: N"
    x = np.load(os.path.join(p, "edge_features.npy"))
    y = np.load(os.path.join(p, "labels.npy"))
    e = np.load(os.path.join(p, "edges.npy"))
    return int(re.search(r"nodes:\s*-\s*num:\s*(\d+)", meta).group(1)), x, y, e


def canon(x, y):
    m = np.column_stack([x.astype(np.float64), y.astype(np.float64)])
    return m[np.lexsort(m.T[::-1])]


def degrees(e, n):
    return np.sort(np.bincount(e.ravel(), minlength=n))


def main():
    a, b = sys.argv[1], sys.argv[2]
    ok = True
    for part in ("train_benign", "val", "test"):
        na, xa, ya, ea = load(a, part)
        nb, xb, yb, eb = load(b, part)
        r = {"nodes": na == nb, "edges": len(ya) == len(yb) and xa.shape == xb.shape,
             "labels": int(ya.sum()) == int(yb.sum())}
        if r["edges"]:
            r["rows (features, label)"] = bool(np.array_equal(canon(xa, ya), canon(xb, yb)))
            r["degree sequence"] = bool(na == nb and np.array_equal(degrees(ea, na), degrees(eb, nb)))
        print(part, f"nodes {na}/{nb} edges {len(ya)}/{len(yb)} attacks {int(ya.sum())}/{int(yb.sum())}", r, flush=True)
        ok &= all(r.values())
    print("CACHE CHECK", "OK" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
