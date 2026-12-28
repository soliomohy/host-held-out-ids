# idsaudit report

- file: `../data/audit_new/unsw/UNSW-NB15_1.csv, ../data/audit_new/unsw/UNSW-NB15_2.csv, ../data/audit_new/unsw/UNSW-NB15_3.csv, ../data/audit_new/unsw/UNSW-NB15_4.csv`  (399,664 rows, 47 candidate columns, attack share 0.1259)
- label column: `Label`; group column: `srcip`; time column: `Stime`; seed 0; 59.1 s
- **overall: PASS**

| check | status | finding |
|---|---|---|
| C4 Generalisation to unseen hosts and periods | PASS | [host] Whole hosts ('srcip', 42 groups) held out. MCC 0.960 (random split) -> 0.936 (random split with the same training size and class mix as the host-grouped split) -> 0.762 (host-grouped split). Raw gap +0.198; controlled gap (matched random minus host-grouped) +0.174 ± 0.270 over 6 paired seeds [interval includes 0]; 12% of the raw gap is explained by training size and class mix alone. 4 seed(s) skipped (invalid split). [time] Time column 'Stime', 6 of 6 expanding windows valid. MCC 0.963 (random split) -> 0.951 (random split with the same training size and class mix as the chronological split) -> 0.933 (chronological split). Raw gap +0.030; controlled gap (matched random minus chronological) +0.018 ± 0.051 over 6 paired seeds [interval includes 0]; 40% of the raw gap is explained by training size and class mix alone. |

## C4 Generalisation to unseen hosts and periods (PASS)

[host] Whole hosts ('srcip', 42 groups) held out. MCC 0.960 (random split) -> 0.936 (random split with the same training size and class mix as the host-grouped split) -> 0.762 (host-grouped split). Raw gap +0.198; controlled gap (matched random minus host-grouped) +0.174 ± 0.270 over 6 paired seeds [interval includes 0]; 12% of the raw gap is explained by training size and class mix alone. 4 seed(s) skipped (invalid split). [time] Time column 'Stime', 6 of 6 expanding windows valid. MCC 0.963 (random split) -> 0.951 (random split with the same training size and class mix as the chronological split) -> 0.933 (chronological split). Raw gap +0.030; controlled gap (matched random minus chronological) +0.018 ± 0.051 over 6 paired seeds [interval includes 0]; 40% of the raw gap is explained by training size and class mix alone.

| measure | value |
|---|---|
| host: host-grouped: MCC random split | 0.9605 |
| host: host-grouped: MCC random split, size and class mix matched | 0.9364 |
| host: host-grouped: MCC host-grouped split | 0.7622 |
| host: host-grouped: raw gap | 0.1983 |
| host: host-grouped: controlled gap (mean) | 0.1743 |
| host: host-grouped: controlled gap (95% half-width) | 0.27 |
| host: host-grouped: seeds used | 6 |
| host: groups | 42 |
| host: features used | 32 |
| host: columns excluded (identifiers/flagged) | Ltime, Stime, ct_state_ttl, dsport, dstip, sbytes, sport, srcip, sttl |
| time: chronological: MCC random split | 0.9632 |
| time: chronological: MCC random split, size and class mix matched | 0.9512 |
| time: chronological: MCC chronological split | 0.933 |
| time: chronological: raw gap | 0.0301 |
| time: chronological: controlled gap (mean) | 0.0182 |
| time: chronological: controlled gap (95% half-width) | 0.0506 |
| time: chronological: seeds used | 6 |

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
