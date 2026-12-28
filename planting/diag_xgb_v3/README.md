# Post-hoc xgb diagnostics (2026-12-05), see results_planted_v3/XGB_DIVERGENCE_NOTES.md
Run from the project root:
- `.venv/bin/python planting/diag_xgb_v3/xgbdiag3.py data/testbed_v2/planted/P0_base.csv data/testbed_v3/planted_nfstream/P0_base.csv` (MCC per seed)
- `.venv/bin/python planting/diag_xgb_v3/xgbdiag2.py` (seed 7: training log loss under alternative settings)
- `.venv/bin/python planting/diag_xgb_v3/xgbdiag.py 7 0` (feature ranges; two seeds)
