---
name: backtest-check
description: Sanity-check a simple long-or-flat trading rule on one price file with costs, next-bar execution, a buy-and-hold comparison, a doubled-cost test and a split-half test. Use when the user asks to backtest or validate a trading idea.
license: MIT
---

# Backtest check

Price files are CSV with the header `date,open,high,low,close,volume`, oldest row first. If the user has no file, ask for one. `SKILL_DIR` is the folder that holds this file.

## Steps

1. Run `python SKILL_DIR/scripts/backtest.py FILE.csv --rule sma-cross --fast 20 --slow 50 --cost-bps 5`. The other rule is `breakout`.
2. Report the `strategy` numbers beside the `buy_hold` numbers in one table.
3. Report the three `flags`, each as a plain sentence.
4. Repeat both sentences in `notes`.

## Reading the flags

- `beats_buy_hold` false: holding the stock did better. Say so plainly.
- `survives_double_cost` false: the result depends on cheap trading.
- `both_halves_positive` false: the result came from one part of the history.

A rule that fails any flag is not ready to trust. Never describe a backtest as proof.

## Rules

- Quote only numbers that the script printed. Never estimate, recall or round a price yourself.
- Say which file the numbers come from and its `as_of` date.
- This is analysis for learning, not financial advice. Do not tell the user to buy or sell. Never place orders.
- If the script prints a line starting with `ERROR`, show that line and stop.
