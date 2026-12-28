"""A11 gate diagnostic (read-only). For every finished re-scoring run in OUT, print the gate record and, for each
mismatching grid row, the setting and the saved vs replayed values. Usage:
  python3 anomale_gate_diag.py ~/reeval/runs/anomale/NF-CSE-CIC-IDS2018-v2 ~/reeval/runs/anomale_rescore/NF-CSE-CIC-IDS2018-v2
"""
import json
import sys
from pathlib import Path

KEYS = ("f1", "mcc", "f1_tf", "mcc_tf", "n", "n_tf", "error")
runs, out = Path(sys.argv[1]).expanduser(), Path(sys.argv[2]).expanduser()
recs = [json.loads(l) for l in open(out / "rescore_runs.jsonl")] if (out / "rescore_runs.jsonl").exists() else []
for rec in recs:
    tag, seed = rec["tag"], rec["seed"]
    print(f"== {tag} s{seed} gate={'PASS' if rec['gate'] else 'FAIL'} start={rec['start_state']} "
          f"rows {rec['rows_replayed']}/{rec['rows_saved']} mismatches={rec['mismatches']}")
    saved = [json.loads(l) for l in open(runs / f"{tag}_s{seed}_grid.jsonl")]
    new = [json.loads(l) for l in open(out / f"{tag}_s{seed}_replay.jsonl")]
    for r in new:
        if r.get("gate"):
            continue
        i = r["grid_index"]
        o = saved[i] if i < len(saved) else {}
        setting = {k: v for k, v in r.items() if k not in KEYS + ("grid_index", "gate")}
        diff = {k: (o.get(k), r.get(k)) for k in KEYS if o.get(k) != r.get(k)}
        print(f"   row {i} {json.dumps(setting)} saved->replayed {json.dumps(diff)}")
