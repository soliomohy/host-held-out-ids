"""Step 7 (run with third_party/venv_ld/bin/python). leakdepth on the CIC-IDS2017 sample with its built-in profile.
Writes results_audit/leakdepth/CIC2017-sample.json."""
import warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd, leakdepth as ld
from sklearn.model_selection import train_test_split
ROOT = Path(__file__).resolve().parents[2]
df = pd.read_csv(ROOT / "data/audit_new/cic2017/cic2017_sample400k.csv", low_memory=False)
df = df.drop(columns=["ts_fixed", "src_file"]).rename(columns={"Flow ID": "flow_id", "Source IP": "source_ip", "Source Port": "source_port",
     "Destination IP": "destination_ip", "Destination Port": "destination_port", "Protocol": "protocol", "Label": "attack_label"})
t = ld.load(df, "cic-ids2017", "CIC2017-sample")
tr, te = train_test_split(np.arange(len(t)), test_size=0.3, stratify=t.y, random_state=0)
rep = ld.audit(t, np.sort(tr), np.sort(te), cross_capture=False)
rep.to_json(ROOT / "results_audit/leakdepth/CIC2017-sample.json")
for r in rep.results["split_overlap"]:
    print(f"  {r['unit']:12s} {r['overlap_share']:.2%}")
for f in rep.findings:
    print(f"  [{f.severity}] {f.message[:140]}")
