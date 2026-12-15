# Task map: lean pack (a) against the reference pack (b)

Reference: `skills/` folder at commit 7e64ef42464868355fb5a9313ea2ea6a28e01521, read 2026-12-16. Rule: a skill is picked only when its own description says it does the task. When two fit equally, the smaller one is picked.

| Task | Reference skill | Reason (paraphrased) |
| --- | --- | --- |
| Is the market backdrop healthy right now? | market-breadth-analyzer | Its description says it scores overall market health from breadth and answers questions about whether a rally is broad. A larger skill, market-environment-analysis, covers global markets and risk-on/off; the smaller breadth skill was chosen. |
| Screen my watchlist for the strongest names | relative-strength-ranker | It says it ranks a user-defined list of stocks by relative strength against the rest and against index funds, and accepts custom lists. The CANSLIM and FinViz screeners are smaller or similar but screen by criteria rather than rank a given list. |
| Read the chart of one stock | technical-analyst | It says it reads price charts for trend, support and resistance, and scenarios. |
| How many shares should I buy? | position-sizer | It says it calculates risk-based share counts from a stop distance. |
| Does this moving-average idea hold up? | backtest-expert | It says it guides the testing and validation of trading strategies, including robustness and bias checks. |
| Review my trading results | trade-performance-coach | It says it reviews closed trades for process, risk discipline and execution. A smaller skill, weekly-performance-digest, summarises closed trades but takes its records from another skill; it was not chosen. |

No task was removed: every task has a fitting reference skill. Each task uses one reference skill, which favours the reference pack on cost.
