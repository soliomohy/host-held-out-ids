"""E-GraphSAGE re-evaluation (Lo et al., NOMS 2022; code e05eb74, netflow/ton-iot/unsw_ton_iot_binary_mean_agg.ipynb
and netflow/bot-iot/unsw_bot_iot_binary_mean_agg.ipynb), cell by cell, with these changes only:
  - rows: train and test rows come from our split file (CSV row indices) instead of train_test_split; "own" reproduces
    the notebook's split rows (prep_splits.py, random_state=123, stratify=label);
  - seeds: Python `random` (the per-row random source IP of cell 3), numpy and torch are seeded with --seed; the
    notebook sets none. PYTHONHASHSEED should be set to the seed as well: cell 17 builds the feature list from a
    set, whose order depends on it;
  - device: `.cuda()` replaced by --device;
  - backend: "dgl" runs the notebook's DGL classes verbatim; "torch" runs the same two layers written with plain
    PyTorch index operations (DGL's CUDA builds are only served from data.dgl.ai, which we do not use). The two
    are checked to compute the same function by egraphsage_backend_check.py before any run;
  - sklearn API: compute_class_weight takes keyword arguments in current scikit-learn (same computation);
  - bookkeeping: a "row" edge attribute keeps each flow's CSV row; the test predictions, the attack probability
    and the rows are saved, and scores are computed on all test edges and on twin-free edges.
Epochs: the notebooks loop `for epoch in range(1, 20000)` (ToN-IoT) and `range(1, 5500)` (BoT-IoT), i.e. 19999 and
5499 full-graph steps.
"""
import argparse
import json
import os
import random
import socket
import struct
import time
from pathlib import Path

import category_encoders as ce
import networkx as nx
import numpy as np
import pandas as pd
import torch as th
import torch.nn as nn
import torch.nn.functional as F
from sklearn import metrics
from sklearn.preprocessing import StandardScaler
from sklearn.utils import class_weight

EPOCHS = {"NF-ToN-IoT": 19999, "NF-BoT-IoT": 5499}


# ------------------------------------------------------------------ data (cells 1-25, 37-41)
def load(csv, split, seed):
    random.seed(seed)
    data = pd.read_csv(csv)                                                                     # cell 1
    data['IPV4_SRC_ADDR'] = data.IPV4_SRC_ADDR.apply(                                           # cell 3
        lambda x: socket.inet_ntoa(struct.pack('>I', random.randint(0xac100001, 0xac1f0001))))
    data['IPV4_SRC_ADDR'] = data.IPV4_SRC_ADDR.apply(str)                                       # cell 4
    data['L4_SRC_PORT'] = data.L4_SRC_PORT.apply(str)
    data['IPV4_DST_ADDR'] = data.IPV4_DST_ADDR.apply(str)
    data['L4_DST_PORT'] = data.L4_DST_PORT.apply(str)
    data['IPV4_SRC_ADDR'] = data['IPV4_SRC_ADDR'] + ':' + data['L4_SRC_PORT']                   # cell 5
    data['IPV4_DST_ADDR'] = data['IPV4_DST_ADDR'] + ':' + data['L4_DST_PORT']
    data.drop(columns=['L4_SRC_PORT', 'L4_DST_PORT'], inplace=True)                             # cell 6
    data.drop(columns=['Attack'], inplace=True)                                                 # cell 8
    data.rename(columns={"Label": "label"}, inplace=True)                                       # cell 9
    label = data.label                                                                          # cell 10
    data.drop(columns=['label'], inplace=True)                                                  # cell 11
    scaler = StandardScaler()                                                                   # cell 12
    data = pd.concat([data, label], axis=1)                                                     # cell 13

    z = np.load(split)                                                                          # cell 15 -> split file
    X_train, X_test = data.loc[z["train"]].copy(), data.loc[z["test"]].copy()
    y_train = label.loc[z["train"]]

    encoder = ce.TargetEncoder(cols=['TCP_FLAGS', 'L7_PROTO', 'PROTOCOL'])                      # cell 16
    encoder.fit(X_train, y_train)
    X_train = encoder.transform(X_train)
    cols_to_norm = list(set(list(X_train.iloc[:, 2:].columns)) - set(list(['label'])))          # cell 17
    X_train[cols_to_norm] = scaler.fit_transform(X_train[cols_to_norm])
    X_train['h'] = X_train[cols_to_norm].values.tolist()                                        # cell 19

    X_test = encoder.transform(X_test)                                                          # cell 37
    X_test[cols_to_norm] = scaler.transform(X_test[cols_to_norm])                               # cell 38
    X_test['h'] = X_test[cols_to_norm].values.tolist()                                          # cell 40
    X_train["row"], X_test["row"] = X_train.index.to_numpy(), X_test.index.to_numpy()          # bookkeeping
    return X_train, X_test, cols_to_norm, z["test_tf"]


def nx_graph(df):
    """Cells 20-21 / 41: undirected multigraph of IP:port nodes, then each edge in both directions."""
    G = nx.from_pandas_edgelist(df, "IPV4_SRC_ADDR", "IPV4_DST_ADDR", ['h', 'label', 'row'],
                                create_using=nx.MultiGraph())
    return G.to_directed()


def to_arrays(G):
    """Edge lists in the order dgl.from_networkx uses (nodes relabelled in sorted order, edges as networkx lists
    them). Checked against dgl.from_networkx by egraphsage_backend_check.py."""
    G = nx.convert_node_labels_to_integers(G, ordering="sorted")
    src, dst, h, lab, row = [], [], [], [], []
    for u, v, a in G.edges(data=True):
        src.append(u); dst.append(v); h.append(a['h']); lab.append(a['label']); row.append(a['row'])
    return dict(n=G.number_of_nodes(), src=th.tensor(src), dst=th.tensor(dst),
                h=th.tensor(np.asarray(h, dtype=np.float32)), label=th.tensor(lab), row=np.asarray(row))


# ------------------------------------------------------------------ model, DGL (cells 27-30, verbatim)
def dgl_classes():
    import dgl.function as fn

    class SAGELayer(nn.Module):
        def __init__(self, ndim_in, edims, ndim_out, activation):
            super(SAGELayer, self).__init__()
            ### force to outut fix dimensions
            self.W_msg = nn.Linear(ndim_in + edims, ndim_out)
            ### apply weight
            self.W_apply = nn.Linear(ndim_in + ndim_out, ndim_out)
            self.activation = activation

        def message_func(self, edges):
            return {'m': self.W_msg(th.cat([edges.src['h'], edges.data['h']], 2))}

        def forward(self, g_dgl, nfeats, efeats):
            with g_dgl.local_scope():
                g = g_dgl
                g.ndata['h'] = nfeats
                g.edata['h'] = efeats
                # Eq4
                g.update_all(self.message_func, fn.mean('m', 'h_neigh'))
                # Eq5
                g.ndata['h'] = F.relu(self.W_apply(th.cat([g.ndata['h'], g.ndata['h_neigh']], 2)))
                return g.ndata['h']

    class MLPPredictor(nn.Module):
        def __init__(self, in_features, out_classes):
            super().__init__()
            self.W = nn.Linear(in_features * 2, out_classes)

        def apply_edges(self, edges):
            h_u = edges.src['h']
            h_v = edges.dst['h']
            score = self.W(th.cat([h_u, h_v], 1))
            return {'score': score}

        def forward(self, graph, h):
            with graph.local_scope():
                graph.ndata['h'] = h
                graph.apply_edges(self.apply_edges)
                return graph.edata['score']

    return SAGELayer, MLPPredictor


# ------------------------------------------------------------------ model, plain PyTorch (same function)
class TorchGraph:
    """Stand-in for the DGL graph: edge endpoints and the two mean-aggregation matrices.
    A_n (nodes x nodes) and A_e (nodes x edges) hold 1/in-degree(v) for every edge u->v, so A_n @ x is the mean of
    x over v's in-neighbours (with multiplicity) and A_e @ e the mean of v's incoming edge features. Rows of nodes
    without in-edges are zero, as in DGL's fn.mean."""
    def __init__(self, n, src, dst):
        self.n, self.src, self.dst = n, src, dst
        dev = src.device
        self.in_deg = th.zeros(n, device=dev).index_add_(0, dst, th.ones_like(dst, dtype=th.float32))
        w = 1.0 / self.in_deg.double()[dst]     # weights in float64, rounded once to the run's precision
        e_idx = th.arange(len(src), device=dev)
        A_n = th.sparse_coo_tensor(th.stack([dst, src]), w, (n, n)).coalesce()
        A_e = th.sparse_coo_tensor(th.stack([dst, e_idx]), w, (n, len(src))).coalesce()
        self.A_n64, self.A_e64 = A_n, A_e
        self.A_n, self.A_e = A_n.float(), A_e.float()
        self.has_in = (self.in_deg > 0).float().view(-1, 1)
        self._agg_e = {}

    def mean_nodes(self, x):
        A = self.A_n64 if x.dtype == th.float64 else self.A_n
        return th.sparse.mm(A, x)

    def mean_edges(self, efeats):  # edge features are inputs (no gradient), so their mean is computed once
        key = (efeats.data_ptr(), tuple(efeats.shape), efeats.dtype)
        if key not in self._agg_e:
            A = self.A_e64 if efeats.dtype == th.float64 else self.A_e
            with th.no_grad():
                self._agg_e[key] = th.sparse.mm(A, efeats[:, 0, :])
        return self._agg_e[key]


class TorchSAGELayer(nn.Module):
    """The notebook's SAGELayer with the same parameters. Because W_msg is affine and fn.mean averages its outputs,
    mean_u W_msg([h_u, e_uv]) = W_msg([mean_u h_u, mean e_uv]) for every node with in-edges (the weights of a
    mean sum to 1, so the bias is kept); nodes without in-edges get 0, as in DGL. Same function, without one
    128-wide tensor per edge (which does not fit in 8 GB for 1.9 M edges)."""
    def __init__(self, ndim_in, edims, ndim_out, activation):
        super().__init__()
        self.W_msg = nn.Linear(ndim_in + edims, ndim_out)
        self.W_apply = nn.Linear(ndim_in + ndim_out, ndim_out)
        self.activation = activation

    def forward(self, g, nfeats, efeats):
        agg_h = g.mean_nodes(nfeats[:, 0, :])                                     # mean of in-neighbour features
        agg_e = g.mean_edges(efeats)                                              # mean of incoming edge features
        h_neigh = (self.W_msg(th.cat([agg_h, agg_e], 1)) * g.has_in.to(agg_h.dtype)).unsqueeze(1)  # Eq4 (mean of messages)
        return F.relu(self.W_apply(th.cat([nfeats, h_neigh], 2)))                 # Eq5


class TorchMLPPredictor(nn.Module):
    """W([h_u, h_v]) = W_u h_u + W_v h_v + b, computed per node and then picked per edge (same function)."""
    def __init__(self, in_features, out_classes):
        super().__init__()
        self.W = nn.Linear(in_features * 2, out_classes)
        self.d = in_features

    def forward(self, g, h):
        su = h @ self.W.weight[:, :self.d].t()
        sv = h @ self.W.weight[:, self.d:].t()
        return su[g.src] + sv[g.dst] + self.W.bias


def build_model(backend, ndim_in, ndim_out, edim, activation, dropout):
    Layer, Pred = dgl_classes() if backend == "dgl" else (TorchSAGELayer, TorchMLPPredictor)

    class SAGE(nn.Module):                                                                      # cell 27
        def __init__(self, ndim_in, ndim_out, edim, activation, dropout):
            super(SAGE, self).__init__()
            self.layers = nn.ModuleList()
            self.layers.append(Layer(ndim_in, edim, 128, activation))
            self.layers.append(Layer(128, edim, ndim_out, activation))
            self.dropout = nn.Dropout(p=dropout)

        def forward(self, g, nfeats, efeats):
            for i, layer in enumerate(self.layers):
                if i != 0:
                    nfeats = self.dropout(nfeats)
                nfeats = layer(g, nfeats, efeats)
            return nfeats.sum(1)

    class Model(nn.Module):                                                                     # cell 30
        def __init__(self, ndim_in, ndim_out, edim, activation, dropout):
            super().__init__()
            self.gnn = SAGE(ndim_in, ndim_out, edim, activation, dropout)
            self.pred = Pred(ndim_out, 2)

        def forward(self, g, nfeats, efeats):
            h = self.gnn(g, nfeats, efeats)
            return self.pred(g, h)

    return Model(ndim_in, ndim_out, edim, activation, dropout)


def make_graph(backend, A, device):
    """Graph + node features (ones, cell 23/41) + edge features, reshaped as in cells 29/42-43."""
    nf = th.ones(A["n"], 1, A["h"].shape[1])
    ef = A["h"].reshape(A["h"].shape[0], 1, A["h"].shape[1])
    if backend == "dgl":
        import dgl
        g = dgl.graph((A["src"], A["dst"]), num_nodes=A["n"]).to(device)
    else:
        g = TorchGraph(A["n"], A["src"].to(device), A["dst"].to(device))
    return g, nf.to(device), ef.to(device)


# ------------------------------------------------------------------ scoring
def scores(y, pred, prob):
    r = {"n": int(len(y)), "n_attack": int(y.sum()), "accuracy": float(metrics.accuracy_score(y, pred)),
         "f1_macro": float(metrics.f1_score(y, pred, average="macro", zero_division=0)),
         "f1_weighted": float(metrics.f1_score(y, pred, average="weighted", zero_division=0)),
         "precision_attack": float(metrics.precision_score(y, pred, zero_division=0)),
         "recall_attack": float(metrics.recall_score(y, pred, zero_division=0)),
         "mcc": float(metrics.matthews_corrcoef(y, pred))}
    if 0 < y.sum() < len(y):
        r["pr_auc"] = float(metrics.average_precision_score(y, prob))
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--epochs", type=int, default=0, help="0 = the notebook's count for this file")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--backend", choices=["dgl", "torch"], default="torch")
    a = ap.parse_args()
    name = Path(a.csv).stem
    epochs = a.epochs or EPOCHS[name]
    tag = Path(a.split).stem
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    random.seed(a.seed); np.random.seed(a.seed); th.manual_seed(a.seed)
    rec = {"paper": "egraphsage", "file": name, "split": a.split, "tag": tag, "seed": a.seed, "epochs": epochs,
           "backend": a.backend, "device": a.device, "pythonhashseed": os.environ.get("PYTHONHASHSEED"),
           "category_encoders": ce.__version__}
    t0 = time.time()

    X_train, X_test, cols, tf_rows = load(a.csv, a.split, a.seed)
    A_tr, A_te = to_arrays(nx_graph(X_train)), to_arrays(nx_graph(X_test))
    rec.update(features=cols, train_edges=int(len(A_tr["src"])), test_edges=int(len(A_te["src"])),
               train_nodes=A_tr["n"], t_load_s=round(time.time() - t0))
    print(f"graphs: train {rec['train_edges']} edges, test {rec['test_edges']} edges ({rec['t_load_s']} s)", flush=True)

    G, node_features, edge_features = make_graph(a.backend, A_tr, a.device)
    edge_label = A_tr["label"].to(a.device)
    cw = class_weight.compute_class_weight('balanced', classes=np.unique(A_tr["label"].numpy()),     # cell 31
                                           y=A_tr["label"].numpy())
    criterion = nn.CrossEntropyLoss(weight=th.FloatTensor(cw).to(a.device))                         # cell 32
    model = build_model(a.backend, node_features.shape[2], 128, node_features.shape[2], F.relu, 0.2).to(a.device)
    opt = th.optim.Adam(model.parameters())                                                         # cell 36
    t1 = time.time()
    for epoch in range(1, epochs + 1):
        pred = model(G, node_features, edge_features)
        loss = criterion(pred, edge_label)              # train_mask is all True (cell 24)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if epoch % 100 == 0 or epoch == 1:
            acc = (pred.argmax(1) == edge_label).float().mean().item()
            print(f"Epoch {epoch:05d} | loss {loss.item():.5f} | training acc {acc:.5f} | "
                  f"{(time.time() - t1) / epoch:.4f} s/epoch", flush=True)
    rec.update(t_train_s=round(time.time() - t1), s_per_epoch=round((time.time() - t1) / epochs, 5),
               final_loss=float(loss.item()))
    th.save(model.state_dict(), out / f"{tag}_s{a.seed}_model.pt")

    Gt, nft, eft = make_graph(a.backend, A_te, a.device)                                            # cells 41-45
    with th.no_grad():                                                     # notebook: train mode (dropout on)
        model.train()
        test_out = model(Gt, nft, eft)
    prob = F.softmax(test_out, 1)[:, 1].cpu().numpy()
    pred = test_out.argmax(1).cpu().numpy()                                                         # cell 47
    y, rows = A_te["label"].numpy(), A_te["row"]
    tf = np.isin(rows, tf_rows)
    rec["all"], rec["twin_free"], rec["twins"] = scores(y, pred, prob), scores(y[tf], pred[tf], prob[tf]), \
        scores(y[~tf], pred[~tf], prob[~tf])
    np.savez_compressed(out / f"{tag}_s{a.seed}_scores.npz", rows=rows, labels=y, pred=pred, prob=prob)
    rec["t_total_s"] = round(time.time() - t0)
    with open(out / "runs.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")
    print("DONE", json.dumps({k: rec[k] for k in ("tag", "seed", "train_edges", "test_edges", "s_per_epoch",
                                                  "all", "twin_free")}), flush=True)


if __name__ == "__main__":
    main()
