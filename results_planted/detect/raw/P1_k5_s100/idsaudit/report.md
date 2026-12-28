# idsaudit report

- file: `data/testbed_v2/planted/P1_k5_s100.csv`  (1,331,602 rows, 13 candidate columns, attack share 0.0215)
- label column: `Label`; group column: `IPV4_SRC_ADDR`; time column: `FLOW_START_MILLISECONDS`; seed 0; 27.3 s
- **overall: FAIL**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | PASS | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 0 more reach >= 0.95; 0 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | FAIL | 5 column(s) predict the label from how values are written (raw spelling) but not from what they mean (canonical value): e.g. '0' vs '0.0', '' vs 'NaN'. |
| C3 Row order and duplication | PASS | File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 34843 vs ~56049 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |
| C4 Generalisation to unseen hosts and periods | SKIP | [host] No valid grouped split in 3 seeds (a test side lacked a class or had < 5% minority). [time] No chronological window had both classes (>= min minority share) on both sides; attacks are probably confined to a few time windows. |

## C1 Identifiers and single-column leakage (PASS)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 0 more reach >= 0.95; 0 of the strong ones look like identifiers by name.


## C2 Formatting and spelling artifacts (FAIL)

5 column(s) predict the label from how values are written (raw spelling) but not from what they mean (canonical value): e.g. '0' vs '0.0', '' vs 'NaN'.

| column | bacc_raw | bacc_canon |
|---|---|---|
| TCP_FLAGS | 1.0 | 0.7102 |
| OUT_PKTS | 0.9999 | 0.5954 |
| OUT_BYTES | 0.9998 | 0.8613 |
| L7_PROTO | 0.9997 | 0.5897 |
| FLOW_DURATION_MILLISECONDS | 0.9961 | 0.5787 |

**Action:** The label can be read off a formatting convention of the export, not off the traffic. Normalise value formats before training; report results after normalisation.


## C3 Row order and duplication (PASS)

File position alone gives balanced accuracy 0.500 (not sorted by label; label runs 34843 vs ~56049 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.5 |
| label runs (observed / expected if shuffled) | 34843 / 56049 |
| rows with an exact duplicate (%) | 0.0 |
| duplicate groups with conflicting labels (%) | 0.0 |


## C4 Generalisation to unseen hosts and periods (SKIP)

[host] No valid grouped split in 3 seeds (a test side lacked a class or had < 5% minority). [time] No chronological window had both classes (>= min minority share) on both sides; attacks are probably confined to a few time windows.

**Action:** Without a host or time column, generalisation beyond random flow-level splits cannot be assessed; state this as a limitation.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
