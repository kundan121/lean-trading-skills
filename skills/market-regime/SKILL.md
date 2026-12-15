---
name: market-regime
description: Label the market as risk-on, neutral or risk-off from an index price file, using trend, drawdown and volatility rules. Use when the user asks about market conditions or market health before looking at single stocks.
license: MIT
---

# Market regime

Price files are CSV with the header `date,open,high,low,close,volume`, oldest row first. If the user has no file, ask for one. `SKILL_DIR` is the folder that holds this file.

## Steps

1. Run `python SKILL_DIR/scripts/regime.py INDEX.csv`.
2. Report `regime` first, then every sentence in `reasons`.
3. Give the supporting numbers: `close`, `sma50`, `sma200`, `vol20` and `drawdown252` as percentages.

## How the label is decided

- `risk-off` if any of these holds: close below the 50-day average below the 200-day average; 15% or more under the one-year high; 20-day volatility of 35% a year or more.
- `risk-on` if the close is above the 50-day average above the 200-day average, within 7% of the one-year high, with volatility under 25%.
- `neutral` otherwise.

## Rules

- Quote only numbers that the script printed. Never estimate, recall or round a price yourself.
- Say which file the numbers come from and its `as_of` date.
- This is analysis for learning, not financial advice. Do not tell the user to buy or sell. Never place orders.
- If the script prints a line starting with `ERROR`, show that line and stop.
