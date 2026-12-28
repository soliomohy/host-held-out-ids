# idsaudit report

- file: `../third_party/cmp_data/NF-ToN-IoT.csv`  (299,971 rows, 12 candidate columns, attack share 0.8032)
- label column: `Label`; group column: `IPV4_SRC_ADDR`; time column: `None`; seed 0; 18.7 s
- **overall: FAIL**

| check | status | finding |
|---|---|---|
| C4 Generalisation to unseen hosts and periods | FAIL | [host] Whole hosts ('IPV4_SRC_ADDR', 76 groups) held out. MCC 0.971 (random split) -> 0.967 (random split with the same training size and class mix as the host-grouped split) -> 0.674 (host-grouped split). Raw gap +0.298; controlled gap (matched random minus host-grouped) +0.293 ± 0.148 over 9 paired seeds; 2% of the raw gap is explained by training size and class mix alone. 1 seed(s) skipped (invalid split). [time] No time column given (use --time-col). |

## C4 Generalisation to unseen hosts and periods (FAIL)

[host] Whole hosts ('IPV4_SRC_ADDR', 76 groups) held out. MCC 0.971 (random split) -> 0.967 (random split with the same training size and class mix as the host-grouped split) -> 0.674 (host-grouped split). Raw gap +0.298; controlled gap (matched random minus host-grouped) +0.293 ± 0.148 over 9 paired seeds; 2% of the raw gap is explained by training size and class mix alone. 1 seed(s) skipped (invalid split). [time] No time column given (use --time-col).

| measure | value |
|---|---|
| host: host-grouped: MCC random split | 0.9713 |
| host: host-grouped: MCC random split, size and class mix matched | 0.9667 |
| host: host-grouped: MCC host-grouped split | 0.6737 |
| host: host-grouped: raw gap | 0.2976 |
| host: host-grouped: controlled gap (mean) | 0.293 |
| host: host-grouped: controlled gap (95% half-width) | 0.1481 |
| host: host-grouped: seeds used | 9 |
| host: groups | 76 |
| host: features used | 7 |
| host: columns excluded (identifiers/flagged) | IPV4_DST_ADDR, IPV4_SRC_ADDR, L4_DST_PORT, L4_SRC_PORT, OUT_BYTES |

**Action:** Report a host-grouped (or time-aware) result next to the random one, over many splits; random-split scores overstate performance on new hosts.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
