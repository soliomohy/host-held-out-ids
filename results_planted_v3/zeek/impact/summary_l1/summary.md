# Impact of planted problems (MCC points, planted minus clean base, pooled over classifiers)

records: 4,830; scored: 4,740; planted records without a base match: 0

| file | problem | view | split | n_seeds | impact_mean | impact_ci95 | distinguishable | mcc_planted | mcc_base | n_clf |
|---|---|---|---|---|---|---|---|---|---|---|
| P1_k1_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k1_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k1_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s10 | P1 | str | group | 10 | -0.24 | 0.54 | False | 89.05 | 89.29 | 3 |
| P1_k1_s10 | P1 | str | group_ctrl | 10 | 0.31 | 0.28 | True | 93.86 | 93.54 | 3 |
| P1_k1_s10 | P1 | str | random | 10 | 0.13 | 0.2 | False | 93.84 | 93.7 | 3 |
| P1_k1_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k1_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k1_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s100 | P1 | str | group | 10 | 0.45 | 1.47 | False | 89.74 | 89.29 | 3 |
| P1_k1_s100 | P1 | str | group_ctrl | 10 | 0.14 | 0.37 | False | 93.68 | 93.54 | 3 |
| P1_k1_s100 | P1 | str | random | 10 | 0.21 | 0.2 | True | 93.92 | 93.7 | 3 |
| P1_k1_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k1_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k1_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s50 | P1 | str | group | 10 | 0.23 | 0.63 | False | 89.52 | 89.29 | 3 |
| P1_k1_s50 | P1 | str | group_ctrl | 10 | 0.21 | 0.31 | False | 93.75 | 93.54 | 3 |
| P1_k1_s50 | P1 | str | random | 10 | 0.41 | 0.41 | True | 94.12 | 93.7 | 3 |
| P1_k3_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k3_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k3_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s10 | P1 | str | group | 10 | 1.12 | 1.0 | True | 90.41 | 89.29 | 3 |
| P1_k3_s10 | P1 | str | group_ctrl | 10 | 1.1 | 0.3 | True | 94.65 | 93.54 | 3 |
| P1_k3_s10 | P1 | str | random | 10 | 1.08 | 0.34 | True | 94.79 | 93.7 | 3 |
| P1_k3_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k3_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k3_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s100 | P1 | str | group | 10 | 10.45 | 6.82 | True | 99.75 | 89.29 | 3 |
| P1_k3_s100 | P1 | str | group_ctrl | 10 | 6.28 | 0.3 | True | 99.82 | 93.54 | 3 |
| P1_k3_s100 | P1 | str | random | 10 | 6.15 | 0.26 | True | 99.86 | 93.7 | 3 |
| P1_k3_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k3_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k3_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s50 | P1 | str | group | 10 | 3.46 | 1.4 | True | 92.75 | 89.29 | 3 |
| P1_k3_s50 | P1 | str | group_ctrl | 10 | 3.36 | 0.32 | True | 96.91 | 93.54 | 3 |
| P1_k3_s50 | P1 | str | random | 10 | 3.25 | 0.23 | True | 96.95 | 93.7 | 3 |
| P1_k5_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k5_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k5_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s10 | P1 | str | group | 10 | 1.14 | 1.32 | False | 90.44 | 89.29 | 3 |
| P1_k5_s10 | P1 | str | group_ctrl | 10 | 0.93 | 0.47 | True | 94.47 | 93.54 | 3 |
| P1_k5_s10 | P1 | str | random | 10 | 0.93 | 0.33 | True | 94.64 | 93.7 | 3 |
| P1_k5_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k5_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k5_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s100 | P1 | str | group | 10 | 10.57 | 6.82 | True | 99.87 | 89.29 | 3 |
| P1_k5_s100 | P1 | str | group_ctrl | 10 | 6.25 | 0.3 | True | 99.79 | 93.54 | 3 |
| P1_k5_s100 | P1 | str | random | 10 | 6.12 | 0.26 | True | 99.83 | 93.7 | 3 |
| P1_k5_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.18 | 99.18 | 3 |
| P1_k5_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k5_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s50 | P1 | str | group | 10 | 3.7 | 1.4 | True | 92.99 | 89.29 | 3 |
| P1_k5_s50 | P1 | str | group_ctrl | 10 | 2.85 | 0.22 | True | 96.4 | 93.54 | 3 |
| P1_k5_s50 | P1 | str | random | 10 | 2.88 | 0.32 | True | 96.59 | 93.7 | 3 |
| P2_s10 | P2 | num | group | 10 | -0.02 | 0.38 | False | 99.17 | 99.18 | 3 |
| P2_s10 | P2 | num | group_ctrl | 10 | 0.02 | 0.03 | False | 99.34 | 99.31 | 3 |
| P2_s10 | P2 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P2_s10 | P2 | num_id | group | 10 | 0.02 | 0.4 | False | 99.05 | 99.03 | 3 |
| P2_s10 | P2 | num_id | group_ctrl | 10 | 0.0 | 0.03 | False | 99.69 | 99.68 | 3 |
| P2_s10 | P2 | num_id | random | 10 | -0.02 | 0.01 | True | 99.68 | 99.7 | 3 |
| P2_s100 | P2 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P2_s100 | P2 | num_id | random | 10 | -0.15 | 0.02 | True | 99.54 | 99.7 | 3 |
| P2_s40 | P2 | num | group | 10 | 0.04 | 0.24 | False | 99.23 | 99.18 | 3 |
| P2_s40 | P2 | num | group_ctrl | 10 | -0.01 | 0.09 | False | 99.31 | 99.31 | 3 |
| P2_s40 | P2 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P2_s40 | P2 | num_id | group | 10 | -0.06 | 0.41 | False | 98.97 | 99.03 | 3 |
| P2_s40 | P2 | num_id | group_ctrl | 10 | -0.06 | 0.09 | False | 99.63 | 99.68 | 3 |
| P2_s40 | P2 | num_id | random | 10 | -0.08 | 0.02 | True | 99.62 | 99.7 | 3 |
| P3_blocks20 | P3 | num | position | 10 | 0.02 | 0.01 | True | 99.3 | 99.28 | 3 |
| P3_blocks20 | P3 | num | random | 10 | 0.01 | 0.01 | False | 99.35 | 99.34 | 3 |
| P3_shuffled | P3 | num | position | 10 | 0.11 | 0.0 | True | 99.39 | 99.28 | 3 |
| P3_shuffled | P3 | num | random | 10 | 0.0 | 0.06 | False | 99.34 | 99.34 | 3 |
| P3_sorted | P3 | num | random | 10 | -0.01 | 0.09 | False | 99.33 | 99.34 | 3 |
| P4_t10 | P4 | num | group | 10 | 0.16 | 0.23 | False | 99.35 | 99.18 | 3 |
| P4_t10 | P4 | num | group_ctrl | 10 | -0.01 | 0.06 | False | 99.31 | 99.31 | 3 |
| P4_t10 | P4 | num | random | 10 | -0.03 | 0.07 | False | 99.31 | 99.34 | 3 |
| P4_t30 | P4 | num | group | 10 | 0.17 | 0.24 | False | 99.36 | 99.18 | 3 |
| P4_t30 | P4 | num | group_ctrl | 10 | -0.0 | 0.06 | False | 99.31 | 99.31 | 3 |
| P4_t30 | P4 | num | random | 10 | -0.02 | 0.06 | False | 99.32 | 99.34 | 3 |
| P4_t60 | P4 | num | group | 10 | 0.18 | 0.25 | False | 99.36 | 99.18 | 3 |
| P4_t60 | P4 | num | group_ctrl | 10 | 0.04 | 0.03 | True | 99.35 | 99.31 | 3 |
| P4_t60 | P4 | num | random | 10 | 0.01 | 0.04 | False | 99.35 | 99.34 | 3 |
| P5_h1 | P5 | num | group | 10 | -49.82 | 17.64 | True | 48.59 | 98.41 | 3 |
| P5_h1 | P5 | num | group_ctrl | 10 | 0.36 | 0.11 | True | 99.39 | 99.03 | 3 |
| P5_h1 | P5 | num | group_role | 10 | -44.15 | 16.38 | True | 52.77 | 96.92 | 3 |
| P5_h1 | P5 | num | group_role_ctrl | 10 | 0.27 | 0.09 | True | 99.36 | 99.09 | 3 |
| P5_h1 | P5 | num | random | 10 | 0.28 | 0.09 | True | 99.38 | 99.1 | 3 |
| P5_h4 | P5 | num | group | 10 | 0.76 | 0.47 | True | 99.17 | 98.41 | 3 |
| P5_h4 | P5 | num | group_ctrl | 10 | 0.11 | 0.17 | False | 99.13 | 99.03 | 3 |
| P5_h4 | P5 | num | group_role | 10 | 1.84 | 1.51 | True | 98.76 | 96.92 | 3 |
| P5_h4 | P5 | num | group_role_ctrl | 10 | 0.08 | 0.12 | False | 99.17 | 99.09 | 3 |
| P5_h4 | P5 | num | random | 10 | 0.06 | 0.13 | False | 99.16 | 99.1 | 3 |
| P6_k1 | P6 | num | group | 10 | -0.43 | 0.77 | False | 98.75 | 99.18 | 3 |
| P6_k1 | P6 | num | group_ctrl | 10 | -0.2 | 0.1 | True | 99.12 | 99.31 | 3 |
| P6_k1 | P6 | num | loso | 10 | -44.59 | 2.76 | True | 54.52 | 99.11 | 3 |
| P6_k1 | P6 | num | random | 10 | -0.22 | 0.09 | True | 99.12 | 99.34 | 3 |
| P6_k1 vs control | P6 | num | group | 10 | -0.15 | 0.71 | False | 98.75 | 98.9 | 3 |
| P6_k1 vs control | P6 | num | group_ctrl | 10 | 0.06 | 0.1 | False | 99.12 | 99.06 | 3 |
| P6_k1 vs control | P6 | num | loso | 10 | -44.33 | 2.75 | True | 54.52 | 98.85 | 3 |
| P6_k1 vs control | P6 | num | random | 10 | 0.08 | 0.08 | True | 99.12 | 99.04 | 3 |
| P6_k2 | P6 | num | group | 10 | 0.15 | 0.19 | False | 99.34 | 99.18 | 3 |
| P6_k2 | P6 | num | group_ctrl | 10 | -0.03 | 0.06 | False | 99.29 | 99.31 | 3 |
| P6_k2 | P6 | num | loso | 10 | 0.1 | 0.05 | True | 99.21 | 99.11 | 3 |
| P6_k2 | P6 | num | random | 10 | -0.05 | 0.06 | False | 99.29 | 99.34 | 3 |
| P6_k2 vs control | P6 | num | group | 10 | 0.19 | 0.19 | False | 99.34 | 99.15 | 3 |
| P6_k2 vs control | P6 | num | group_ctrl | 10 | -0.01 | 0.08 | False | 99.29 | 99.3 | 3 |
| P6_k2 vs control | P6 | num | loso | 10 | 0.15 | 0.01 | True | 99.21 | 99.05 | 3 |
| P6_k2 vs control | P6 | num | random | 10 | -0.01 | 0.06 | False | 99.29 | 99.3 | 3 |
| P6c_k1 | P6c | num | group | 10 | -0.29 | 0.13 | True | 98.9 | 99.18 | 3 |
| P6c_k1 | P6c | num | group_ctrl | 10 | -0.26 | 0.11 | True | 99.06 | 99.31 | 3 |
| P6c_k1 | P6c | num | loso | 10 | -0.26 | 0.08 | True | 98.85 | 99.11 | 3 |
| P6c_k1 | P6c | num | random | 10 | -0.3 | 0.08 | True | 99.04 | 99.34 | 3 |
| P6c_k2 | P6c | num | group | 10 | -0.04 | 0.03 | True | 99.15 | 99.18 | 3 |
| P6c_k2 | P6c | num | group_ctrl | 10 | -0.02 | 0.09 | False | 99.3 | 99.31 | 3 |
| P6c_k2 | P6c | num | loso | 10 | -0.06 | 0.05 | True | 99.05 | 99.11 | 3 |
| P6c_k2 | P6c | num | random | 10 | -0.04 | 0.08 | False | 99.3 | 99.34 | 3 |
| P7_c1 | P7 | num | loso | 10 | -0.72 | 0.05 | True | 98.39 | 99.11 | 3 |
| P7_c1 | P7 | num | random | 10 | -0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P7_c3 | P7 | num | loso | 10 | -1.76 | 0.05 | True | 97.35 | 99.11 | 3 |
| P7_c3 | P7 | num | random | 10 | -0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P8_binary_only | P8 | num | group | 10 | 0.18 | 0.28 | False | 99.37 | 99.18 | 3 |
| P8_binary_only | P8 | num | group_ctrl | 10 | 0.03 | 0.02 | True | 99.35 | 99.31 | 3 |
| P8_binary_only | P8 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P8_binary_only | P8 | num_id | group | 10 | 0.41 | 0.53 | False | 99.44 | 99.03 | 3 |
| P8_binary_only | P8 | num_id | group_ctrl | 10 | -0.22 | 0.03 | True | 99.46 | 99.68 | 3 |
| P8_binary_only | P8 | num_id | random | 10 | -0.21 | 0.02 | True | 99.48 | 99.7 | 3 |

## Host-grouped split: change of the controlled gap

| file | view | gap_planted | gap_base | gap_change_mean | gap_change_ci95 | distinguishable | n_seeds |
|---|---|---|---|---|---|---|---|
| P1_k1_s10 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k1_s10 | str | 4.8 | 4.25 | 0.55 | 0.62 | False | 10 |
| P1_k1_s100 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k1_s100 | str | 3.94 | 4.25 | -0.31 | 1.59 | False | 10 |
| P1_k1_s50 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k1_s50 | str | 4.23 | 4.25 | -0.02 | 0.67 | False | 10 |
| P1_k3_s10 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k3_s10 | str | 4.24 | 4.25 | -0.01 | 1.2 | False | 10 |
| P1_k3_s100 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k3_s100 | str | 0.08 | 4.25 | -4.17 | 6.8 | False | 10 |
| P1_k3_s50 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k3_s50 | str | 4.15 | 4.25 | -0.09 | 1.47 | False | 10 |
| P1_k5_s10 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k5_s10 | str | 4.03 | 4.25 | -0.22 | 1.55 | False | 10 |
| P1_k5_s100 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k5_s100 | str | -0.08 | 4.25 | -4.33 | 6.81 | False | 10 |
| P1_k5_s50 | num | 0.13 | 0.13 | 0.0 | 0.0 | False | 10 |
| P1_k5_s50 | str | 3.4 | 4.25 | -0.85 | 1.41 | False | 10 |
| P2_s10 | num | 0.17 | 0.13 | 0.04 | 0.4 | False | 10 |
| P2_s10 | num_id | 0.64 | 0.65 | -0.01 | 0.42 | False | 10 |
| P2_s40 | num | 0.08 | 0.13 | -0.05 | 0.26 | False | 10 |
| P2_s40 | num_id | 0.66 | 0.65 | 0.01 | 0.44 | False | 10 |
| P4_t10 | num | -0.04 | 0.13 | -0.17 | 0.23 | False | 10 |
| P4_t30 | num | -0.04 | 0.13 | -0.17 | 0.23 | False | 10 |
| P4_t60 | num | -0.01 | 0.13 | -0.14 | 0.23 | False | 10 |
| P5_h1 | num | 50.8 | 0.61 | 50.19 | 17.61 | True | 10 |
| P5_h4 | num | -0.04 | 0.61 | -0.65 | 0.43 | True | 10 |
| P6_k1 | num | 0.37 | 0.13 | 0.24 | 0.81 | False | 10 |
| P6_k2 | num | -0.05 | 0.13 | -0.18 | 0.18 | True | 10 |
| P6c_k1 | num | 0.16 | 0.13 | 0.03 | 0.21 | False | 10 |
| P6c_k2 | num | 0.15 | 0.13 | 0.02 | 0.11 | False | 10 |
| P8_binary_only | num | -0.02 | 0.13 | -0.15 | 0.29 | False | 10 |
| P8_binary_only | num_id | 0.02 | 0.65 | -0.63 | 0.52 | True | 10 |

## Benign false alarms by device role (host-grouped test sides; % of that role's benign flows)

| file | split | role | seeds_on_test | fpr_pct | ci95 | seeds_role_fully_held_out | fpr_pct_when_fully_held_out |
|---|---|---|---|---|---|---|---|
| P0_base | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P0_base | group | broker | 5 | 6.56 | 6.69 | 5 | 6.56 |
| P0_base | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | gw | 9 | 0.02 | 0.0 | 0 | nan |
| P0_base | group | infra | 2 | 9.81 | 7.26 | 2 | 9.81 |
| P0_base | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | air | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | attacker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P0_base | group_role | broker | 2 | 0.0 | 0.0 | 2 | 0.0 |
| P0_base | group_role | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | dash | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | gw | 10 | 0.01 | 0.0 | 0 | nan |
| P0_base | group_role | infra | 3 | 0.01 | 0.0 | 3 | 0.01 |
| P0_base | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | weather | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P0s1_base | group | broker | 5 | 18.1 | 21.07 | 5 | 18.1 |
| P0s1_base | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P0s1_base | group | infra | 2 | 1.9 | 24.18 | 2 | 1.9 |
| P0s1_base | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | weather | 5 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | air | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | attacker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P0s1_base | group_role | broker | 2 | 16.67 | 211.77 | 2 | 16.67 |
| P0s1_base | group_role | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | dash | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | gw | 10 | 0.01 | 0.0 | 0 | nan |
| P0s1_base | group_role | infra | 3 | 1.41 | 6.06 | 3 | 1.41 |
| P0s1_base | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | weather | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k1_s10 | group | broker | 5 | 6.35 | 6.76 | 5 | 6.35 |
| P1_k1_s10 | group | cam | 10 | 0.01 | 0.02 | 0 | nan |
| P1_k1_s10 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s10 | group | infra | 2 | 15.84 | 3.49 | 2 | 15.84 |
| P1_k1_s10 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k1_s100 | group | broker | 5 | 5.24 | 7.59 | 5 | 5.24 |
| P1_k1_s100 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P1_k1_s100 | group | infra | 2 | 13.49 | 2.28 | 2 | 13.49 |
| P1_k1_s100 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k1_s50 | group | broker | 5 | 7.14 | 9.53 | 5 | 7.14 |
| P1_k1_s50 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s50 | group | infra | 2 | 13.81 | 23.88 | 2 | 13.81 |
| P1_k1_s50 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k3_s10 | group | broker | 5 | 7.46 | 6.99 | 5 | 7.46 |
| P1_k3_s10 | group | cam | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k3_s10 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k3_s10 | group | infra | 2 | 15.33 | 2.88 | 2 | 15.33 |
| P1_k3_s10 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k3_s100 | group | broker | 5 | 1.59 | 2.7 | 5 | 1.59 |
| P1_k3_s100 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P1_k3_s100 | group | infra | 2 | 0.0 | 0.02 | 2 | 0.0 |
| P1_k3_s100 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k3_s50 | group | broker | 5 | 5.71 | 7.8 | 5 | 5.71 |
| P1_k3_s50 | group | cam | 10 | 0.0 | 0.01 | 0 | nan |
| P1_k3_s50 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | gw | 9 | 0.02 | 0.0 | 0 | nan |
| P1_k3_s50 | group | infra | 2 | 15.39 | 7.27 | 2 | 15.39 |
| P1_k3_s50 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k5_s10 | group | broker | 5 | 7.78 | 9.89 | 5 | 7.78 |
| P1_k5_s10 | group | cam | 10 | 0.01 | 0.02 | 0 | nan |
| P1_k5_s10 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s10 | group | infra | 2 | 14.05 | 13.04 | 2 | 14.05 |
| P1_k5_s10 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k5_s100 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P1_k5_s100 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P1_k5_s100 | group | infra | 2 | 0.0 | 0.02 | 2 | 0.0 |
| P1_k5_s100 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k5_s50 | group | broker | 5 | 7.14 | 8.27 | 5 | 7.14 |
| P1_k5_s50 | group | cam | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k5_s50 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | gw | 9 | 0.02 | 0.0 | 0 | nan |
| P1_k5_s50 | group | infra | 2 | 12.73 | 15.56 | 2 | 12.73 |
| P1_k5_s50 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | attacker | 4 | 0.0 | 0.0 | 4 | 0.0 |
| P2_s10 | group | broker | 6 | 0.26 | 0.68 | 6 | 0.26 |
| P2_s10 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | dash | 8 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P2_s10 | group | infra | 4 | 0.01 | 0.0 | 4 | 0.01 |
| P2_s10 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | weather | 7 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | attacker | 4 | 0.0 | 0.0 | 4 | 0.0 |
| P2_s40 | group | broker | 6 | 2.25 | 5.38 | 6 | 2.25 |
| P2_s40 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | dash | 8 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P2_s40 | group | infra | 4 | 0.01 | 0.01 | 4 | 0.01 |
| P2_s40 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | weather | 7 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P4_t10 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P4_t10 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P4_t10 | group | infra | 2 | 0.0 | 0.04 | 2 | 0.0 |
| P4_t10 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P4_t30 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P4_t30 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P4_t30 | group | infra | 2 | 0.0 | 0.0 | 2 | 0.0 |
| P4_t30 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P4_t60 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t60 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P4_t60 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P4_t60 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t60 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P4_t60 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P4_t60 | group | infra | 2 | 0.01 | 0.08 | 2 | 0.01 |
| P4_t60 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P4_t60 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t60 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t60 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | attacker | 4 | 0.0 | 0.0 | 4 | 0.0 |
| P5_h1 | group | broker | 4 | 3.57 | 11.37 | 4 | 3.57 |
| P5_h1 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | gw | 10 | 0.01 | 0.01 | 0 | nan |
| P5_h1 | group | infra | 2 | 0.01 | 0.13 | 2 | 0.01 |
| P5_h1 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | weather | 5 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | air | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | attacker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P5_h1 | group_role | broker | 2 | 16.67 | 211.77 | 2 | 16.67 |
| P5_h1 | group_role | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | dash | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | gw | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | infra | 3 | 0.01 | 0.03 | 3 | 0.01 |
| P5_h1 | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | weather | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P5_h4 | group | broker | 5 | 13.33 | 22.67 | 5 | 13.33 |
| P5_h4 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group | infra | 2 | 0.01 | 0.0 | 2 | 0.01 |
| P5_h4 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | weather | 5 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | air | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | attacker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P5_h4 | group_role | broker | 2 | 16.67 | 211.77 | 2 | 16.67 |
| P5_h4 | group_role | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | dash | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | gw | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group_role | infra | 3 | 1.89 | 8.08 | 3 | 1.89 |
| P5_h4 | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | weather | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P6_k1 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P6_k1 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P6_k1 | group | infra | 2 | 0.0 | 0.04 | 2 | 0.0 |
| P6_k1 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P6_k2 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P6_k2 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P6_k2 | group | infra | 2 | 0.01 | 0.04 | 2 | 0.01 |
| P6_k2 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P6c_k1 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P6c_k1 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P6c_k1 | group | infra | 2 | 0.0 | 0.0 | 2 | 0.0 |
| P6c_k1 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P6c_k2 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P6c_k2 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P6c_k2 | group | infra | 2 | 0.01 | 0.08 | 2 | 0.01 |
| P6c_k2 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P8_binary_only | group | broker | 1 | 0.0 | nan | 1 | 0.0 |
| P8_binary_only | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | dash | 10 | 0.01 | 0.0 | 0 | nan |
| P8_binary_only | group | gw | 10 | 0.02 | 0.0 | 0 | nan |
| P8_binary_only | group | infra | 3 | 0.01 | 0.01 | 3 | 0.01 |
| P8_binary_only | group | other | 10 | 0.06 | 0.01 | 0 | nan |
| P8_binary_only | group | pump | 8 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | weather | 8 | 0.0 | 0.0 | 0 | nan |

## Per-family recall on the clean base (numbers view; % of the family's test flows detected)

| file | problem | view | split | family | recall_pct | ci95 | n_seeds | test_flows_mean | seeds_unseen |
|---|---|---|---|---|---|---|---|---|---|
| P0_base | P0 | num | group | dns_tunnel | 100.0 | 0.0 | 9 | 45 | 0 |
| P0_base | P0 | num | group | http_probe | 100.0 | 0.0 | 10 | 259 | 0 |
| P0_base | P0 | num | group | mqtt_bruteforce | 99.97 | 0.02 | 10 | 1386 | 0 |
| P0_base | P0 | num | group | mqtt_exfil | 99.96 | 0.06 | 10 | 457 | 0 |
| P0_base | P0 | num | group | mqtt_flood | 99.26 | 0.55 | 10 | 540 | 0 |
| P0_base | P0 | num | group | scan | 100.0 | 0.0 | 10 | 753 | 0 |
| P0_base | P0 | num | group | slow_conn | 99.02 | 1.47 | 10 | 1852 | 0 |
| P0_base | P0 | num | group | slow_scan | 0.0 | 0.0 | 10 | 80 | 0 |
| P0_base | P0 | num | group | ssh_bruteforce | 100.0 | 0.0 | 10 | 284 | 0 |
| P0_base | P0 | num | group | synflood | 100.0 | 0.0 | 10 | 655 | 0 |
| P0_base | P0 | num | group | udpflood | 100.0 | 0.0 | 10 | 1004 | 0 |
| P0_base | P0 | num | group_ctrl | dns_tunnel | 99.64 | 0.61 | 10 | 35 | 0 |
| P0_base | P0 | num | group_ctrl | http_probe | 100.0 | 0.0 | 10 | 211 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_bruteforce | 99.94 | 0.03 | 10 | 1136 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_exfil | 100.0 | 0.0 | 10 | 327 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_flood | 99.34 | 0.18 | 10 | 465 | 0 |
| P0_base | P0 | num | group_ctrl | scan | 100.0 | 0.0 | 10 | 643 | 0 |
| P0_base | P0 | num | group_ctrl | slow_conn | 99.98 | 0.02 | 10 | 1618 | 0 |
| P0_base | P0 | num | group_ctrl | slow_scan | 0.0 | 0.0 | 10 | 70 | 0 |
| P0_base | P0 | num | group_ctrl | ssh_bruteforce | 100.0 | 0.0 | 10 | 198 | 0 |
| P0_base | P0 | num | group_ctrl | synflood | 100.0 | 0.0 | 10 | 570 | 0 |
| P0_base | P0 | num | group_ctrl | udpflood | 100.0 | 0.0 | 10 | 763 | 0 |
| P0_base | P0 | num | group_role | dns_tunnel | 99.86 | 0.31 | 10 | 47 | 0 |
| P0_base | P0 | num | group_role | http_probe | 100.0 | 0.0 | 10 | 281 | 0 |
| P0_base | P0 | num | group_role | mqtt_bruteforce | 99.97 | 0.02 | 10 | 1525 | 0 |
| P0_base | P0 | num | group_role | mqtt_exfil | 99.98 | 0.03 | 10 | 498 | 0 |
| P0_base | P0 | num | group_role | mqtt_flood | 99.19 | 0.39 | 10 | 694 | 0 |
| P0_base | P0 | num | group_role | scan | 100.0 | 0.0 | 10 | 897 | 0 |
| P0_base | P0 | num | group_role | slow_conn | 96.78 | 2.49 | 10 | 2011 | 0 |
| P0_base | P0 | num | group_role | slow_scan | 0.0 | 0.0 | 10 | 108 | 0 |
| P0_base | P0 | num | group_role | ssh_bruteforce | 100.0 | 0.0 | 10 | 271 | 0 |
| P0_base | P0 | num | group_role | synflood | 100.0 | 0.0 | 10 | 777 | 0 |
| P0_base | P0 | num | group_role | udpflood | 100.0 | 0.0 | 10 | 1066 | 0 |
| P0_base | P0 | num | group_role_ctrl | dns_tunnel | 99.57 | 0.54 | 10 | 36 | 0 |
| P0_base | P0 | num | group_role_ctrl | http_probe | 100.0 | 0.0 | 10 | 222 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_bruteforce | 99.95 | 0.04 | 10 | 1190 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_exfil | 99.99 | 0.02 | 10 | 341 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_flood | 99.32 | 0.21 | 10 | 493 | 0 |
| P0_base | P0 | num | group_role_ctrl | scan | 100.0 | 0.0 | 10 | 677 | 0 |
| P0_base | P0 | num | group_role_ctrl | slow_conn | 99.98 | 0.02 | 10 | 1692 | 0 |
| P0_base | P0 | num | group_role_ctrl | slow_scan | 0.0 | 0.0 | 10 | 72 | 0 |
| P0_base | P0 | num | group_role_ctrl | ssh_bruteforce | 100.0 | 0.0 | 10 | 204 | 0 |
| P0_base | P0 | num | group_role_ctrl | synflood | 100.0 | 0.0 | 10 | 604 | 0 |
| P0_base | P0 | num | group_role_ctrl | udpflood | 100.0 | 0.0 | 10 | 810 | 0 |
| P0_base | P0 | num | loso | dns_tunnel | 100.0 | 0.0 | 10 | 136 | 0 |
| P0_base | P0 | num | loso | http_probe | 100.0 | 0.0 | 10 | 826 | 0 |
| P0_base | P0 | num | loso | mqtt_bruteforce | 99.98 | 0.01 | 10 | 4487 | 0 |
| P0_base | P0 | num | loso | mqtt_exfil | 99.99 | 0.01 | 10 | 1322 | 0 |
| P0_base | P0 | num | loso | mqtt_flood | 99.45 | 0.01 | 10 | 1818 | 0 |
| P0_base | P0 | num | loso | scan | 100.0 | 0.0 | 10 | 2585 | 0 |
| P0_base | P0 | num | loso | slow_conn | 98.58 | 0.36 | 10 | 6392 | 0 |
| P0_base | P0 | num | loso | slow_scan | 0.0 | 0.0 | 10 | 273 | 0 |
| P0_base | P0 | num | loso | ssh_bruteforce | 100.0 | 0.0 | 10 | 810 | 0 |
| P0_base | P0 | num | loso | synflood | 100.0 | 0.0 | 10 | 2278 | 0 |
| P0_base | P0 | num | loso | udpflood | 100.0 | 0.0 | 10 | 3016 | 0 |
| P0_base | P0 | num | position | dns_tunnel | 100.0 | 0.0 | 10 | 50 | 0 |
| P0_base | P0 | num | position | http_probe | 100.0 | 0.0 | 10 | 287 | 0 |
| P0_base | P0 | num | position | mqtt_bruteforce | 100.0 | 0.0 | 10 | 1119 | 0 |
| P0_base | P0 | num | position | mqtt_exfil | 100.0 | 0.0 | 10 | 432 | 0 |
| P0_base | P0 | num | position | mqtt_flood | 98.77 | 0.04 | 10 | 676 | 0 |
| P0_base | P0 | num | position | scan | 100.0 | 0.0 | 10 | 875 | 0 |
| P0_base | P0 | num | position | slow_conn | 99.98 | 0.0 | 10 | 2248 | 0 |
| P0_base | P0 | num | position | slow_scan | 0.0 | 0.0 | 10 | 96 | 0 |
| P0_base | P0 | num | position | ssh_bruteforce | 100.0 | 0.0 | 10 | 261 | 0 |
| P0_base | P0 | num | position | synflood | 100.0 | 0.0 | 10 | 799 | 0 |
| P0_base | P0 | num | position | udpflood | 100.0 | 0.0 | 10 | 1010 | 0 |
| P0_base | P0 | num | random | dns_tunnel | 99.48 | 0.89 | 10 | 41 | 0 |
| P0_base | P0 | num | random | http_probe | 100.0 | 0.0 | 10 | 250 | 0 |
| P0_base | P0 | num | random | mqtt_bruteforce | 99.98 | 0.01 | 10 | 1345 | 0 |
| P0_base | P0 | num | random | mqtt_exfil | 100.0 | 0.0 | 10 | 386 | 0 |
| P0_base | P0 | num | random | mqtt_flood | 99.41 | 0.18 | 10 | 554 | 0 |
| P0_base | P0 | num | random | scan | 100.0 | 0.0 | 10 | 772 | 0 |
| P0_base | P0 | num | random | slow_conn | 99.98 | 0.03 | 10 | 1926 | 0 |
| P0_base | P0 | num | random | slow_scan | 0.0 | 0.0 | 10 | 81 | 0 |
| P0_base | P0 | num | random | ssh_bruteforce | 100.0 | 0.0 | 10 | 234 | 0 |
| P0_base | P0 | num | random | synflood | 100.0 | 0.0 | 10 | 686 | 0 |
| P0_base | P0 | num | random | udpflood | 100.0 | 0.0 | 10 | 908 | 0 |

## Per-family recall change for host- and time-confined attacks (points, vs reference)

| file | problem | ref | view | split | family | change_pts | ci95 | distinguishable | n_seeds | seeds_unseen |
|---|---|---|---|---|---|---|---|---|---|---|
| P5_h1 | P5 | P0s1_base | num | group | dns_tunnel | -96.67 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group | http_probe | -84.96 | 50.33 | True | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_bruteforce | -100.0 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_exfil | -93.58 | 81.55 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_flood | -98.37 | 4.91 | True | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | scan | -33.33 | 423.54 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | slow_conn | -68.79 | 42.51 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group | slow_scan | 0.0 | 0.0 | False | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group | ssh_bruteforce | -94.44 | 14.28 | True | 6 | 6 |
| P5_h1 | P5 | P0s1_base | num | group | synflood | -28.32 | 38.55 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | udpflood | -6.67 | 18.51 | False | 5 | 1 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | 1.06 | 2.42 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | http_probe | 0.02 | 0.23 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | 0.12 | 0.15 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | -0.03 | 0.06 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | 0.71 | 0.67 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_conn | -0.02 | 0.04 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role | dns_tunnel | -98.83 | 3.71 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | http_probe | -81.27 | 238.05 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | -99.96 | 0.57 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_exfil | -100.0 | 0.0 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_flood | -97.47 | 2.25 | True | 6 | 6 |
| P5_h1 | P5 | P0s1_base | num | group_role | scan | -33.33 | 143.42 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | slow_conn | -81.34 | 179.63 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | slow_scan | 0.0 | 0.0 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | ssh_bruteforce | -100.0 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group_role | synflood | -46.24 | 60.49 | False | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | udpflood | -4.76 | 11.65 | False | 7 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | 1.23 | 2.53 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | http_probe | 0.07 | 0.24 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | -0.04 | 0.13 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | 0.1 | 0.17 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.45 | 0.84 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | -0.02 | 0.06 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | dns_tunnel | 0.56 | 2.42 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | http_probe | -0.0 | 0.23 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_bruteforce | 0.07 | 0.09 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_exfil | 0.08 | 0.22 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_flood | 0.32 | 0.69 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_conn | -0.01 | 0.03 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | dns_tunnel | 0.48 | 4.3 | False | 3 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | http_probe | 0.03 | 0.27 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_bruteforce | -0.07 | 0.21 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_exfil | -0.2 | 0.62 | False | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_flood | 1.26 | 1.06 | True | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | scan | 0.0 | 0.0 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_conn | 3.09 | 3.8 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_scan | 0.0 | 0.0 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | ssh_bruteforce | 0.0 | 0.0 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | udpflood | 0.0 | 0.0 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | -0.62 | 3.89 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | http_probe | -0.01 | 0.24 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | 0.1 | 0.17 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | -0.27 | 0.25 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | 0.31 | 0.68 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_conn | 0.01 | 0.01 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | dns_tunnel | -1.74 | 2.91 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | http_probe | -0.09 | 0.17 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | 0.01 | 0.17 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_exfil | -0.34 | 0.28 | True | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_flood | 1.66 | 2.52 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | scan | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_conn | 10.78 | 10.77 | True | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_scan | 0.0 | 0.0 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | ssh_bruteforce | 0.0 | 0.0 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | synflood | 0.0 | 0.0 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | udpflood | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | 0.62 | 2.66 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | http_probe | 0.03 | 0.26 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | 0.05 | 0.1 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | 0.06 | 0.26 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.45 | 0.92 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | -0.0 | 0.05 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | dns_tunnel | 0.14 | 2.43 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | http_probe | 0.0 | 0.23 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_bruteforce | 0.07 | 0.12 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_exfil | 0.01 | 0.24 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_flood | 0.33 | 0.63 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_conn | 0.01 | 0.01 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | dns_tunnel | -0.55 | 1.44 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | http_probe | 0.48 | 0.68 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_bruteforce | -0.14 | 0.24 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_exfil | 0.03 | 0.15 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_flood | -0.28 | 2.85 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | scan | 0.0 | 0.0 | False | 7 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_conn | -1.4 | 3.88 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_scan | 0.0 | 0.0 | False | 9 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | synflood | 0.0 | 0.0 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | dns_tunnel | -0.56 | 0.77 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | http_probe | 0.39 | 0.88 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_bruteforce | 0.06 | 0.21 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_exfil | 0.0 | 0.17 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_flood | 0.24 | 0.81 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_conn | 0.05 | 0.07 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | loso | dns_tunnel | -89.44 | 4.51 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | http_probe | -65.96 | 0.28 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_bruteforce | -99.73 | 0.01 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_exfil | -99.8 | 0.03 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_flood | -97.32 | 0.14 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | scan | 0.0 | 0.0 | False | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_conn | -92.63 | 5.67 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_scan | 0.0 | 0.0 | False | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | ssh_bruteforce | -100.0 | 0.0 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | synflood | -34.54 | 0.0 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | udpflood | -20.11 | 12.25 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | random | dns_tunnel | -0.25 | 1.5 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | http_probe | 0.42 | 0.87 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_bruteforce | 0.15 | 0.29 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_exfil | 0.03 | 0.16 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_flood | 0.6 | 0.67 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_conn | 0.05 | 0.07 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | dns_tunnel | -0.29 | 0.49 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | http_probe | 0.13 | 0.31 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_bruteforce | 0.02 | 0.02 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_exfil | 0.02 | 0.1 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_flood | 0.1 | 0.42 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_conn | 0.75 | 1.15 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | dns_tunnel | 0.08 | 0.71 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_bruteforce | 0.02 | 0.04 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_exfil | 0.01 | 0.03 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_flood | -0.4 | 0.35 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_conn | -0.0 | 0.04 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | dns_tunnel | -0.51 | 0.13 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | http_probe | -0.04 | 0.02 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_bruteforce | -0.0 | 0.02 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_exfil | 0.0 | 0.03 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_flood | -0.11 | 0.17 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_conn | 1.43 | 0.01 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | dns_tunnel | 0.04 | 0.9 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | http_probe | 0.02 | 0.04 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_bruteforce | 0.02 | 0.06 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_exfil | 0.02 | 0.04 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_flood | -0.19 | 0.38 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | slow_conn | -0.02 | 0.06 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |

## Splits that could not be scored as intended

| file | view | split | status | records |
|---|---|---|---|---|
| P2_s100 | num | group | no_valid_split | 30 |
| P2_s100 | num_id | group | no_valid_split | 30 |
| P3_sorted | num | position | one_class_side | 30 |
