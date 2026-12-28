# idsaudit report

- file: `third_party/cmp_data/NF-UNSW-NB15.csv`  (299,578 rows, 12 candidate columns, attack share 0.0443)
- label column: `Label`; group column: `None`; time column: `None`; seed 0; 4.8 s
- **overall: WARN**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | WARN | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 2 more reach >= 0.95; 2 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | PASS | File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 23089 vs ~25367 expected if shuffled). 1.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |

## C1 Identifiers and single-column leakage (WARN)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 2 more reach >= 0.95; 2 of the strong ones look like identifiers by name.

| column | identifier_like | bacc_canon | bacc_tree | best |
|---|---|---|---|---|
| IPV4_SRC_ADDR | True | 0.9875 |  | 0.9875 |
| IPV4_DST_ADDR | True | 0.9875 |  | 0.9875 |

**Action:** Remove or justify each flagged column, rerun without them, and report both results. Identifier columns (addresses, ports, timestamps) describe the capture setup rather than the traffic.


## C2 Formatting and spelling artifacts (PASS)

No column predicts the label from spelling alone.


## C3 Row order and duplication (PASS)

File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 23089 vs ~25367 expected if shuffled). 1.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.5 |
| label runs (observed / expected if shuffled) | 23089 / 25367 |
| rows with an exact duplicate (%) | 1.0 |
| duplicate groups with conflicting labels (%) | 0.0 |

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
