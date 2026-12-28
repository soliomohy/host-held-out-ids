# Planted-artifact files (Paper 2, section 5.9)

`plant.py` takes the clean testbed base (the three `balanced` sessions, pooled in time order) and writes one derived
file per problem and strength, each with a manifest and a record of exactly which rows changed. Plan:
`paper2_material/PLAN_planted_artifacts.md`. P5 (host-confined) and P6 (time-confined) are captured with the
orchestrator's `host_confined` / `time_confined` modes, not planted.

```
.venv/bin/python planting/plant.py --base data/testbed_v2/balanced_s1.csv data/testbed_v2/balanced_s2.csv \
    data/testbed_v2/balanced_s3.csv --out data/testbed_v2/planted            # all problems, seed 0
.venv/bin/python planting/plant.py ... --only P4 --seed 1                   # one problem, another seed
```

## Files written (22)
| File | Problem | What changes |
|---|---|---|
| `P0_base` | clean base, same reader/writer | nothing (negative control) |
| `P1_k{1,3,5}_s{10,50,100}` | formatting artifact | in the first k of OUT_BYTES, OUT_PKTS, TCP_FLAGS, FLOW_DURATION_MILLISECONDS, L7_PROTO, integers are written in float notation (`0` -> `0.0`) for 10/50/100 % of attack rows |
| `P2_s{10,40,100}` | identifier leak | source address of 10/40/100 % of attack flows -> `172.30.0.250` (never used in the lab) |
| `P3_{sorted,blocks20,shuffled}` | row order | rows sorted benign-then-families (stable); 20 alternating label blocks; random shuffle (control) |
| `P4_t{10,30,60}` | feature-vector twins | +10/30/60 % copies of random rows, with another lab host as source, a new ephemeral port and a start 1-60 s later; same features, destination, session and label |
| `P7_c{1,3}` | capture-dependent encoding | in the last session only, `0` -> empty field in OUT_BYTES (and OUT_PKTS, TCP_FLAGS) |
| `P8_binary_only` | leak visible only for the binary label | every attack flow and a computed number of benign flows get one of four tag addresses `172.30.0.240-243`; at each address largest family < benign < all attacks |

Each `<name>.csv` has `<name>.manifest.json` (problem, parameters, seed, MD5 of the file and of the base files, rows,
attack share, twin share, verification result) and `<name>.changes.npz` (changed row indices; for P3 the permutation;
for P4 `is_copy` and `source_row`). `index.csv` lists all files.

## Built-in verification (runs on every file)
- P0, P1, P2, P7, P8: cell-by-cell comparison with the base; only the manifest's rows and columns may differ, and
  every listed row must differ.
- P3: same multiset of rows as the base (row hashes).
- P4: the base rows are unchanged and in order; every copy equals its source row on features, destination, session
  and label.
A file that fails is not kept as valid: the script stops.

## Test on synthetic sessions (2026-11-24)
Three synthetic sessions with session 1's family mix (122,736 rows): all 22 files verified. idsaudit 0.1.0 (C1-C3):
P0 PASS; P1_k1_s100 C2 FAIL; P2_s100 C1 FAIL (identifier); P3_sorted and P3_blocks20 C3 FAIL (2 and 20 label runs vs
~5,351 expected); P8 C1 WARN; P7_c1 PASS (idsaudit has no capture-missingness check; leakdepth's capture check is the
one expected to see it). P8 address lookup: binary balanced accuracy 0.992, every single family 0.500.
These are checks of the planting code, not results; the real numbers come from the real base.

## Notes for the analysis
- P1 leaves numeric values unchanged: a pipeline that parses numbers is unaffected, so its impact must be measured with
  a string/categorical encoding (as in the Edge-IIoTset recipe) and its detection with the tools.
- In the balanced base every session has about the same attack share, so P7 is a capture artifact that is not
  label-informative by design; it tests capture checks, and its label effect is expected near zero.
- P2, P4 and P8 change source addresses, so they also change the host-grouped split; that is part of the problem.
- Strengths follow the plan; any change must be recorded here and in the manifests (they are generated from the code).

## Impact experiments (`impact.py`, `impact_summary.py`, compute VM: `compute/run_batch9.sh`)
Impact = planted MCC minus clean-base MCC, paired by (feature view, split, fold, classifier, seed); pooled over the
three classifiers within a seed, then mean and 95 % t-interval over seeds 0-9. Each problem runs only under the
practice that can expose it (and one practice that should not, as a negative check); the base runs under all:

| Problem | Feature views | Splits |
|---|---|---|
| P0 base | num, num_id, str | random, group (+ matched control), loso, position |
| P1 formatting | str (num = negative check) | random, group |
| P2 identifier | num_id (num = negative check) | random, group |
| P3 order | num | position (random = negative check) |
| P4 twins | num | random, group |
| P5 / P6 captured | num | random, group, loso |
| P7 capture encoding | num | loso, random |
| P8 binary-only | num_id (num = negative check) | random, group |

Views: `num` = eight NetFlow features parsed as numbers (blank -> NaN); `num_id` = plus addresses (integer) and ports;
`str` = the eight features label-encoded from their raw strings (sorted codes fitted on training, unseen -1).
Splits: `random` stratified 70/30; `group` = src/ids_lf.py host rule, with `group_ctrl` = matched random control;
`loso` = leave one session out; `position` = first 70 % of the file for training (shuffle=False).
Outputs: `impact_pooled.csv`, `impact_by_clf.csv`, `group_gap_change.csv` (change of matched-minus-grouped gap),
`status.csv` and `summary.md`; splits that cannot be scored (no valid host split; one class on a side) are counted,
never averaged.

Reading notes: under `str` the clean base scores low, because sorted string codes lose numeric order; read P1's
impact next to the base's `num` score. On the synthetic test (2 seeds, 3 classifiers) the negative checks were exactly
0, P1/P2/P4/P8 were distinguishable, P2 at 100 % left no valid host split (all attacks on one address), and P3 sorted
under `position` had no attack in training (one_class_side). Full plan: 1,220 fits per classifier on the real base.

## Detection experiments (`detect.py`, `ld_one.py`; Mac, the three tools' own environments)
```
.venv/bin/python planting/detect.py run   --dir data/testbed_v2/planted --out results_planted/detect   # resumable
.venv/bin/python planting/detect.py score --dir data/testbed_v2/planted --out results_planted/detect
```
`run` executes idsaudit (full file, C1-C4, C4 with 3 seeds), leakdepth (full file, random 70/30 split seed 0, SESSION
as capture unit, flow start in seconds) and DataBadSmells SingleFeatureEfficacyTest (one run per attack family, on an
order-preserving 100,000-row sample with the same row positions in every file that has the base's row count;
identifiers kept). `score` writes `detect_matrix.csv` (file x tool: yes / no / n/a), `detect_decisions.csv` (with
the evidence and every other new flag) and `detect_signals.csv` (all values read).

Rule: DETECTED = the signal that concerns the planted property is in the tool's output on the planted file and not on
the clean base (per-problem signals in the docstring of `detect.py`). n/a = the tool has no check for that problem.
The base's own flags are listed separately (false alarms unless they are genuine traffic signal). DataBadSmells reports
F1 scores without a threshold; the 0.95 used here is ours (idsaudit's flag level).

Synthetic test (2026-11-25; 46,080 rows; DataBadSmells on 20,000 rows and 3 families):

| File | idsaudit | leakdepth | DataBadSmells |
|---|---|---|---|
| P1_k5_s100 | yes (C2, all 5 columns) | n/a | no (the tool parses numbers, so `0` and `0.0` are equal) |
| P2_s100 | yes (C1) | no | yes (F1 1.000) |
| P3_sorted | yes (C3, 2 runs vs 2,110) | n/a | n/a |
| P4_t60 | no (copies differ in address/port/time) | yes (dup overlap 52.9 % vs 0.1 %) | n/a |
| P7_c3 | no | yes (OUT_BYTES only; the other two below its 0.5 missing-share difference) | n/a |
| P8_binary_only | yes (C1, 0.991) | no | no (per-family F1 0.499) |

Base flags: leakdepth overlap-dup / hostpair / session (expected on a random split), none from the other two.
Checks of the code, not results. Captured P5/P6 files: name them `P5_<mode>.csv` / `P6_<mode>.csv` in the planted
folder (same columns); they are scored against the base like the others.

## Added 2026-11-25: P0s1, captured P5, planted P6
- `P0s1_base`: balanced session 1 alone, the same-length reference for the captured host-confined sessions.
- `--captured P5_h1=<host_confined_s4.csv>:hosts_per_family=1 P5_h4=<host_confined_s5.csv>:hosts_per_family=4`: copies the
  captured files through the same reader/writer, with manifests; P5 impact and detection are measured against P0s1.
- `P6_k1`, `P6_k2` (time-confined, planted instead of captured; decision 2026-11-25): each family's attack flows are kept in
  k sessions (round-robin assignment, in the manifest) and removed elsewhere; benign flows unchanged. `P6c_k1`, `P6c_k2`:
  size-matched controls that remove the same number of attack flows per family from any session. Impact is reported
  against the base AND as "P6_k<k> vs control" (isolates confinement from fewer attack flows). P6 runs under random,
  group and leave-one-session-out. Synthetic test: P6_k1 detected by leakdepth (capture-confined classes), its control
  not; P6_k2 not detected (a class in two captures is not "confined" in leakdepth's sense). Total: 27 files + captured.

## Role-stratified host split (sensitivity check for unseen device types; added 2026-11-25)
Why: in the session checks (one GroupShuffleSplit draw, the same in sessions 1 and 2) all four cameras fell on the test
side and 7-12 % of their benign flows were flagged; other roles <= 0.02 %. The paper's host rule (src/ids_lf.py) rarely
does that: on a synthetic three-session base with the testbed's 41 source hosts, all four cameras were on the test side
in 2 of 400 draws (0.5 %).
What `impact.py` adds (numbers view; P0, P0s1, P5): split `group_role` = within every device role (from
`testbed_roles.json`, generated from the compose file) 30 % of its hosts (at least 1, at most all but 1) go to test, so
no role is unseen in training; single-host roles (servers, attacker, unknown) go to either side at random; same class
constraint; plus `group_role_ctrl` (matched control). Every `group` and `group_role` record stores `fpr_by_role`
(benign flows and false alarms per role of the source host), `test_hosts_by_role` and `hosts_by_role`.
`impact_summary.py` writes `role_fpr_long.csv` and `role_fpr.csv`: false-alarm rate per role and split (mean over
seeds, 95 % interval), the number of seeds in which a role was entirely on the test side, and the rate in those seeds.
Synthetic test with a planted camera effect (camera benign flows look like attacks unless cameras are seen in
training): seed 134 (all cameras held out) group MCC 0.284, cameras 88.6 % false alarms; group_role 0.906, cameras 0 %.

## Per-family recall (added 2026-11-25)
Every impact record stores `recall_by_family` = {family: [test flows, detected, training flows]}. `impact_summary.py`
writes `family_recall_long.csv`, `family_recall.csv` (per file, view, split and family: recall in %, folds pooled by
counts, classifiers averaged within a seed, mean and 95 % interval over seeds, mean test flows, seeds in which the
family had no training flow) and `family_recall_change.csv` (paired change vs the reference: P5 vs P0s1, P6_k vs P6c_k,
others vs P0_base). summary.md shows the clean base's per-family recall and the P5/P6 changes.
Synthetic test (families with signatures that do not generalise): P6_k1 under leave-one-session-out, every family
unseen in training in all 3 seeds, recall 0 % (control 19-89 %, change -19 to -89 points); under the random split
no change (all intervals include 0).

## Figure: per-family recall (`fig_family_recall.py`; added 2026-11-25)
`.venv/bin/python planting/fig_family_recall.py results_planted/summary` -> `paper2_material/figures/fig_family_recall.{pdf,png}`.
Dot plot, families on y, recall on one shared x axis (0-100 %); rows = time-confined (P6_k1, P6_k2 vs control P6c_k1)
and host-confined (P5_h1, P5_h4 vs P0s1); columns = random split | split that holds out what was confined (leave one
session out for P6, host-grouped for P5). Reference = hollow blue, strongest setting = orange, weaker = aqua (the
paper's validated palette); thin grey connectors show the change; 95 % intervals clipped to 0-100; an x marker = the
family had no training flow in every seed. A row is drawn only if its reference and at least one planted file exist.
Rendered and checked on synthetic data (2026-11-25).

## Figure: detection matrix (`fig_detection.py`; added 2026-11-25)
`.venv/bin/python planting/fig_detection.py results_planted/detect` -> `paper2_material/figures/fig_detection.{pdf,png}`.
One row per derived file, grouped under problem headings and ordered weak to strong (controls first), one column per
tool. Cells: yes (blue 600, white text), no (neutral), "no check" (white, hairline border), "yes (false alarm)" on a
control row (orange); every cell carries its word. First row: number of flags each tool raises on the clean base.
Rendered and checked on synthetic detection results (2026-11-25).

## Figure: impact forest plot (`fig_impact.py`; added 2026-11-25)
`.venv/bin/python planting/fig_impact.py results_planted/summary` -> `paper2_material/figures/fig_impact.{pdf,png}`.
One row per derived file under problem headings (weak to strong), x = change in MCC (points) with 95 % intervals around
a zero line; colour = split (random / host-grouped / leave one session out / first 70 % of file, the paper's slots
1-4 in fixed order); filled = the practice that exposes the problem, hollow = its negative check. P5 vs one session,
P6 vs its control. Unscorable splits are written into the row once per split. Rendered and checked on synthetic data.

## Filling the paper (`fill_results.py`; added 2026-11-25)
`.venv/bin/python planting/fill_results.py --planted data/testbed_v2/planted --detect results_planted/detect --summary results_planted/summary`
writes `paper2_material/generated/{planted_macros,tab_planted_detect,tab_planted_impact}.tex`. results_planted.tex
loads them if present (macros via \IfFileExists + \providecommand defaults; table rows via a macro defined outside the
tabular with \@@input, because an \IfFileExists inside a tabular breaks \bottomrule). Without them the draft compiles
with red \todo placeholders. Only numbers are filled; the interpretive sentences stay \todo. The session-log checks
(attack flows in benign windows, reserved ports on benign flows) are not in the files and stay \todo.
Tested 2026-11-25: synthetic outputs filled into a scratch copy of paper2_material, compiled clean (both tables render,
unscorable splits as text, $^\circ$ marks intervals that include 0).

## Order of the final run (after the real sessions)
1. compute VM: `compute/run_batch9.sh` (planting + impact + summary) -> copy `results/planted/summary/` and the planted
   folder's manifests back to the Mac.
2. Mac: `planting/plant.py` (same command, deterministic; compare MD5s with the VM manifests), then
   `planting/detect.py run` and `score`.
3. Mac: `fig_detection.py`, `fig_impact.py`, `fig_family_recall.py`, then `fill_results.py`; uncomment the figure blocks.

## Figure: benign false alarms by device role (`fig_role_fpr.py`; added 2026-11-25)
`.venv/bin/python planting/fig_role_fpr.py results_planted/summary` -> `paper2_material/figures/fig_role_fpr.{pdf,png}`.
Per device role: plain host split (blue) vs role-stratified host split (orange); one dot per seed (classifiers
averaged), bar = mean; x marker = seed in which every host of that role was on the test side (not drawn for
single-host roles); symmetric-log x axis (% of the role's benign test flows flagged). Checked on synthetic data with a
planted camera effect (seed 134: cameras 88 % under the host split, 0 % under the role-stratified split).

## Amendment X1 (2026-12-05, written before any rerun; after the v3 impact results and the xgb diagnosis were seen)
Reason: on the testbed v3 bases, XGBoost's boosting diverges in about half the seeds (training log loss rises from
0.016 to 0.73 on one seed; AUC 0.50-0.60), while rf and lgbm score MCC 0.99 on the same splits; on v2 it does not
(results_planted_v3/XGB_DIVERGENCE_NOTES.md). xgboost >= 2.0 starts boosting from the class prior; the earlier default
was 0.5. Found after seeing results; disclosed as such. It is a correction of a classifier default, not a tuning.
- Change: xgb only, `XGBClassifier(..., base_score=0.5)`, i.e. the pre-2.0 starting point; n_estimators, learning
  rate, depth and every other setting unchanged. rf and lgbm unchanged and not rerun. Chosen from the mechanism
  (one diagnostic seed), not by comparing candidate settings across records.
- Code: `planting/impact.py --xgb-base-score 0.5` (default: unset = the old behaviour, so earlier records stay
  reproducible); every new record carries "xgb_base_score".
- Reruns, all on the Mac with the pinned environment (xgboost 3.4.1, scikit-learn 1.9.1, numpy 2.5.5, pandas 3.1.1),
  so every corrected xgb record comes from one machine and one version:
  - v2 (strand E): every xgb record, `results_planted/impact_xgb_x1.jsonl` (1,510) and `impact_xgb_p5_x1.jsonl` (100);
  - v3, nfstream and Zeek: every xgb record, `results_planted_v3/<ex>/impact/impact_xgb_x1.jsonl` (1,510 each), and
    the P5 runs when they are made.
  Planted files are re-made on the Mac where missing, and must match the existing manifests' MD5s.
- The old xgb records stay (impact_xgb.jsonl, impact_xgb_p5.jsonl) and are reported as the pre-X1 run. Summaries and
  the v2-v3 comparison are recomputed with rf + lgbm + xgb_x1.
- Check, fixed now and reported whatever it shows: the number of xgb records with AUC < 0.65 where rf on the same
  record has AUC > 0.9, before and after X1, per base. No further change of setting follows from it: if divergence
  remains, it is reported as such.
- Paper 2 (v2) tables that pool xgb are refilled from the X1 records, and the change is stated.

## Amendment L1 (2026-12-05, written before any rerun; after the v3 results and the post-hoc LightGBM diagnosis were seen)
Reason: on the time-confined files (P6/P6c, k1), LightGBM's training diverges: leaf outputs reach 10^5-10^7 and the
training log loss rises after an early minimum (planting/diag_lgbm_v3/README.md). Records where LightGBM has AUC < 0.65
while rf on the same record has AUC > 0.9: v2 0, v3 nfstream 62, v3 Zeek 57 (of 1,610 each). The same family of problem
as XGBoost's before Amendment X1: the boosting starts from the class prior on near-separable, low-prevalence data.
Found after seeing results; disclosed as such. A correction of a classifier default, not a tuning.
- Change: lgbm only, `LGBMClassifier(..., boost_from_average=False)`, i.e. boosting starts from a score of 0
  (probability 0.5), the counterpart of X1's base_score 0.5; n_estimators, learning rate, leaves and every other
  setting unchanged. rf and xgb (X1) unchanged and not rerun. In the diagnosis four settings were each tried on the
  same 1-4 diagnostic records and all removed the failure (learning_rate 0.05, min_sum_hessian_in_leaf 1,
  boost_from_average False, max_delta_step 1); this one is chosen for consistency with X1, not by comparing settings
  across the study's records.
- Code: `planting/impact.py --lgbm-no-boost-from-average` (default off = the old behaviour, so earlier records stay
  reproducible); every new record carries "lgbm_boost_from_average": false.
- Reruns, all on the Mac with the pinned environment (lightgbm 4.7.0, scikit-learn 1.9.1, numpy 2.5.5, pandas 3.1.1),
  so every corrected lgbm record comes from one machine and one version:
  - v2: every lgbm record, `results_planted/impact_lgbm_l1.jsonl` (1,510) and `impact_lgbm_p5_l1.jsonl` (100);
  - v3, nfstream and Zeek: `results_planted_v3/<ex>/impact/impact_lgbm_l1.jsonl` (1,510 each) and
    `impact_lgbm_p5_l1.jsonl` (100 each).
  Planted files: the Mac copies already checked against the manifests for X1 (v2 planted_x1, v3 planted_nfstream,
  planted_zeek_x1, planted_<ex>_p5); checked again before the rerun.
- The old lgbm records stay (impact_lgbm.jsonl, impact_lgbm_p5.jsonl) and are reported as the pre-L1 run. Summaries,
  the v2-v3 comparison and Paper 2's tables are recomputed with rf + xgb (X1) + lgbm (L1), and the change is stated.
- Check, fixed now and reported whatever it shows: the number of lgbm records with AUC < 0.65 where rf on the same
  record has AUC > 0.9, before and after L1, per base; also the number of records where lgbm is >= 0.3 MCC below rf.
  No further change of setting follows from it: if failures remain, they are reported as such.
- RESULT (2026-12-06; reruns on the Mac, finished 6 Dec 01:25 UTC, every record ok as before: 1,480 + 100 scored per
  base, 30 unscorable as before). Fixed check, lgbm AUC < 0.65 where rf AUC > 0.9 (1,580 records scored by both, per base):
  v2 11 -> 1, v3 nfstream 62 -> 0, v3 Zeek 57 -> 2. The remaining 3 are records where rf scores as low or lower (v2 P6_k1
  loso fold 2 seed 4, both MCC 0.304; Zeek P5_h1 group s0 0.520 vs 0.520, group_role s9 0.402 vs rf 0.075).
  lgbm >= 0.3 MCC below rf: v2 14 -> 3, nfstream 113 -> 20, Zeek 92 -> 3.
  Examined after seeing them (post hoc, changes nothing): the 20 nfstream records are host splits (17 of them seed 5 or 6
  across the base and P1/P2 files that share its draw, plus P1_k3_s100 str s0, P0s1 group_role s3, P6c_k2 s0) where lgbm
  ranks almost perfectly (AUC 0.996-0.9999) but flags about 0.9% of benign flows of unseen hosts (rf 0-0.02%): a
  threshold failure, not divergence. It alone makes nfstream's base host gap 2.1 (was 0.1). Zeek's 2 others: P6_k1 loso
  fold 1 seeds 1 and 5, lgbm predicts no attack (MCC 0, AUC 0.95-0.97). v2's: P6_k1 group s7 (fpr 0.86%), P5_h1 group s6.
  On v2's base host split lgbm now drops in the same two draws as rf (seeds 1 and 7: 0.717 / 0.738, rf 0.712 / 0.739),
  so the base host gap rose 4.0 -> 5.2.
- Summaries: summary_l1/ beside summary_x1/ (inputs: rf (+rf_b on v2) + rf_p5 + xgb_x1 + xgb_p5_x1 + lgbm_l1 + lgbm_p5_l1;
  the same recipe with the old lgbm files reproduces summary_x1 byte for byte). Pooled verdicts that change X1 -> L1: v2
  impact 6 of 126 (|change| median 0.02, max 5.42), gap change 2 of 33; nfstream 9 / 1; Zeek 12 / 2. Comparison:
  results_planted_v3/IMPACT_COMPARISON_L1.* (impact same/differs nfstream 88/38, Zeek 90/36; gap 28/5, 26/7).
- Claims that change in Paper 2: P4 at 60% under the host split +4.0 +/- 4.0 -> +5.3 +/- 5.9 (no longer distinguishable;
  no twin-copy impact claim survives in abstract/intro/conclusion); P5 54.5 -> 51.8, P6 37.3 -> 40.2 (abstract "52 or
  40"); partial problems 2-4 -> 2-5 points; v3 P5 61.3/49.0 -> 55.5/49.8, P6 34.9/34.6 -> 39.3/44.3.

- Correction (2026-12-05, found while running the L1 check): the v2 counts quoted for X1 and L1 were computed against
  results_planted/impact_rf.jsonl only (1,040 of v2's 1,610 rf records; the second rf stream impact_rf_b.jsonl and
  impact_rf_p5.jsonl were left out). Against all rf records (1,580 scored by both): xgb before X1 7, after 0 (not
  1 -> 0 of 1,010); lgbm before L1 11 (not 0). v3 counts are unaffected (one rf file per exporter). The check's
  definition is unchanged; only its v2 inputs were incomplete.
