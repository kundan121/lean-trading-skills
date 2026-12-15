---
name: position-size
description: Compute how many shares to trade from account size, risk percent, entry price and stop price, with the maximum loss, 1R to 3R targets and warnings. Use when the user asks about position size, how many shares, or risk per trade.
license: MIT
---

# Position size

No price file is needed. `SKILL_DIR` is the folder that holds this file.

## Steps

1. Collect four numbers from the user: account size, risk percent per trade, entry price, stop price. Ask for any that is missing. Do not assume one.
2. Run `python SKILL_DIR/scripts/size.py --account A --risk-pct P --entry E --stop S`. Add `--lot N` if shares trade in lots.
3. Report `shares`, `position_value`, `position_pct` and `max_loss`.
4. Show the `targets` table and explain that 1R is a gain equal to the risk.
5. Repeat every entry of `warnings` word for word.

## Rules

- Quote only numbers that the script printed. Never estimate, recall or round a price yourself.
- Say which file the numbers come from and its `as_of` date.
- This is analysis for learning, not financial advice. Do not tell the user to buy or sell. Never place orders.
- If the script prints a line starting with `ERROR`, show that line and stop.
