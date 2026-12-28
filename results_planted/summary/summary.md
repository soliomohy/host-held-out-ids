# Impact of planted problems (MCC points, planted minus clean base, pooled over classifiers)

records: 4,830; scored: 4,740; planted records without a base match: 0

| file | problem | view | split | n_seeds | impact_mean | impact_ci95 | distinguishable | mcc_planted | mcc_base | n_clf |
|---|---|---|---|---|---|---|---|---|---|---|
| P1_k1_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k1_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k1_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k1_s10 | P1 | str | group | 10 | 0.47 | 0.6 | False | 85.62 | 85.15 | 3 |
| P1_k1_s10 | P1 | str | group_ctrl | 10 | 0.28 | 0.11 | True | 93.73 | 93.45 | 3 |
| P1_k1_s10 | P1 | str | random | 10 | 0.3 | 0.13 | True | 93.88 | 93.59 | 3 |
| P1_k1_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k1_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k1_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k1_s100 | P1 | str | group | 10 | 7.56 | 2.87 | True | 92.71 | 85.15 | 3 |
| P1_k1_s100 | P1 | str | group_ctrl | 10 | 4.39 | 0.5 | True | 97.85 | 93.45 | 3 |
| P1_k1_s100 | P1 | str | random | 10 | 4.52 | 0.24 | True | 98.11 | 93.59 | 3 |
| P1_k1_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k1_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k1_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k1_s50 | P1 | str | group | 10 | 2.26 | 1.2 | True | 87.41 | 85.15 | 3 |
| P1_k1_s50 | P1 | str | group_ctrl | 10 | 2.06 | 0.18 | True | 95.52 | 93.45 | 3 |
| P1_k1_s50 | P1 | str | random | 10 | 1.96 | 0.14 | True | 95.55 | 93.59 | 3 |
| P1_k3_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k3_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k3_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k3_s10 | P1 | str | group | 10 | 0.26 | 1.31 | False | 85.41 | 85.15 | 3 |
| P1_k3_s10 | P1 | str | group_ctrl | 10 | 0.61 | 0.13 | True | 94.07 | 93.45 | 3 |
| P1_k3_s10 | P1 | str | random | 10 | 0.56 | 0.18 | True | 94.14 | 93.59 | 3 |
| P1_k3_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k3_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k3_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k3_s100 | P1 | str | group | 10 | 14.18 | 5.36 | True | 99.33 | 85.15 | 3 |
| P1_k3_s100 | P1 | str | group_ctrl | 10 | 6.52 | 0.35 | True | 99.98 | 93.45 | 3 |
| P1_k3_s100 | P1 | str | random | 10 | 6.38 | 0.23 | True | 99.97 | 93.59 | 3 |
| P1_k3_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k3_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k3_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k3_s50 | P1 | str | group | 10 | 3.93 | 3.58 | True | 89.08 | 85.15 | 3 |
| P1_k3_s50 | P1 | str | group_ctrl | 10 | 3.07 | 0.22 | True | 96.53 | 93.45 | 3 |
| P1_k3_s50 | P1 | str | random | 10 | 3.05 | 0.22 | True | 96.63 | 93.59 | 3 |
| P1_k5_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k5_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k5_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k5_s10 | P1 | str | group | 10 | 0.5 | 0.72 | False | 85.65 | 85.15 | 3 |
| P1_k5_s10 | P1 | str | group_ctrl | 10 | 0.64 | 0.14 | True | 94.09 | 93.45 | 3 |
| P1_k5_s10 | P1 | str | random | 10 | 0.62 | 0.16 | True | 94.2 | 93.59 | 3 |
| P1_k5_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k5_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k5_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k5_s100 | P1 | str | group | 10 | 14.79 | 6.33 | True | 99.94 | 85.15 | 3 |
| P1_k5_s100 | P1 | str | group_ctrl | 10 | 6.51 | 0.34 | True | 99.96 | 93.45 | 3 |
| P1_k5_s100 | P1 | str | random | 10 | 6.38 | 0.22 | True | 99.96 | 93.59 | 3 |
| P1_k5_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 89.46 | 89.46 | 3 |
| P1_k5_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.07 | 94.07 | 3 |
| P1_k5_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k5_s50 | P1 | str | group | 10 | 3.67 | 2.93 | True | 88.82 | 85.15 | 3 |
| P1_k5_s50 | P1 | str | group_ctrl | 10 | 3.23 | 0.21 | True | 96.68 | 93.45 | 3 |
| P1_k5_s50 | P1 | str | random | 10 | 3.17 | 0.17 | True | 96.76 | 93.59 | 3 |
| P2_s10 | P2 | num | group | 10 | 1.81 | 3.8 | False | 91.27 | 89.46 | 3 |
| P2_s10 | P2 | num | group_ctrl | 10 | -0.02 | 0.14 | False | 94.05 | 94.07 | 3 |
| P2_s10 | P2 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P2_s10 | P2 | num_id | group | 10 | 0.36 | 2.74 | False | 90.12 | 89.76 | 3 |
| P2_s10 | P2 | num_id | group_ctrl | 10 | 0.43 | 0.37 | True | 94.84 | 94.41 | 3 |
| P2_s10 | P2 | num_id | random | 10 | 0.48 | 0.05 | True | 95.03 | 94.55 | 3 |
| P2_s100 | P2 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P2_s100 | P2 | num_id | random | 10 | 5.45 | 0.05 | True | 100.0 | 94.55 | 3 |
| P2_s40 | P2 | num | group | 10 | -3.0 | 8.32 | False | 86.46 | 89.46 | 3 |
| P2_s40 | P2 | num | group_ctrl | 10 | -0.21 | 0.21 | True | 93.86 | 94.07 | 3 |
| P2_s40 | P2 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P2_s40 | P2 | num_id | group | 10 | -1.05 | 3.38 | False | 88.71 | 89.76 | 3 |
| P2_s40 | P2 | num_id | group_ctrl | 10 | 1.77 | 0.39 | True | 96.18 | 94.41 | 3 |
| P2_s40 | P2 | num_id | random | 10 | 2.02 | 0.04 | True | 96.57 | 94.55 | 3 |
| P3_blocks20 | P3 | num | position | 10 | -0.26 | 0.05 | True | 93.9 | 94.16 | 3 |
| P3_blocks20 | P3 | num | random | 10 | 0.01 | 0.04 | False | 94.12 | 94.11 | 3 |
| P3_shuffled | P3 | num | position | 10 | -0.36 | 0.04 | True | 93.8 | 94.16 | 3 |
| P3_shuffled | P3 | num | random | 10 | -0.11 | 0.12 | False | 94.0 | 94.11 | 3 |
| P3_sorted | P3 | num | random | 10 | -0.08 | 0.15 | False | 94.03 | 94.11 | 3 |
| P4_t10 | P4 | num | group | 10 | 3.75 | 3.9 | False | 93.22 | 89.46 | 3 |
| P4_t10 | P4 | num | group_ctrl | 10 | -1.7 | 3.87 | False | 92.36 | 94.07 | 3 |
| P4_t10 | P4 | num | random | 10 | 0.02 | 0.17 | False | 94.13 | 94.11 | 3 |
| P4_t30 | P4 | num | group | 10 | 4.13 | 3.82 | True | 93.59 | 89.46 | 3 |
| P4_t30 | P4 | num | group_ctrl | 10 | 0.06 | 0.2 | False | 94.13 | 94.07 | 3 |
| P4_t30 | P4 | num | random | 10 | 0.1 | 0.14 | False | 94.21 | 94.11 | 3 |
| P4_t60 | P4 | num | group | 10 | 4.11 | 3.92 | True | 93.58 | 89.46 | 3 |
| P4_t60 | P4 | num | group_ctrl | 10 | -1.17 | 2.07 | False | 92.9 | 94.07 | 3 |
| P4_t60 | P4 | num | random | 10 | -0.55 | 1.27 | False | 93.56 | 94.11 | 3 |
| P5_h1 | P5 | num | group | 10 | -49.8 | 20.56 | True | 37.22 | 87.02 | 3 |
| P5_h1 | P5 | num | group_ctrl | 10 | -0.75 | 0.87 | False | 92.62 | 93.37 | 3 |
| P5_h1 | P5 | num | group_role | 10 | -51.25 | 22.66 | True | 36.39 | 87.64 | 3 |
| P5_h1 | P5 | num | group_role_ctrl | 10 | -1.23 | 0.72 | True | 92.12 | 93.35 | 3 |
| P5_h1 | P5 | num | random | 10 | -0.55 | 0.17 | True | 93.0 | 93.55 | 3 |
| P5_h4 | P5 | num | group | 10 | 4.93 | 5.86 | False | 91.95 | 87.02 | 3 |
| P5_h4 | P5 | num | group_ctrl | 10 | 0.7 | 0.77 | False | 94.07 | 93.37 | 3 |
| P5_h4 | P5 | num | group_role | 10 | 1.66 | 5.65 | False | 89.3 | 87.64 | 3 |
| P5_h4 | P5 | num | group_role_ctrl | 10 | 0.46 | 0.71 | False | 93.81 | 93.35 | 3 |
| P5_h4 | P5 | num | random | 10 | 0.81 | 0.34 | True | 94.37 | 93.55 | 3 |
| P6_k1 | P6 | num | group | 10 | -5.8 | 7.55 | False | 83.66 | 89.46 | 3 |
| P6_k1 | P6 | num | group_ctrl | 10 | -2.05 | 3.05 | False | 92.01 | 94.07 | 3 |
| P6_k1 | P6 | num | loso | 10 | -40.63 | 1.52 | True | 53.4 | 94.03 | 3 |
| P6_k1 | P6 | num | random | 10 | -5.08 | 6.9 | False | 89.03 | 94.11 | 3 |
| P6_k1 vs control | P6 | num | group | 10 | -0.51 | 8.43 | False | 83.66 | 84.17 | 3 |
| P6_k1 vs control | P6 | num | group_ctrl | 10 | -1.51 | 3.13 | False | 92.01 | 93.52 | 3 |
| P6_k1 vs control | P6 | num | loso | 10 | -37.06 | 3.0 | True | 53.4 | 90.46 | 3 |
| P6_k1 vs control | P6 | num | random | 10 | -3.99 | 7.12 | False | 89.03 | 93.02 | 3 |
| P6_k2 | P6 | num | group | 10 | 0.91 | 3.77 | False | 90.37 | 89.46 | 3 |
| P6_k2 | P6 | num | group_ctrl | 10 | -0.12 | 0.22 | False | 93.95 | 94.07 | 3 |
| P6_k2 | P6 | num | loso | 10 | -2.7 | 0.05 | True | 91.33 | 94.03 | 3 |
| P6_k2 | P6 | num | random | 10 | -0.08 | 0.14 | False | 94.03 | 94.11 | 3 |
| P6_k2 vs control | P6 | num | group | 10 | 3.79 | 7.1 | False | 90.37 | 86.58 | 3 |
| P6_k2 vs control | P6 | num | group_ctrl | 10 | -0.0 | 0.24 | False | 93.95 | 93.95 | 3 |
| P6_k2 vs control | P6 | num | loso | 10 | -2.58 | 0.06 | True | 91.33 | 93.91 | 3 |
| P6_k2 vs control | P6 | num | random | 10 | 0.01 | 0.14 | False | 94.03 | 94.01 | 3 |
| P6c_k1 | P6c | num | group | 10 | -5.3 | 9.1 | False | 84.17 | 89.46 | 3 |
| P6c_k1 | P6c | num | group_ctrl | 10 | -0.54 | 0.31 | True | 93.52 | 94.07 | 3 |
| P6c_k1 | P6c | num | loso | 10 | -3.58 | 2.22 | True | 90.46 | 94.03 | 3 |
| P6c_k1 | P6c | num | random | 10 | -1.09 | 1.46 | False | 93.02 | 94.11 | 3 |
| P6c_k2 | P6c | num | group | 10 | -2.88 | 8.49 | False | 86.58 | 89.46 | 3 |
| P6c_k2 | P6c | num | group_ctrl | 10 | -0.11 | 0.16 | False | 93.95 | 94.07 | 3 |
| P6c_k2 | P6c | num | loso | 10 | -0.12 | 0.03 | True | 93.91 | 94.03 | 3 |
| P6c_k2 | P6c | num | random | 10 | -0.09 | 0.14 | False | 94.01 | 94.11 | 3 |
| P7_c1 | P7 | num | loso | 10 | -0.51 | 0.01 | True | 93.52 | 94.03 | 3 |
| P7_c1 | P7 | num | random | 10 | 0.0 | 0.01 | False | 94.11 | 94.11 | 3 |
| P7_c3 | P7 | num | loso | 10 | -0.73 | 0.19 | True | 93.3 | 94.03 | 3 |
| P7_c3 | P7 | num | random | 10 | -0.48 | 0.71 | False | 93.62 | 94.11 | 3 |
| P8_binary_only | P8 | num | group | 10 | 4.07 | 4.16 | False | 93.54 | 89.46 | 3 |
| P8_binary_only | P8 | num | group_ctrl | 10 | -0.03 | 0.1 | False | 94.04 | 94.07 | 3 |
| P8_binary_only | P8 | num | random | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P8_binary_only | P8 | num_id | group | 10 | 8.67 | 3.28 | True | 98.43 | 89.76 | 3 |
| P8_binary_only | P8 | num_id | group_ctrl | 10 | 4.48 | 0.65 | True | 98.89 | 94.41 | 3 |
| P8_binary_only | P8 | num_id | random | 10 | 4.79 | 0.06 | True | 99.34 | 94.55 | 3 |

## Host-grouped split: change of the controlled gap

| file | view | gap_planted | gap_base | gap_change_mean | gap_change_ci95 | distinguishable | n_seeds |
|---|---|---|---|---|---|---|---|
| P1_k1_s10 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k1_s10 | str | 8.11 | 8.31 | -0.2 | 0.66 | False | 10 |
| P1_k1_s100 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k1_s100 | str | 5.13 | 8.31 | -3.17 | 2.7 | True | 10 |
| P1_k1_s50 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k1_s50 | str | 8.1 | 8.31 | -0.2 | 1.12 | False | 10 |
| P1_k3_s10 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k3_s10 | str | 8.65 | 8.31 | 0.35 | 1.31 | False | 10 |
| P1_k3_s100 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k3_s100 | str | 0.64 | 8.31 | -7.66 | 5.14 | True | 10 |
| P1_k3_s50 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k3_s50 | str | 7.45 | 8.31 | -0.85 | 3.56 | False | 10 |
| P1_k5_s10 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k5_s10 | str | 8.44 | 8.31 | 0.13 | 0.71 | False | 10 |
| P1_k5_s100 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k5_s100 | str | 0.02 | 8.31 | -8.28 | 6.13 | True | 10 |
| P1_k5_s50 | num | 4.6 | 4.6 | 0.0 | 0.0 | False | 10 |
| P1_k5_s50 | str | 7.86 | 8.31 | -0.44 | 2.99 | False | 10 |
| P2_s10 | num | 2.78 | 4.6 | -1.83 | 3.73 | False | 10 |
| P2_s10 | num_id | 4.72 | 4.65 | 0.07 | 2.55 | False | 10 |
| P2_s40 | num | 7.4 | 4.6 | 2.79 | 8.22 | False | 10 |
| P2_s40 | num_id | 7.46 | 4.65 | 2.82 | 3.14 | False | 10 |
| P4_t10 | num | -0.85 | 4.6 | -5.45 | 4.83 | True | 10 |
| P4_t30 | num | 0.53 | 4.6 | -4.07 | 3.91 | True | 10 |
| P4_t60 | num | -0.68 | 4.6 | -5.28 | 4.15 | True | 10 |
| P5_h1 | num | 55.4 | 6.35 | 49.05 | 20.92 | True | 10 |
| P5_h4 | num | 2.13 | 6.35 | -4.22 | 5.65 | False | 10 |
| P6_k1 | num | 8.35 | 4.6 | 3.75 | 8.23 | False | 10 |
| P6_k2 | num | 3.58 | 4.6 | -1.02 | 3.78 | False | 10 |
| P6c_k1 | num | 9.36 | 4.6 | 4.75 | 9.2 | False | 10 |
| P6c_k2 | num | 7.37 | 4.6 | 2.77 | 8.43 | False | 10 |
| P8_binary_only | num | 0.5 | 4.6 | -4.1 | 4.18 | False | 10 |
| P8_binary_only | num_id | 0.45 | 4.65 | -4.19 | 3.1 | True | 10 |

## Benign false alarms by device role (host-grouped test sides; % of that role's benign flows)

| file | split | role | seeds_on_test | fpr_pct | ci95 | seeds_role_fully_held_out | fpr_pct_when_fully_held_out |
|---|---|---|---|---|---|---|---|
| P0_base | group | air | 10 | 0.04 | 0.03 | 0 | nan |
| P0_base | group | attacker | 3 | 0.95 | 1.28 | 3 | 0.95 |
| P0_base | group | broker | 2 | 55.63 | 0.99 | 2 | 55.63 |
| P0_base | group | cam | 8 | 0.79 | 0.25 | 0 | nan |
| P0_base | group | dash | 10 | 0.04 | 0.01 | 0 | nan |
| P0_base | group | gw | 9 | 0.14 | 0.17 | 0 | nan |
| P0_base | group | pump | 10 | 0.02 | 0.0 | 0 | nan |
| P0_base | group | soil | 9 | 0.11 | 0.1 | 0 | nan |
| P0_base | group_role | air | 10 | 0.01 | 0.02 | 0 | nan |
| P0_base | group_role | attacker | 5 | 0.74 | 1.26 | 5 | 0.74 |
| P0_base | group_role | broker | 2 | 83.33 | 210.17 | 2 | 83.33 |
| P0_base | group_role | cam | 10 | 0.26 | 0.06 | 0 | nan |
| P0_base | group_role | dash | 10 | 0.03 | 0.02 | 0 | nan |
| P0_base | group_role | gw | 10 | 0.04 | 0.04 | 0 | nan |
| P0_base | group_role | pump | 10 | 0.01 | 0.03 | 0 | nan |
| P0_base | group_role | soil | 10 | 0.01 | 0.01 | 0 | nan |
| P0s1_base | group | air | 10 | 0.01 | 0.0 | 0 | nan |
| P0s1_base | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P0s1_base | group | broker | 2 | 66.87 | 0.0 | 2 | 66.87 |
| P0s1_base | group | cam | 8 | 0.25 | 0.07 | 0 | nan |
| P0s1_base | group | dash | 10 | 0.03 | 0.02 | 0 | nan |
| P0s1_base | group | gw | 9 | 0.04 | 0.01 | 0 | nan |
| P0s1_base | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | air | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | attacker | 5 | 0.02 | 0.04 | 5 | 0.02 |
| P0s1_base | group_role | broker | 2 | 83.33 | 211.77 | 2 | 83.33 |
| P0s1_base | group_role | cam | 10 | 0.19 | 0.05 | 0 | nan |
| P0s1_base | group_role | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P0s1_base | group_role | gw | 10 | 0.04 | 0.02 | 0 | nan |
| P0s1_base | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | soil | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k1_s10 | group | air | 10 | 0.03 | 0.03 | 0 | nan |
| P1_k1_s10 | group | attacker | 3 | 1.56 | 1.68 | 3 | 1.56 |
| P1_k1_s10 | group | broker | 2 | 58.39 | 103.93 | 2 | 58.39 |
| P1_k1_s10 | group | cam | 8 | 0.86 | 0.2 | 0 | nan |
| P1_k1_s10 | group | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P1_k1_s10 | group | gw | 9 | 0.09 | 0.16 | 0 | nan |
| P1_k1_s10 | group | pump | 10 | 0.01 | 0.0 | 0 | nan |
| P1_k1_s10 | group | soil | 9 | 0.13 | 0.15 | 0 | nan |
| P1_k1_s100 | group | air | 10 | 0.02 | 0.02 | 0 | nan |
| P1_k1_s100 | group | attacker | 3 | 1.46 | 1.27 | 3 | 1.46 |
| P1_k1_s100 | group | broker | 2 | 58.35 | 103.72 | 2 | 58.35 |
| P1_k1_s100 | group | cam | 8 | 0.4 | 0.11 | 0 | nan |
| P1_k1_s100 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s100 | group | gw | 9 | 0.09 | 0.16 | 0 | nan |
| P1_k1_s100 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | soil | 9 | 0.06 | 0.07 | 0 | nan |
| P1_k1_s50 | group | air | 10 | 0.03 | 0.04 | 0 | nan |
| P1_k1_s50 | group | attacker | 3 | 1.87 | 1.08 | 3 | 1.87 |
| P1_k1_s50 | group | broker | 2 | 58.34 | 104.67 | 2 | 58.34 |
| P1_k1_s50 | group | cam | 8 | 0.87 | 0.29 | 0 | nan |
| P1_k1_s50 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s50 | group | gw | 9 | 0.09 | 0.16 | 0 | nan |
| P1_k1_s50 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | soil | 9 | 0.14 | 0.15 | 0 | nan |
| P1_k3_s10 | group | air | 10 | 0.03 | 0.03 | 0 | nan |
| P1_k3_s10 | group | attacker | 3 | 1.47 | 2.49 | 3 | 1.47 |
| P1_k3_s10 | group | broker | 2 | 66.64 | 1.51 | 2 | 66.64 |
| P1_k3_s10 | group | cam | 8 | 0.87 | 0.19 | 0 | nan |
| P1_k3_s10 | group | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P1_k3_s10 | group | gw | 9 | 0.1 | 0.17 | 0 | nan |
| P1_k3_s10 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | soil | 9 | 0.14 | 0.16 | 0 | nan |
| P1_k3_s100 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k3_s100 | group | attacker | 3 | 0.31 | 1.23 | 3 | 0.31 |
| P1_k3_s100 | group | broker | 2 | 33.42 | 0.74 | 2 | 33.42 |
| P1_k3_s100 | group | cam | 8 | 0.17 | 0.08 | 0 | nan |
| P1_k3_s100 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k3_s100 | group | gw | 9 | 0.09 | 0.16 | 0 | nan |
| P1_k3_s100 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | soil | 9 | 0.0 | 0.01 | 0 | nan |
| P1_k3_s50 | group | air | 10 | 0.02 | 0.03 | 0 | nan |
| P1_k3_s50 | group | attacker | 3 | 1.39 | 2.22 | 3 | 1.39 |
| P1_k3_s50 | group | broker | 2 | 74.9 | 106.12 | 2 | 74.9 |
| P1_k3_s50 | group | cam | 8 | 0.59 | 0.3 | 0 | nan |
| P1_k3_s50 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k3_s50 | group | gw | 9 | 0.09 | 0.16 | 0 | nan |
| P1_k3_s50 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | soil | 9 | 0.08 | 0.11 | 0 | nan |
| P1_k5_s10 | group | air | 10 | 0.03 | 0.03 | 0 | nan |
| P1_k5_s10 | group | attacker | 3 | 1.76 | 1.09 | 3 | 1.76 |
| P1_k5_s10 | group | broker | 2 | 58.37 | 103.57 | 2 | 58.37 |
| P1_k5_s10 | group | cam | 8 | 0.84 | 0.19 | 0 | nan |
| P1_k5_s10 | group | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P1_k5_s10 | group | gw | 9 | 0.1 | 0.16 | 0 | nan |
| P1_k5_s10 | group | pump | 10 | 0.01 | 0.0 | 0 | nan |
| P1_k5_s10 | group | soil | 9 | 0.14 | 0.15 | 0 | nan |
| P1_k5_s100 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k5_s100 | group | attacker | 3 | 0.31 | 1.23 | 3 | 0.31 |
| P1_k5_s100 | group | broker | 2 | 25.07 | 105.83 | 2 | 25.07 |
| P1_k5_s100 | group | cam | 8 | 0.17 | 0.08 | 0 | nan |
| P1_k5_s100 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s100 | group | gw | 9 | 0.09 | 0.16 | 0 | nan |
| P1_k5_s100 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | soil | 9 | 0.0 | 0.01 | 0 | nan |
| P1_k5_s50 | group | air | 10 | 0.02 | 0.02 | 0 | nan |
| P1_k5_s50 | group | attacker | 3 | 1.34 | 1.37 | 3 | 1.34 |
| P1_k5_s50 | group | broker | 2 | 74.88 | 106.3 | 2 | 74.88 |
| P1_k5_s50 | group | cam | 8 | 0.59 | 0.17 | 0 | nan |
| P1_k5_s50 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s50 | group | gw | 9 | 0.09 | 0.16 | 0 | nan |
| P1_k5_s50 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | soil | 9 | 0.1 | 0.11 | 0 | nan |
| P2_s10 | group | air | 10 | 0.03 | 0.01 | 0 | nan |
| P2_s10 | group | attacker | 3 | 0.01 | 0.01 | 3 | 0.01 |
| P2_s10 | group | broker | 2 | 50.21 | 210.29 | 2 | 50.21 |
| P2_s10 | group | cam | 6 | 0.54 | 0.2 | 0 | nan |
| P2_s10 | group | dash | 9 | 0.05 | 0.02 | 0 | nan |
| P2_s10 | group | gw | 9 | 0.07 | 0.02 | 0 | nan |
| P2_s10 | group | pump | 10 | 0.02 | 0.01 | 0 | nan |
| P2_s10 | group | soil | 9 | 0.06 | 0.05 | 0 | nan |
| P2_s40 | group | air | 10 | 0.04 | 0.03 | 0 | nan |
| P2_s40 | group | attacker | 3 | 0.23 | 0.69 | 3 | 0.23 |
| P2_s40 | group | broker | 2 | 83.27 | 208.6 | 2 | 83.27 |
| P2_s40 | group | cam | 6 | 0.64 | 0.35 | 0 | nan |
| P2_s40 | group | dash | 9 | 0.1 | 0.1 | 0 | nan |
| P2_s40 | group | gw | 9 | 0.12 | 0.09 | 0 | nan |
| P2_s40 | group | pump | 10 | 0.04 | 0.06 | 0 | nan |
| P2_s40 | group | soil | 9 | 0.08 | 0.12 | 0 | nan |
| P4_t10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P4_t10 | group | broker | 2 | 0.1 | 0.42 | 2 | 0.1 |
| P4_t10 | group | cam | 8 | 0.25 | 0.03 | 0 | nan |
| P4_t10 | group | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P4_t10 | group | gw | 9 | 0.04 | 0.01 | 0 | nan |
| P4_t10 | group | pump | 10 | 0.01 | 0.0 | 0 | nan |
| P4_t10 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | air | 10 | 0.01 | 0.0 | 0 | nan |
| P4_t30 | group | attacker | 3 | 0.0 | 0.01 | 3 | 0.0 |
| P4_t30 | group | broker | 2 | 0.07 | 0.89 | 2 | 0.07 |
| P4_t30 | group | cam | 8 | 0.18 | 0.03 | 0 | nan |
| P4_t30 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P4_t30 | group | gw | 9 | 0.03 | 0.02 | 0 | nan |
| P4_t30 | group | pump | 10 | 0.01 | 0.0 | 0 | nan |
| P4_t30 | group | soil | 9 | 0.01 | 0.0 | 0 | nan |
| P4_t60 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P4_t60 | group | attacker | 3 | 0.01 | 0.02 | 3 | 0.01 |
| P4_t60 | group | broker | 2 | 0.0 | 0.0 | 2 | 0.0 |
| P4_t60 | group | cam | 8 | 0.13 | 0.02 | 0 | nan |
| P4_t60 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P4_t60 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P4_t60 | group | pump | 10 | 0.01 | 0.01 | 0 | nan |
| P4_t60 | group | soil | 9 | 0.01 | 0.01 | 0 | nan |
| P5_h1 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P5_h1 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P5_h1 | group | broker | 2 | 33.59 | 420.26 | 2 | 33.59 |
| P5_h1 | group | cam | 8 | 0.29 | 0.16 | 0 | nan |
| P5_h1 | group | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P5_h1 | group | gw | 9 | 0.04 | 0.01 | 0 | nan |
| P5_h1 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | soil | 9 | 0.01 | 0.01 | 0 | nan |
| P5_h1 | group_role | air | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h1 | group_role | attacker | 5 | 0.01 | 0.01 | 5 | 0.01 |
| P5_h1 | group_role | broker | 2 | 66.75 | 1.09 | 2 | 66.75 |
| P5_h1 | group_role | cam | 10 | 0.22 | 0.11 | 0 | nan |
| P5_h1 | group_role | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P5_h1 | group_role | gw | 10 | 0.02 | 0.01 | 0 | nan |
| P5_h1 | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | soil | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P5_h4 | group | attacker | 3 | 0.01 | 0.0 | 3 | 0.01 |
| P5_h4 | group | broker | 2 | 0.51 | 1.29 | 2 | 0.51 |
| P5_h4 | group | cam | 8 | 0.29 | 0.07 | 0 | nan |
| P5_h4 | group | dash | 10 | 0.05 | 0.03 | 0 | nan |
| P5_h4 | group | gw | 8 | 0.03 | 0.01 | 0 | nan |
| P5_h4 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | air | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group_role | attacker | 5 | 0.01 | 0.0 | 5 | 0.01 |
| P5_h4 | group_role | broker | 2 | 0.61 | 0.0 | 2 | 0.61 |
| P5_h4 | group_role | cam | 10 | 0.19 | 0.05 | 0 | nan |
| P5_h4 | group_role | dash | 10 | 0.03 | 0.03 | 0 | nan |
| P5_h4 | group_role | gw | 10 | 0.02 | 0.01 | 0 | nan |
| P5_h4 | group_role | pump | 10 | 0.01 | 0.01 | 0 | nan |
| P5_h4 | group_role | soil | 10 | 0.01 | 0.0 | 0 | nan |
| P6_k1 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P6_k1 | group | attacker | 3 | 0.03 | 0.07 | 3 | 0.03 |
| P6_k1 | group | broker | 2 | 66.69 | 1.19 | 2 | 66.69 |
| P6_k1 | group | cam | 8 | 0.2 | 0.15 | 0 | nan |
| P6_k1 | group | dash | 10 | 0.01 | 0.01 | 0 | nan |
| P6_k1 | group | gw | 9 | 0.02 | 0.02 | 0 | nan |
| P6_k1 | group | pump | 10 | 0.0 | 0.01 | 0 | nan |
| P6_k1 | group | soil | 9 | 0.0 | 0.01 | 0 | nan |
| P6_k2 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | attacker | 3 | 0.02 | 0.04 | 3 | 0.02 |
| P6_k2 | group | broker | 2 | 50.12 | 209.4 | 2 | 50.12 |
| P6_k2 | group | cam | 8 | 0.24 | 0.06 | 0 | nan |
| P6_k2 | group | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P6_k2 | group | gw | 9 | 0.03 | 0.01 | 0 | nan |
| P6_k2 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | air | 10 | 0.0 | 0.01 | 0 | nan |
| P6c_k1 | group | attacker | 3 | 0.04 | 0.15 | 3 | 0.04 |
| P6c_k1 | group | broker | 2 | 99.84 | 1.19 | 2 | 99.84 |
| P6c_k1 | group | cam | 8 | 0.13 | 0.03 | 0 | nan |
| P6c_k1 | group | dash | 10 | 0.02 | 0.02 | 0 | nan |
| P6c_k1 | group | gw | 9 | 0.03 | 0.02 | 0 | nan |
| P6c_k1 | group | pump | 10 | 0.01 | 0.02 | 0 | nan |
| P6c_k1 | group | soil | 9 | 0.01 | 0.01 | 0 | nan |
| P6c_k2 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P6c_k2 | group | broker | 2 | 66.69 | 419.98 | 2 | 66.69 |
| P6c_k2 | group | cam | 8 | 0.31 | 0.24 | 0 | nan |
| P6c_k2 | group | dash | 10 | 0.03 | 0.01 | 0 | nan |
| P6c_k2 | group | gw | 9 | 0.03 | 0.01 | 0 | nan |
| P6c_k2 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | attacker | 3 | 0.01 | 0.03 | 3 | 0.01 |
| P8_binary_only | group | broker | 4 | 0.21 | 0.24 | 4 | 0.21 |
| P8_binary_only | group | cam | 8 | 0.12 | 0.04 | 0 | nan |
| P8_binary_only | group | dash | 8 | 0.02 | 0.03 | 1 | 0.1 |
| P8_binary_only | group | gw | 10 | 0.02 | 0.01 | 0 | nan |
| P8_binary_only | group | other | 10 | 1.11 | 0.54 | 0 | nan |
| P8_binary_only | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | soil | 10 | 0.0 | 0.0 | 0 | nan |

## Per-family recall on the clean base (numbers view; % of the family's test flows detected)

| file | problem | view | split | family | recall_pct | ci95 | n_seeds | test_flows_mean | seeds_unseen |
|---|---|---|---|---|---|---|---|---|---|
| P0_base | P0 | num | group | dns_tunnel | 47.13 | 3.87 | 10 | 942 | 0 |
| P0_base | P0 | num | group | http_probe | 96.3 | 8.54 | 9 | 438 | 0 |
| P0_base | P0 | num | group | mqtt_bruteforce | 99.06 | 1.08 | 10 | 320 | 0 |
| P0_base | P0 | num | group | mqtt_exfil | 35.76 | 2.44 | 10 | 333 | 0 |
| P0_base | P0 | num | group | mqtt_flood | 96.67 | 7.54 | 10 | 210 | 0 |
| P0_base | P0 | num | group | scan | 96.66 | 7.54 | 10 | 728 | 0 |
| P0_base | P0 | num | group | slow_conn | 100.0 | 0.0 | 10 | 3720 | 0 |
| P0_base | P0 | num | group | slow_scan | 33.85 | 2.09 | 10 | 378 | 0 |
| P0_base | P0 | num | group | ssh_bruteforce | 96.67 | 7.54 | 10 | 268 | 0 |
| P0_base | P0 | num | group | synflood | 99.95 | 0.11 | 10 | 670 | 0 |
| P0_base | P0 | num | group | udpflood | 96.69 | 7.48 | 10 | 880 | 0 |
| P0_base | P0 | num | group_ctrl | dns_tunnel | 49.66 | 1.78 | 10 | 706 | 0 |
| P0_base | P0 | num | group_ctrl | http_probe | 99.98 | 0.03 | 10 | 391 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_bruteforce | 97.56 | 1.55 | 10 | 272 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_exfil | 35.32 | 2.28 | 10 | 279 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_flood | 100.0 | 0.0 | 10 | 184 | 0 |
| P0_base | P0 | num | group_ctrl | scan | 100.0 | 0.0 | 10 | 570 | 0 |
| P0_base | P0 | num | group_ctrl | slow_conn | 100.0 | 0.0 | 10 | 3043 | 0 |
| P0_base | P0 | num | group_ctrl | slow_scan | 36.12 | 3.33 | 10 | 310 | 0 |
| P0_base | P0 | num | group_ctrl | ssh_bruteforce | 100.0 | 0.0 | 10 | 211 | 0 |
| P0_base | P0 | num | group_ctrl | synflood | 100.0 | 0.0 | 10 | 614 | 0 |
| P0_base | P0 | num | group_ctrl | udpflood | 100.0 | 0.0 | 10 | 687 | 0 |
| P0_base | P0 | num | group_role | dns_tunnel | 49.35 | 0.55 | 10 | 906 | 0 |
| P0_base | P0 | num | group_role | http_probe | 98.46 | 3.48 | 10 | 526 | 0 |
| P0_base | P0 | num | group_role | mqtt_bruteforce | 99.04 | 1.1 | 10 | 340 | 0 |
| P0_base | P0 | num | group_role | mqtt_exfil | 35.79 | 1.65 | 10 | 343 | 0 |
| P0_base | P0 | num | group_role | mqtt_flood | 99.93 | 0.11 | 10 | 287 | 0 |
| P0_base | P0 | num | group_role | scan | 99.97 | 0.06 | 10 | 768 | 0 |
| P0_base | P0 | num | group_role | slow_conn | 99.99 | 0.02 | 10 | 3660 | 0 |
| P0_base | P0 | num | group_role | slow_scan | 34.41 | 1.7 | 10 | 458 | 0 |
| P0_base | P0 | num | group_role | ssh_bruteforce | 100.0 | 0.0 | 10 | 286 | 0 |
| P0_base | P0 | num | group_role | synflood | 99.94 | 0.09 | 10 | 1023 | 0 |
| P0_base | P0 | num | group_role | udpflood | 100.0 | 0.0 | 10 | 881 | 0 |
| P0_base | P0 | num | group_role_ctrl | dns_tunnel | 49.25 | 1.62 | 10 | 760 | 0 |
| P0_base | P0 | num | group_role_ctrl | http_probe | 99.98 | 0.02 | 10 | 421 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_bruteforce | 98.67 | 1.29 | 10 | 291 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_exfil | 35.73 | 1.72 | 10 | 299 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_flood | 100.0 | 0.0 | 10 | 200 | 0 |
| P0_base | P0 | num | group_role_ctrl | scan | 100.0 | 0.0 | 10 | 614 | 0 |
| P0_base | P0 | num | group_role_ctrl | slow_conn | 100.0 | 0.0 | 10 | 3279 | 0 |
| P0_base | P0 | num | group_role_ctrl | slow_scan | 36.08 | 3.38 | 10 | 330 | 0 |
| P0_base | P0 | num | group_role_ctrl | ssh_bruteforce | 100.0 | 0.0 | 10 | 227 | 0 |
| P0_base | P0 | num | group_role_ctrl | synflood | 100.0 | 0.0 | 10 | 660 | 0 |
| P0_base | P0 | num | group_role_ctrl | udpflood | 100.0 | 0.0 | 10 | 736 | 0 |
| P0_base | P0 | num | loso | dns_tunnel | 49.51 | 0.03 | 10 | 2834 | 0 |
| P0_base | P0 | num | loso | http_probe | 99.98 | 0.0 | 10 | 1520 | 0 |
| P0_base | P0 | num | loso | mqtt_bruteforce | 98.86 | 0.34 | 10 | 1063 | 0 |
| P0_base | P0 | num | loso | mqtt_exfil | 33.16 | 0.26 | 10 | 1079 | 0 |
| P0_base | P0 | num | loso | mqtt_flood | 100.0 | 0.0 | 10 | 736 | 0 |
| P0_base | P0 | num | loso | scan | 100.0 | 0.0 | 10 | 2270 | 0 |
| P0_base | P0 | num | loso | slow_conn | 99.99 | 0.0 | 10 | 12000 | 0 |
| P0_base | P0 | num | loso | slow_scan | 34.6 | 0.0 | 10 | 1239 | 0 |
| P0_base | P0 | num | loso | ssh_bruteforce | 100.0 | 0.0 | 10 | 841 | 0 |
| P0_base | P0 | num | loso | synflood | 100.0 | 0.0 | 10 | 2376 | 0 |
| P0_base | P0 | num | loso | udpflood | 100.0 | 0.0 | 10 | 2682 | 0 |
| P0_base | P0 | num | position | dns_tunnel | 49.12 | 0.07 | 10 | 997 | 0 |
| P0_base | P0 | num | position | http_probe | 100.0 | 0.0 | 10 | 485 | 0 |
| P0_base | P0 | num | position | mqtt_bruteforce | 98.8 | 1.11 | 10 | 300 | 0 |
| P0_base | P0 | num | position | mqtt_exfil | 21.22 | 0.36 | 10 | 356 | 0 |
| P0_base | P0 | num | position | mqtt_flood | 100.0 | 0.0 | 10 | 252 | 0 |
| P0_base | P0 | num | position | scan | 100.0 | 0.0 | 10 | 930 | 0 |
| P0_base | P0 | num | position | slow_conn | 99.99 | 0.0 | 10 | 4200 | 0 |
| P0_base | P0 | num | position | slow_scan | 31.86 | 0.0 | 10 | 407 | 0 |
| P0_base | P0 | num | position | ssh_bruteforce | 100.0 | 0.0 | 10 | 244 | 0 |
| P0_base | P0 | num | position | synflood | 100.0 | 0.0 | 10 | 939 | 0 |
| P0_base | P0 | num | position | udpflood | 100.0 | 0.0 | 10 | 832 | 0 |
| P0_base | P0 | num | random | dns_tunnel | 49.55 | 1.26 | 10 | 835 | 0 |
| P0_base | P0 | num | random | http_probe | 99.98 | 0.02 | 10 | 463 | 0 |
| P0_base | P0 | num | random | mqtt_bruteforce | 98.32 | 1.31 | 10 | 320 | 0 |
| P0_base | P0 | num | random | mqtt_exfil | 36.8 | 1.1 | 10 | 330 | 0 |
| P0_base | P0 | num | random | mqtt_flood | 100.0 | 0.0 | 10 | 218 | 0 |
| P0_base | P0 | num | random | scan | 100.0 | 0.0 | 10 | 675 | 0 |
| P0_base | P0 | num | random | slow_conn | 99.99 | 0.0 | 10 | 3598 | 0 |
| P0_base | P0 | num | random | slow_scan | 36.02 | 3.0 | 10 | 365 | 0 |
| P0_base | P0 | num | random | ssh_bruteforce | 99.99 | 0.03 | 10 | 251 | 0 |
| P0_base | P0 | num | random | synflood | 100.0 | 0.0 | 10 | 726 | 0 |
| P0_base | P0 | num | random | udpflood | 100.0 | 0.0 | 10 | 810 | 0 |

## Per-family recall change for host- and time-confined attacks (points, vs reference)

| file | problem | ref | view | split | family | change_pts | ci95 | distinguishable | n_seeds | seeds_unseen |
|---|---|---|---|---|---|---|---|---|---|---|
| P5_h1 | P5 | P0s1_base | num | group | dns_tunnel | -47.88 | 2.41 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_exfil | -29.89 | 20.45 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_flood | -100.0 | 0.0 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | scan | 0.0 | 0.0 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | slow_conn | -80.41 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group | slow_scan | -34.05 | 4.9 | True | 5 | 5 |
| P5_h1 | P5 | P0s1_base | num | group | ssh_bruteforce | -100.0 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group | synflood | -59.9 | 74.4 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | udpflood | -33.54 | 0.44 | True | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | -3.22 | 3.5 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | http_probe | -0.32 | 0.55 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | 1.76 | 1.33 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | -3.73 | 3.91 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | -0.05 | 0.12 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_scan | -1.55 | 4.09 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | -0.12 | 0.28 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role | dns_tunnel | -47.32 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | -99.36 | 1.78 | True | 5 | 5 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_exfil | -26.48 | 10.01 | True | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | scan | -33.31 | 143.33 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | slow_scan | -29.3 | 2.76 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | ssh_bruteforce | -100.0 | 0.0 | True | 7 | 7 |
| P5_h1 | P5 | P0s1_base | num | group_role | synflood | -69.59 | 22.73 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | udpflood | -33.44 | 82.81 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | -0.8 | 2.75 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | http_probe | -0.09 | 0.14 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | 1.71 | 2.02 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | -1.72 | 7.29 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 0.53 | 7.63 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | dns_tunnel | -1.44 | 1.74 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | http_probe | -0.2 | 0.23 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_bruteforce | 2.1 | 1.71 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_exfil | -3.55 | 3.1 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_flood | -0.01 | 0.15 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_scan | -1.57 | 3.71 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | dns_tunnel | 2.62 | 3.2 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | http_probe | 0.03 | 0.07 | False | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_bruteforce | 0.71 | 3.32 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_exfil | -10.03 | 10.84 | False | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_flood | -12.4 | 29.59 | False | 8 | 1 |
| P5_h4 | P5 | P0s1_base | num | group | scan | 0.0 | 0.0 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_conn | 0.25 | 0.81 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_scan | 4.03 | 7.78 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | ssh_bruteforce | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | synflood | -16.57 | 29.2 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | udpflood | 0.0 | 0.0 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | 3.32 | 2.59 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | http_probe | -0.08 | 0.19 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | 0.11 | 2.07 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | -5.53 | 4.1 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | -0.07 | 0.16 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_scan | 0.91 | 4.93 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | dns_tunnel | 4.04 | 3.17 | True | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | http_probe | 0.0 | 0.0 | False | 3 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | -3.76 | 3.98 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_exfil | -6.83 | 6.46 | True | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_flood | 0.0 | 0.0 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | scan | 0.0 | 0.0 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_conn | -0.02 | 0.08 | False | 3 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_scan | 3.73 | 4.1 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | ssh_bruteforce | 0.0 | 0.0 | False | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | synflood | -25.96 | 32.74 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | udpflood | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | 4.96 | 2.5 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | 0.99 | 2.82 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | -2.94 | 6.91 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 2.42 | 3.7 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | dns_tunnel | 3.39 | 2.46 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_bruteforce | 0.92 | 1.31 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_exfil | -4.53 | 3.18 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_flood | -0.03 | 0.2 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_scan | 1.33 | 3.59 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | dns_tunnel | -3.73 | 4.11 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | http_probe | -3.29 | 7.34 | False | 5 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_bruteforce | 3.94 | 5.0 | False | 9 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_exfil | 3.17 | 4.02 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_flood | -7.73 | 12.01 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | scan | -3.41 | 13.41 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_conn | -4.56 | 7.38 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_scan | -8.13 | 4.99 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | ssh_bruteforce | -8.33 | 12.9 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | synflood | -5.28 | 10.9 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | udpflood | -3.33 | 13.54 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | dns_tunnel | -1.03 | 4.24 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | http_probe | -0.26 | 0.5 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_bruteforce | -1.57 | 10.79 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_exfil | 1.3 | 3.27 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_flood | -3.46 | 7.52 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | scan | -0.13 | 0.21 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_conn | -0.31 | 0.7 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_scan | -5.97 | 4.78 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | synflood | -0.03 | 0.04 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | loso | dns_tunnel | -47.16 | 5.75 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | http_probe | -94.19 | 3.5 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_bruteforce | -86.5 | 5.88 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_exfil | -18.58 | 1.3 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_flood | -98.92 | 2.43 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | scan | 0.13 | 11.56 | False | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_conn | -77.19 | 6.5 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_scan | -29.76 | 1.87 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | ssh_bruteforce | -94.29 | 3.99 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | synflood | -40.23 | 3.89 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | udpflood | 5.73 | 5.77 | False | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | random | dns_tunnel | -0.15 | 2.94 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | http_probe | -1.65 | 5.04 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_bruteforce | -5.01 | 8.68 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_exfil | 3.81 | 3.3 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_flood | 0.04 | 0.09 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | scan | -6.67 | 10.05 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_conn | -2.75 | 6.38 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_scan | -5.37 | 4.53 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | synflood | -5.1 | 8.13 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | udpflood | -6.67 | 10.05 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | dns_tunnel | 2.39 | 3.91 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | http_probe | 0.26 | 7.87 | False | 6 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_bruteforce | 1.85 | 8.26 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_exfil | -0.63 | 2.76 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_flood | 3.2 | 8.52 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | scan | 3.33 | 7.54 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_conn | 3.34 | 7.54 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_scan | 1.57 | 3.41 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | ssh_bruteforce | 0.0 | 12.81 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | synflood | 3.33 | 7.54 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | udpflood | 3.33 | 7.54 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | dns_tunnel | 2.23 | 1.88 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_bruteforce | 0.07 | 1.92 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_exfil | 0.02 | 3.97 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_conn | 0.0 | 0.01 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_scan | -1.16 | 2.02 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | dns_tunnel | -0.43 | 0.04 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | http_probe | -16.41 | 0.0 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_bruteforce | -7.57 | 2.66 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_exfil | -14.4 | 0.29 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | scan | -20.67 | 0.0 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_conn | -0.32 | 0.0 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_scan | 0.64 | 0.0 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | dns_tunnel | 1.7 | 1.73 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_bruteforce | 0.7 | 1.98 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_exfil | 0.52 | 3.83 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | slow_conn | 0.0 | 0.01 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | slow_scan | -0.18 | 1.93 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |

## Splits that could not be scored as intended

| file | view | split | status | records |
|---|---|---|---|---|
| P2_s100 | num | group | no_valid_split | 30 |
| P2_s100 | num_id | group | no_valid_split | 30 |
| P3_sorted | num | position | one_class_side | 30 |
