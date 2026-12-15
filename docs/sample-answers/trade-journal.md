# Sample answer: trade-journal

Journal: `journal.csv`, five invented sample trades entered with `journal.py add` (ALFA, BRAVO, CHARLIE, DELTA, ALFA, dated 2026-11-02 to 2026-11-16). The stats output has no `as_of` field, so only the file is named.

Command: `python skills/trade-journal/scripts/journal.py stats --file journal.csv`

- `trades`: 5 (`wins` 2, `losses` 3)
- `win_rate`: 0.4 (40%)
- `avg_win_r`: 1.75
- `avg_loss_r`: -1.0
- `expectancy_r`: 0.1
- `profit_factor`: 1.8571
- `max_consecutive_losses`: 2
- `total_pnl`: 360.0
- `max_drawdown_pnl`: -300.0

R is the amount risked on a trade: a result of 1.75 R means a gain of 1.75 times the money at risk between entry and stop.

With fewer than 30 trades the sample is too small to judge. Five trades say almost nothing about a method.

This is analysis for learning, not financial advice. No orders are placed.
