# Title

Show HN: Six trading skills in 1391 characters of context, 84 skills need 35968

# First comment

I built six small Agent Skills for market analysis and wrote a benchmark tool to measure what a skill pack costs in context.

The always-loaded listing (names and descriptions) is 1391 characters for these six skills. The reference pack, tradermonty/claude-trading-skills, is 35968 characters for its 84 skills, a ratio of 25.9x. It is a much broader toolkit than mine, and the comparison is about cost, not breadth. I measured it at a fixed commit.

To repeat it, run `python bench/skillbench.py measure skills`, then the `compare` command in the README against your own clone of the reference.

Every number an agent quotes comes from a tested script. Six agent trials passed, but they were run by sub-agents in copies of the repository, not by me in a plugin session. I did not run the live token measurement, so all token counts are estimates (characters divided by 4).

Limit: daily bars only, and backtests are long-or-flat on one file.

Educational analysis, not financial advice. It never places orders.

Repo: https://github.com/kundan121/lean-trading-skills
