# Sample answer: chart-read

Command: `python skills/chart-read/scripts/chart.py data/sample/ALFA.csv --svg chart.svg`
File: `data/sample/ALFA.csv` (invented sample data, not market data). `as_of`: 2026-11-13.

**Trend: mixed** (`trend_stack`). The last close is 54.11. The three averages are `sma20` 53.848, `sma50` 56.4494 and `sma200` 54.1656. They are not stacked in one order, so the averages do not show a clean trend.

- `support`: 51.57 (nearest swing low below the close)
- `resistance`: 55.45 (nearest swing high above the close)
- `atr14`: 0.9443, which is `atr_pct` 0.0175 (1.75%) of the close: the typical daily range.
- `volume_ratio`: 0.7015. It is between 0.5 and 1.5, so there is nothing to flag about volume.
- `gap_pct`: 0.0009. It is within 2% either way, so there is nothing to flag about a gap.

The candlestick chart is in `chart.svg` (the script wrote it and printed its path).

This is analysis for learning, not financial advice. No orders are placed.
