# idsaudit report

- file: `data/audit_new/cic2017/cic2017_sample400k.csv`  (362,518 rows, 85 candidate columns, attack share 0.1972)
- label column: `Label`; group column: `Source IP`; time column: `ts_fixed`; seed 0; 77.4 s
- **overall: FAIL**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | WARN | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 4 more reach >= 0.95; 3 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | PASS | No column predicts the label from spelling alone. |
| C3 Row order and duplication | FAIL | File position alone gives balanced accuracy 0.860 (sorted by label; label runs 9437 vs ~114779 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |
| C4 Generalisation to unseen hosts and periods | FAIL | [host] Whole hosts ('Source IP', 9127 groups) held out. MCC 0.991 (random split) -> 0.614 (random split with the same training size and class mix as the host-grouped split) -> 0.009 (host-grouped split). Raw gap +0.982; controlled gap (matched random minus host-grouped) +0.605 ± 0.402 over 3 paired seeds; 38% of the raw gap is explained by training size and class mix alone. 7 seed(s) skipped (invalid split). [time] Time column 'ts_fixed', 3 of 6 expanding windows valid. MCC 0.992 (random split) -> 0.967 (random split with the same training size and class mix as the chronological split) -> 0.499 (chronological split). Raw gap +0.493; controlled gap (matched random minus chronological) +0.468 ± 1.168 over 3 paired seeds [interval includes 0]; 5% of the raw gap is explained by training size and class mix alone. |

## C1 Identifiers and single-column leakage (WARN)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 4 more reach >= 0.95; 3 of the strong ones look like identifiers by name.

| column | identifier_like | bacc_canon | bacc_tree | best |
|---|---|---|---|---|
| Source IP | True | 0.9979 |  | 0.9979 |
| Destination IP | True | 0.9928 |  | 0.9928 |
| Timestamp | True | 0.9517 |  | 0.9517 |
| ts_fixed | False | 0.9517 | 0.9271 | 0.9517 |

**Action:** Remove or justify each flagged column, rerun without them, and report both results. Identifier columns (addresses, ports, timestamps) describe the capture setup rather than the traffic.


## C2 Formatting and spelling artifacts (PASS)

No column predicts the label from spelling alone.


## C3 Row order and duplication (FAIL)

File position alone gives balanced accuracy 0.860 (sorted by label; label runs 9437 vs ~114779 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.8597 |
| label runs (observed / expected if shuffled) | 9437 / 114779 |
| rows with an exact duplicate (%) | 0.0 |
| duplicate groups with conflicting labels (%) | 0.0 |

**Action:** Never use contiguous or head/tail splits on this file; shuffle (or use grouped/time splits) before any split.


## C4 Generalisation to unseen hosts and periods (FAIL)

[host] Whole hosts ('Source IP', 9127 groups) held out. MCC 0.991 (random split) -> 0.614 (random split with the same training size and class mix as the host-grouped split) -> 0.009 (host-grouped split). Raw gap +0.982; controlled gap (matched random minus host-grouped) +0.605 ± 0.402 over 3 paired seeds; 38% of the raw gap is explained by training size and class mix alone. 7 seed(s) skipped (invalid split). [time] Time column 'ts_fixed', 3 of 6 expanding windows valid. MCC 0.992 (random split) -> 0.967 (random split with the same training size and class mix as the chronological split) -> 0.499 (chronological split). Raw gap +0.493; controlled gap (matched random minus chronological) +0.468 ± 1.168 over 3 paired seeds [interval includes 0]; 5% of the raw gap is explained by training size and class mix alone.

| measure | value |
|---|---|
| host: host-grouped: MCC random split | 0.9909 |
| host: host-grouped: MCC random split, size and class mix matched | 0.6145 |
| host: host-grouped: MCC host-grouped split | 0.0094 |
| host: host-grouped: raw gap | 0.9816 |
| host: host-grouped: controlled gap (mean) | 0.6051 |
| host: host-grouped: controlled gap (95% half-width) | 0.4016 |
| host: host-grouped: seeds used | 3 |
| host: groups | 9127 |
| host: features used | 70 |
| host: columns excluded (identifiers/flagged) | Destination IP, Destination Port, Flow ID, Source IP, Source Port, Timestamp, ts_fixed |
| time: chronological: MCC random split | 0.9921 |
| time: chronological: MCC random split, size and class mix matched | 0.9674 |
| time: chronological: MCC chronological split | 0.4995 |
| time: chronological: raw gap | 0.4926 |
| time: chronological: controlled gap (mean) | 0.468 |
| time: chronological: controlled gap (95% half-width) | 1.1679 |
| time: chronological: seeds used | 3 |

**Action:** Report a host-grouped (or time-aware) result next to the random one, over many splits; random-split scores overstate performance on new hosts.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
