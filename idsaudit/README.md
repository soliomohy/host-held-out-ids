# idsaudit

Five screening checks for intrusion-detection datasets and evaluation protocols. Dependencies: numpy, pandas, scikit-learn.

```bash
pip install -e .
idsaudit flows.csv --label Label --group-col IPV4_SRC_ADDR --time-col ts --out audit_out
```

| id | check | what fires it |
|---|---|---|
| C1 | identifiers and single-column leakage | one column alone reaches >= 0.95 (WARN) / 0.999 (FAIL) held-out balanced accuracy |
| C2 | formatting and spelling artifacts | a column predicts the label from raw spelling (`0` vs `0.0`, `` vs `NaN`) but not from its canonical value |
| C3 | row order and duplication | file position predicts the label (sorted file); many exact duplicates |
| C4 | generalisation to unseen hosts and periods | MCC gap between a random split and (a) a held-out-hosts split (`--group-col`, >= 20 groups) and (b) a chronological expanding-window split (`--time-col`, epoch number or date string); each gap is reported raw and **controlled**: the random split is redrawn with the same training size and class mix as the harder split (and scored on the same test class mix), so effects of unseen hosts/periods are separated from smaller training sets and different class mix; paired over seeds with a 95% interval; status is the worst part that could run |
| C5 | train-only fitting | MCC gap between fitting selection + Isolation Forest on all data (naive) and on training data only (strict) |

A flag is a reason to look, not proof of a defect; a pass does not show an evaluation is valid. Thresholds are in `Config`.
Identifier-like and flagged columns are excluded from the model features of C4 and C5 (`--keep-flagged` to include them).
Exit code is 1 when the overall status reaches `--fail-on` (default FAIL), so it can run in CI.

Tests (synthetic datasets with planted defects): `PYTHONPATH=src python -m unittest discover -s tests -v`
