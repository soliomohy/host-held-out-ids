# LightGBM failures on the time-confined files: POST-HOC diagnosis (2026-12-05)

Looked at after the v3 results were seen (V3_REVIEW.md 6a). Changes no record and no verdict. Script: lgbmdiag.py
(same random split as impact.py: train_test_split(test_size=0.3, stratify=y, random_state=seed); same classifier,
LGBMClassifier(n_estimators=100, n_jobs=-1, random_state=seed, verbose=-1)); outputs run_*.txt. Mac, pinned env
(lightgbm 4.7.0, scikit-learn 1.9.1, numpy 2.5.5, pandas 3.1.1).

## Where it fails (records where LightGBM is >= 0.3 MCC below random forest on the same file/view/split/fold/seed)
- v2: 12 of 1,510 (10 with AUC < 0.9, all P6/P6c); v3 nfstream 112 (107 with AUC < 0.9, 106 of them P6/P6c);
  v3 Zeek 91 (89 with AUC < 0.9, 86 P6/P6c). Under every split, including the plain random split.
- These files have the lowest training attack share (0.41% on v3, 0.74% on v2; base 1.25% / 2.2%) and are nearly
  separable (random forest MCC 0.98-0.99 on the same splits).
- A different, smaller pattern is not this mechanism and was not investigated: 5 v3 nfstream host-split records
  (P0_base, P1, P2 files) with AUC >= 0.99 but MCC 0.67-0.70 (ranking intact, about 0.9% false alarms).

## Mechanism (training diverges)
With default settings the leaf outputs explode and the training log loss rises after an early minimum:

| record (Mac) | default MCC / AUC | train log loss: min @ tree -> last | largest leaf |abs| |
|---|---|---|---|
| v3 nfstream P6c_k1 random s5 (VM 0.05) | 0.12 / 0.60 | 0.0019 @ 54 -> 0.222 | 12,507,864 |
| v3 nfstream P6c_k1 random s0 | 0.49 / 0.81 | 0.0008 @ 39 -> 0.256 | 3,581,791 |
| v3 nfstream P6c_k1 random s3 | 0.81 / 0.84 | 0.0024 @ 20 -> 0.044 | 733,311 |
| v3 Zeek P6_k1 random s0 (VM 0.05) | 0.74 / 0.58 | 0.0007 @ 31 -> 0.062 | 699,330 |
| v2 P6_k1 random s6 (VM 0.22) | 0.94 / 0.999 | 0.0028 @ 100 (no rise) | 441 |

Reading: LightGBM starts from the class prior (boost_from_average; log-odds about -5.5 at 0.4% attacks). Leaves
holding mostly confidently classified flows have tiny hessian sums (p(1-p) near 0, default minimum 0.001), so their
Newton step (gradient sum / hessian sum) becomes huge; later trees overcorrect. The same family of problem as XGBoost's
before Amendment X1 (prior start + near-separable data). Not genuine difficulty of the files.
Not bit-repeatable across machines: the v2 record failed on the VM, not on the Mac (as for XGBoost).

Each of these settings alone removes it on every record tried (seed 5 all four; seeds 0, 3 and Zeek s0 max_delta_step):
learning_rate 0.05, min_sum_hessian_in_leaf 1, boost_from_average False, max_delta_step 1 -> MCC 0.973-0.990, AUC 1.000,
largest leaf 0.7-18.7, training loss falling to the last tree. Diagnostics only, not used for results.

## Consequence
- Pooled rows of P6/P6c files on v3 (and a few on v2) mix this failure in; the paper's P6 vs control (session out)
  result holds for each classifier, so no stated conclusion depends on it.
- Options: (a) report as run, stating the mechanism (current text says "unstable"); or (b) an amendment like X1,
  written before any rerun: one LightGBM setting changed for v2 AND v3 (e.g. boost_from_average=False, the analogue
  of X1's base_score 0.5), every LightGBM record rerun on one machine, the fixed check (LightGBM AUC < 0.65 where rf
  AUC > 0.9) reported before and after, tables refilled and the change disclosed. That check today: v2 0 (corrected: 11, against all v2 rf records incl. impact_rf_b.jsonl), v3 nfstream 62,
  Zeek 57 (of 1,610 LightGBM records each, P5 included). Rerun cost on the Mac: 4,830 records at about 4-5 s per fit
  here (the X1 xgb rerun of 4,630 records took 4.5 h), so roughly 8-10 hours.
