"""CKPTDIAG (2026-12-03): for each A10 checkpoint (seeds 1-9), recompute validation + test errors (no training) and compare the
code's stored threshold with a fine-grid threshold. READ-ONLY on A10: runs from the s0diag clone copy, copies of the data caches,
reads checkpoints from the A10 clone. Output: /opt/reeval/runs/graphids_dgl_ckptdiag/seed_K.json (+ summary.json)."""
import json, os, sys
import numpy as np, torch, yaml
sys.path.insert(0, "/opt/reeval/GraphIDS-dgl-s0diag"); os.chdir("/opt/reeval/GraphIDS-dgl-s0diag")
import reeval_diag as rd
from sklearn.metrics import average_precision_score
from models.GraphIDS import GraphIDS
from utils.dataloaders import NetFlowDataset, GraphDataLoader
from utils.trainers import validate, test

NAME = "NF-CSE-CIC-IDS2018-v3"; DEV = "cuda"
C = {k: v["value"] for k, v in yaml.safe_load(open(f"configs/{NAME}.yaml")).items()}
OUT = "/opt/reeval/runs/graphids_dgl_ckptdiag"; os.makedirs(OUT, exist_ok=True)

def run(seed):
    torch.use_deterministic_algorithms(True); torch.backends.cudnn.benchmark = False
    import random; random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    ds = NetFlowDataset(name=NAME, data_dir=f"/opt/reeval/dgl_data_ckptdiag/s{seed}", force_reload=False,
                        fraction=C["fraction"], data_type=C["data_type"], seed=seed)
    nd = ds.train_data.feature.read("node", None, "h").shape[1]; ed = ds.train_data.feature.read("edge", None, "h").shape[1]
    m = GraphIDS(ndim_in=nd, edim_in=ed, ndim_hidden=C["ndim_hidden"], edim_out=C["edim_out"], embed_dim=C["ae_embedding_dim"],
                 num_heads=4, num_layers=C["num_layers"], window_size=C["window_size"], dropout=C["dropout"],
                 ae_dropout=C["ae_dropout"], positional_encoding=C["positional_encoding"], nhops=C["nhops"],
                 mask_ratio=C["mask_ratio"]).to(DEV)
    ep, thr = m.load_checkpoint(f"/opt/reeval/GraphIDS-dgl/checkpoints/GraphIDS_{NAME}_{seed}.ckpt")
    mk = lambda d: GraphDataLoader(d, batch_size=C["batch_size"], nhops=C["nhops"], seed=seed, shuffle=True, device=DEV)
    _, ve, vl = validate(m, mk(ds.val_data), C["ae_batch_size"], C["window_size"], DEV)
    f1, pr, te, tl, _ = test(m, mk(ds.test_data), C["ae_batch_size"], C["window_size"], DEV, thr)
    ve, vl, te, tl = [rd._np(x).astype(np.float64 if i % 2 == 0 else np.int64) for i, x in enumerate((ve, vl, te, tl))]
    cand = np.unique(np.quantile(ve, np.linspace(0.5, 0.99999, 5000)))
    fc = rd.macro_f1_curve(ve, vl, cand); j = int(np.argmax(fc)); tf = float(cand[j])
    lo, hi = ve.min(), ve.max(); step = (hi - lo) / 499
    r = {"seed": seed, "ckpt_epoch": int(ep), "code_threshold": float(thr), "thr_over_step": float((thr - lo) / step),
         "val_max": float(hi), "val_q999": float(np.quantile(ve, .999)), "grid_step": float(step),
         "val_f1_code": float(rd.macro_f1_curve(ve, vl, [thr])[0]), "fine_threshold": tf, "val_f1_fine": float(fc[j]),
         "test_f1_code": float(f1), "test_pr_auc": float(pr), "test_f1_fine": float(rd.macro_f1_curve(te, tl, [tf])[0]),
         "n_val": int(len(ve)), "n_test": int(len(te))}
    json.dump(r, open(f"{OUT}/seed_{seed}.json", "w"), indent=1); print(json.dumps(r), flush=True)

for s in [int(x) for x in sys.argv[1:]]:
    run(s)
