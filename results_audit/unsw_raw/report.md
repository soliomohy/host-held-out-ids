# idsaudit report

- file: `data/audit_new/unsw/UNSW-NB15_1.csv, data/audit_new/unsw/UNSW-NB15_2.csv, data/audit_new/unsw/UNSW-NB15_3.csv, data/audit_new/unsw/UNSW-NB15_4.csv`  (399,664 rows, 47 candidate columns, attack share 0.1259)
- label column: `Label`; group column: `srcip`; time column: `Stime`; seed 0; 46.0 s
- **overall: WARN**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | WARN | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 5 more reach >= 0.95; 2 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | PASS | File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 33049 vs ~87979 expected if shuffled). 16.6% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |
| C4 Generalisation to unseen hosts and periods | PASS | [host] MCC 0.962 under a random flow-level split vs 0.954 when whole hosts ('srcip', 42 groups) are held out: gap +0.008 (mean of 1 valid seed(s), 2 skipped). [time] MCC 0.964 under a random split vs 0.958 when training on earlier traffic and testing on later traffic ('Stime', 3 of 3 expanding windows valid): gap +0.006. |

## C1 Identifiers and single-column leakage (WARN)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 5 more reach >= 0.95; 2 of the strong ones look like identifiers by name.

| column | identifier_like | bacc_canon | bacc_tree | best |
|---|---|---|---|---|
| dstip | True | 0.9905 |  | 0.9905 |
| srcip | True | 0.9905 |  | 0.9905 |
| sttl | False | 0.9901 | 0.9901 | 0.9901 |
| ct_state_ttl | False | 0.9875 | 0.9875 | 0.9875 |
| sbytes | False | 0.9519 | 0.8567 | 0.9519 |

**Action:** Remove or justify each flagged column, rerun without them, and report both results. Identifier columns (addresses, ports, timestamps) describe the capture setup rather than the traffic.


## C2 Formatting and spelling artifacts (PASS)

No column predicts the label from spelling alone.


## C3 Row order and duplication (PASS)

File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 33049 vs ~87979 expected if shuffled). 16.6% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.5 |
| label runs (observed / expected if shuffled) | 33049 / 87979 |
| rows with an exact duplicate (%) | 16.6 |
| duplicate groups with conflicting labels (%) | 0.0 |


## C4 Generalisation to unseen hosts and periods (PASS)

[host] MCC 0.962 under a random flow-level split vs 0.954 when whole hosts ('srcip', 42 groups) are held out: gap +0.008 (mean of 1 valid seed(s), 2 skipped). [time] MCC 0.964 under a random split vs 0.958 when training on earlier traffic and testing on later traffic ('Stime', 3 of 3 expanding windows valid): gap +0.006.

| measure | value |
|---|---|
| host: MCC, random split | 0.962 |
| host: MCC, host-grouped split | 0.9535 |
| host: gap | 0.0085 |
| host: groups | 42 |
| host: features used | 32 |
| host: columns excluded (identifiers/flagged) | Ltime, Stime, ct_state_ttl, dsport, dstip, sbytes, sport, srcip, sttl |
| time: MCC, random split | 0.9641 |
| time: MCC, chronological split | 0.9576 |
| time: gap | 0.0065 |
| time: windows used | 3 |
| time: attack share in test windows | 0.22, 0.20, 0.21 |

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
