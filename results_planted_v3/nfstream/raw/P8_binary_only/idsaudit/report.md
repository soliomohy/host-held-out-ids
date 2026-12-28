# idsaudit report

- file: `data/testbed_v3/planted_nfstream/P8_binary_only.csv`  (1,911,866 rows, 13 candidate columns, attack share 0.0125)
- label column: `Label`; group column: `IPV4_SRC_ADDR`; time column: `FLOW_START_MILLISECONDS`; seed 0; 44.5 s
- **overall: WARN**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | WARN | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 1 more reach >= 0.95; 1 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | PASS | File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 38517 vs ~47287 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |
| C4 Generalisation to unseen hosts and periods | SKIP | [host] No valid grouped split in 3 seeds (a test side lacked a class or had < 5% minority). [time] No chronological window had both classes (>= min minority share) on both sides; attacks are probably confined to a few time windows. |

## C1 Identifiers and single-column leakage (WARN)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 1 more reach >= 0.95; 1 of the strong ones look like identifiers by name.

| column | identifier_like | bacc_canon | bacc_tree | best |
|---|---|---|---|---|
| IPV4_SRC_ADDR | True | 0.996 |  | 0.996 |

**Action:** Remove or justify each flagged column, rerun without them, and report both results. Identifier columns (addresses, ports, timestamps) describe the capture setup rather than the traffic.


## C2 Formatting and spelling artifacts (PASS)

No column predicts the label from spelling alone.


## C3 Row order and duplication (PASS)

File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 38517 vs ~47287 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.5 |
| label runs (observed / expected if shuffled) | 38517 / 47287 |
| rows with an exact duplicate (%) | 0.0 |
| duplicate groups with conflicting labels (%) | 0.0 |


## C4 Generalisation to unseen hosts and periods (SKIP)

[host] No valid grouped split in 3 seeds (a test side lacked a class or had < 5% minority). [time] No chronological window had both classes (>= min minority share) on both sides; attacks are probably confined to a few time windows.

**Action:** Without a host or time column, generalisation beyond random flow-level splits cannot be assessed; state this as a limitation.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
