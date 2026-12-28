# Edge-IIoTset without session fields: plan (2026-12-23, written before any run)
**Post hoc.** Prompted by Uysal (IEEE Access 2026, 10.1109/ACCESS.2026.3750038), read today: on Edge-IIoTset, removing
tcp.srcport, tcp.dstport, udp.port, udp.stream, tcp.seq, tcp.ack, tcp.ack_raw and tcp.checksum lowered row-level scores,
raised endpoint-disjoint ones and cut the gap from 0.41-0.54 to about 0.11 balanced accuracy. Our 39 model features include five
of the eight: udp.stream, tcp.seq, tcp.ack, tcp.ack_raw, tcp.checksum (the ports are already excluded). No result of ours
without them has been seen.
- **Question:** how much of our controlled host gap on Edge-IIoTset (68.2 +/- 7.3) rests on these five fields?
- **Runs:** the paper's host split and matched control (src/ids_lf.py, unchanged), seeds 0-9, RF, XGBoost, LightGBM, twice: all 39
  features, and the 34 left without the five. Both on this Mac, because XGBoost here differs from the recorded runs; full is compared
  with reduced only within this machine. Rows and splits are the same in both (no new deduplication).
- **Primary:** pooled controlled gap (matched minus host, MCC points) with 95% t interval for both sets, and the paired change.
  "Cost remains" if the reduced set's interval excludes 0. Per classifier as secondary, plus balanced accuracy for comparison with Uysal.
- **Also reported:** which of the few hosts that carry benign traffic is on the test side per seed; the lookup gap of
  hostcv/ on the reduced set (a 16th case, never added to the 15).
- Whatever comes out is reported in the paper next to 68.2, which stays as the pre-specified number.
