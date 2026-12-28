"""A10a (2026-12-02): run the GraphIDS dgl branch's OWN preprocessing for one seed on a machine with enough memory.

Does exactly what main.py (bd87466) does before building the model, and nothing else:
    set_seed(config.seed)                                   # main.py, set_seed from main.py itself
    dataset = NetFlowDataset(name=config.dataset, data_dir=config.data_dir, force_reload=config.reload_dataset,
                             fraction=config.fraction, data_type=config.data_type, seed=config.seed)
with config.dataset / fraction / data_type read from the unchanged config file and reload_dataset = True (A10).
NetFlowDataset reads the CSV, takes the per-Attack 20% sample and the 80/10/10 split with random_state=seed, fits the
scaler on benign training rows, builds the graphs and writes the cache under <data_dir>/graph_data/, then loads it
(as main.py would). Training then runs on the GPU container from this cache (graphids_dgl_queue.sh, no CSV read there).
Run from anywhere; it changes into the clone, because the code writes scalers/ relative to the working directory.
Usage: python graphids_dgl_prep.py --clone /opt/reeval/GraphIDS-dgl --data_dir /opt/reeval/dgl_data/s24 --seed 24
A10b (draft, 2026-12-02): --split_file F passes split_file=F to NetFlowDataset; this needs the clone patched with
reeval/graphids_dgl_file_split.patch (rows and split from F instead of the sample and the two train_test_split calls).
"""
import argparse
import json
import os
import resource
import sys
import time

import yaml


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clone", required=True)
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--config", default="configs/NF-CSE-CIC-IDS2018-v3.yaml")
    ap.add_argument("--split_file", default=None, help="A10b only (patched clone)")
    a = ap.parse_args()
    os.chdir(a.clone)
    sys.path.insert(0, a.clone)
    cfg = {k: (v["value"] if isinstance(v, dict) and "value" in v else v)
           for k, v in yaml.safe_load(open(a.config)).items()}
    from main import set_seed                                   # noqa: E402  (the code's own function)
    from utils.dataloaders import NetFlowDataset                # noqa: E402
    t0 = time.time()
    set_seed(a.seed)
    ds = NetFlowDataset(name=cfg["dataset"], data_dir=a.data_dir, force_reload=True,
                        fraction=cfg["fraction"], data_type=cfg["data_type"], seed=a.seed,
                        **({"split_file": a.split_file} if a.split_file else {}))
    sizes = {}
    for part in ("train_data", "val_data", "test_data"):
        d = getattr(ds, part)
        sizes[part] = {"edges": int(d.feature.read("edge", None, "h").shape[0]),
                       "edge_dim": int(d.feature.read("edge", None, "h").shape[1])}
    print(json.dumps({"seed": a.seed, "dataset": cfg["dataset"], "fraction": cfg["fraction"],
                      "data_type": cfg["data_type"], "data_dir": a.data_dir, "split_file": a.split_file, "sizes": sizes,
                      "seconds": round(time.time() - t0), "peak_rss_gb":
                      round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 1)}), flush=True)


if __name__ == "__main__":
    main()
