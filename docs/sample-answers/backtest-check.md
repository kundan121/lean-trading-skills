# Sample answer: backtest-check

Command: `python skills/backtest-check/scripts/backtest.py data/sample/ALFA.csv --rule sma-cross --fast 20 --slow 50 --cost-bps 5`
File: `data/sample/ALFA.csv` (invented sample data, not market data), 750 rows. `as_of`: 2026-11-13.

| Measure | `strategy` | `buy_hold` |
| --- | ---: | ---: |
| total_return | 0.157 | 0.3517 |
| cagr | 0.0503 | 0.1067 |
| max_drawdown | -0.2738 | -0.3608 |
| sharpe | 0.3498 | 0.5277 |

The strategy made 7 trades and was invested for 0.6027 of the time (`exposure`). Cost check on total return: 0.1651 with no cost, 0.157 with cost, 0.1489 with doubled cost.

Flags:

- `beats_buy_hold` is false: holding the stock did better.
- `survives_double_cost` is true: the result still held with doubled trading cost.
- `both_halves_positive` is false: the first half returned 0.1998 and the second half returned -0.0357, so the result came from one part of the history.

Notes from the script:

- signals use the close of day t and trade at the close of day t+1
- one price file and one rule: this is a sanity check, not proof of an edge

A rule that fails any flag is not ready to trust, and this one fails two. A backtest is not proof. This is analysis for learning, not financial advice. No orders are placed.
