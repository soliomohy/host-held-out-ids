# idsaudit report

- file: `third_party/cmp_data/Edge-raw.csv`  (300,120 rows, 61 candidate columns, attack share 0.2706)
- label column: `Attack_label`; group column: `None`; time column: `None`; seed 0; 17.3 s
- **overall: FAIL**

| check | status | finding |
|---|---|---|
| C1 Identifiers and single-column leakage | PASS | 0 column(s) alone reach >= 0.999 held-out balanced accuracy, 0 more reach >= 0.95; 0 of the strong ones look like identifiers by name. |
| C2 Formatting and spelling artifacts | FAIL | 5 column(s) predict the label from how values are written (raw spelling) but not from what they mean (canonical value): e.g. '0' vs '0.0', '' vs 'NaN'. |
| C3 Row order and duplication | FAIL | File position alone gives balanced accuracy 0.962 (sorted by label; label runs 2 vs ~118474 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels. |

## C1 Identifiers and single-column leakage (PASS)

0 column(s) alone reach >= 0.999 held-out balanced accuracy, 0 more reach >= 0.95; 0 of the strong ones look like identifiers by name.


## C2 Formatting and spelling artifacts (FAIL)

5 column(s) predict the label from how values are written (raw spelling) but not from what they mean (canonical value): e.g. '0' vs '0.0', '' vs 'NaN'.

| column | bacc_raw | bacc_canon |
|---|---|---|
| dns.qry.name.len | 1.0 | 0.5002 |
| mqtt.conack.flags | 1.0 | 0.5 |
| mqtt.msg | 1.0 | 0.5 |
| mqtt.protoname | 1.0 | 0.5 |
| mqtt.topic | 1.0 | 0.5 |

**Action:** The label can be read off a formatting convention of the export, not off the traffic. Normalise value formats before training; report results after normalisation.


## C3 Row order and duplication (FAIL)

File position alone gives balanced accuracy 0.962 (sorted by label; label runs 2 vs ~118474 expected if shuffled). 0.0% of rows have an exact duplicate (feature-wise); 0.00% of duplicate groups carry conflicting labels.

| measure | value |
|---|---|
| file-order balanced accuracy | 0.9618 |
| label runs (observed / expected if shuffled) | 2 / 118474 |
| rows with an exact duplicate (%) | 0.03 |
| duplicate groups with conflicting labels (%) | 0.0 |

**Action:** Never use contiguous or head/tail splits on this file; shuffle (or use grouped/time splits) before any split.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
