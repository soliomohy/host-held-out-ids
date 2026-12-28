# XGBoost training divergence on the v3 base (found 2026-12-05, after the v3 impact runs; NOT for the paper yet)

Found while reading the first v2-vs-v3 impact comparison (planting/compare_impact_v3.py, IMPACT_COMPARISON.md):
v3's pooled intervals are wide (often +/- 5-15 MCC points against +/- 0.1-0.5 on v2), and impact_by_clf.csv shows
the width comes from xgb (e.g. P4_t30 random: xgb +/- 32-35, rf and lgbm +/- 0.07). Post-hoc diagnosis; no
record or verdict has been changed.

## Facts
- Clean base, numbers view, plain stratified random split (P0_base, num, random), xgb MCC per seed 0-9:
  - VM, nfstream: 0.993 0.993 0.984 -0.004 0.052 -0.007 0.316 0.000 0.958 0.993 (AUC 0.50-0.60 in seeds 3-7);
  - VM, Zeek: five seeds between 0.0 and 0.38;
  - rf and lgbm on the same splits: 0.991-0.995 in every seed.
- Reproduced on the Mac with the same pinned versions (xgboost 3.4.1, scikit-learn 1.9.1, numpy 2.5.5), scripts
  in planting/diag_xgb_v3/: v3 nfstream P0_base, seeds 0-9: 0.992 0.993 0.228 0.000 0.530 0.000 0.989
  0.194 0.050 0.992. The failing seeds differ from the VM's (the Mac is arm64; the VM's CPU differs), so the failure is not bit-repeatable
  across machines; on one machine it is (n_jobs=1 gives the same result as n_jobs=-1).
- The same code and versions on the v2 base (data/testbed_v2/planted/P0_base.csv): 0.938-0.945 in all ten seeds,
  matching strand E's records. Over every v2 record, xgb has AUC < 0.65 where rf has AUC > 0.9 in 1 record (corrected 2026-12-05: 7 of 1,580 against all v2 rf records incl. impact_rf_b.jsonl; the first count used impact_rf.jsonl only); on v3
  in 308 of 1,480 scored records (nfstream) and 158 of 1,480 (Zeek).
- Mechanism (seed 7, nfstream, Mac): xgb's training log loss is 0.016 after the first tree and RISES to 0.73 after
  100 trees: the boosting diverges. xgboost >= 2.0 starts from the class prior (base_score = 0.0125 here) instead
  of 0.5; with the default learning rate 0.3 on a nearly separable base (rf MCC 0.99), the Newton steps overshoot.
  Diagnostics on that seed (not used for results): base_score=0.5 -> MCC 0.995; learning_rate=0.1 -> 0.994;
  tree_method=exact or max_bin=1024 -> still diverges (0.17, 0.36).
- LightGBM: AUC < 0.65 where rf > 0.9 in 62 (nfstream) / 57 (Zeek) v3 records, almost all in P6/P6c (k1) files
  under loso, group and group_ctrl; 0 on v2. Not diagnosed yet; may be genuine difficulty of those files.

## Consequence (to decide; nothing changed)
The v3 impact comparison pools rf, xgb and lgbm. On v3, xgb's divergence adds seed-to-seed noise unrelated to the
planted problems, so many "differs" verdicts against v2 come from that noise, not from the testbed.
Options: report as run with this disclosed (and per-classifier rows); or a dated amendment that
changes xgb's setting for v3 AND v2 (rerun both, so the comparison stays like for like), disclosed as a correction
found after seeing results.
