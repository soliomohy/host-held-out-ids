"""Anomal-E (Caville et al., Knowledge-Based Systems 2022) run on a re-evaluation split file (Paper 2 upgrade, U1).

The code follows Anomal_E_cicids2017.ipynb (waimorris/Anomal-E, commit 6051082) cell by cell. The only changes
(amendment A3) are:
  - rows: taken from a split file of CSV row indices (prep_splits.py) instead of the notebook's own
    sample + train_test_split (prep_splits.py already reproduces those exactly for the "own" protocol);
  - training: the notebook's commented-out DGI loop is run (4000 epochs, keep the lowest-loss state, no early
    stopping), with seeds set (the notebook sets none);
  - bookkeeping: a "row" edge attribute carries each flow's CSV row through networkx/DGL, so every edge score maps to
    a flow and to the twin-free subset;
  - detectors: the notebook's grids are run unchanged, but the score of EVERY setting is written (macro F1 and MCC,
    on all test edges and on twin-free edges). The published "best setting on the test set" is recomputed from the
    table afterwards, and so are fixed-setting comparisons.
Model, preprocessing, graph construction and detector grids are the notebook's.

Usage:
  python anomale_reeval.py --csv NF-CSE-CIC-IDS2018-v2.csv --split splits/anomale/NF-CSE-CIC-IDS2018-v2/own_s13.npz \
      --out runs/anomale --seed 13 [--epochs 4000] [--device cpu|cuda] [--detectors hbos,cblof,pca,if]
"""
import argparse
import copy
import gc
import itertools
import json
import math
import os
import random
import time
from pathlib import Path

import category_encoders as ce
import dgl
import dgl.function as fn
import networkx as nx
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F
from sklearn import preprocessing
from sklearn.metrics import f1_score, matthews_corrcoef
from sklearn.preprocessing import Normalizer

CAT_COLS = ['TCP_FLAGS', 'L7_PROTO', 'PROTOCOL', 'CLIENT_TCP_FLAGS', 'SERVER_TCP_FLAGS', 'ICMP_TYPE',
            'ICMP_IPV4_TYPE', 'DNS_QUERY_ID', 'DNS_QUERY_TYPE', 'FTP_COMMAND_RET_CODE']  # notebook cell 9
CONT = [0.001, 0.01, 0.04, 0.05, 0.1, 0.2]  # notebook cells 34/46


# ------------------------------------------------------------------ model (notebook cells 15-18, unchanged)
class SAGELayer(nn.Module):
    def __init__(self, ndim_in, edims, ndim_out, activation):
        super(SAGELayer, self).__init__()
        self.W_apply = nn.Linear(ndim_in + edims, ndim_out)
        self.activation = F.relu
        self.W_edge = nn.Linear(128 * 2, 256)
        self.reset_parameters()

    def reset_parameters(self):
        gain = nn.init.calculate_gain('relu')
        nn.init.xavier_uniform_(self.W_apply.weight, gain=gain)

    def message_func(self, edges):
        return {'m': edges.data['h']}

    def forward(self, g_dgl, nfeats, efeats):
        with g_dgl.local_scope():
            g = g_dgl
            g.ndata['h'] = nfeats
            g.edata['h'] = efeats
            g.update_all(self.message_func, fn.mean('m', 'h_neigh'))
            g.ndata['h'] = F.relu(self.W_apply(torch.cat([g.ndata['h'], g.ndata['h_neigh']], 2)))
            u, v = g.edges()
            edge = self.W_edge(torch.cat((g.srcdata['h'][u], g.dstdata['h'][v]), 2))
            return g.ndata['h'], edge


class SAGE(nn.Module):
    def __init__(self, ndim_in, ndim_out, edim, activation):
        super(SAGE, self).__init__()
        self.layers = nn.ModuleList()
        self.layers.append(SAGELayer(ndim_in, edim, 128, F.relu))

    def forward(self, g, nfeats, efeats, corrupt=False):
        if corrupt:
            e_perm = torch.randperm(g.number_of_edges(), device=efeats.device)
            efeats = efeats[e_perm]
        for i, layer in enumerate(self.layers):
            nfeats, e_feats = layer(g, nfeats, efeats)
        return nfeats.sum(1), e_feats.sum(1)


class Discriminator(nn.Module):
    def __init__(self, n_hidden):
        super(Discriminator, self).__init__()
        self.weight = nn.Parameter(torch.Tensor(n_hidden, n_hidden))
        self.reset_parameters()

    def uniform(self, size, tensor):
        bound = 1.0 / math.sqrt(size)
        if tensor is not None:
            tensor.data.uniform_(-bound, bound)

    def reset_parameters(self):
        size = self.weight.size(0)
        self.uniform(size, self.weight)

    def forward(self, features, summary):
        features = torch.matmul(features, torch.matmul(self.weight, summary))
        return features


class DGI(nn.Module):
    def __init__(self, ndim_in, ndim_out, edim, activation):
        super(DGI, self).__init__()
        self.encoder = SAGE(ndim_in, ndim_out, edim, F.relu)
        self.discriminator = Discriminator(256)
        self.loss = nn.BCEWithLogitsLoss()

    def forward(self, g, n_features, e_features):
        positive = self.encoder(g, n_features, e_features, corrupt=False)
        negative = self.encoder(g, n_features, e_features, corrupt=True)
        positive = positive[1]
        negative = negative[1]
        summary = torch.sigmoid(positive.mean(dim=0))
        positive = self.discriminator(positive, summary)
        negative = self.discriminator(negative, summary)
        l1 = self.loss(positive, torch.ones_like(positive))
        l2 = self.loss(negative, torch.zeros_like(negative))
        return l1 + l2


# ------------------------------------------------------------------ data (notebook cells 1-14)
def load(csv, split):
    data = pd.read_csv(csv)                                                   # cell 1
    data.rename(columns=lambda x: x.strip(), inplace=True)                    # cell 3
    for c in ('IPV4_SRC_ADDR', 'L4_SRC_PORT', 'IPV4_DST_ADDR', 'L4_DST_PORT'):
        data[c] = data[c].apply(str)
    data.drop(columns=["L4_SRC_PORT", "L4_DST_PORT"], inplace=True)          # cell 4
    z = np.load(split)
    tr_rows, te_rows, tf_rows = z["train"], z["test"], z["test_tf"]
    if len(z["val"]):
        raise ValueError("Anomal-E has no validation set; the split file has one")
    data = data.loc[np.concatenate([tr_rows, te_rows])]                       # replaces cells 6 and 8 (A3)
    X = data.drop(columns=["Attack", "Label"])
    y = data[["Attack", "Label"]]
    X_train, X_test = X.loc[tr_rows], X.loc[te_rows]
    y_train, y_test = y.loc[tr_rows], y.loc[te_rows]

    encoder = ce.TargetEncoder(cols=CAT_COLS)                                 # cell 9
    encoder.fit(X_train, y_train.Label)
    X_train = encoder.transform(X_train)
    X_test = encoder.transform(X_test)
    X_train.replace([np.inf, -np.inf], np.nan, inplace=True)                 # cell 10
    X_test.replace([np.inf, -np.inf], np.nan, inplace=True)
    X_train.fillna(0, inplace=True)
    X_test.fillna(0, inplace=True)

    scaler = Normalizer()                                                     # cell 11
    cols_to_norm = list(set(list(X_train.iloc[:, 2:].columns)))
    scaler.fit(X_train[cols_to_norm])
    X_train[cols_to_norm] = scaler.transform(X_train[cols_to_norm])
    X_train['h'] = X_train.iloc[:, 2:].values.tolist()
    X_test[cols_to_norm] = scaler.transform(X_test[cols_to_norm])
    X_test['h'] = X_test.iloc[:, 2:].values.tolist()
    train = pd.concat([X_train, y_train], axis=1)
    test = pd.concat([X_test, y_test], axis=1)

    lab_enc = preprocessing.LabelEncoder()                                    # cell 13
    lab_enc.fit(data["Attack"])
    train["Attack"] = lab_enc.transform(train["Attack"])
    test["Attack"] = lab_enc.transform(test["Attack"])
    train["row"] = train.index.to_numpy()                                     # A3: CSV row of each flow
    test["row"] = test.index.to_numpy()

    def graph(df):                                                            # cell 14 (+ "row")
        g = nx.from_pandas_edgelist(df, "IPV4_SRC_ADDR", "IPV4_DST_ADDR", ["h", "Label", "Attack", "row"],
                                    create_using=nx.MultiGraph())
        g = g.to_directed()
        g = dgl.from_networkx(g, edge_attrs=['h', 'Attack', 'Label', 'row'])
        g.ndata['h'] = torch.ones([g.number_of_nodes(), g.edata['h'].shape[1]])
        g.ndata['h'] = torch.reshape(g.ndata['h'], (g.ndata['h'].shape[0], 1, g.ndata['h'].shape[1]))  # cells 21/26
        g.edata['h'] = torch.reshape(g.edata['h'], (g.edata['h'].shape[0], 1, g.edata['h'].shape[1]))
        return g

    raw_tr = pd.concat([X_train.drop(columns=["IPV4_SRC_ADDR", "IPV4_DST_ADDR", "h"]), y_train], axis=1)  # cell 39
    raw_te = pd.concat([X_test.drop(columns=["IPV4_SRC_ADDR", "IPV4_DST_ADDR", "h"]), y_test], axis=1)
    return graph(train), graph(test), lab_enc, raw_tr, raw_te, tf_rows


# ------------------------------------------------------------------ detectors (notebook cells 33-68)
def detector_grids(which):
    from pyod.models.cblof import CBLOF
    from pyod.models.hbos import HBOS
    from pyod.models.pca import PCA
    from sklearn.ensemble import IsolationForest
    g = {"cblof": ("n_clusters", [2, 3, 5, 7, 9, 10], lambda k, c: CBLOF(n_clusters=k, contamination=c), False),
         "hbos": ("n_bins", [5, 10, 15, 20, 25, 30], lambda k, c: HBOS(n_bins=k, contamination=c), False),
         "pca": ("n_components", [5, 10, 15, 20, 25, 30], lambda k, c: PCA(n_components=k, contamination=c), False),
         "if": ("n_estimators", [20, 50, 100, 150], lambda k, c: IsolationForest(n_estimators=k, contamination=c),
                True)}  # IsolationForest predicts +1/-1: the notebook maps 1 -> 0, else 1
    return {k: v for k, v in g.items() if k in which}


def scores(y, pred, tf_mask):
    out = {"f1": f1_score(y, pred, average='macro'), "mcc": matthews_corrcoef(y, pred)}
    if tf_mask.any():
        out.update(f1_tf=f1_score(y[tf_mask], pred[tf_mask], average='macro'),
                   mcc_tf=matthews_corrcoef(y[tf_mask], pred[tf_mask]))
    return {k: round(float(v), 6) for k, v in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--split", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--epochs", type=int, default=4000)  # notebook cell 19
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--detectors", default="cblof,hbos,pca,if")
    ap.add_argument("--threads", type=int, default=0, help="torch CPU threads (0 = torch default)")
    ap.add_argument("--ckpt-every", type=int, default=250, help="save a resumable training checkpoint every N epochs")
    ap.add_argument("--resume", action="store_true",
                    help="continue from this run's checkpoint if one exists (A8); without it, any old one is ignored")
    ap.add_argument("--stop-after", type=int, default=0, help="testing only: exit after this many epochs")
    a = ap.parse_args()
    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    if a.threads:
        torch.set_num_threads(a.threads)
    tag = Path(a.split).stem
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rec = {"paper": "anomale", "split": a.split, "tag": tag, "seed": a.seed, "epochs": a.epochs, "device": a.device}
    t0 = time.time()

    train_g, test_g, lab_enc, raw_tr, raw_te, tf_rows = load(a.csv, a.split)
    rec.update(train_edges=int(train_g.num_edges()), test_edges=int(test_g.num_edges()),
               nodes_train=int(train_g.num_nodes()), t_load_s=round(time.time() - t0))
    print(f"graphs: train {train_g.num_edges()} edges, test {test_g.num_edges()} edges ({rec['t_load_s']} s)", flush=True)

    ndim_in = train_g.ndata['h'].shape[2]                                     # cell 19 (shape after reshape)
    edim = train_g.edata['h'].shape[2]
    dgi = DGI(ndim_in, 128, edim, F.relu).to(a.device)                        # cell 20
    opt = torch.optim.Adam(dgi.parameters(), lr=1e-3, weight_decay=0.)
    tg = train_g.to(a.device)
    nfeat, efeat = tg.ndata['h'], tg.edata['h']

    best, best_t, best_state, dur = 1e9, 0, None, []                         # cell 23, uncommented (A3)
    t1 = time.time()
    # A8: resumable training. ckpt = state at the end of an epoch (model, optimiser, best so far, all RNG states);
    # post = the finished training (best state, record, all RNG states right after training, used by the grid).
    ckpt_p, post_p = out / f"{tag}_s{a.seed}_train.ckpt", out / f"{tag}_s{a.seed}_posttrain.pt"

    def rng_state():
        return {"torch": torch.get_rng_state(), "numpy": np.random.get_state(), "python": random.getstate()}

    def set_rng(s):
        torch.set_rng_state(s["torch"]); np.random.set_state(s["numpy"]); random.setstate(s["python"])

    start, post = 0, None
    if a.resume and post_p.exists():
        post = torch.load(post_p, weights_only=False)
        rec["resumed"] = "posttrain"
    elif a.resume and (out / f"{tag}_s{a.seed}_dgi.pt").exists():
        # runs finished before A8 (2026-11-29 shutdown): only the best state was saved, no RNG state. The grid then
        # starts from the RNG state left by load(); this equals an uninterrupted run only if training draws no numpy
        # or Python random numbers (checked by anomale_resume_check.sh, case 3).
        post = {"best_state": torch.load(out / f"{tag}_s{a.seed}_dgi.pt", weights_only=False),
                "rec": {"best_loss": None, "best_epoch": None, "t_train_s": None, "s_per_epoch": None},
                "rng": rng_state()}
        rec["resumed"] = "dgi.pt (saved before A8; best loss and epoch not recorded)"
    elif a.resume and ckpt_p.exists():
        c = torch.load(ckpt_p, weights_only=False)
        dgi.load_state_dict(c["model"]); opt.load_state_dict(c["opt"])
        best, best_t, best_state, dur, start = c["best"], c["best_t"], c["best_state"], c["dur"], c["epoch"] + 1
        set_rng(c["rng"])
        rec["resumed"] = f"epoch {start}"
        print(f"resumed from checkpoint at epoch {start}", flush=True)
    for epoch in range(start, a.epochs if post is None else start):
        dgi.train()
        te = time.time()
        opt.zero_grad()
        loss = dgi(tg, nfeat, efeat)
        loss.backward()
        opt.step()
        if loss < best:
            best, best_t = loss.item(), epoch
            best_state = copy.deepcopy(dgi.state_dict())                      # notebook: torch.save('best_dgi.pkl')
        dur.append(time.time() - te)
        if epoch % 50 == 0:
            print(f"Epoch {epoch:05d} | Time(s) {np.mean(dur[3:] or dur):.4f} | Loss {loss.item():.4f}", flush=True)
        if a.ckpt_every and (epoch + 1) % a.ckpt_every == 0 and epoch + 1 < a.epochs:
            torch.save({"epoch": epoch, "model": dgi.state_dict(), "opt": opt.state_dict(), "best": best,
                        "best_t": best_t, "best_state": best_state, "dur": dur, "rng": rng_state()},
                       str(ckpt_p) + ".tmp")
            os.replace(str(ckpt_p) + ".tmp", ckpt_p)                          # atomic: never a half-written file
        if a.stop_after and epoch + 1 >= a.stop_after:
            print(f"stopping after epoch {epoch} (--stop-after)", flush=True)
            return
    if post is None:
        rec.update(best_loss=round(best, 6), best_epoch=best_t, t_train_s=round(time.time() - t1),
                   s_per_epoch=round(float(np.mean(dur[3:] or dur)), 4))
        post = {"best_state": best_state, "rec": {k: rec[k] for k in ("best_loss", "best_epoch", "t_train_s", "s_per_epoch")},
                "rng": rng_state()}
        torch.save(post, str(post_p) + ".tmp"); os.replace(str(post_p) + ".tmp", post_p)
        ckpt_p.unlink(missing_ok=True)
    else:
        best_state = post["best_state"]
        rec.update(post["rec"])
        set_rng(post["rng"])                                                  # same RNG state as right after training
    torch.save(best_state, out / f"{tag}_s{a.seed}_dgi.pt")
    dgi.load_state_dict(best_state)                                           # cell 24
    dgi.eval()

    with torch.no_grad():                                                     # cells 25-28
        training_emb = dgi.encoder(tg, nfeat, efeat)[1].detach().cpu().numpy()
        sg = test_g.to(a.device)
        testing_emb = dgi.encoder(sg, sg.ndata['h'], sg.edata['h'])[1].detach().cpu().numpy()
    df_train = pd.DataFrame(training_emb)                                     # cell 29
    df_train["Label"] = train_g.edata['Label'].numpy()
    df_test = pd.DataFrame(testing_emb)
    df_test["Label"] = test_g.edata['Label'].numpy()
    te_rows_edges = test_g.edata['row'].numpy()

    views = {  # cells 33 and 40: (train benign, train all, test samples, test labels, test rows)
        "emb": (df_train[df_train.Label == 0].drop(columns=["Label"]), df_train.drop(columns=["Label"]),
                df_test.drop(columns=["Label"]), df_test["Label"].to_numpy(), te_rows_edges),
        "raw": (raw_tr[raw_tr.Label == 0].drop(columns=["Label", "Attack"]), raw_tr.drop(columns=["Label", "Attack"]),
                raw_te.drop(columns=["Label", "Attack"]), raw_te["Label"].to_numpy(), raw_te.index.to_numpy()),
    }
    grid_path = out / f"{tag}_s{a.seed}_grid.jsonl"
    with open(grid_path, "w") as gf:
        for det, (pname, pvals, make, is_if) in detector_grids(a.detectors.split(",")).items():
            for view, (Xb, Xa, Xt, yt, rows) in views.items():
                tf_mask = np.isin(rows, tf_rows)
                for train_on, Xtr in (("benign", Xb), ("all", Xa)):
                    for k, c in itertools.product(pvals, CONT):
                        r = {"detector": det, "view": view, "train_on": train_on, pname: k, "contamination": c}
                        try:
                            clf = make(k, c)
                            Xf, Xp = (Xtr.to_numpy(), Xt.to_numpy()) if is_if else (Xtr, Xt)
                            clf.fit(Xf)
                            p = clf.predict(Xp)
                            p = np.where(p == 1, 0, 1) if is_if else np.asarray(p)
                            r.update(scores(yt, p, tf_mask), n=int(len(yt)), n_tf=int(tf_mask.sum()))
                        except ValueError as e:  # the notebook skips settings that raise ValueError (cells 41-52)
                            r["error"] = str(e)[:200]
                        gf.write(json.dumps(r) + "\n"); gf.flush()
                        gc.collect()
                print(f"{det} {view} done ({round(time.time() - t0)} s)", flush=True)
    rec.update(grid=str(grid_path), t_total_s=round(time.time() - t0))
    with open(out / "runs.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")
    print("DONE", json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
