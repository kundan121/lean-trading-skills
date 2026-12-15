# Sample answer: market-regime

Command: `python skills/market-regime/scripts/regime.py data/sample/INDEX.csv`
File: `data/sample/INDEX.csv` (invented sample data, not market data). `as_of`: 2026-11-13.

**Regime: risk-off.**

Reason from the script: the index is 15% or more below its one-year high.

Supporting numbers (fractions as printed, percentages beside them):

- `close`: 102.1
- `sma50`: 102.4654
- `sma200`: 101.6348
- `vol20`: 0.1527 (15.27% a year)
- `drawdown252`: -0.2177 (-21.77% from the one-year high)
- `trend`: mixed

The close sits between the 50-day and 200-day averages, so the trend is mixed. The label comes from the drawdown rule alone. Volatility is below the 35% limit.

This is analysis for learning, not financial advice. No orders are placed.
