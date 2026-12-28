# idsaudit report

- file: `../third_party/cmp_data/ToN-raw.csv`  (211,043 rows, 42 candidate columns, attack share 0.7631)
- label column: `label`; group column: `src_ip`; time column: `None`; seed 0; 21.4 s
- **overall: WARN**

| check | status | finding |
|---|---|---|
| C4 Generalisation to unseen hosts and periods | WARN | [host] Whole hosts ('src_ip', 51 groups) held out. MCC 0.969 (random split) -> 0.964 (random split with the same training size and class mix as the host-grouped split) -> 0.808 (host-grouped split). Raw gap +0.161; controlled gap (matched random minus host-grouped) +0.156 ± 0.130 over 9 paired seeds; 3% of the raw gap is explained by training size and class mix alone. 1 seed(s) skipped (invalid split). [time] No time column given (use --time-col). |

## C4 Generalisation to unseen hosts and periods (WARN)

[host] Whole hosts ('src_ip', 51 groups) held out. MCC 0.969 (random split) -> 0.964 (random split with the same training size and class mix as the host-grouped split) -> 0.808 (host-grouped split). Raw gap +0.161; controlled gap (matched random minus host-grouped) +0.156 ± 0.130 over 9 paired seeds; 3% of the raw gap is explained by training size and class mix alone. 1 seed(s) skipped (invalid split). [time] No time column given (use --time-col).

| measure | value |
|---|---|
| host: host-grouped: MCC random split | 0.9691 |
| host: host-grouped: MCC random split, size and class mix matched | 0.9644 |
| host: host-grouped: MCC host-grouped split | 0.8084 |
| host: host-grouped: raw gap | 0.1606 |
| host: host-grouped: controlled gap (mean) | 0.156 |
| host: host-grouped: controlled gap (95% half-width) | 0.1305 |
| host: host-grouped: seeds used | 9 |
| host: groups | 51 |
| host: features used | 12 |
| host: columns excluded (identifiers/flagged) | dst_ip, dst_ip_bytes, dst_port, src_ip, src_ip_bytes, src_port |

**Action:** Report a host-grouped (or time-aware) result next to the random one, over many splits; random-split scores overstate performance on new hosts.

---
Screening, not proof: a flag is a reason to look; a pass does not establish that an evaluation is valid.
