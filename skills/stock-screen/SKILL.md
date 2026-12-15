---
name: stock-screen
description: Rank a folder of stock price files by 6-month momentum after a liquidity filter, and list what was skipped and why. Use when the user asks to screen, rank or shortlist stocks from their own price data.
license: MIT
---

# Stock screen

Price files are CSV with the header `date,open,high,low,close,volume`, oldest row first. If the user has no file, ask for one. `SKILL_DIR` is the folder that holds this file.

## Steps

1. Run `python SKILL_DIR/scripts/screen.py DATA_DIR --top 5`. Add `--min-dollar-volume N` if the user gives a liquidity floor.
2. Show `ranked` as a table: symbol, close, `mom126`, `mom21`, `dist_high252`, `vol20`.
3. List every entry of `skipped` with its reason.
4. Say how many files were read (`universe`) and how many passed (`passed`).

## Reading the columns

- `mom126`: return over the last 126 trading days. The ranking uses this.
- `mom21`: return over the last 21 trading days.
- `dist_high252`: distance below the one-year high. 0 means at the high.
- `adv20`: average daily traded value over 20 days.

## Rules

- Quote only numbers that the script printed. Never estimate, recall or round a price yourself.
- Say which file the numbers come from and its `as_of` date.
- This is analysis for learning, not financial advice. Do not tell the user to buy or sell. Never place orders.
- If the script prints a line starting with `ERROR`, show that line and stop.
