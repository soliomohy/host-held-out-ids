# Impact of planted problems (MCC points, planted minus clean base, pooled over classifiers)

records: 4,830; scored: 4,740; planted records without a base match: 0

| file | problem | view | split | n_seeds | impact_mean | impact_ci95 | distinguishable | mcc_planted | mcc_base | n_clf |
|---|---|---|---|---|---|---|---|---|---|---|
| P1_k1_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k1_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k1_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k1_s10 | P1 | str | group | 10 | 0.64 | 0.74 | False | 86.73 | 86.09 | 3 |
| P1_k1_s10 | P1 | str | group_ctrl | 10 | 0.39 | 0.1 | True | 94.0 | 93.61 | 3 |
| P1_k1_s10 | P1 | str | random | 10 | 0.36 | 0.12 | True | 94.09 | 93.73 | 3 |
| P1_k1_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k1_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k1_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k1_s100 | P1 | str | group | 10 | 9.37 | 3.13 | True | 95.45 | 86.09 | 3 |
| P1_k1_s100 | P1 | str | group_ctrl | 10 | 5.37 | 0.27 | True | 98.98 | 93.61 | 3 |
| P1_k1_s100 | P1 | str | random | 10 | 5.31 | 0.17 | True | 99.04 | 93.73 | 3 |
| P1_k1_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k1_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k1_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k1_s50 | P1 | str | group | 10 | 2.9 | 1.6 | True | 88.99 | 86.09 | 3 |
| P1_k1_s50 | P1 | str | group_ctrl | 10 | 2.53 | 0.19 | True | 96.15 | 93.61 | 3 |
| P1_k1_s50 | P1 | str | random | 10 | 2.42 | 0.16 | True | 96.15 | 93.73 | 3 |
| P1_k3_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k3_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k3_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k3_s10 | P1 | str | group | 10 | 0.91 | 0.55 | True | 87.0 | 86.09 | 3 |
| P1_k3_s10 | P1 | str | group_ctrl | 10 | 0.64 | 0.12 | True | 94.25 | 93.61 | 3 |
| P1_k3_s10 | P1 | str | random | 10 | 0.55 | 0.1 | True | 94.28 | 93.73 | 3 |
| P1_k3_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k3_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k3_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k3_s100 | P1 | str | group | 10 | 13.25 | 4.87 | True | 99.34 | 86.09 | 3 |
| P1_k3_s100 | P1 | str | group_ctrl | 10 | 6.36 | 0.3 | True | 99.98 | 93.61 | 3 |
| P1_k3_s100 | P1 | str | random | 10 | 6.24 | 0.17 | True | 99.98 | 93.73 | 3 |
| P1_k3_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k3_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k3_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k3_s50 | P1 | str | group | 10 | 3.81 | 3.53 | True | 89.9 | 86.09 | 3 |
| P1_k3_s50 | P1 | str | group_ctrl | 10 | 3.13 | 0.17 | True | 96.74 | 93.61 | 3 |
| P1_k3_s50 | P1 | str | random | 10 | 3.08 | 0.12 | True | 96.81 | 93.73 | 3 |
| P1_k5_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k5_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k5_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k5_s10 | P1 | str | group | 10 | 0.76 | 0.52 | True | 86.84 | 86.09 | 3 |
| P1_k5_s10 | P1 | str | group_ctrl | 10 | 0.66 | 0.13 | True | 94.27 | 93.61 | 3 |
| P1_k5_s10 | P1 | str | random | 10 | 0.59 | 0.08 | True | 94.32 | 93.73 | 3 |
| P1_k5_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k5_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k5_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k5_s100 | P1 | str | group | 10 | 13.86 | 5.9 | True | 99.94 | 86.09 | 3 |
| P1_k5_s100 | P1 | str | group_ctrl | 10 | 6.35 | 0.28 | True | 99.96 | 93.61 | 3 |
| P1_k5_s100 | P1 | str | random | 10 | 6.23 | 0.17 | True | 99.96 | 93.73 | 3 |
| P1_k5_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 90.14 | 90.14 | 3 |
| P1_k5_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 94.11 | 94.11 | 3 |
| P1_k5_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P1_k5_s50 | P1 | str | group | 10 | 3.33 | 3.23 | True | 89.42 | 86.09 | 3 |
| P1_k5_s50 | P1 | str | group_ctrl | 10 | 3.26 | 0.2 | True | 96.87 | 93.61 | 3 |
| P1_k5_s50 | P1 | str | random | 10 | 3.12 | 0.12 | True | 96.86 | 93.73 | 3 |
| P2_s10 | P2 | num | group | 10 | 1.16 | 3.36 | False | 91.3 | 90.14 | 3 |
| P2_s10 | P2 | num | group_ctrl | 10 | -0.01 | 0.14 | False | 94.1 | 94.11 | 3 |
| P2_s10 | P2 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P2_s10 | P2 | num_id | group | 10 | 1.39 | 2.68 | False | 90.65 | 89.25 | 3 |
| P2_s10 | P2 | num_id | group_ctrl | 10 | 0.52 | 0.34 | True | 94.99 | 94.47 | 3 |
| P2_s10 | P2 | num_id | random | 10 | 0.5 | 0.03 | True | 95.13 | 94.63 | 3 |
| P2_s100 | P2 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P2_s100 | P2 | num_id | random | 10 | 5.37 | 0.07 | True | 100.0 | 94.63 | 3 |
| P2_s40 | P2 | num | group | 10 | 0.87 | 2.8 | False | 91.01 | 90.14 | 3 |
| P2_s40 | P2 | num | group_ctrl | 10 | -0.2 | 0.2 | True | 93.91 | 94.11 | 3 |
| P2_s40 | P2 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P2_s40 | P2 | num_id | group | 10 | 0.96 | 3.03 | False | 90.21 | 89.25 | 3 |
| P2_s40 | P2 | num_id | group_ctrl | 10 | 1.79 | 0.41 | True | 96.26 | 94.47 | 3 |
| P2_s40 | P2 | num_id | random | 10 | 2.0 | 0.05 | True | 96.64 | 94.63 | 3 |
| P3_blocks20 | P3 | num | position | 10 | -0.12 | 0.05 | True | 94.01 | 94.13 | 3 |
| P3_blocks20 | P3 | num | random | 10 | 0.0 | 0.03 | False | 94.15 | 94.15 | 3 |
| P3_shuffled | P3 | num | position | 10 | -0.27 | 0.04 | True | 93.86 | 94.13 | 3 |
| P3_shuffled | P3 | num | random | 10 | -0.09 | 0.15 | False | 94.06 | 94.15 | 3 |
| P3_sorted | P3 | num | random | 10 | -0.08 | 0.13 | False | 94.07 | 94.15 | 3 |
| P4_t10 | P4 | num | group | 10 | 3.24 | 3.88 | False | 93.39 | 90.14 | 3 |
| P4_t10 | P4 | num | group_ctrl | 10 | 0.04 | 0.23 | False | 94.14 | 94.11 | 3 |
| P4_t10 | P4 | num | random | 10 | 0.05 | 0.19 | False | 94.2 | 94.15 | 3 |
| P4_t30 | P4 | num | group | 10 | 3.62 | 3.89 | False | 93.76 | 90.14 | 3 |
| P4_t30 | P4 | num | group_ctrl | 10 | 0.09 | 0.22 | False | 94.2 | 94.11 | 3 |
| P4_t30 | P4 | num | random | 10 | 0.11 | 0.15 | False | 94.26 | 94.15 | 3 |
| P4_t60 | P4 | num | group | 10 | 4.02 | 3.97 | True | 94.16 | 90.14 | 3 |
| P4_t60 | P4 | num | group_ctrl | 10 | 0.35 | 0.22 | True | 94.46 | 94.11 | 3 |
| P4_t60 | P4 | num | random | 10 | 0.3 | 0.12 | True | 94.45 | 94.15 | 3 |
| P5_h1 | P5 | num | group | 10 | -54.49 | 20.14 | True | 32.67 | 87.16 | 3 |
| P5_h1 | P5 | num | group_ctrl | 10 | -0.76 | 0.77 | False | 92.71 | 93.47 | 3 |
| P5_h1 | P5 | num | group_role | 10 | -52.35 | 24.56 | True | 34.35 | 86.69 | 3 |
| P5_h1 | P5 | num | group_role_ctrl | 10 | -1.27 | 0.7 | True | 92.2 | 93.47 | 3 |
| P5_h1 | P5 | num | random | 10 | -0.58 | 0.17 | True | 93.04 | 93.62 | 3 |
| P5_h4 | P5 | num | group | 10 | 4.96 | 5.86 | False | 92.12 | 87.16 | 3 |
| P5_h4 | P5 | num | group_ctrl | 10 | 0.73 | 0.69 | True | 94.2 | 93.47 | 3 |
| P5_h4 | P5 | num | group_role | 10 | 2.87 | 6.04 | False | 89.56 | 86.69 | 3 |
| P5_h4 | P5 | num | group_role_ctrl | 10 | 0.48 | 0.55 | False | 93.95 | 93.47 | 3 |
| P5_h4 | P5 | num | random | 10 | 0.84 | 0.35 | True | 94.45 | 93.62 | 3 |
| P6_k1 | P6 | num | group | 10 | -6.38 | 6.02 | True | 83.77 | 90.14 | 3 |
| P6_k1 | P6 | num | group_ctrl | 10 | -1.68 | 2.96 | False | 92.42 | 94.11 | 3 |
| P6_k1 | P6 | num | loso | 10 | -40.82 | 1.52 | True | 53.27 | 94.1 | 3 |
| P6_k1 | P6 | num | random | 10 | -4.86 | 6.87 | False | 89.29 | 94.15 | 3 |
| P6_k1 vs control | P6 | num | group | 10 | -0.73 | 8.54 | False | 83.77 | 84.5 | 3 |
| P6_k1 vs control | P6 | num | group_ctrl | 10 | -1.44 | 2.96 | False | 92.42 | 93.86 | 3 |
| P6_k1 vs control | P6 | num | loso | 10 | -37.32 | 3.0 | True | 53.27 | 90.6 | 3 |
| P6_k1 vs control | P6 | num | random | 10 | -3.95 | 7.11 | False | 89.29 | 93.23 | 3 |
| P6_k2 | P6 | num | group | 10 | 1.18 | 2.2 | False | 91.33 | 90.14 | 3 |
| P6_k2 | P6 | num | group_ctrl | 10 | -0.12 | 0.2 | False | 93.99 | 94.11 | 3 |
| P6_k2 | P6 | num | loso | 10 | -0.24 | 0.05 | True | 93.86 | 94.1 | 3 |
| P6_k2 | P6 | num | random | 10 | -0.04 | 0.13 | False | 94.11 | 94.15 | 3 |
| P6_k2 vs control | P6 | num | group | 10 | 2.54 | 4.49 | False | 91.33 | 88.78 | 3 |
| P6_k2 vs control | P6 | num | group_ctrl | 10 | -0.04 | 0.24 | False | 93.99 | 94.02 | 3 |
| P6_k2 vs control | P6 | num | loso | 10 | -0.16 | 0.06 | True | 93.86 | 94.01 | 3 |
| P6_k2 vs control | P6 | num | random | 10 | 0.03 | 0.13 | False | 94.11 | 94.08 | 3 |
| P6c_k1 | P6c | num | group | 10 | -5.64 | 7.34 | False | 84.5 | 90.14 | 3 |
| P6c_k1 | P6c | num | group_ctrl | 10 | -0.24 | 0.25 | False | 93.86 | 94.11 | 3 |
| P6c_k1 | P6c | num | loso | 10 | -3.5 | 2.22 | True | 90.6 | 94.1 | 3 |
| P6c_k1 | P6c | num | random | 10 | -0.92 | 1.47 | False | 93.23 | 94.15 | 3 |
| P6c_k2 | P6c | num | group | 10 | -1.36 | 2.78 | False | 88.78 | 90.14 | 3 |
| P6c_k2 | P6c | num | group_ctrl | 10 | -0.08 | 0.15 | False | 94.02 | 94.11 | 3 |
| P6c_k2 | P6c | num | loso | 10 | -0.08 | 0.03 | True | 94.01 | 94.1 | 3 |
| P6c_k2 | P6c | num | random | 10 | -0.07 | 0.14 | False | 94.08 | 94.15 | 3 |
| P7_c1 | P7 | num | loso | 10 | -0.51 | 0.01 | True | 93.59 | 94.1 | 3 |
| P7_c1 | P7 | num | random | 10 | -0.0 | 0.01 | False | 94.15 | 94.15 | 3 |
| P7_c3 | P7 | num | loso | 10 | -1.01 | 0.19 | True | 93.09 | 94.1 | 3 |
| P7_c3 | P7 | num | random | 10 | -0.02 | 0.01 | True | 94.13 | 94.15 | 3 |
| P8_binary_only | P8 | num | group | 10 | 3.5 | 4.17 | False | 93.64 | 90.14 | 3 |
| P8_binary_only | P8 | num | group_ctrl | 10 | -0.01 | 0.14 | False | 94.1 | 94.11 | 3 |
| P8_binary_only | P8 | num | random | 10 | 0.0 | 0.0 | False | 94.15 | 94.15 | 3 |
| P8_binary_only | P8 | num_id | group | 10 | 10.09 | 4.13 | True | 99.34 | 89.25 | 3 |
| P8_binary_only | P8 | num_id | group_ctrl | 10 | 4.73 | 0.39 | True | 99.2 | 94.47 | 3 |
| P8_binary_only | P8 | num_id | random | 10 | 4.76 | 0.07 | True | 99.4 | 94.63 | 3 |

## Host-grouped split: change of the controlled gap

| file | view | gap_planted | gap_base | gap_change_mean | gap_change_ci95 | distinguishable | n_seeds |
|---|---|---|---|---|---|---|---|
| P1_k1_s10 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k1_s10 | str | 7.27 | 7.53 | -0.25 | 0.76 | False | 10 |
| P1_k1_s100 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k1_s100 | str | 3.53 | 7.53 | -4.0 | 3.04 | True | 10 |
| P1_k1_s50 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k1_s50 | str | 7.16 | 7.53 | -0.37 | 1.56 | False | 10 |
| P1_k3_s10 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k3_s10 | str | 7.25 | 7.53 | -0.27 | 0.56 | False | 10 |
| P1_k3_s100 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k3_s100 | str | 0.64 | 7.53 | -6.89 | 4.71 | True | 10 |
| P1_k3_s50 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k3_s50 | str | 6.84 | 7.53 | -0.69 | 3.53 | False | 10 |
| P1_k5_s10 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k5_s10 | str | 7.43 | 7.53 | -0.1 | 0.51 | False | 10 |
| P1_k5_s100 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k5_s100 | str | 0.02 | 7.53 | -7.51 | 5.75 | True | 10 |
| P1_k5_s50 | num | 3.96 | 3.96 | 0.0 | 0.0 | False | 10 |
| P1_k5_s50 | str | 7.46 | 7.53 | -0.07 | 3.31 | False | 10 |
| P2_s10 | num | 2.79 | 3.96 | -1.17 | 3.28 | False | 10 |
| P2_s10 | num_id | 4.34 | 5.22 | -0.88 | 2.53 | False | 10 |
| P2_s40 | num | 2.9 | 3.96 | -1.06 | 2.73 | False | 10 |
| P2_s40 | num_id | 6.05 | 5.22 | 0.83 | 2.79 | False | 10 |
| P4_t10 | num | 0.76 | 3.96 | -3.21 | 3.89 | False | 10 |
| P4_t30 | num | 0.43 | 3.96 | -3.53 | 3.9 | False | 10 |
| P4_t60 | num | 0.3 | 3.96 | -3.66 | 3.9 | False | 10 |
| P5_h1 | num | 60.04 | 6.31 | 53.73 | 20.53 | True | 10 |
| P5_h4 | num | 2.07 | 6.31 | -4.24 | 5.71 | False | 10 |
| P6_k1 | num | 8.65 | 3.96 | 4.69 | 6.87 | False | 10 |
| P6_k2 | num | 2.66 | 3.96 | -1.3 | 2.14 | False | 10 |
| P6c_k1 | num | 9.36 | 3.96 | 5.4 | 7.47 | False | 10 |
| P6c_k2 | num | 5.24 | 3.96 | 1.28 | 2.76 | False | 10 |
| P8_binary_only | num | 0.46 | 3.96 | -3.51 | 4.14 | False | 10 |
| P8_binary_only | num_id | -0.14 | 5.22 | -5.36 | 4.16 | True | 10 |

## Benign false alarms by device role (host-grouped test sides; % of that role's benign flows)

| file | split | role | seeds_on_test | fpr_pct | ci95 | seeds_role_fully_held_out | fpr_pct_when_fully_held_out |
|---|---|---|---|---|---|---|---|
| P0_base | group | air | 10 | 0.04 | 0.03 | 0 | nan |
| P0_base | group | attacker | 3 | 1.08 | 1.34 | 3 | 1.08 |
| P0_base | group | broker | 2 | 66.71 | 140.41 | 2 | 66.71 |
| P0_base | group | cam | 8 | 0.68 | 0.22 | 0 | nan |
| P0_base | group | dash | 10 | 0.04 | 0.01 | 0 | nan |
| P0_base | group | gw | 9 | 0.06 | 0.01 | 0 | nan |
| P0_base | group | pump | 10 | 0.02 | 0.0 | 0 | nan |
| P0_base | group | soil | 9 | 0.08 | 0.08 | 0 | nan |
| P0_base | group_role | air | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | attacker | 5 | 0.74 | 1.26 | 5 | 0.74 |
| P0_base | group_role | broker | 2 | 83.33 | 210.17 | 2 | 83.33 |
| P0_base | group_role | cam | 10 | 0.24 | 0.03 | 0 | nan |
| P0_base | group_role | dash | 10 | 0.01 | 0.01 | 0 | nan |
| P0_base | group_role | gw | 10 | 0.02 | 0.01 | 0 | nan |
| P0_base | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | air | 10 | 0.01 | 0.0 | 0 | nan |
| P0s1_base | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P0s1_base | group | broker | 2 | 66.87 | 0.0 | 2 | 66.87 |
| P0s1_base | group | cam | 8 | 0.25 | 0.08 | 0 | nan |
| P0s1_base | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P0s1_base | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P0s1_base | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | air | 10 | 0.01 | 0.0 | 0 | nan |
| P0s1_base | group_role | attacker | 5 | 0.02 | 0.04 | 5 | 0.02 |
| P0s1_base | group_role | broker | 2 | 83.38 | 211.22 | 2 | 83.38 |
| P0s1_base | group_role | cam | 10 | 0.19 | 0.05 | 0 | nan |
| P0s1_base | group_role | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P0s1_base | group_role | gw | 10 | 0.02 | 0.01 | 0 | nan |
| P0s1_base | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | soil | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k1_s10 | group | air | 10 | 0.02 | 0.03 | 0 | nan |
| P1_k1_s10 | group | attacker | 3 | 1.49 | 1.72 | 3 | 1.49 |
| P1_k1_s10 | group | broker | 2 | 66.74 | 209.96 | 2 | 66.74 |
| P1_k1_s10 | group | cam | 8 | 0.69 | 0.12 | 0 | nan |
| P1_k1_s10 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s10 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | soil | 9 | 0.09 | 0.1 | 0 | nan |
| P1_k1_s100 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k1_s100 | group | attacker | 3 | 1.13 | 1.01 | 3 | 1.13 |
| P1_k1_s100 | group | broker | 2 | 66.71 | 209.54 | 2 | 66.71 |
| P1_k1_s100 | group | cam | 8 | 0.17 | 0.04 | 0 | nan |
| P1_k1_s100 | group | dash | 10 | 0.01 | 0.0 | 0 | nan |
| P1_k1_s100 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P1_k1_s100 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | soil | 9 | 0.01 | 0.01 | 0 | nan |
| P1_k1_s50 | group | air | 10 | 0.02 | 0.03 | 0 | nan |
| P1_k1_s50 | group | attacker | 3 | 1.78 | 1.21 | 3 | 1.78 |
| P1_k1_s50 | group | broker | 2 | 66.69 | 210.55 | 2 | 66.69 |
| P1_k1_s50 | group | cam | 8 | 0.68 | 0.19 | 0 | nan |
| P1_k1_s50 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s50 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s50 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | soil | 9 | 0.1 | 0.11 | 0 | nan |
| P1_k3_s10 | group | air | 10 | 0.02 | 0.03 | 0 | nan |
| P1_k3_s10 | group | attacker | 3 | 1.27 | 2.17 | 3 | 1.27 |
| P1_k3_s10 | group | broker | 2 | 66.71 | 209.6 | 2 | 66.71 |
| P1_k3_s10 | group | cam | 8 | 0.71 | 0.15 | 0 | nan |
| P1_k3_s10 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k3_s10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k3_s10 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | soil | 9 | 0.1 | 0.11 | 0 | nan |
| P1_k3_s100 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | attacker | 3 | 0.31 | 1.23 | 3 | 0.31 |
| P1_k3_s100 | group | broker | 2 | 41.74 | 104.94 | 2 | 41.74 |
| P1_k3_s100 | group | cam | 8 | 0.15 | 0.03 | 0 | nan |
| P1_k3_s100 | group | dash | 10 | 0.01 | 0.0 | 0 | nan |
| P1_k3_s100 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P1_k3_s100 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s100 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | air | 10 | 0.01 | 0.02 | 0 | nan |
| P1_k3_s50 | group | attacker | 3 | 1.22 | 1.87 | 3 | 1.22 |
| P1_k3_s50 | group | broker | 2 | 83.24 | 0.42 | 2 | 83.24 |
| P1_k3_s50 | group | cam | 8 | 0.46 | 0.15 | 0 | nan |
| P1_k3_s50 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k3_s50 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k3_s50 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | soil | 9 | 0.05 | 0.07 | 0 | nan |
| P1_k5_s10 | group | air | 10 | 0.02 | 0.03 | 0 | nan |
| P1_k5_s10 | group | attacker | 3 | 1.56 | 1.37 | 3 | 1.56 |
| P1_k5_s10 | group | broker | 2 | 66.71 | 209.6 | 2 | 66.71 |
| P1_k5_s10 | group | cam | 8 | 0.7 | 0.15 | 0 | nan |
| P1_k5_s10 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s10 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | soil | 9 | 0.09 | 0.11 | 0 | nan |
| P1_k5_s100 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | attacker | 3 | 0.31 | 1.23 | 3 | 0.31 |
| P1_k5_s100 | group | broker | 2 | 33.39 | 0.15 | 2 | 33.39 |
| P1_k5_s100 | group | cam | 8 | 0.15 | 0.02 | 0 | nan |
| P1_k5_s100 | group | dash | 10 | 0.01 | 0.0 | 0 | nan |
| P1_k5_s100 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P1_k5_s100 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s100 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | air | 10 | 0.01 | 0.02 | 0 | nan |
| P1_k5_s50 | group | attacker | 3 | 1.3 | 1.38 | 3 | 1.3 |
| P1_k5_s50 | group | broker | 2 | 83.24 | 0.42 | 2 | 83.24 |
| P1_k5_s50 | group | cam | 8 | 0.48 | 0.08 | 0 | nan |
| P1_k5_s50 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s50 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s50 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | soil | 9 | 0.08 | 0.09 | 0 | nan |
| P2_s10 | group | air | 10 | 0.03 | 0.0 | 0 | nan |
| P2_s10 | group | attacker | 3 | 0.24 | 0.96 | 3 | 0.24 |
| P2_s10 | group | broker | 2 | 50.18 | 0.65 | 2 | 50.18 |
| P2_s10 | group | cam | 6 | 0.54 | 0.2 | 0 | nan |
| P2_s10 | group | dash | 9 | 0.03 | 0.01 | 0 | nan |
| P2_s10 | group | gw | 9 | 0.06 | 0.02 | 0 | nan |
| P2_s10 | group | pump | 10 | 0.02 | 0.0 | 0 | nan |
| P2_s10 | group | soil | 9 | 0.06 | 0.05 | 0 | nan |
| P2_s40 | group | air | 10 | 0.02 | 0.0 | 0 | nan |
| P2_s40 | group | attacker | 3 | 0.23 | 0.69 | 3 | 0.23 |
| P2_s40 | group | broker | 2 | 66.76 | 419.53 | 2 | 66.76 |
| P2_s40 | group | cam | 6 | 0.63 | 0.34 | 0 | nan |
| P2_s40 | group | dash | 9 | 0.03 | 0.01 | 0 | nan |
| P2_s40 | group | gw | 9 | 0.04 | 0.01 | 0 | nan |
| P2_s40 | group | pump | 10 | 0.01 | 0.0 | 0 | nan |
| P2_s40 | group | soil | 9 | 0.02 | 0.01 | 0 | nan |
| P4_t10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P4_t10 | group | broker | 2 | 0.07 | 0.0 | 2 | 0.07 |
| P4_t10 | group | cam | 8 | 0.25 | 0.03 | 0 | nan |
| P4_t10 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P4_t10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P4_t10 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t10 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P4_t30 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P4_t30 | group | broker | 2 | 0.0 | 0.0 | 2 | 0.0 |
| P4_t30 | group | cam | 8 | 0.18 | 0.02 | 0 | nan |
| P4_t30 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P4_t30 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P4_t30 | group | pump | 10 | 0.01 | 0.0 | 0 | nan |
| P4_t30 | group | soil | 9 | 0.01 | 0.0 | 0 | nan |
| P4_t60 | group | air | 10 | 0.01 | 0.0 | 0 | nan |
| P4_t60 | group | attacker | 3 | 0.01 | 0.01 | 3 | 0.01 |
| P4_t60 | group | broker | 2 | 0.0 | 0.0 | 2 | 0.0 |
| P4_t60 | group | cam | 8 | 0.11 | 0.01 | 0 | nan |
| P4_t60 | group | dash | 10 | 0.01 | 0.0 | 0 | nan |
| P4_t60 | group | gw | 9 | 0.01 | 0.01 | 0 | nan |
| P4_t60 | group | pump | 10 | 0.01 | 0.0 | 0 | nan |
| P4_t60 | group | soil | 9 | 0.01 | 0.0 | 0 | nan |
| P5_h1 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P5_h1 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P5_h1 | group | broker | 2 | 33.53 | 420.99 | 2 | 33.53 |
| P5_h1 | group | cam | 8 | 0.28 | 0.15 | 0 | nan |
| P5_h1 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P5_h1 | group | gw | 9 | 0.03 | 0.01 | 0 | nan |
| P5_h1 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group | soil | 9 | 0.01 | 0.01 | 0 | nan |
| P5_h1 | group_role | air | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h1 | group_role | attacker | 5 | 0.01 | 0.01 | 5 | 0.01 |
| P5_h1 | group_role | broker | 2 | 66.75 | 1.09 | 2 | 66.75 |
| P5_h1 | group_role | cam | 10 | 0.22 | 0.11 | 0 | nan |
| P5_h1 | group_role | dash | 10 | 0.01 | 0.01 | 0 | nan |
| P5_h1 | group_role | gw | 10 | 0.02 | 0.01 | 0 | nan |
| P5_h1 | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h1 | group_role | soil | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group | air | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group | attacker | 3 | 0.01 | 0.01 | 3 | 0.01 |
| P5_h4 | group | broker | 2 | 0.61 | 0.0 | 2 | 0.61 |
| P5_h4 | group | cam | 8 | 0.29 | 0.07 | 0 | nan |
| P5_h4 | group | dash | 10 | 0.04 | 0.02 | 0 | nan |
| P5_h4 | group | gw | 8 | 0.03 | 0.02 | 0 | nan |
| P5_h4 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | air | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group_role | attacker | 5 | 0.01 | 0.0 | 5 | 0.01 |
| P5_h4 | group_role | broker | 2 | 0.61 | 0.0 | 2 | 0.61 |
| P5_h4 | group_role | cam | 10 | 0.19 | 0.05 | 0 | nan |
| P5_h4 | group_role | dash | 10 | 0.02 | 0.02 | 0 | nan |
| P5_h4 | group_role | gw | 10 | 0.02 | 0.01 | 0 | nan |
| P5_h4 | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | air | 10 | 0.01 | 0.01 | 0 | nan |
| P6_k1 | group | attacker | 3 | 0.03 | 0.07 | 3 | 0.03 |
| P6_k1 | group | broker | 2 | 66.6 | 2.37 | 2 | 66.6 |
| P6_k1 | group | cam | 8 | 0.2 | 0.16 | 0 | nan |
| P6_k1 | group | dash | 10 | 0.01 | 0.01 | 0 | nan |
| P6_k1 | group | gw | 9 | 0.02 | 0.02 | 0 | nan |
| P6_k1 | group | pump | 10 | 0.0 | 0.01 | 0 | nan |
| P6_k1 | group | soil | 9 | 0.0 | 0.01 | 0 | nan |
| P6_k2 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | attacker | 3 | 0.01 | 0.04 | 3 | 0.01 |
| P6_k2 | group | broker | 2 | 33.64 | 0.0 | 2 | 33.64 |
| P6_k2 | group | cam | 8 | 0.21 | 0.05 | 0 | nan |
| P6_k2 | group | dash | 10 | 0.02 | 0.0 | 0 | nan |
| P6_k2 | group | gw | 9 | 0.02 | 0.0 | 0 | nan |
| P6_k2 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k2 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P6c_k1 | group | air | 10 | 0.0 | 0.01 | 0 | nan |
| P6c_k1 | group | attacker | 3 | 0.04 | 0.15 | 3 | 0.04 |
| P6c_k1 | group | broker | 2 | 99.87 | 0.0 | 2 | 99.87 |
| P6c_k1 | group | cam | 8 | 0.13 | 0.03 | 0 | nan |
| P6c_k1 | group | dash | 10 | 0.01 | 0.01 | 0 | nan |
| P6c_k1 | group | gw | 9 | 0.01 | 0.02 | 0 | nan |
| P6c_k1 | group | pump | 10 | 0.01 | 0.02 | 0 | nan |
| P6c_k1 | group | soil | 9 | 0.0 | 0.01 | 0 | nan |
| P6c_k2 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P6c_k2 | group | broker | 2 | 83.3 | 210.58 | 2 | 83.3 |
| P6c_k2 | group | cam | 8 | 0.21 | 0.04 | 0 | nan |
| P6c_k2 | group | dash | 10 | 0.02 | 0.01 | 0 | nan |
| P6c_k2 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P6c_k2 | group | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P6c_k2 | group | soil | 9 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | attacker | 3 | 0.01 | 0.03 | 3 | 0.01 |
| P8_binary_only | group | broker | 4 | 0.14 | 0.19 | 4 | 0.14 |
| P8_binary_only | group | cam | 8 | 0.11 | 0.04 | 0 | nan |
| P8_binary_only | group | dash | 8 | 0.02 | 0.04 | 1 | 0.13 |
| P8_binary_only | group | gw | 10 | 0.01 | 0.0 | 0 | nan |
| P8_binary_only | group | other | 10 | 0.69 | 0.05 | 0 | nan |
| P8_binary_only | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P8_binary_only | group | soil | 10 | 0.0 | 0.0 | 0 | nan |

## Per-family recall on the clean base (numbers view; % of the family's test flows detected)

| file | problem | view | split | family | recall_pct | ci95 | n_seeds | test_flows_mean | seeds_unseen |
|---|---|---|---|---|---|---|---|---|---|
| P0_base | P0 | num | group | dns_tunnel | 49.42 | 0.5 | 10 | 942 | 0 |
| P0_base | P0 | num | group | http_probe | 100.0 | 0.0 | 9 | 438 | 0 |
| P0_base | P0 | num | group | mqtt_bruteforce | 99.68 | 0.72 | 10 | 320 | 0 |
| P0_base | P0 | num | group | mqtt_exfil | 35.33 | 2.6 | 10 | 333 | 0 |
| P0_base | P0 | num | group | mqtt_flood | 100.0 | 0.0 | 10 | 210 | 0 |
| P0_base | P0 | num | group | scan | 100.0 | 0.0 | 10 | 728 | 0 |
| P0_base | P0 | num | group | slow_conn | 100.0 | 0.01 | 10 | 3720 | 0 |
| P0_base | P0 | num | group | slow_scan | 34.42 | 1.96 | 10 | 378 | 0 |
| P0_base | P0 | num | group | ssh_bruteforce | 100.0 | 0.0 | 10 | 268 | 0 |
| P0_base | P0 | num | group | synflood | 100.0 | 0.0 | 10 | 670 | 0 |
| P0_base | P0 | num | group | udpflood | 100.0 | 0.0 | 10 | 880 | 0 |
| P0_base | P0 | num | group_ctrl | dns_tunnel | 49.85 | 1.62 | 10 | 706 | 0 |
| P0_base | P0 | num | group_ctrl | http_probe | 100.0 | 0.0 | 10 | 391 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_bruteforce | 99.01 | 1.15 | 10 | 272 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_exfil | 33.15 | 1.96 | 10 | 279 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_flood | 100.0 | 0.0 | 10 | 184 | 0 |
| P0_base | P0 | num | group_ctrl | scan | 100.0 | 0.0 | 10 | 570 | 0 |
| P0_base | P0 | num | group_ctrl | slow_conn | 100.0 | 0.0 | 10 | 3043 | 0 |
| P0_base | P0 | num | group_ctrl | slow_scan | 36.12 | 3.33 | 10 | 310 | 0 |
| P0_base | P0 | num | group_ctrl | ssh_bruteforce | 100.0 | 0.0 | 10 | 211 | 0 |
| P0_base | P0 | num | group_ctrl | synflood | 100.0 | 0.0 | 10 | 614 | 0 |
| P0_base | P0 | num | group_ctrl | udpflood | 100.0 | 0.0 | 10 | 687 | 0 |
| P0_base | P0 | num | group_role | dns_tunnel | 49.31 | 0.58 | 10 | 906 | 0 |
| P0_base | P0 | num | group_role | http_probe | 100.0 | 0.0 | 10 | 526 | 0 |
| P0_base | P0 | num | group_role | mqtt_bruteforce | 99.36 | 0.96 | 10 | 340 | 0 |
| P0_base | P0 | num | group_role | mqtt_exfil | 34.67 | 1.65 | 10 | 343 | 0 |
| P0_base | P0 | num | group_role | mqtt_flood | 100.0 | 0.0 | 10 | 287 | 0 |
| P0_base | P0 | num | group_role | scan | 100.0 | 0.0 | 10 | 768 | 0 |
| P0_base | P0 | num | group_role | slow_conn | 99.99 | 0.02 | 10 | 3660 | 0 |
| P0_base | P0 | num | group_role | slow_scan | 34.85 | 1.23 | 10 | 458 | 0 |
| P0_base | P0 | num | group_role | ssh_bruteforce | 100.0 | 0.0 | 10 | 286 | 0 |
| P0_base | P0 | num | group_role | synflood | 100.0 | 0.0 | 10 | 1023 | 0 |
| P0_base | P0 | num | group_role | udpflood | 100.0 | 0.0 | 10 | 881 | 0 |
| P0_base | P0 | num | group_role_ctrl | dns_tunnel | 49.26 | 1.61 | 10 | 760 | 0 |
| P0_base | P0 | num | group_role_ctrl | http_probe | 100.0 | 0.0 | 10 | 421 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_bruteforce | 99.72 | 0.63 | 10 | 291 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_exfil | 33.45 | 1.51 | 10 | 299 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_flood | 100.0 | 0.0 | 10 | 200 | 0 |
| P0_base | P0 | num | group_role_ctrl | scan | 100.0 | 0.0 | 10 | 614 | 0 |
| P0_base | P0 | num | group_role_ctrl | slow_conn | 100.0 | 0.0 | 10 | 3279 | 0 |
| P0_base | P0 | num | group_role_ctrl | slow_scan | 36.08 | 3.38 | 10 | 330 | 0 |
| P0_base | P0 | num | group_role_ctrl | ssh_bruteforce | 100.0 | 0.0 | 10 | 227 | 0 |
| P0_base | P0 | num | group_role_ctrl | synflood | 100.0 | 0.0 | 10 | 660 | 0 |
| P0_base | P0 | num | group_role_ctrl | udpflood | 100.0 | 0.0 | 10 | 736 | 0 |
| P0_base | P0 | num | loso | dns_tunnel | 49.51 | 0.03 | 10 | 2834 | 0 |
| P0_base | P0 | num | loso | http_probe | 100.0 | 0.0 | 10 | 1520 | 0 |
| P0_base | P0 | num | loso | mqtt_bruteforce | 99.71 | 0.34 | 10 | 1063 | 0 |
| P0_base | P0 | num | loso | mqtt_exfil | 31.74 | 0.26 | 10 | 1079 | 0 |
| P0_base | P0 | num | loso | mqtt_flood | 100.0 | 0.0 | 10 | 736 | 0 |
| P0_base | P0 | num | loso | scan | 100.0 | 0.0 | 10 | 2270 | 0 |
| P0_base | P0 | num | loso | slow_conn | 100.0 | 0.0 | 10 | 12000 | 0 |
| P0_base | P0 | num | loso | slow_scan | 34.6 | 0.0 | 10 | 1239 | 0 |
| P0_base | P0 | num | loso | ssh_bruteforce | 100.0 | 0.0 | 10 | 841 | 0 |
| P0_base | P0 | num | loso | synflood | 100.0 | 0.0 | 10 | 2376 | 0 |
| P0_base | P0 | num | loso | udpflood | 100.0 | 0.0 | 10 | 2682 | 0 |
| P0_base | P0 | num | position | dns_tunnel | 49.12 | 0.07 | 10 | 997 | 0 |
| P0_base | P0 | num | position | http_probe | 100.0 | 0.0 | 10 | 485 | 0 |
| P0_base | P0 | num | position | mqtt_bruteforce | 98.8 | 1.11 | 10 | 300 | 0 |
| P0_base | P0 | num | position | mqtt_exfil | 19.72 | 0.36 | 10 | 356 | 0 |
| P0_base | P0 | num | position | mqtt_flood | 100.0 | 0.0 | 10 | 252 | 0 |
| P0_base | P0 | num | position | scan | 100.0 | 0.0 | 10 | 930 | 0 |
| P0_base | P0 | num | position | slow_conn | 100.0 | 0.0 | 10 | 4200 | 0 |
| P0_base | P0 | num | position | slow_scan | 31.86 | 0.0 | 10 | 407 | 0 |
| P0_base | P0 | num | position | ssh_bruteforce | 100.0 | 0.0 | 10 | 244 | 0 |
| P0_base | P0 | num | position | synflood | 100.0 | 0.0 | 10 | 939 | 0 |
| P0_base | P0 | num | position | udpflood | 100.0 | 0.0 | 10 | 832 | 0 |
| P0_base | P0 | num | random | dns_tunnel | 49.57 | 1.26 | 10 | 835 | 0 |
| P0_base | P0 | num | random | http_probe | 100.0 | 0.0 | 10 | 463 | 0 |
| P0_base | P0 | num | random | mqtt_bruteforce | 98.97 | 1.24 | 10 | 320 | 0 |
| P0_base | P0 | num | random | mqtt_exfil | 34.79 | 1.16 | 10 | 330 | 0 |
| P0_base | P0 | num | random | mqtt_flood | 100.0 | 0.0 | 10 | 218 | 0 |
| P0_base | P0 | num | random | scan | 100.0 | 0.0 | 10 | 675 | 0 |
| P0_base | P0 | num | random | slow_conn | 100.0 | 0.0 | 10 | 3598 | 0 |
| P0_base | P0 | num | random | slow_scan | 36.02 | 3.0 | 10 | 365 | 0 |
| P0_base | P0 | num | random | ssh_bruteforce | 100.0 | 0.0 | 10 | 251 | 0 |
| P0_base | P0 | num | random | synflood | 100.0 | 0.0 | 10 | 726 | 0 |
| P0_base | P0 | num | random | udpflood | 100.0 | 0.0 | 10 | 810 | 0 |

## Per-family recall change for host- and time-confined attacks (points, vs reference)

| file | problem | ref | view | split | family | change_pts | ci95 | distinguishable | n_seeds | seeds_unseen |
|---|---|---|---|---|---|---|---|---|---|---|
| P5_h1 | P5 | P0s1_base | num | group | dns_tunnel | -48.27 | 1.55 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_exfil | -29.1 | 2.64 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_flood | -100.0 | 0.0 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | scan | 0.0 | 0.0 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | slow_conn | -95.22 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group | slow_scan | -34.05 | 4.9 | True | 5 | 5 |
| P5_h1 | P5 | P0s1_base | num | group | ssh_bruteforce | -100.0 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group | synflood | -59.9 | 74.4 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | udpflood | -44.65 | 48.03 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | -3.53 | 3.47 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | http_probe | -0.19 | 0.28 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | 1.27 | 1.56 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | -4.68 | 4.65 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_scan | -1.55 | 4.09 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role | dns_tunnel | -47.32 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | -100.0 | 0.0 | True | 5 | 5 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_exfil | -27.57 | 13.47 | True | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | scan | -33.32 | 143.38 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | slow_scan | -29.3 | 2.76 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | ssh_bruteforce | -100.0 | 0.0 | True | 7 | 7 |
| P5_h1 | P5 | P0s1_base | num | group_role | synflood | -69.59 | 22.73 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | udpflood | -55.66 | 126.57 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | -0.76 | 2.8 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | 1.65 | 1.33 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | -2.08 | 6.83 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 0.57 | 7.65 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | dns_tunnel | -1.23 | 1.94 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | http_probe | -0.2 | 0.23 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_bruteforce | 2.19 | 1.18 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_exfil | -3.46 | 3.5 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_scan | -1.55 | 3.72 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | dns_tunnel | 3.43 | 2.81 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | http_probe | 0.0 | 0.0 | False | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_bruteforce | 0.82 | 2.43 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_exfil | -9.15 | 8.3 | True | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_flood | -12.5 | 29.56 | False | 8 | 1 |
| P5_h4 | P5 | P0s1_base | num | group | scan | 0.0 | 0.0 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_conn | -0.0 | 0.01 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_scan | 4.07 | 7.77 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | ssh_bruteforce | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | synflood | -16.57 | 29.2 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | udpflood | 0.0 | 0.0 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | 3.01 | 2.51 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | http_probe | -0.08 | 0.19 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | -0.5 | 2.11 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | -5.6 | 3.97 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_scan | 0.91 | 4.93 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | dns_tunnel | 3.68 | 3.09 | True | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | http_probe | 0.0 | 0.0 | False | 3 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | -0.98 | 2.73 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_exfil | -6.84 | 6.17 | True | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_flood | 0.0 | 0.0 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | scan | 0.0 | 0.0 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_conn | -0.02 | 0.08 | False | 3 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_scan | 3.73 | 4.1 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | ssh_bruteforce | 0.0 | 0.0 | False | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | synflood | -25.96 | 32.74 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | udpflood | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | 5.09 | 2.41 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | 0.31 | 2.44 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | -2.66 | 6.65 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 2.42 | 3.7 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | dns_tunnel | 3.56 | 2.22 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_bruteforce | 1.54 | 1.66 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_exfil | -4.43 | 2.78 | True | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_conn | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_scan | 1.33 | 3.59 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | dns_tunnel | -1.34 | 3.06 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | http_probe | -3.29 | 7.34 | False | 5 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_bruteforce | -0.07 | 7.6 | False | 9 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_exfil | 3.6 | 3.63 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_flood | -7.73 | 12.01 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | scan | -3.41 | 13.41 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_conn | -4.98 | 7.25 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_scan | -8.13 | 4.99 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | ssh_bruteforce | -8.33 | 12.9 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | synflood | -5.28 | 10.9 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | udpflood | -3.33 | 13.54 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | dns_tunnel | 0.41 | 2.13 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | http_probe | -0.26 | 0.5 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_bruteforce | 2.29 | 6.87 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_exfil | 1.73 | 3.16 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_flood | -3.33 | 7.54 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | scan | -0.13 | 0.21 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_conn | -0.31 | 0.7 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_scan | -5.97 | 4.78 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | synflood | -0.03 | 0.04 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | loso | dns_tunnel | -47.16 | 5.75 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | http_probe | -94.19 | 3.5 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_bruteforce | -90.94 | 5.88 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_exfil | -16.44 | 1.3 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_flood | -98.92 | 2.43 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | scan | 0.13 | 11.56 | False | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_conn | -82.54 | 6.5 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_scan | -29.76 | 1.87 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | ssh_bruteforce | -94.29 | 3.99 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | synflood | -40.23 | 3.89 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | udpflood | 5.73 | 5.77 | False | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | random | dns_tunnel | 0.31 | 2.83 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | http_probe | -1.65 | 5.04 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_bruteforce | -1.87 | 9.37 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_exfil | 4.03 | 3.1 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_flood | 0.04 | 0.1 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | scan | -6.67 | 10.05 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_conn | -2.75 | 6.38 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_scan | -5.37 | 4.53 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | synflood | -5.1 | 8.13 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | udpflood | -6.67 | 10.05 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | dns_tunnel | 0.68 | 1.05 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | http_probe | 0.0 | 0.0 | False | 6 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_bruteforce | 0.55 | 1.49 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_exfil | -0.09 | 2.23 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_flood | 0.0 | 0.0 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_conn | -0.15 | 0.33 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_scan | 0.6 | 1.93 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | ssh_bruteforce | 0.0 | 0.0 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | dns_tunnel | 2.06 | 1.87 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_bruteforce | -0.2 | 1.31 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_exfil | -0.7 | 3.85 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_conn | 0.01 | 0.01 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_scan | -1.16 | 2.02 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | dns_tunnel | 0.34 | 0.04 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_bruteforce | -1.35 | 2.66 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_exfil | -13.81 | 0.29 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_flood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_conn | 0.0 | 0.0 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_scan | 0.64 | 0.0 | True | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | dns_tunnel | 1.64 | 1.73 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_bruteforce | 0.71 | 1.61 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_exfil | 0.17 | 3.6 | False | 10 | 0 |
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
