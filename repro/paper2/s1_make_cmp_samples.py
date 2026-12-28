"""Step 1. Order-preserving uniform samples (~300k rows) used for the three-tool comparison and the idsaudit C1-C3 /
leakdepth runs on NF-ToN-IoT, NF-UNSW-NB15, ToN-IoT (raw) and Edge-IIoTset (raw). One RNG (seed 0) is used across the
files IN THIS ORDER, exactly as in the original run of 2026-11-23, so the order matters for byte-identical output.
Usage: python s1_make_cmp_samples.py [OUT_DIR]   (default third_party/cmp_data)"""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "third_party" / "cmp_data"
OUT.mkdir(parents=True, exist_ok=True)
SRC = {"NF-ToN-IoT": "data/NF-ToN-IoT.csv", "NF-UNSW-NB15": "data/NF-UNSW-NB15.csv",
       "ToN-raw": "data/audit_new/ton/Train_Test_Network_dataset/train_test_network.csv",
       "Edge-raw": "data/new/DNN-EdgeIIoT-dataset.csv"}
rng = np.random.default_rng(0)
for name, rel in SRC.items():
    p = ROOT / rel
    with open(p, "rb") as f:
        total = sum(c.count(b"\n") for c in iter(lambda: f.read(1 << 22), b""))
    frac = min(1, 300000 / total)
    keep = rng.random(total + 1) <= frac
    with open(p, "r", encoding="utf-8-sig", errors="replace") as f, open(OUT / f"{name}.csv", "w") as g:
        for i, line in enumerate(f):
            if i == 0 or keep[min(i, total)]:
                g.write(line)
    print("wrote", OUT / f"{name}.csv")
