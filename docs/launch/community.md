# Post for a community of people who use coding agents

Six trading skills cost 1391 characters of always-loaded context. What does your skill pack cost?

Skill packs are not free: every installed skill adds its name and description to the context the agent always holds. I wanted a number, so I wrote a small benchmark, skillbench, and measured a large, well-made reference pack, tradermonty/claude-trading-skills, at a fixed commit. Its 84 skills list at 35968 characters. My six skills list at 1391, a ratio of 25.9x. The reference covers far more topics than mine; this compares cost, not breadth, and the task map behind the per-task rows is published in the repository.

The six skills cover regime, screen, chart, position size, backtest check and journal. Each runs a Python script, standard library only, and the agent quotes the script output instead of working numbers out itself. Every number the agent quotes comes from a tested script.

You can repeat the measurement, or measure your own pack, with `python bench/skillbench.py measure skills` pointed at your folder.

Honest limits: the token figures are estimates (characters divided by 4), I did not run the live measurement, and six agent trials were run by sub-agents, not in a plugin session. The skills use daily bars only.

Educational analysis, not financial advice. No orders are placed.

https://github.com/kundan121/lean-trading-skills
