# idsaudit report

- file: `third_party/cmp_data/NF-ToN-IoT.csv`  (299,971 rows, 12 candidate columns, attack share 0.8032)
- label column: `Label`; group column: `None`; time column: `None`; seed 0; 4.4 s
- **overall: WARN**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | WARN | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 2 more reach >= 0.95; 1 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | WARN | File position alone gives balanced accuracy 0.667 (not sorted by label; label runs 29018 vs ~94837 expected if shuffled). 22.3% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |

## C1 Identifiers and single-column leakage (WARN)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 2 more reach >= 0.95; 1 of the strong ones look like identifiers by name.

| column | identifier_like | bacc_canon | bacc_tree | best |
|---|---|---|---|---|
| IPV4_SRC_ADDR | True | 0.968 |  | 0.968 |
| OUT_BYTES | False | 0.9538 | 0.8053 | 0.9538 |

**Action:** Remove or justify each flagged column, rerun without them, and report both results. Identifier columns (addresses, ports, timestamps) describe the capture setup rather than the traffic.


## C2 Formatting and spelling artifacts (PASS)

No column predicts the label from spelling alone.


## C3 Row order and duplication (WARN)

File position alone gives balanced accuracy 0.667 (not sorted by label; label runs 29018 vs ~94837 expected if shuffled). 22.3% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.6665 |
| label runs (observed / expected if shuffled) | 29018 / 94837 |
| rows with an exact duplicate (%) | 22.29 |
| duplicate groups with conflicting labels (%) | 0.0 |

**Action:** Many exact duplicates will fall on both sides of a random split; deduplicate first or report it.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
