# Usage: .venv/bin/python reeval/test_graphids_dgl_patch.py <dir with the patched dgl tree (git archive bd87466 + patch)>
"""Offline test of the A10b dataloader patch (no dgl/torch): stub the libraries, run process() on a synthetic v3-like
CSV through (a) the code's own sample + split and (b) the patch's file mode with the own split rebuilt as in
prep_splits.py, and compare the rows and scaled features of train/val/test."""
import os, sys, types, pickle, tempfile
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split

class G:
    def __init__(self, uv, num_nodes): self.uv = uv; self.n = num_nodes; self.edata = {}
dgl = types.ModuleType("dgl"); dgl.graph = lambda uv, num_nodes: G(uv, num_nodes)
gb = types.ModuleType("dgl.graphbolt"); dgl.graphbolt = gb
gb.DataLoader = object
torch = types.ModuleType("torch"); torch.tensor = lambda x: np.asarray(x)
tud = types.ModuleType("torch.utils.data"); tud.Dataset = object
tu = types.ModuleType("torch.utils"); tu.data = tud; torch.utils = tu
tn = types.ModuleType("torch.nn"); tnu = types.ModuleType("torch.nn.utils"); tnr = types.ModuleType("torch.nn.utils.rnn")
tnr.pad_sequence = None; tn.utils = tnu; tnu.rnn = tnr; torch.nn = tn
sys.modules.update({"torch.nn": tn, "torch.nn.utils": tnu, "torch.nn.utils.rnn": tnr})
for k, v in {"dgl": dgl, "dgl.graphbolt": gb, "torch": torch, "torch.utils": tu, "torch.utils.data": tud}.items():
    sys.modules[k] = v
sys.path.insert(0, sys.argv[1]); os.chdir(tempfile.mkdtemp())
import utils.dataloaders as dl
saved = {}
dl.NetFlowDataset.save_graph = lambda self, g, d, in_memory: saved.__setitem__(os.path.basename(d), g)

rng = np.random.default_rng(1); n = 6000
ips = [f"10.0.0.{i}" for i in range(40)]
df = pd.DataFrame({"IPV4_SRC_ADDR": rng.choice(ips, n), "IPV4_DST_ADDR": rng.choice(ips, n),
                   "FLOW_START_MILLISECONDS": rng.integers(0, 300, n), "FLOW_END_MILLISECONDS": rng.integers(0, 300, n),
                   "A": rng.random(n), "B": rng.integers(0, 50, n).astype(float), "C": rng.random(n) * 1e3})
att = rng.choice(["Benign"] * 6 + ["DoS", "Bot", "Infil"], n); df["Attack"] = att; df["Label"] = (att != "Benign").astype(int)
df.loc[5, "A"] = np.inf
root = tempfile.mkdtemp(); name = "X-v3"; os.makedirs(f"{root}/{name}"); df.to_csv(f"{root}/{name}/{name}.csv", index=False)

def run(**kw):
    saved.clear()
    ds = dl.NetFlowDataset.__new__(dl.NetFlowDataset)
    dl.NetFlowDataset.process(ds, name, root, f"{root}/out", False, [False] * 3, 0.2, "benign", seed, force_reload=True, **kw)
    return {k: (np.asarray(g.edata["h"]), np.asarray(g.edata["Label"]), g.n, np.asarray(g.uv[0]), np.asarray(g.uv[1])) for k, g in saved.items()}

def canon(h, y):
    m = np.column_stack([h, y]); return m[np.lexsort(m.T[::-1])]

ok = True
for seed in (0, 3, 24):
    a = run()
    full = pd.read_csv(f"{root}/{name}/{name}.csv")
    rows = full[["Attack"]].groupby(by="Attack").sample(frac=0.2, random_state=seed).index.to_numpy()
    atk = full["Attack"].astype(str).to_numpy()[rows]; k = len(rows)
    tr, vt = train_test_split(np.arange(k), test_size=0.2, random_state=seed, stratify=atk)
    va, te = train_test_split(vt, test_size=0.5, random_state=seed, stratify=atk[vt])
    f = f"{root}/split_{seed}.npz"; np.savez(f, train=rows[np.sort(tr)], val=rows[np.sort(va)], test=rows[np.sort(te)])
    b = run(split_file=f)
    for part in ("train_benign", "val", "test"):
        ha, ya, na = a[part][:3]; hb, yb, nb = b[part][:3]
        same = ha.shape == hb.shape and np.array_equal(canon(ha, ya), canon(hb, yb)) and na == nb
        da = np.sort(np.bincount(np.concatenate([a[part][3], a[part][4]]), minlength=na))
        db = np.sort(np.bincount(np.concatenate([b[part][3], b[part][4]]), minlength=nb))
        print(seed, part, ha.shape, "same rows+features" if same else "DIFFER", "degrees same" if np.array_equal(da, db) else "degrees DIFFER")
        ok &= same and np.array_equal(da, db)
print("PATCH TEST", "OK" if ok else "FAILED")
seed = 0; a = run(); b = run(split_file=f"{root}/split_3.npz")
print("NEGATIVE CONTROL (seed 0 code vs seed 3 file):", "same (BAD)" if np.array_equal(canon(*a["test"][:2]), canon(*b["test"][:2])) else "differ (good)")
