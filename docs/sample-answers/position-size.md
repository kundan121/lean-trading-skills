# Sample answer: position-size

Inputs from the user: account 100000, risk 1 percent, entry 50, stop 47. No price file is used, so there is no `as_of` date.

Command: `python skills/position-size/scripts/size.py --account 100000 --risk-pct 1 --entry 50 --stop 47`

- `side`: long
- `risk_budget`: 1000.0
- `risk_per_share`: 3.0
- `shares`: 333
- `position_value`: 16650.0
- `position_pct`: 0.1665 (16.65% of the account)
- `max_loss`: 999.0

Targets (1R is a gain equal to the risk taken on the trade, here 3.0 a share):

| Target | Price |
| --- | ---: |
| 1R | 53.0 |
| 2R | 56.0 |
| 3R | 59.0 |

Warnings: the script printed none.

This is arithmetic on the numbers the user gave. It is analysis for learning, not financial advice. No orders are placed.
