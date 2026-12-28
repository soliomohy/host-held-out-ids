# Impact of planted problems (MCC points, planted minus clean base, pooled over classifiers)

records: 4,830; scored: 4,740; planted records without a base match: 0

| file | problem | view | split | n_seeds | impact_mean | impact_ci95 | distinguishable | mcc_planted | mcc_base | n_clf |
|---|---|---|---|---|---|---|---|---|---|---|
| P1_k1_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k1_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s10 | P1 | str | group | 10 | -0.05 | 0.34 | False | 89.71 | 89.76 | 3 |
| P1_k1_s10 | P1 | str | group_ctrl | 10 | 0.25 | 0.22 | True | 94.47 | 94.22 | 3 |
| P1_k1_s10 | P1 | str | random | 10 | 0.16 | 0.25 | False | 94.43 | 94.28 | 3 |
| P1_k1_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k1_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s100 | P1 | str | group | 10 | 0.03 | 1.17 | False | 89.79 | 89.76 | 3 |
| P1_k1_s100 | P1 | str | group_ctrl | 10 | -0.32 | 0.35 | False | 93.9 | 94.22 | 3 |
| P1_k1_s100 | P1 | str | random | 10 | -0.22 | 0.31 | False | 94.06 | 94.28 | 3 |
| P1_k1_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k1_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k1_s50 | P1 | str | group | 10 | 0.02 | 0.61 | False | 89.78 | 89.76 | 3 |
| P1_k1_s50 | P1 | str | group_ctrl | 10 | -0.13 | 0.27 | False | 94.09 | 94.22 | 3 |
| P1_k1_s50 | P1 | str | random | 10 | 0.19 | 0.21 | False | 94.46 | 94.28 | 3 |
| P1_k3_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k3_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s10 | P1 | str | group | 10 | 1.51 | 1.6 | False | 91.27 | 89.76 | 3 |
| P1_k3_s10 | P1 | str | group_ctrl | 10 | 0.89 | 0.47 | True | 95.11 | 94.22 | 3 |
| P1_k3_s10 | P1 | str | random | 10 | 0.99 | 0.41 | True | 95.26 | 94.28 | 3 |
| P1_k3_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k3_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s100 | P1 | str | group | 10 | 10.07 | 6.13 | True | 99.83 | 89.76 | 3 |
| P1_k3_s100 | P1 | str | group_ctrl | 10 | 5.65 | 0.46 | True | 99.87 | 94.22 | 3 |
| P1_k3_s100 | P1 | str | random | 10 | 5.59 | 0.3 | True | 99.87 | 94.28 | 3 |
| P1_k3_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k3_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k3_s50 | P1 | str | group | 10 | 3.48 | 1.2 | True | 93.24 | 89.76 | 3 |
| P1_k3_s50 | P1 | str | group_ctrl | 10 | 2.75 | 0.38 | True | 96.97 | 94.22 | 3 |
| P1_k3_s50 | P1 | str | random | 10 | 2.79 | 0.26 | True | 97.07 | 94.28 | 3 |
| P1_k5_s10 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s10 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k5_s10 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s10 | P1 | str | group | 10 | 1.47 | 1.46 | True | 91.23 | 89.76 | 3 |
| P1_k5_s10 | P1 | str | group_ctrl | 10 | 0.6 | 0.47 | True | 94.82 | 94.22 | 3 |
| P1_k5_s10 | P1 | str | random | 10 | 0.82 | 0.51 | True | 95.1 | 94.28 | 3 |
| P1_k5_s100 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s100 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k5_s100 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s100 | P1 | str | group | 10 | 9.78 | 6.26 | True | 99.54 | 89.76 | 3 |
| P1_k5_s100 | P1 | str | group_ctrl | 10 | 5.44 | 0.62 | True | 99.66 | 94.22 | 3 |
| P1_k5_s100 | P1 | str | random | 10 | 5.56 | 0.29 | True | 99.83 | 94.28 | 3 |
| P1_k5_s50 | P1 | num | group | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s50 | P1 | num | group_ctrl | 10 | 0.0 | 0.0 | False | 99.31 | 99.31 | 3 |
| P1_k5_s50 | P1 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P1_k5_s50 | P1 | str | group | 10 | 3.5 | 1.31 | True | 93.26 | 89.76 | 3 |
| P1_k5_s50 | P1 | str | group_ctrl | 10 | 2.12 | 0.51 | True | 96.34 | 94.22 | 3 |
| P1_k5_s50 | P1 | str | random | 10 | 2.4 | 0.41 | True | 96.68 | 94.28 | 3 |
| P2_s10 | P2 | num | group | 10 | -0.17 | 0.32 | False | 99.17 | 99.34 | 3 |
| P2_s10 | P2 | num | group_ctrl | 10 | 0.02 | 0.03 | False | 99.34 | 99.31 | 3 |
| P2_s10 | P2 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P2_s10 | P2 | num_id | group | 10 | -0.24 | 0.65 | False | 98.86 | 99.1 | 3 |
| P2_s10 | P2 | num_id | group_ctrl | 10 | -0.0 | 0.03 | False | 99.68 | 99.68 | 3 |
| P2_s10 | P2 | num_id | random | 10 | -0.02 | 0.01 | True | 99.67 | 99.69 | 3 |
| P2_s100 | P2 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P2_s100 | P2 | num_id | random | 10 | -0.14 | 0.02 | True | 99.55 | 99.69 | 3 |
| P2_s40 | P2 | num | group | 10 | -5.77 | 8.31 | False | 93.57 | 99.34 | 3 |
| P2_s40 | P2 | num | group_ctrl | 10 | -1.36 | 3.06 | False | 97.95 | 99.31 | 3 |
| P2_s40 | P2 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P2_s40 | P2 | num_id | group | 10 | -1.27 | 1.8 | False | 97.83 | 99.1 | 3 |
| P2_s40 | P2 | num_id | group_ctrl | 10 | -0.67 | 0.91 | False | 99.01 | 99.68 | 3 |
| P2_s40 | P2 | num_id | random | 10 | -0.08 | 0.02 | True | 99.61 | 99.69 | 3 |
| P3_blocks20 | P3 | num | position | 10 | 0.02 | 0.01 | True | 99.3 | 99.28 | 3 |
| P3_blocks20 | P3 | num | random | 10 | 0.0 | 0.01 | False | 99.34 | 99.34 | 3 |
| P3_shuffled | P3 | num | position | 10 | 0.12 | 0.0 | True | 99.4 | 99.28 | 3 |
| P3_shuffled | P3 | num | random | 10 | -0.0 | 0.06 | False | 99.34 | 99.34 | 3 |
| P3_sorted | P3 | num | random | 10 | -0.01 | 0.08 | False | 99.33 | 99.34 | 3 |
| P4_t10 | P4 | num | group | 10 | 0.01 | 0.03 | False | 99.35 | 99.34 | 3 |
| P4_t10 | P4 | num | group_ctrl | 10 | -0.01 | 0.06 | False | 99.31 | 99.31 | 3 |
| P4_t10 | P4 | num | random | 10 | -0.03 | 0.07 | False | 99.31 | 99.34 | 3 |
| P4_t30 | P4 | num | group | 10 | 0.02 | 0.06 | False | 99.36 | 99.34 | 3 |
| P4_t30 | P4 | num | group_ctrl | 10 | -0.0 | 0.06 | False | 99.31 | 99.31 | 3 |
| P4_t30 | P4 | num | random | 10 | -0.02 | 0.06 | False | 99.32 | 99.34 | 3 |
| P4_t60 | P4 | num | group | 10 | 0.03 | 0.09 | False | 99.36 | 99.34 | 3 |
| P4_t60 | P4 | num | group_ctrl | 10 | 0.04 | 0.03 | True | 99.35 | 99.31 | 3 |
| P4_t60 | P4 | num | random | 10 | 0.01 | 0.03 | False | 99.35 | 99.34 | 3 |
| P5_h1 | P5 | num | group | 10 | -49.02 | 14.78 | True | 49.51 | 98.53 | 3 |
| P5_h1 | P5 | num | group_ctrl | 10 | 0.36 | 0.12 | True | 99.39 | 99.03 | 3 |
| P5_h1 | P5 | num | group_role | 10 | -46.43 | 18.8 | True | 51.35 | 97.79 | 3 |
| P5_h1 | P5 | num | group_role_ctrl | 10 | 0.27 | 0.09 | True | 99.36 | 99.09 | 3 |
| P5_h1 | P5 | num | random | 10 | 0.28 | 0.09 | True | 99.38 | 99.1 | 3 |
| P5_h4 | P5 | num | group | 10 | 0.37 | 0.9 | False | 98.9 | 98.53 | 3 |
| P5_h4 | P5 | num | group_ctrl | 10 | 0.11 | 0.17 | False | 99.14 | 99.03 | 3 |
| P5_h4 | P5 | num | group_role | 10 | 1.21 | 1.42 | False | 99.0 | 97.79 | 3 |
| P5_h4 | P5 | num | group_role_ctrl | 10 | 0.08 | 0.12 | False | 99.17 | 99.09 | 3 |
| P5_h4 | P5 | num | random | 10 | 0.06 | 0.13 | False | 99.16 | 99.1 | 3 |
| P6_k1 | P6 | num | group | 10 | -15.1 | 8.56 | True | 84.24 | 99.34 | 3 |
| P6_k1 | P6 | num | group_ctrl | 10 | -13.74 | 8.4 | True | 85.57 | 99.31 | 3 |
| P6_k1 | P6 | num | loso | 10 | -53.93 | 4.12 | True | 45.23 | 99.16 | 3 |
| P6_k1 | P6 | num | random | 10 | -18.06 | 7.0 | True | 81.28 | 99.34 | 3 |
| P6_k1 vs control | P6 | num | group | 10 | 8.4 | 8.99 | False | 84.24 | 75.83 | 3 |
| P6_k1 vs control | P6 | num | group_ctrl | 10 | 5.06 | 10.76 | False | 85.57 | 80.51 | 3 |
| P6_k1 vs control | P6 | num | loso | 10 | -34.56 | 6.12 | True | 45.23 | 79.78 | 3 |
| P6_k1 vs control | P6 | num | random | 10 | 4.29 | 12.48 | False | 81.28 | 76.99 | 3 |
| P6_k2 | P6 | num | group | 10 | -4.17 | 4.85 | False | 95.16 | 99.34 | 3 |
| P6_k2 | P6 | num | group_ctrl | 10 | -4.4 | 5.24 | False | 94.92 | 99.31 | 3 |
| P6_k2 | P6 | num | loso | 10 | -0.79 | 1.94 | False | 98.37 | 99.16 | 3 |
| P6_k2 | P6 | num | random | 10 | -0.05 | 0.06 | False | 99.29 | 99.34 | 3 |
| P6_k2 vs control | P6 | num | group | 10 | -1.88 | 3.51 | False | 95.16 | 97.04 | 3 |
| P6_k2 vs control | P6 | num | group_ctrl | 10 | -2.25 | 3.34 | False | 94.92 | 97.16 | 3 |
| P6_k2 vs control | P6 | num | loso | 10 | -0.87 | 1.91 | False | 98.37 | 99.24 | 3 |
| P6_k2 vs control | P6 | num | random | 10 | -0.01 | 0.06 | False | 99.29 | 99.3 | 3 |
| P6c_k1 | P6c | num | group | 10 | -23.5 | 5.97 | True | 75.83 | 99.34 | 3 |
| P6c_k1 | P6c | num | group_ctrl | 10 | -18.8 | 5.22 | True | 80.51 | 99.31 | 3 |
| P6c_k1 | P6c | num | loso | 10 | -19.37 | 4.2 | True | 79.78 | 99.16 | 3 |
| P6c_k1 | P6c | num | random | 10 | -22.35 | 7.73 | True | 76.99 | 99.34 | 3 |
| P6c_k2 | P6c | num | group | 10 | -2.29 | 3.53 | False | 97.04 | 99.34 | 3 |
| P6c_k2 | P6c | num | group_ctrl | 10 | -2.15 | 3.3 | False | 97.16 | 99.31 | 3 |
| P6c_k2 | P6c | num | loso | 10 | 0.08 | 0.09 | False | 99.24 | 99.16 | 3 |
| P6c_k2 | P6c | num | random | 10 | -0.04 | 0.08 | False | 99.3 | 99.34 | 3 |
| P7_c1 | P7 | num | loso | 10 | -0.75 | 0.0 | True | 98.41 | 99.16 | 3 |
| P7_c1 | P7 | num | random | 10 | -0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P7_c3 | P7 | num | loso | 10 | -1.79 | 0.0 | True | 97.37 | 99.16 | 3 |
| P7_c3 | P7 | num | random | 10 | -0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P8_binary_only | P8 | num | group | 10 | 0.03 | 0.19 | False | 99.37 | 99.34 | 3 |
| P8_binary_only | P8 | num | group_ctrl | 10 | 0.03 | 0.03 | True | 99.34 | 99.31 | 3 |
| P8_binary_only | P8 | num | random | 10 | 0.0 | 0.0 | False | 99.34 | 99.34 | 3 |
| P8_binary_only | P8 | num_id | group | 10 | 0.34 | 0.46 | False | 99.44 | 99.1 | 3 |
| P8_binary_only | P8 | num_id | group_ctrl | 10 | -0.21 | 0.03 | True | 99.46 | 99.68 | 3 |
| P8_binary_only | P8 | num_id | random | 10 | -0.21 | 0.02 | True | 99.48 | 99.69 | 3 |

## Host-grouped split: change of the controlled gap

| file | view | gap_planted | gap_base | gap_change_mean | gap_change_ci95 | distinguishable | n_seeds |
|---|---|---|---|---|---|---|---|
| P1_k1_s10 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k1_s10 | str | 4.76 | 4.46 | 0.3 | 0.35 | False | 10 |
| P1_k1_s100 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k1_s100 | str | 4.11 | 4.46 | -0.35 | 1.39 | False | 10 |
| P1_k1_s50 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k1_s50 | str | 4.31 | 4.46 | -0.15 | 0.71 | False | 10 |
| P1_k3_s10 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k3_s10 | str | 3.85 | 4.46 | -0.62 | 1.82 | False | 10 |
| P1_k3_s100 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k3_s100 | str | 0.05 | 4.46 | -4.41 | 6.18 | False | 10 |
| P1_k3_s50 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k3_s50 | str | 3.73 | 4.46 | -0.73 | 1.27 | False | 10 |
| P1_k5_s10 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k5_s10 | str | 3.59 | 4.46 | -0.88 | 1.69 | False | 10 |
| P1_k5_s100 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k5_s100 | str | 0.12 | 4.46 | -4.34 | 6.26 | False | 10 |
| P1_k5_s50 | num | -0.02 | -0.02 | 0.0 | 0.0 | False | 10 |
| P1_k5_s50 | str | 3.08 | 4.46 | -1.38 | 1.46 | False | 10 |
| P2_s10 | num | 0.17 | -0.02 | 0.19 | 0.33 | False | 10 |
| P2_s10 | num_id | 0.82 | 0.58 | 0.24 | 0.67 | False | 10 |
| P2_s40 | num | 4.38 | -0.02 | 4.41 | 6.82 | False | 10 |
| P2_s40 | num_id | 1.18 | 0.58 | 0.61 | 0.94 | False | 10 |
| P4_t10 | num | -0.04 | -0.02 | -0.02 | 0.05 | False | 10 |
| P4_t30 | num | -0.04 | -0.02 | -0.02 | 0.08 | False | 10 |
| P4_t60 | num | -0.01 | -0.02 | 0.01 | 0.08 | False | 10 |
| P5_h1 | num | 49.88 | 0.5 | 49.38 | 14.76 | True | 10 |
| P5_h4 | num | 0.24 | 0.5 | -0.26 | 1.0 | False | 10 |
| P6_k1 | num | 1.33 | -0.02 | 1.35 | 11.27 | False | 10 |
| P6_k2 | num | -0.25 | -0.02 | -0.22 | 0.97 | False | 10 |
| P6c_k1 | num | 4.68 | -0.02 | 4.7 | 7.81 | False | 10 |
| P6c_k2 | num | 0.12 | -0.02 | 0.14 | 0.66 | False | 10 |
| P8_binary_only | num | -0.02 | -0.02 | -0.0 | 0.19 | False | 10 |
| P8_binary_only | num_id | 0.03 | 0.58 | -0.55 | 0.44 | True | 10 |

## Benign false alarms by device role (host-grouped test sides; % of that role's benign flows)

| file | split | role | seeds_on_test | fpr_pct | ci95 | seeds_role_fully_held_out | fpr_pct_when_fully_held_out |
|---|---|---|---|---|---|---|---|
| P0_base | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P0_base | group | broker | 5 | 6.46 | 6.49 | 5 | 6.46 |
| P0_base | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P0_base | group | gw | 9 | 0.02 | 0.0 | 0 | nan |
| P0_base | group | infra | 2 | 8.76 | 20.64 | 2 | 8.76 |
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
| P0s1_base | group | broker | 5 | 24.76 | 34.32 | 5 | 24.76 |
| P0s1_base | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P0s1_base | group | infra | 2 | 0.0 | 0.0 | 2 | 0.0 |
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
| P0s1_base | group_role | infra | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P0s1_base | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P0s1_base | group_role | weather | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k1_s10 | group | broker | 5 | 6.35 | 6.76 | 5 | 6.35 |
| P1_k1_s10 | group | cam | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k1_s10 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s10 | group | gw | 9 | 0.03 | 0.01 | 0 | nan |
| P1_k1_s10 | group | infra | 2 | 14.03 | 18.51 | 2 | 14.03 |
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
| P1_k1_s100 | group | infra | 2 | 13.69 | 0.27 | 2 | 13.69 |
| P1_k1_s100 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s100 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k1_s50 | group | broker | 5 | 6.19 | 6.95 | 5 | 6.19 |
| P1_k1_s50 | group | cam | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k1_s50 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k1_s50 | group | infra | 2 | 13.75 | 23.04 | 2 | 13.75 |
| P1_k1_s50 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k1_s50 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k3_s10 | group | broker | 5 | 5.87 | 7.78 | 5 | 5.87 |
| P1_k3_s10 | group | cam | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k3_s10 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s10 | group | gw | 9 | 0.02 | 0.0 | 0 | nan |
| P1_k3_s10 | group | infra | 2 | 11.56 | 0.3 | 2 | 11.56 |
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
| P1_k3_s50 | group | infra | 2 | 12.73 | 26.25 | 2 | 12.73 |
| P1_k3_s50 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k3_s50 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | attacker | 3 | 0.0 | 0.0 | 3 | 0.0 |
| P1_k5_s10 | group | broker | 5 | 7.3 | 7.15 | 5 | 7.3 |
| P1_k5_s10 | group | cam | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k5_s10 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s10 | group | gw | 9 | 0.02 | 0.01 | 0 | nan |
| P1_k5_s10 | group | infra | 2 | 12.56 | 5.96 | 2 | 12.56 |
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
| P1_k5_s50 | group | broker | 5 | 5.24 | 8.2 | 5 | 5.24 |
| P1_k5_s50 | group | cam | 10 | 0.01 | 0.01 | 0 | nan |
| P1_k5_s50 | group | dash | 7 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | gw | 9 | 0.02 | 0.0 | 0 | nan |
| P1_k5_s50 | group | infra | 2 | 11.91 | 25.93 | 2 | 11.91 |
| P1_k5_s50 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P1_k5_s50 | group | weather | 4 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | air | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | attacker | 4 | 0.0 | 0.0 | 4 | 0.0 |
| P2_s10 | group | broker | 6 | 0.93 | 1.7 | 6 | 0.93 |
| P2_s10 | group | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | dash | 8 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | gw | 9 | 0.01 | 0.0 | 0 | nan |
| P2_s10 | group | infra | 4 | 0.01 | 0.0 | 4 | 0.01 |
| P2_s10 | group | pump | 9 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P2_s10 | group | weather | 7 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | air | 10 | 0.4 | 0.84 | 0 | nan |
| P2_s40 | group | attacker | 4 | 1.03 | 2.97 | 4 | 1.03 |
| P2_s40 | group | broker | 6 | 3.7 | 7.66 | 6 | 3.7 |
| P2_s40 | group | cam | 10 | 0.45 | 0.95 | 0 | nan |
| P2_s40 | group | dash | 8 | 0.0 | 0.0 | 0 | nan |
| P2_s40 | group | gw | 9 | 0.41 | 0.81 | 0 | nan |
| P2_s40 | group | infra | 4 | 0.01 | 0.01 | 4 | 0.01 |
| P2_s40 | group | pump | 9 | 0.45 | 0.97 | 0 | nan |
| P2_s40 | group | soil | 10 | 0.45 | 0.94 | 0 | nan |
| P2_s40 | group | valve | 10 | 0.42 | 0.89 | 0 | nan |
| P2_s40 | group | weather | 7 | 0.63 | 1.41 | 0 | nan |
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
| P5_h4 | group_role | broker | 2 | 33.33 | 0.0 | 2 | 33.33 |
| P5_h4 | group_role | cam | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | dash | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | gw | 10 | 0.01 | 0.0 | 0 | nan |
| P5_h4 | group_role | infra | 3 | 0.01 | 0.03 | 3 | 0.01 |
| P5_h4 | group_role | pump | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | soil | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | valve | 10 | 0.0 | 0.0 | 0 | nan |
| P5_h4 | group_role | weather | 10 | 0.0 | 0.0 | 0 | nan |
| P6_k1 | group | air | 10 | 0.08 | 0.1 | 0 | nan |
| P6_k1 | group | attacker | 3 | 0.0 | 0.02 | 3 | 0.0 |
| P6_k1 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P6_k1 | group | cam | 10 | 0.09 | 0.16 | 0 | nan |
| P6_k1 | group | dash | 7 | 0.1 | 0.15 | 0 | nan |
| P6_k1 | group | gw | 9 | 0.12 | 0.12 | 0 | nan |
| P6_k1 | group | infra | 2 | 0.0 | 0.04 | 2 | 0.0 |
| P6_k1 | group | pump | 9 | 0.1 | 0.13 | 0 | nan |
| P6_k1 | group | soil | 10 | 0.24 | 0.23 | 0 | nan |
| P6_k1 | group | valve | 10 | 0.14 | 0.13 | 0 | nan |
| P6_k1 | group | weather | 4 | 0.31 | 0.47 | 0 | nan |
| P6_k2 | group | air | 10 | 0.05 | 0.07 | 0 | nan |
| P6_k2 | group | attacker | 3 | 0.38 | 1.47 | 3 | 0.38 |
| P6_k2 | group | broker | 5 | 4.76 | 13.22 | 5 | 4.76 |
| P6_k2 | group | cam | 10 | 0.05 | 0.1 | 0 | nan |
| P6_k2 | group | dash | 7 | 0.04 | 0.05 | 0 | nan |
| P6_k2 | group | gw | 9 | 0.04 | 0.04 | 0 | nan |
| P6_k2 | group | infra | 2 | 0.01 | 0.04 | 2 | 0.01 |
| P6_k2 | group | pump | 9 | 0.08 | 0.14 | 0 | nan |
| P6_k2 | group | soil | 10 | 0.06 | 0.09 | 0 | nan |
| P6_k2 | group | valve | 10 | 0.11 | 0.15 | 0 | nan |
| P6_k2 | group | weather | 4 | 0.02 | 0.08 | 0 | nan |
| P6c_k1 | group | air | 10 | 1.47 | 3.17 | 0 | nan |
| P6c_k1 | group | attacker | 3 | 0.11 | 0.2 | 3 | 0.11 |
| P6c_k1 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P6c_k1 | group | cam | 10 | 1.36 | 2.96 | 0 | nan |
| P6c_k1 | group | dash | 7 | 0.19 | 0.15 | 0 | nan |
| P6c_k1 | group | gw | 9 | 1.81 | 3.67 | 0 | nan |
| P6c_k1 | group | infra | 2 | 0.0 | 0.0 | 2 | 0.0 |
| P6c_k1 | group | pump | 9 | 1.64 | 3.63 | 0 | nan |
| P6c_k1 | group | soil | 10 | 1.44 | 3.1 | 0 | nan |
| P6c_k1 | group | valve | 10 | 1.49 | 3.21 | 0 | nan |
| P6c_k1 | group | weather | 4 | 3.37 | 10.58 | 0 | nan |
| P6c_k2 | group | air | 10 | 0.02 | 0.04 | 0 | nan |
| P6c_k2 | group | attacker | 3 | 0.06 | 0.25 | 3 | 0.06 |
| P6c_k2 | group | broker | 5 | 0.0 | 0.0 | 5 | 0.0 |
| P6c_k2 | group | cam | 10 | 0.02 | 0.05 | 0 | nan |
| P6c_k2 | group | dash | 7 | 0.03 | 0.08 | 0 | nan |
| P6c_k2 | group | gw | 9 | 0.12 | 0.25 | 0 | nan |
| P6c_k2 | group | infra | 2 | 0.01 | 0.08 | 2 | 0.01 |
| P6c_k2 | group | pump | 9 | 0.02 | 0.05 | 0 | nan |
| P6c_k2 | group | soil | 10 | 0.02 | 0.05 | 0 | nan |
| P6c_k2 | group | valve | 10 | 0.02 | 0.04 | 0 | nan |
| P6c_k2 | group | weather | 4 | 0.06 | 0.18 | 0 | nan |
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
| P0_base | P0 | num | group | mqtt_bruteforce | 99.96 | 0.02 | 10 | 1386 | 0 |
| P0_base | P0 | num | group | mqtt_exfil | 99.96 | 0.06 | 10 | 457 | 0 |
| P0_base | P0 | num | group | mqtt_flood | 99.23 | 0.57 | 10 | 540 | 0 |
| P0_base | P0 | num | group | scan | 100.0 | 0.0 | 10 | 753 | 0 |
| P0_base | P0 | num | group | slow_conn | 100.0 | 0.01 | 10 | 1852 | 0 |
| P0_base | P0 | num | group | slow_scan | 0.0 | 0.0 | 10 | 80 | 0 |
| P0_base | P0 | num | group | ssh_bruteforce | 100.0 | 0.0 | 10 | 284 | 0 |
| P0_base | P0 | num | group | synflood | 100.0 | 0.0 | 10 | 655 | 0 |
| P0_base | P0 | num | group | udpflood | 100.0 | 0.0 | 10 | 1004 | 0 |
| P0_base | P0 | num | group_ctrl | dns_tunnel | 99.64 | 0.61 | 10 | 35 | 0 |
| P0_base | P0 | num | group_ctrl | http_probe | 100.0 | 0.0 | 10 | 211 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_bruteforce | 99.94 | 0.03 | 10 | 1136 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_exfil | 100.0 | 0.0 | 10 | 327 | 0 |
| P0_base | P0 | num | group_ctrl | mqtt_flood | 99.36 | 0.2 | 10 | 465 | 0 |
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
| P0_base | P0 | num | group_role | slow_conn | 98.21 | 2.19 | 10 | 2011 | 0 |
| P0_base | P0 | num | group_role | slow_scan | 0.0 | 0.0 | 10 | 108 | 0 |
| P0_base | P0 | num | group_role | ssh_bruteforce | 100.0 | 0.0 | 10 | 271 | 0 |
| P0_base | P0 | num | group_role | synflood | 100.0 | 0.0 | 10 | 777 | 0 |
| P0_base | P0 | num | group_role | udpflood | 100.0 | 0.0 | 10 | 1066 | 0 |
| P0_base | P0 | num | group_role_ctrl | dns_tunnel | 99.57 | 0.54 | 10 | 36 | 0 |
| P0_base | P0 | num | group_role_ctrl | http_probe | 100.0 | 0.0 | 10 | 222 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_bruteforce | 99.95 | 0.04 | 10 | 1190 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_exfil | 99.98 | 0.04 | 10 | 341 | 0 |
| P0_base | P0 | num | group_role_ctrl | mqtt_flood | 99.31 | 0.21 | 10 | 493 | 0 |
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
| P0_base | P0 | num | loso | mqtt_flood | 99.46 | 0.01 | 10 | 1818 | 0 |
| P0_base | P0 | num | loso | scan | 100.0 | 0.0 | 10 | 2585 | 0 |
| P0_base | P0 | num | loso | slow_conn | 98.89 | 0.54 | 10 | 6392 | 0 |
| P0_base | P0 | num | loso | slow_scan | 0.0 | 0.0 | 10 | 273 | 0 |
| P0_base | P0 | num | loso | ssh_bruteforce | 100.0 | 0.0 | 10 | 810 | 0 |
| P0_base | P0 | num | loso | synflood | 100.0 | 0.0 | 10 | 2278 | 0 |
| P0_base | P0 | num | loso | udpflood | 100.0 | 0.0 | 10 | 3016 | 0 |
| P0_base | P0 | num | position | dns_tunnel | 100.0 | 0.0 | 10 | 50 | 0 |
| P0_base | P0 | num | position | http_probe | 100.0 | 0.0 | 10 | 287 | 0 |
| P0_base | P0 | num | position | mqtt_bruteforce | 100.0 | 0.0 | 10 | 1119 | 0 |
| P0_base | P0 | num | position | mqtt_exfil | 100.0 | 0.0 | 10 | 432 | 0 |
| P0_base | P0 | num | position | mqtt_flood | 98.78 | 0.04 | 10 | 676 | 0 |
| P0_base | P0 | num | position | scan | 100.0 | 0.0 | 10 | 875 | 0 |
| P0_base | P0 | num | position | slow_conn | 99.97 | 0.0 | 10 | 2248 | 0 |
| P0_base | P0 | num | position | slow_scan | 0.0 | 0.0 | 10 | 96 | 0 |
| P0_base | P0 | num | position | ssh_bruteforce | 100.0 | 0.0 | 10 | 261 | 0 |
| P0_base | P0 | num | position | synflood | 100.0 | 0.0 | 10 | 799 | 0 |
| P0_base | P0 | num | position | udpflood | 100.0 | 0.0 | 10 | 1010 | 0 |
| P0_base | P0 | num | random | dns_tunnel | 99.48 | 0.89 | 10 | 41 | 0 |
| P0_base | P0 | num | random | http_probe | 100.0 | 0.0 | 10 | 250 | 0 |
| P0_base | P0 | num | random | mqtt_bruteforce | 99.98 | 0.01 | 10 | 1345 | 0 |
| P0_base | P0 | num | random | mqtt_exfil | 99.99 | 0.02 | 10 | 386 | 0 |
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
| P5_h1 | P5 | P0s1_base | num | group | http_probe | -95.3 | 9.71 | True | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_bruteforce | -100.0 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_exfil | -100.0 | 0.0 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | mqtt_flood | -98.46 | 4.54 | True | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | scan | -16.67 | 211.77 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group | slow_conn | -64.38 | 16.9 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group | slow_scan | 0.0 | 0.0 | False | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group | ssh_bruteforce | -88.89 | 18.06 | True | 6 | 6 |
| P5_h1 | P5 | P0s1_base | num | group | synflood | -28.32 | 38.55 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group | udpflood | -6.67 | 18.51 | False | 5 | 1 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | 0.39 | 1.97 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | http_probe | 0.02 | 0.23 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | 0.11 | 0.15 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | 0.73 | 0.74 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_conn | -0.03 | 0.05 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role | dns_tunnel | -98.5 | 4.77 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | http_probe | -81.27 | 238.05 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | -99.96 | 0.57 | True | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_exfil | -100.0 | 0.0 | True | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | mqtt_flood | -96.79 | 3.8 | True | 6 | 6 |
| P5_h1 | P5 | P0s1_base | num | group_role | scan | -33.33 | 143.42 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | slow_conn | -65.67 | 378.69 | False | 2 | 2 |
| P5_h1 | P5 | P0s1_base | num | group_role | slow_scan | 0.0 | 0.0 | False | 3 | 3 |
| P5_h1 | P5 | P0s1_base | num | group_role | ssh_bruteforce | -100.0 | nan | False | 1 | 1 |
| P5_h1 | P5 | P0s1_base | num | group_role | synflood | -46.24 | 60.49 | False | 4 | 4 |
| P5_h1 | P5 | P0s1_base | num | group_role | udpflood | -9.52 | 15.04 | False | 7 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | 1.23 | 2.53 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | http_probe | 0.07 | 0.24 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | -0.04 | 0.13 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | 0.11 | 0.18 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.49 | 0.92 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | -0.02 | 0.05 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | dns_tunnel | 0.79 | 2.7 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | http_probe | -0.0 | 0.23 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_bruteforce | 0.07 | 0.09 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_exfil | 0.11 | 0.1 | True | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | mqtt_flood | 0.32 | 0.69 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_conn | -0.01 | 0.04 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h1 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | dns_tunnel | 0.48 | 4.3 | False | 3 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | http_probe | 0.03 | 0.27 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_bruteforce | -0.07 | 0.21 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_exfil | -0.18 | 0.57 | False | 5 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | mqtt_flood | 1.26 | 1.0 | True | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | scan | 0.0 | 0.0 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_conn | 6.17 | 11.43 | False | 7 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | slow_scan | 0.0 | 0.0 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | ssh_bruteforce | 0.0 | 0.0 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group | udpflood | 0.0 | 0.0 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | dns_tunnel | -0.26 | 2.58 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | http_probe | -0.01 | 0.24 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_bruteforce | 0.09 | 0.18 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_exfil | -0.17 | 0.21 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | mqtt_flood | 0.33 | 0.76 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_conn | 0.01 | 0.01 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | dns_tunnel | -1.23 | 2.32 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | http_probe | -0.09 | 0.17 | False | 4 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_bruteforce | 0.01 | 0.17 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_exfil | -0.29 | 0.3 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | mqtt_flood | 2.34 | 4.13 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | scan | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_conn | 7.24 | 11.44 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | slow_scan | 0.0 | 0.0 | False | 6 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | ssh_bruteforce | 0.0 | 0.0 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | synflood | 0.0 | 0.0 | False | 9 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role | udpflood | 0.0 | 0.0 | False | 8 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | dns_tunnel | 1.15 | 2.33 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | http_probe | 0.03 | 0.26 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_bruteforce | 0.05 | 0.1 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_exfil | -0.04 | 0.29 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | mqtt_flood | 0.43 | 0.96 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_conn | -0.01 | 0.04 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | group_role_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | dns_tunnel | 0.63 | 2.49 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | http_probe | 0.0 | 0.23 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_bruteforce | 0.07 | 0.12 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_exfil | 0.01 | 0.11 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | mqtt_flood | 0.33 | 0.63 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_conn | 0.01 | 0.02 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P5_h4 | P5 | P0s1_base | num | random | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | dns_tunnel | 7.48 | 13.43 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | http_probe | 13.1 | 11.82 | True | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_bruteforce | 16.38 | 14.94 | True | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_exfil | 4.97 | 10.94 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | mqtt_flood | 8.82 | 13.02 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | scan | 14.29 | 16.48 | False | 7 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_conn | 5.31 | 10.53 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | slow_scan | -1.71 | 1.81 | False | 9 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | ssh_bruteforce | 10.0 | 11.52 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | synflood | 0.99 | 15.08 | False | 8 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group | udpflood | 13.33 | 16.67 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | dns_tunnel | 8.09 | 10.51 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | http_probe | 10.44 | 18.66 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_bruteforce | 3.33 | 17.39 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_exfil | -4.6 | 16.8 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | mqtt_flood | -1.36 | 17.48 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_conn | 8.26 | 12.98 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | slow_scan | -3.33 | 7.54 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | ssh_bruteforce | 10.0 | 11.52 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | synflood | -1.85 | 6.32 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | group_ctrl | udpflood | -0.02 | 11.24 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | loso | dns_tunnel | -66.67 | 5.21 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | http_probe | -47.31 | 5.04 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_bruteforce | -86.12 | 6.95 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_exfil | -73.74 | 5.29 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | mqtt_flood | -72.81 | 5.8 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | scan | 9.79 | 5.74 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_conn | -71.47 | 7.27 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | slow_scan | -1.23 | 2.55 | False | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | ssh_bruteforce | -72.18 | 4.15 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | synflood | -26.42 | 4.64 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | loso | udpflood | -32.96 | 15.86 | True | 10 | 10 |
| P6_k1 | P6 | P6c_k1 | num | random | dns_tunnel | -0.93 | 10.57 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | http_probe | -0.89 | 16.02 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_bruteforce | 6.36 | 14.64 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_exfil | -1.09 | 12.24 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | mqtt_flood | -2.76 | 12.43 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | scan | -3.33 | 13.54 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_conn | 3.88 | 10.65 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | slow_scan | -0.29 | 0.45 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | ssh_bruteforce | 0.0 | 15.9 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | synflood | -6.77 | 13.65 | False | 10 | 0 |
| P6_k1 | P6 | P6c_k1 | num | random | udpflood | -0.02 | 15.9 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | dns_tunnel | -4.0 | 8.47 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | http_probe | -0.11 | 10.96 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_bruteforce | -3.3 | 7.55 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_exfil | -2.23 | 5.16 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | mqtt_flood | -3.45 | 8.3 | False | 9 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_conn | -2.83 | 7.7 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | ssh_bruteforce | -3.33 | 7.54 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | dns_tunnel | -3.25 | 7.59 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | http_probe | -0.34 | 0.56 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_bruteforce | -3.34 | 7.54 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_exfil | 2.03 | 11.65 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | mqtt_flood | 1.86 | 12.1 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_conn | -3.2 | 7.37 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | ssh_bruteforce | 0.0 | 11.24 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | group_ctrl | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | dns_tunnel | -2.17 | 4.1 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | http_probe | -1.68 | 3.7 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_bruteforce | -0.0 | 0.02 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_exfil | 0.0 | 0.03 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | mqtt_flood | -0.1 | 0.17 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_conn | -1.5 | 3.87 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | slow_scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | ssh_bruteforce | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | synflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | loso | udpflood | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | dns_tunnel | 0.04 | 0.9 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | http_probe | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_bruteforce | 0.02 | 0.06 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_exfil | 0.01 | 0.03 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | mqtt_flood | -0.22 | 0.38 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | scan | 0.0 | 0.0 | False | 10 | 0 |
| P6_k2 | P6 | P6c_k2 | num | random | slow_conn | -0.01 | 0.06 | False | 10 | 0 |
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
