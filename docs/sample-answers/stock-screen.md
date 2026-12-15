# Sample answer: stock-screen

Command: `python skills/stock-screen/scripts/screen.py data/sample --top 5`
Folder: `data/sample` (invented sample data, not market data). `as_of`: 2026-11-13.

Files read (`universe`): 6. Passed the liquidity filter (`passed`): 5.

| Rank | symbol | close | mom126 | mom21 | dist_high252 | vol20 |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | ALFA | 54.11 | 0.1285 | -0.0624 | -0.1628 | 0.2555 |
| 2 | INDEX | 102.1 | 0.0679 | -0.0105 | -0.2177 | 0.1527 |
| 3 | BRAVO | 62.03 | 0.0212 | -0.0505 | -0.1204 | 0.1964 |
| 4 | CHARLIE | 35.82 | -0.1231 | -0.114 | -0.4017 | 0.5346 |
| 5 | DELTA | 183.65 | -0.1794 | 0.1009 | -0.2306 | 0.2458 |

The ranking uses `mom126`, the return over the last 126 trading days, highest first. `dist_high252` of 0 would mean at the one-year high.

Skipped:

- ECHO: average daily traded value is below the minimum.

This is a ranking of the sample files, not a recommendation. It is analysis for learning, not financial advice. No orders are placed.
