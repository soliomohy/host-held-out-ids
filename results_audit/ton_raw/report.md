# idsaudit report

- file: `data/audit_new/ton/Train_Test_Network_dataset/train_test_network.csv`  (211,043 rows, 42 candidate columns, attack share 0.7631)
- label column: `label`; group column: `src_ip`; time column: `None`; seed 0; 16.5 s
- **overall: FAIL**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | WARN | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 1 more reach >= 0.95; 1 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | FAIL | File position alone gives balanced accuracy 0.921 (sorted by label; label runs 3 vs ~76309 expected if shuffled). 13.1% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |
| C4 Generalisation to unseen hosts and periods | PASS | [host] MCC 0.970 under a random flow-level split vs 0.873 when whole hosts ('src_ip', 51 groups) are held out: gap +0.097 (mean of 3 valid seed(s)). [time] No time column given (use --time-col). |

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


## C4 Generalisation to unseen hosts and periods (PASS)

[host] MCC 0.970 under a random flow-level split vs 0.873 when whole hosts ('src_ip', 51 groups) are held out: gap +0.097 (mean of 3 valid seed(s)). [time] No time column given (use --time-col).

| measure | value |
|---|---|
| host: MCC, random split | 0.9705 |
| host: MCC, host-grouped split | 0.873 |
| host: gap | 0.0975 |
| host: groups | 51 |
| host: features used | 12 |
| host: columns excluded (identifiers/flagged) | dst_ip, dst_ip_bytes, dst_port, src_ip, src_ip_bytes, src_port |

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
