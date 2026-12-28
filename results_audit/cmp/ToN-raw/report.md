# idsaudit report

- file: `third_party/cmp_data/ToN-raw.csv`  (211,043 rows, 42 candidate columns, attack share 0.7631)
- label column: `label`; group column: `None`; time column: `None`; seed 0; 10.6 s
- **overall: FAIL**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | WARN | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 1 more reach >= 0.95; 1 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | FAIL | File position alone gives balanced accuracy 0.921 (sorted by label; label runs 3 vs ~76309 expected if shuffled). 13.1% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |

## C1 Identifiers and single-column leakage (WARN)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 1 more reach >= 0.95; 1 of the strong ones look like identifiers by name.

| column | identifier_like | bacc_canon | bacc_tree | best |
|---|---|---|---|---|
| src_ip | True | 0.9801 |  | 0.9801 |

**Action:** Remove or justify each flagged column, rerun without them, and report both results. Identifier columns (addresses, ports, timestamps) describe the capture setup rather than the traffic.


## C2 Formatting and spelling artifacts (PASS)

No column predicts the label from spelling alone.


## C3 Row order and duplication (FAIL)

File position alone gives balanced accuracy 0.921 (sorted by label; label runs 3 vs ~76309 expected if shuffled). 13.1% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.9215 |
| label runs (observed / expected if shuffled) | 3 / 76309 |
| rows with an exact duplicate (%) | 13.14 |
| duplicate groups with conflicting labels (%) | 0.0 |

**Action:** Never use contiguous or head/tail splits on this file; shuffle (or use grouped/time splits) before any split.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
