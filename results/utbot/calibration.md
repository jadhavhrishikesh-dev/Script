# UT Bot calibration for Polymarket BTC 5-min (walk-forward)

Train: 2026-10-12 17:25:00+00:00 -> 2026-11-27 17:20:00+00:00  |  Test (unseen): 2026-11-27 17:25:00+00:00 -> 2026-12-11 17:20:00+00:00

Resolved windows train/test: 13223/4032; with entry price: 0/2013

Ranked by: train_z

Grid: 480 configs, 472 with >= 400 train bets

## Top train configs

| tf   |   key |   atr | ha    | mode         |   train_bets |   train_win |   train_z |   train_ev_real |   train_ev_t |   train_priced |
|:-----|------:|------:|:------|:-------------|-------------:|------------:|----------:|----------------:|-------------:|---------------:|
| 1m   |   0.5 |    14 | False | follow state |        13219 |       55.22 |     11.99 |             nan |          nan |              0 |
| 1m   |   0.5 |    20 | False | follow state |        13218 |       55.06 |     11.64 |             nan |          nan |              0 |
| 1m   |   0.5 |    10 | False | follow state |        13220 |       54.98 |     11.46 |             nan |          nan |              0 |
| 1m   |   0.5 |     5 | False | follow state |        13221 |       54.97 |     11.44 |             nan |          nan |              0 |
| 1m   |   0.5 |    14 | False | follow fresh |        10886 |       55.34 |     11.14 |             nan |          nan |              0 |
| 1m   |   0.5 |    20 | False | follow fresh |        10856 |       55.2  |     10.85 |             nan |          nan |              0 |
| 1m   |   0.5 |    10 | False | follow fresh |        10915 |       55.16 |     10.79 |             nan |          nan |              0 |
| 1m   |   0.5 |     5 | False | follow fresh |        10961 |       55.07 |     10.61 |             nan |          nan |              0 |
| 1m   |   1   |     5 | False | follow fresh |         8589 |       53.93 |      7.28 |             nan |          nan |              0 |
| 1m   |   1   |    14 | False | follow fresh |         8532 |       53.93 |      7.25 |             nan |          nan |              0 |
| 1m   |   1   |    20 | False | follow fresh |         8509 |       53.92 |      7.23 |             nan |          nan |              0 |
| 1m   |   1   |     5 | False | follow state |        13221 |       53.02 |      6.95 |             nan |          nan |              0 |
| 1m   |   1   |    10 | False | follow fresh |         8540 |       53.72 |      6.88 |             nan |          nan |              0 |
| 1m   |   1   |    20 | False | follow state |        13218 |       52.99 |      6.87 |             nan |          nan |              0 |
| 1m   |   1   |    14 | False | follow state |        13219 |       52.93 |      6.74 |             nan |          nan |              0 |
| 1m   |   1   |    10 | False | follow state |        13220 |       52.9  |      6.66 |             nan |          nan |              0 |
| 5m   |   0.5 |    10 | False | follow fresh |         3555 |       54.23 |      5.05 |             nan |          nan |              0 |
| 1m   |   1.5 |     5 | False | follow fresh |         6553 |       52.98 |      4.83 |             nan |          nan |              0 |
| 1m   |   0.5 |    10 | True  | follow fresh |         9120 |       52.5  |      4.77 |             nan |          nan |              0 |
| 5m   |   1   |    14 | False | follow fresh |         1919 |       55.39 |      4.73 |             nan |          nan |              0 |

## Out-of-sample test (real entry prices, no fees)

| tf   |   key |   atr | ha    | mode         |   train_win |   train_z | filter     |   test_bets |   test_win |   avg_entry |   ev_per_share |   t_stat |   total_pnl_1share |
|:-----|------:|------:|:------|:-------------|------------:|----------:|:-----------|------------:|-----------:|------------:|---------------:|---------:|-------------------:|
| 1m   |   0.5 |    14 | False | follow state |       55.22 |     11.99 | none       |        2013 |      53.55 |       0.544 |        -0.0086 |    -0.8  |             -17.27 |
| 1m   |   0.5 |    14 | False | follow state |       55.22 |     11.99 | edge>=0.00 |        1031 |      43.36 |       0.45  |        -0.0166 |    -1.09 |             -17.13 |
| 1m   |   0.5 |    14 | False | follow state |       55.22 |     11.99 | edge>=0.02 |         914 |      42.45 |       0.439 |        -0.0141 |    -0.88 |             -12.93 |
| 1m   |   0.5 |    14 | False | follow state |       55.22 |     11.99 | edge>=0.05 |         712 |      39.75 |       0.417 |        -0.0196 |    -1.08 |             -13.95 |
| 1m   |   0.5 |    20 | False | follow state |       55.06 |     11.64 | none       |        2013 |      53.4  |       0.543 |        -0.0091 |    -0.85 |             -18.3  |
| 1m   |   0.5 |    20 | False | follow state |       55.06 |     11.64 | edge>=0.00 |        1033 |      43.08 |       0.449 |        -0.0185 |    -1.22 |             -19.08 |
| 1m   |   0.5 |    20 | False | follow state |       55.06 |     11.64 | edge>=0.02 |         918 |      42.27 |       0.438 |        -0.0152 |    -0.95 |             -13.96 |
| 1m   |   0.5 |    20 | False | follow state |       55.06 |     11.64 | edge>=0.05 |         717 |      39.61 |       0.416 |        -0.0202 |    -1.12 |             -14.46 |
| 1m   |   0.5 |    10 | False | follow state |       54.98 |     11.46 | none       |        2013 |      53.6  |       0.544 |        -0.0078 |    -0.73 |             -15.74 |
| 1m   |   0.5 |    10 | False | follow state |       54.98 |     11.46 | edge>=0.00 |        1032 |      43.41 |       0.45  |        -0.0157 |    -1.03 |             -16.17 |
| 1m   |   0.5 |    10 | False | follow state |       54.98 |     11.46 | edge>=0.02 |         911 |      42.48 |       0.438 |        -0.0131 |    -0.81 |             -11.95 |
| 1m   |   0.5 |    10 | False | follow state |       54.98 |     11.46 | edge>=0.05 |         708 |      39.55 |       0.416 |        -0.0207 |    -1.14 |             -14.68 |
| 1m   |   0.5 |     5 | False | follow state |       54.97 |     11.44 | none       |        2013 |      53.85 |       0.544 |        -0.0053 |    -0.5  |             -10.7  |
| 1m   |   0.5 |     5 | False | follow state |       54.97 |     11.44 | edge>=0.00 |        1033 |      43.66 |       0.45  |        -0.0132 |    -0.87 |             -13.65 |
| 1m   |   0.5 |     5 | False | follow state |       54.97 |     11.44 | edge>=0.02 |         911 |      42.7  |       0.438 |        -0.0108 |    -0.67 |              -9.87 |
| 1m   |   0.5 |     5 | False | follow state |       54.97 |     11.44 | edge>=0.05 |         711 |      39.94 |       0.417 |        -0.0171 |    -0.94 |             -12.16 |
| 1m   |   0.5 |    14 | False | follow fresh |       55.34 |     11.14 | none       |        1639 |      54.48 |       0.551 |        -0.0059 |    -0.5  |              -9.71 |
| 1m   |   0.5 |    14 | False | follow fresh |       55.34 |     11.14 | edge>=0.00 |         796 |      43.59 |       0.452 |        -0.0161 |    -0.94 |             -12.85 |
| 1m   |   0.5 |    14 | False | follow fresh |       55.34 |     11.14 | edge>=0.02 |         703 |      42.53 |       0.44  |        -0.015  |    -0.82 |             -10.57 |
| 1m   |   0.5 |    14 | False | follow fresh |       55.34 |     11.14 | edge>=0.05 |         546 |      39.56 |       0.419 |        -0.0232 |    -1.13 |             -12.69 |
| 1m   |   0.5 |    20 | False | follow fresh |       55.2  |     10.85 | none       |        1631 |      54.32 |       0.55  |        -0.0071 |    -0.6  |             -11.58 |
| 1m   |   0.5 |    20 | False | follow fresh |       55.2  |     10.85 | edge>=0.00 |         790 |      43.04 |       0.451 |        -0.0211 |    -1.22 |             -16.64 |
| 1m   |   0.5 |    20 | False | follow fresh |       55.2  |     10.85 | edge>=0.02 |         700 |      42.14 |       0.44  |        -0.0186 |    -1.01 |             -12.98 |
| 1m   |   0.5 |    20 | False | follow fresh |       55.2  |     10.85 | edge>=0.05 |         542 |      39.3  |       0.418 |        -0.025  |    -1.22 |             -13.56 |
| 1m   |   0.5 |    10 | False | follow fresh |       55.16 |     10.79 | none       |        1635 |      54.37 |       0.551 |        -0.0068 |    -0.57 |             -11.12 |
| 1m   |   0.5 |    10 | False | follow fresh |       55.16 |     10.79 | edge>=0.00 |         801 |      43.82 |       0.452 |        -0.0143 |    -0.83 |             -11.42 |
| 1m   |   0.5 |    10 | False | follow fresh |       55.16 |     10.79 | edge>=0.02 |         710 |      42.82 |       0.441 |        -0.013  |    -0.71 |              -9.22 |
| 1m   |   0.5 |    10 | False | follow fresh |       55.16 |     10.79 | edge>=0.05 |         550 |      39.82 |       0.42  |        -0.0214 |    -1.05 |             -11.75 |
| 1m   |   0.5 |     5 | False | follow fresh |       55.07 |     10.61 | none       |        1638 |      54.52 |       0.55  |        -0.0046 |    -0.39 |              -7.58 |
| 1m   |   0.5 |     5 | False | follow fresh |       55.07 |     10.61 | edge>=0.00 |         808 |      44.06 |       0.452 |        -0.0116 |    -0.68 |              -9.35 |
| 1m   |   0.5 |     5 | False | follow fresh |       55.07 |     10.61 | edge>=0.02 |         713 |      42.78 |       0.44  |        -0.0126 |    -0.69 |              -8.98 |
| 1m   |   0.5 |     5 | False | follow fresh |       55.07 |     10.61 | edge>=0.05 |         554 |      39.89 |       0.419 |        -0.02   |    -0.98 |             -11.07 |
| 1m   |   1   |     5 | False | follow fresh |       53.93 |      7.28 | none       |        1134 |      54.06 |       0.533 |         0.0077 |     0.54 |               8.71 |
| 1m   |   1   |     5 | False | follow fresh |       53.93 |      7.28 | edge>=0.00 |         584 |      41.95 |       0.431 |        -0.0115 |    -0.57 |              -6.73 |
| 1m   |   1   |     5 | False | follow fresh |       53.93 |      7.28 | edge>=0.02 |         516 |      38.76 |       0.418 |        -0.0306 |    -1.43 |             -15.77 |
| 1m   |   1   |     5 | False | follow fresh |       53.93 |      7.28 | edge>=0.05 |         415 |      38.07 |       0.397 |        -0.0164 |    -0.69 |              -6.81 |
| 1m   |   1   |    14 | False | follow fresh |       53.93 |      7.25 | none       |        1119 |      55.32 |       0.533 |         0.0199 |     1.4  |              22.23 |
| 1m   |   1   |    14 | False | follow fresh |       53.93 |      7.25 | edge>=0.00 |         578 |      43.43 |       0.433 |         0.0011 |     0.05 |               0.61 |
| 1m   |   1   |    14 | False | follow fresh |       53.93 |      7.25 | edge>=0.02 |         513 |      40.74 |       0.421 |        -0.0137 |    -0.64 |              -7.01 |
| 1m   |   1   |    14 | False | follow fresh |       53.93 |      7.25 | edge>=0.05 |         412 |      40.29 |       0.401 |         0.0023 |     0.1  |               0.96 |
