---
name: trade-journal
description: Record closed trades in a CSV journal and compute win rate, average win and loss in R, expectancy, profit factor, losing streak and drawdown. Use when the user wants to log a trade or review their trading results.
license: MIT
---

# Trade journal

`SKILL_DIR` is the folder that holds this file. The journal is a CSV file the user owns.

## Add a trade

1. Collect: date, symbol, side (`long` or `short`), entry, stop, exit, shares. Ask for any that is missing.
2. Run `python SKILL_DIR/scripts/journal.py add --file journal.csv --date D --symbol S --side long --entry E --stop T --exit X --shares N`.

## Review

1. Run `python SKILL_DIR/scripts/journal.py stats --file journal.csv`.
2. Report `trades`, `win_rate`, `avg_win_r`, `avg_loss_r` and `expectancy_r`. Explain that R is the amount risked on a trade.
3. Report `profit_factor`, `max_consecutive_losses`, `total_pnl` and `max_drawdown_pnl`.
4. With fewer than 30 trades, say that the sample is too small to judge.

## Rules

- Quote only numbers that the script printed. Never estimate, recall or round a price yourself.
- Say which file the numbers come from and its `as_of` date.
- This is analysis for learning, not financial advice. Do not tell the user to buy or sell. Never place orders.
- If the script prints a line starting with `ERROR`, show that line and stop.
