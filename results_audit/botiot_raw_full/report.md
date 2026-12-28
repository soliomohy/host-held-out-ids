# idsaudit report

- file: `data/audit_new/botiot/5%/All features/UNSW_2018_IoT_Botnet_Full5pc_1.csv, data/audit_new/botiot/5%/All features/UNSW_2018_IoT_Botnet_Full5pc_2.csv, data/audit_new/botiot/5%/All features/UNSW_2018_IoT_Botnet_Full5pc_3.csv, data/audit_new/botiot/5%/All features/UNSW_2018_IoT_Botnet_Full5pc_4.csv`  (3,668,522 rows, 43 candidate columns, attack share 0.9999)
- label column: `attack`; group column: `saddr`; time column: `stime`; seed 0; 206.8 s
- **overall: FAIL**
- NOTE: The minority class has only 477 rows in this sample; balanced accuracy and MCC are noisy and single-column flags can occur by chance. Use a larger sample (--max-rows 0) before drawing conclusions.

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | FAIL | 1 column(s) alone reach >= 0.999 held-out balanced accuracy, 0 more reach >= 0.95; 1 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | FAIL | File position alone gives balanced accuracy 0.500 (sorted by label; label runs 3 vs ~955 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |

## C1 Identifiers and single-column leakage (FAIL)

1 column(s) alone reach >= 0.999 held-out balanced accuracy, 0 more reach >= 0.95; 1 of the strong ones look like identifiers by name.

| column | identifier_like | bacc_canon | bacc_tree | best |
|---|---|---|---|---|
| pkSeqID | True | 0.5 | 1.0 | 1.0 |

**Action:** Remove or justify each flagged column, rerun without them, and report both results. Identifier columns (addresses, ports, timestamps) describe the capture setup rather than the traffic.


## C2 Formatting and spelling artifacts (PASS)

No column predicts the label from spelling alone.


## C3 Row order and duplication (FAIL)

File position alone gives balanced accuracy 0.500 (sorted by label; label runs 3 vs ~955 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.5 |
| label runs (observed / expected if shuffled) | 3 / 955 |
| rows with an exact duplicate (%) | 0.0 |
| duplicate groups with conflicting labels (%) | 0.0 |

**Action:** Never use contiguous or head/tail splits on this file; shuffle (or use grouped/time splits) before any split.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
