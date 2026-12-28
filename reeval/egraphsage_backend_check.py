"""Check that the plain-PyTorch E-GraphSAGE layers compute the same function as the notebook's DGL layers.
Run on ids-reeval (CPU; venv-anomale has dgl 2.1.0 + torch 2.1.2):
  PYTHONHASHSEED=0 ~/reeval/venv-anomale/bin/python ~/reeval/egraphsage_backend_check.py \
      --csv ~/reeval/nf/NF-ToN-IoT/NF-ToN-IoT.csv --split ~/reeval/splits/egraphsage/NF-ToN-IoT/own_s123.npz
Uses 2% of the split's train and test rows (real columns). Checks:
  1. graph: dgl.from_networkx (the notebook's call) and our networkx-only edge lists give the same nodes, edges,
     edge order and edge attributes;
  2. forward and backward: with the same weights, both models give the same edge scores and parameter gradients;
  3. training: from the same initial weights and seed, 50 full-graph Adam steps give the same losses;
  4. test pass in train mode (as in the notebook): the same predictions.
"""
import argparse
import os
import sys
import tempfile

import numpy as np
import torch as th
import torch.nn.functional as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import egraphsage_reeval as E  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--csv", required=True)
ap.add_argument("--split", required=True)
a = ap.parse_args()

import dgl  # noqa: E402

z = np.load(a.split); rng = np.random.default_rng(0)
mini = os.path.join(tempfile.mkdtemp(), "mini.npz")
tr = np.sort(rng.choice(z["train"], len(z["train"]) // 50, replace=False))
te = np.sort(rng.choice(z["test"], len(z["test"]) // 50, replace=False))
np.savez(mini, train=tr, val=np.array([], dtype=np.int64), test=te, test_tf=np.intersect1d(te, z["test_tf"]))
X_train, X_test, cols, _ = E.load(a.csv, mini, 0)
print("mini split: train", len(tr), "test", len(te), "features", cols)
ok = {}

# 1. graph construction
for nm, X in (("train", X_train), ("test", X_test)):
    G = E.nx_graph(X)
    D = dgl.from_networkx(G, edge_attrs=['h', 'label', 'row'])
    A = E.to_arrays(G)
    s, d = D.edges()
    ok[f"1. {nm} graph: same node count, edges, order and attributes"] = (
        D.num_nodes() == A["n"] and th.equal(s, A["src"]) and th.equal(d, A["dst"])
        and th.equal(D.edata['h'].float(), A["h"]) and th.equal(D.edata['label'], A["label"])
        and np.array_equal(D.edata['row'].numpy(), A["row"]))
    if nm == "train":
        A_tr = A
    else:
        A_te = A

# 2. forward / backward with identical weights
g_d, nf, ef = E.make_graph("dgl", A_tr, "cpu")
g_t, _, _ = E.make_graph("torch", A_tr, "cpu")
th.manual_seed(1)
m_d = E.build_model("dgl", nf.shape[2], 128, nf.shape[2], F.relu, 0.2)
m_t = E.build_model("torch", nf.shape[2], 128, nf.shape[2], F.relu, 0.2)
m_t.load_state_dict(m_d.state_dict())
m_d.eval(); m_t.eval()
o_d, o_t = m_d(g_d, nf, ef), m_t(g_t, nf, ef)
lab = A_tr["label"]
F.cross_entropy(o_d, lab).backward(); F.cross_entropy(o_t, lab).backward()
gd = {k: p.grad for k, p in m_d.named_parameters()}
gmax = max((gd[k] - p.grad).abs().max().item() for k, p in m_t.named_parameters())
ok["2. forward: same edge scores (max abs diff < 1e-5)"] = (o_d - o_t).abs().max().item() < 1e-5
ok["2. backward: same gradients (max abs diff < 1e-5)"] = gmax < 1e-5
print("   forward max diff", (o_d - o_t).abs().max().item(), "gradient max diff", gmax)

# 3. 50 training steps from the same start, same dropout seed
losses = {}
for b, g in (("dgl", g_d), ("torch", g_t)):
    m = E.build_model(b, nf.shape[2], 128, nf.shape[2], F.relu, 0.2)
    m.load_state_dict(m_d.state_dict() if b == "dgl" else m_d.state_dict())
    th.manual_seed(7)
    opt = th.optim.Adam(m.parameters()); m.train(); L = []
    for _ in range(50):
        loss = F.cross_entropy(m(g, nf, ef), lab); opt.zero_grad(); loss.backward(); opt.step(); L.append(loss.item())
    losses[b] = np.array(L)
    if b == "dgl":
        m_dtrained = m
    else:
        m_ttrained = m
rel = np.max(np.abs(losses["dgl"] - losses["torch"]) / np.abs(losses["dgl"]))
print("   float32: losses dgl", losses["dgl"][[0, 9, 49]].round(6), "torch", losses["torch"][[0, 9, 49]].round(6),
      "max rel diff", rel, "(reported; rounding order differs)")

# 3b. the same 50 steps in float64, where rounding is ~1e-16: the two must agree to near machine precision
#     if they compute the same function. Also the original's own float32-vs-float64 drift, for scale.
l64 = {}
for b, g in (("dgl", g_d), ("torch", g_t)):
    m = E.build_model(b, nf.shape[2], 128, nf.shape[2], F.relu, 0.2)
    m.load_state_dict(m_d.state_dict()); m.double()
    th.manual_seed(7)
    opt = th.optim.Adam(m.parameters()); m.train(); L = []
    for _ in range(50):
        loss = F.cross_entropy(m(g, nf.double(), ef.double()), lab); opt.zero_grad(); loss.backward(); opt.step()
        L.append(loss.item())
    l64[b] = np.array(L)
rel64 = np.max(np.abs(l64["dgl"] - l64["torch"]) / np.abs(l64["dgl"]))
drift = np.max(np.abs(losses["dgl"] - l64["dgl"]) / np.abs(l64["dgl"]))
ok["3. training in float64: same 50 losses (max relative diff < 1e-9)"] = rel64 < 1e-9
print("   float64: max rel diff dgl vs torch", rel64, "| original DGL float32 vs float64 drift", drift)

# 4. test pass in train mode with the same dropout seed
gt_d, nft, eft = E.make_graph("dgl", A_te, "cpu")
gt_t, _, _ = E.make_graph("torch", A_te, "cpu")
with th.no_grad():
    th.manual_seed(11); p_d = m_dtrained(gt_d, nft, eft).argmax(1)
    th.manual_seed(11); p_t = m_ttrained(gt_t, nft, eft).argmax(1)
agree = (p_d == p_t).float().mean().item()
ok["4. test predictions agree on >= 99.9% of edges"] = agree >= 0.999
print("   test prediction agreement", agree)

for k, v in ok.items():
    print("OK  " if v else "FAIL", k)
print("BACKEND CHECK", "PASSED" if all(ok.values()) else "FAILED")
