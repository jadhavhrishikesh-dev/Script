# UT Bot vs Polymarket BTC 5-min

Period: 2026-10-12 17:10:00+00:00 -> 2026-12-11 17:05:00+00:00 (60d)

Windows: 17280, base Up rate 48.77%

Real Polymarket windows resolved: 2016 of 2016; Binance-proxy agreement with real resolution: 87.40%
Windows with Up-token start price: 0; median Up price nan

| strategy                     | tf   | key   | ha    | truth                    |   bets |   win_rate |   ci95 |   z_vs_50 |   ev_at_0_50 |   ev_at_0_52 |
|:-----------------------------|:-----|:------|:------|:-------------------------|-------:|-----------:|-------:|----------:|-------------:|-------------:|
| UT fresh Buy/Sell            | 5m   | 1     | False | Binance proxy, all days  |   2482 |      47.18 |   1.96 |     -2.81 |      -0.0282 |      -0.0482 |
| UT fresh Buy/Sell            | 5m   | 1     | False | REAL Polymarket, last 7d |    239 |      52.72 |   6.33 |      0.84 |       0.0272 |       0.0072 |
| UT trend state               | 5m   | 1     | False | Binance proxy, all days  |  17268 |      48.07 |   0.75 |     -5.07 |      -0.0193 |      -0.0393 |
| UT trend state               | 5m   | 1     | False | REAL Polymarket, last 7d |   2016 |      49.75 |   2.18 |     -0.22 |      -0.0025 |      -0.0225 |
| UT fresh, faded              | 5m   | 1     | False | Binance proxy, all days  |   2482 |      52.82 |   1.96 |      2.81 |       0.0282 |       0.0082 |
| UT fresh, faded              | 5m   | 1     | False | REAL Polymarket, last 7d |    239 |      47.28 |   6.33 |     -0.84 |      -0.0272 |      -0.0472 |
| UT fresh Buy/Sell            | 5m   | 1     | True  | Binance proxy, all days  |   1722 |      47.27 |   2.36 |     -2.27 |      -0.0273 |      -0.0473 |
| UT fresh Buy/Sell            | 5m   | 1     | True  | REAL Polymarket, last 7d |    175 |      45.71 |   7.38 |     -1.13 |      -0.0429 |      -0.0629 |
| UT trend state               | 5m   | 1     | True  | Binance proxy, all days  |  17268 |      48.31 |   0.75 |     -4.43 |      -0.0169 |      -0.0369 |
| UT trend state               | 5m   | 1     | True  | REAL Polymarket, last 7d |   2016 |      48.26 |   2.18 |     -1.56 |      -0.0174 |      -0.0374 |
| UT fresh, faded              | 5m   | 1     | True  | Binance proxy, all days  |   1722 |      52.73 |   2.36 |      2.27 |       0.0273 |       0.0073 |
| UT fresh, faded              | 5m   | 1     | True  | REAL Polymarket, last 7d |    175 |      54.29 |   7.38 |      1.13 |       0.0429 |       0.0229 |
| UT fresh Buy/Sell            | 5m   | 2     | False | Binance proxy, all days  |   1030 |      45.34 |   3.04 |     -2.99 |      -0.0466 |      -0.0666 |
| UT fresh Buy/Sell            | 5m   | 2     | False | REAL Polymarket, last 7d |     91 |      53.85 |  10.24 |      0.73 |       0.0385 |       0.0185 |
| UT trend state               | 5m   | 2     | False | Binance proxy, all days  |  17268 |      48.64 |   0.75 |     -3.58 |      -0.0136 |      -0.0336 |
| UT trend state               | 5m   | 2     | False | REAL Polymarket, last 7d |   2016 |      49.26 |   2.18 |     -0.67 |      -0.0074 |      -0.0274 |
| UT fresh, faded              | 5m   | 2     | False | Binance proxy, all days  |   1030 |      54.66 |   3.04 |      2.99 |       0.0466 |       0.0266 |
| UT fresh, faded              | 5m   | 2     | False | REAL Polymarket, last 7d |     91 |      46.15 |  10.24 |     -0.73 |      -0.0385 |      -0.0585 |
| UT fresh Buy/Sell            | 5m   | 2     | True  | Binance proxy, all days  |    756 |      45.11 |   3.55 |     -2.69 |      -0.0489 |      -0.0689 |
| UT fresh Buy/Sell            | 5m   | 2     | True  | REAL Polymarket, last 7d |     69 |      49.28 |  11.8  |     -0.12 |      -0.0072 |      -0.0272 |
| UT trend state               | 5m   | 2     | True  | Binance proxy, all days  |  17268 |      49.34 |   0.75 |     -1.74 |      -0.0066 |      -0.0266 |
| UT trend state               | 5m   | 2     | True  | REAL Polymarket, last 7d |   2016 |      48.91 |   2.18 |     -0.98 |      -0.0109 |      -0.0309 |
| UT fresh, faded              | 5m   | 2     | True  | Binance proxy, all days  |    756 |      54.89 |   3.55 |      2.69 |       0.0489 |       0.0289 |
| UT fresh, faded              | 5m   | 2     | True  | REAL Polymarket, last 7d |     69 |      50.72 |  11.8  |      0.12 |       0.0072 |      -0.0128 |
| UT fresh Buy/Sell            | 5m   | 3     | False | Binance proxy, all days  |    528 |      48.48 |   4.26 |     -0.7  |      -0.0152 |      -0.0352 |
| UT fresh Buy/Sell            | 5m   | 3     | False | REAL Polymarket, last 7d |     49 |      48.98 |  14    |     -0.14 |      -0.0102 |      -0.0302 |
| UT trend state               | 5m   | 3     | False | Binance proxy, all days  |  17268 |      49.13 |   0.75 |     -2.3  |      -0.0087 |      -0.0287 |
| UT trend state               | 5m   | 3     | False | REAL Polymarket, last 7d |   2016 |      48.36 |   2.18 |     -1.47 |      -0.0164 |      -0.0364 |
| UT fresh, faded              | 5m   | 3     | False | Binance proxy, all days  |    528 |      51.52 |   4.26 |      0.7  |       0.0152 |      -0.0048 |
| UT fresh, faded              | 5m   | 3     | False | REAL Polymarket, last 7d |     49 |      51.02 |  14    |      0.14 |       0.0102 |      -0.0098 |
| UT fresh Buy/Sell            | 5m   | 3     | True  | Binance proxy, all days  |    448 |      45.09 |   4.61 |     -2.08 |      -0.0491 |      -0.0691 |
| UT fresh Buy/Sell            | 5m   | 3     | True  | REAL Polymarket, last 7d |     47 |      38.3  |  13.9  |     -1.6  |      -0.117  |      -0.137  |
| UT trend state               | 5m   | 3     | True  | Binance proxy, all days  |  17268 |      49.18 |   0.75 |     -2.16 |      -0.0082 |      -0.0282 |
| UT trend state               | 5m   | 3     | True  | REAL Polymarket, last 7d |   2016 |      48.71 |   2.18 |     -1.16 |      -0.0129 |      -0.0329 |
| UT fresh, faded              | 5m   | 3     | True  | Binance proxy, all days  |    448 |      54.91 |   4.61 |      2.08 |       0.0491 |       0.0291 |
| UT fresh, faded              | 5m   | 3     | True  | REAL Polymarket, last 7d |     47 |      61.7  |  13.9  |      1.6  |       0.117  |       0.097  |
| UT fresh Buy/Sell            | 1m   | 1     | False | Binance proxy, all days  |  10944 |      48.86 |   0.94 |     -2.39 |      -0.0114 |      -0.0314 |
| UT fresh Buy/Sell            | 1m   | 1     | False | REAL Polymarket, last 7d |   1130 |      55.31 |   2.9  |      3.57 |       0.0531 |       0.0331 |
| UT trend state               | 1m   | 1     | False | Binance proxy, all days  |  17277 |      48.42 |   0.75 |     -4.15 |      -0.0158 |      -0.0358 |
| UT trend state               | 1m   | 1     | False | REAL Polymarket, last 7d |   2016 |      52.63 |   2.18 |      2.36 |       0.0263 |       0.0063 |
| UT fresh, faded              | 1m   | 1     | False | Binance proxy, all days  |  10944 |      51.14 |   0.94 |      2.39 |       0.0114 |      -0.0086 |
| UT fresh, faded              | 1m   | 1     | False | REAL Polymarket, last 7d |   1130 |      44.69 |   2.9  |     -3.57 |      -0.0531 |      -0.0731 |
| UT fresh Buy/Sell            | 1m   | 1     | True  | Binance proxy, all days  |   8853 |      48.91 |   1.04 |     -2.05 |      -0.0109 |      -0.0309 |
| UT fresh Buy/Sell            | 1m   | 1     | True  | REAL Polymarket, last 7d |    931 |      50.05 |   3.21 |      0.03 |       0.0005 |      -0.0195 |
| UT trend state               | 1m   | 1     | True  | Binance proxy, all days  |  17277 |      48.16 |   0.75 |     -4.85 |      -0.0184 |      -0.0384 |
| UT trend state               | 1m   | 1     | True  | REAL Polymarket, last 7d |   2016 |      48.51 |   2.18 |     -1.34 |      -0.0149 |      -0.0349 |
| UT fresh, faded              | 1m   | 1     | True  | Binance proxy, all days  |   8853 |      51.09 |   1.04 |      2.05 |       0.0109 |      -0.0091 |
| UT fresh, faded              | 1m   | 1     | True  | REAL Polymarket, last 7d |    931 |      49.95 |   3.21 |     -0.03 |      -0.0005 |      -0.0205 |
| UT fresh Buy/Sell            | 1m   | 2     | False | Binance proxy, all days  |   6330 |      48.78 |   1.23 |     -1.94 |      -0.0122 |      -0.0322 |
| UT fresh Buy/Sell            | 1m   | 2     | False | REAL Polymarket, last 7d |    595 |      52.27 |   4.01 |      1.11 |       0.0227 |       0.0027 |
| UT trend state               | 1m   | 2     | False | Binance proxy, all days  |  17277 |      48.13 |   0.75 |     -4.91 |      -0.0187 |      -0.0387 |
| UT trend state               | 1m   | 2     | False | REAL Polymarket, last 7d |   2016 |      48.46 |   2.18 |     -1.38 |      -0.0154 |      -0.0354 |
| UT fresh, faded              | 1m   | 2     | False | Binance proxy, all days  |   6330 |      51.22 |   1.23 |      1.94 |       0.0122 |      -0.0078 |
| UT fresh, faded              | 1m   | 2     | False | REAL Polymarket, last 7d |    595 |      47.73 |   4.01 |     -1.11 |      -0.0227 |      -0.0427 |
| UT fresh Buy/Sell            | 1m   | 2     | True  | Binance proxy, all days  |   5040 |      49.42 |   1.38 |     -0.82 |      -0.0058 |      -0.0258 |
| UT fresh Buy/Sell            | 1m   | 2     | True  | REAL Polymarket, last 7d |    478 |      49.79 |   4.48 |     -0.09 |      -0.0021 |      -0.0221 |
| UT trend state               | 1m   | 2     | True  | Binance proxy, all days  |  17277 |      48.47 |   0.75 |     -4.01 |      -0.0153 |      -0.0353 |
| UT trend state               | 1m   | 2     | True  | REAL Polymarket, last 7d |   2016 |      47.87 |   2.18 |     -1.92 |      -0.0213 |      -0.0413 |
| UT fresh, faded              | 1m   | 2     | True  | Binance proxy, all days  |   5040 |      50.58 |   1.38 |      0.82 |       0.0058 |      -0.0142 |
| UT fresh, faded              | 1m   | 2     | True  | REAL Polymarket, last 7d |    478 |      50.21 |   4.48 |      0.09 |       0.0021 |      -0.0179 |
| UT fresh Buy/Sell            | 1m   | 3     | False | Binance proxy, all days  |   3816 |      48.93 |   1.59 |     -1.33 |      -0.0107 |      -0.0307 |
| UT fresh Buy/Sell            | 1m   | 3     | False | REAL Polymarket, last 7d |    327 |      45.57 |   5.4  |     -1.6  |      -0.0443 |      -0.0643 |
| UT trend state               | 1m   | 3     | False | Binance proxy, all days  |  17277 |      48.64 |   0.75 |     -3.57 |      -0.0136 |      -0.0336 |
| UT trend state               | 1m   | 3     | False | REAL Polymarket, last 7d |   2016 |      47.87 |   2.18 |     -1.92 |      -0.0213 |      -0.0413 |
| UT fresh, faded              | 1m   | 3     | False | Binance proxy, all days  |   3816 |      51.07 |   1.59 |      1.33 |       0.0107 |      -0.0093 |
| UT fresh, faded              | 1m   | 3     | False | REAL Polymarket, last 7d |    327 |      54.43 |   5.4  |      1.6  |       0.0443 |       0.0243 |
| UT fresh Buy/Sell            | 1m   | 3     | True  | Binance proxy, all days  |   3093 |      48.43 |   1.76 |     -1.74 |      -0.0157 |      -0.0357 |
| UT fresh Buy/Sell            | 1m   | 3     | True  | REAL Polymarket, last 7d |    256 |      45.31 |   6.1  |     -1.5  |      -0.0469 |      -0.0669 |
| UT trend state               | 1m   | 3     | True  | Binance proxy, all days  |  17277 |      48.63 |   0.75 |     -3.61 |      -0.0137 |      -0.0337 |
| UT trend state               | 1m   | 3     | True  | REAL Polymarket, last 7d |   2016 |      48.31 |   2.18 |     -1.51 |      -0.0169 |      -0.0369 |
| UT fresh, faded              | 1m   | 3     | True  | Binance proxy, all days  |   3093 |      51.57 |   1.76 |      1.74 |       0.0157 |      -0.0043 |
| UT fresh, faded              | 1m   | 3     | True  | REAL Polymarket, last 7d |    256 |      54.69 |   6.1  |      1.5  |       0.0469 |       0.0269 |
| Baseline: repeat last window | 5m   | -     | -     | Binance proxy, all days  |  17279 |      48.5  |   0.75 |     -3.93 |      -0.015  |      -0.035  |
| Baseline: repeat last window | 5m   | -     | -     | REAL Polymarket, last 7d |   2016 |      51.19 |   2.18 |      1.07 |       0.0119 |      -0.0081 |
| Baseline: always Up          | 5m   | -     | -     | Binance proxy, all days  |  17280 |      48.77 |   0.75 |     -3.23 |      -0.0123 |      -0.0323 |
| Baseline: always Up          | 5m   | -     | -     | REAL Polymarket, last 7d |   2016 |      48.86 |   2.18 |     -1.02 |      -0.0114 |      -0.0314 |