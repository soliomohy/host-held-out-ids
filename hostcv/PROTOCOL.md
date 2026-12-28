# Cheap surrogate for host-held-out evaluation: protocol

Written 2026-12-23, before any run described under "Confirmatory runs". Changes after this point are dated amendments.

## Question
The paper shows that host-held-out MCC varies by up to 73 points between splits, so 7 to 21 splits are needed for a
+/-10-point interval, and that no audit warns of the cost. Can a surrogate that trains no model (a) cut the number of
splits needed and (b) warn of the cost?

## What was already seen (EXPLORATORY, seeds 0-9, the paper's recorded host scores)
Four coarsenings of one lookup were compared (exact, 1, 2, 4 steps per octave). Correlation with the host MCC pooled over
RF, XGBoost, LightGBM, at 1 step: NF-ToN-IoT 0.91, NF-UNSW-NB15 0.94, NF-CSE-CIC-IDS2018 0.99, Edge-IIoTset 0.36.
One step was best on the three NetFlow files and is chosen for that reason; these figures are therefore optimistic.
On Edge-IIoTset every setting was weak. No surrogate random-split score and no captured file has been looked at.

## Frozen surrogate
`hostcv/surrogate.py`, bins = 1: each feature x becomes floor(sign(x) log2(1+|x|)); a cell is the tuple of all features;
the prediction is the training majority label of the cell, or of the training side for unseen cells; ties go to benign.

## Confirmatory runs
- Draws: seeds 100-149, the paper's host rule. Classifiers: RF, XGBoost, LightGBM, 100 trees, library defaults, random
  state = seed, all on this Mac (its XGBoost does not reproduce the recorded seed-0 value, so old and new runs are never
  mixed). Score: host MCC averaged over the three classifiers. The matched control is not rerun: it barely varies.
- Files: the four of the paper; and two never tried with the surrogate, raw ToN-IoT and raw UNSW-NB15 (numeric columns
  minus address, port and time columns; exact duplicates removed). A seed with no accepted draw is recorded, not replaced.
- No file, seed or classifier is dropped because of its result. Edge-IIoTset stays in.

### T1 Fewer splits
Regression estimator: mean(M) - b (mean(S) - mu_S), b by least squares inside the subset. The 50 draws are treated as the
population: mu_S and the target are their means. 5,000 random subsets of n = 5, 10, 20.
- Primary: RMSE ratio (adjusted / plain) at n = 10. <= 0.71 (variance at least halved): "helps". >= 1: "hurts". Between: "small gain".
- Secondary: squared correlation with a 95% bootstrap interval; coverage of 95% t intervals with finite-population
  correction for both; the same with the test side's attack share as the covariate, a simpler rival.
- Claim allowed: only for files on which it helps, naming those on which it does not.

### T2 Warning
Surrogate host gap = surrogate MCC on stratified 70/30 splits (seeds 0-9, mean) minus its mean over 1,000 host draws.
Rule: warn when the gap is >= 10 points. Truth: the trained models' pooled raw host gap is >= 10 points.
- Cases: the six files above, and the clean single session, P5 one device and P5 four devices of the three captures
  (first capture; second capture with nfstream and with Zeek), using the measured gaps in summary_l1 / the v3 summaries.
- Report the full table with hits, misses, false warnings, whatever they are. No threshold change afterwards.

## Limits known in advance
Six files, tree ensembles only; the published detectors are not covered. 50 draws are themselves a sample of all draws.
Control variates are a standard technique; what is tested is whether this one works for host splits of flow files.

## Amendment 1 (2026-12-23, before any trained random-split run)
The protocol did not fix the number of seeds for the trained random side of T2 on the six files. It is fixed at 3 (seeds
0-2, `random_side.py`). The host side is the mean of the 50 T1 draws, already seen when this was written.
