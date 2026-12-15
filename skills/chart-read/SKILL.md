---
name: chart-read
description: Read one stock chart from a price file and report trend, moving averages, average true range, support and resistance, volume and gap, plus an SVG candlestick chart. Use when the user asks to analyze or draw a chart for one symbol.
license: MIT
---

# Chart read

Price files are CSV with the header `date,open,high,low,close,volume`, oldest row first. If the user has no file, ask for one. `SKILL_DIR` is the folder that holds this file.

## Steps

1. Run `python SKILL_DIR/scripts/chart.py FILE.csv --svg chart.svg`. Add `--bars N` to change how many bars are drawn.
2. Describe the trend from `trend_stack` and the three averages.
3. Give `support` and `resistance`. If one is `null`, say that no recent swing level lies on that side.
4. Give `atr14` and `atr_pct` as the typical daily range.
5. Mention `volume_ratio` if it is above 1.5 or below 0.5, and `gap_pct` if it is beyond 2% either way.
6. Give the user the file `chart.svg`.

## Rules

- Quote only numbers that the script printed. Never estimate, recall or round a price yourself.
- Say which file the numbers come from and its `as_of` date.
- This is analysis for learning, not financial advice. Do not tell the user to buy or sell. Never place orders.
- If the script prints a line starting with `ERROR`, show that line and stop.
