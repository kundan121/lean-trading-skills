# lean-trading-skills

Six trading skills in 1391 characters of always-loaded text. The 84-skill reference pack needs 35968. Every number the agent quotes comes from a tested script.

## What was measured

The numbers below come from `bench/results.md`. Token counts are `skillbench` estimates (characters divided by 4). Reference pack: [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills), measured on its `skills/` folder at commit `7e64ef42464868355fb5a9313ea2ea6a28e01521`.

| Measure | A | B | B compared with A |
| --- | --- | --- | --- |
| Pack | skills | .cache/reference/skills | |
| Skills | 6 | 84 | 14.0x |
| Listing characters (name + description, capped) | 1391 | 35968 | 25.9x |
| Share of a 8000-character listing budget | 17% | 450% | |
| Fits that budget | yes | no | |
| Descriptions over the per-skill cap | 0 | 0 | |
| Body tokens, all skills (estimate) | 1652 | 204355 | 123.7x |
| Task: Is the market backdrop healthy right now? (body tokens loaded) | 286 | 1748 | 6.1x |
| Task: Screen my watchlist for the strongest names (body tokens loaded) | 294 | 2251 | 7.7x |
| Task: Read the chart of one stock (body tokens loaded) | 262 | 5044 | 19.3x |
| Task: How many shares should I buy? (body tokens loaded) | 234 | 1952 | 8.3x |
| Task: Does this moving-average idea hold up? (body tokens loaded) | 300 | 2503 | 8.3x |
| Task: Review my trading results (body tokens loaded) | 276 | 2258 | 8.2x |

The reference pack covers many more topics than this pack. The table compares cost, not breadth.

Live context measurement: not run. It needs paid model calls, so this README uses character counts and estimates only (`bench/live/summary.md`).

> **Educational analysis, not financial advice. These skills never place orders.**

## Install

```text
npx skills add kundan121/lean-trading-skills

# or, as a Claude Code plugin from a local clone:
git clone https://github.com/kundan121/lean-trading-skills
claude --plugin-dir lean-trading-skills
```

## The six skills

| Skill | Question it answers | Example prompt |
| --- | --- | --- |
| `market-regime` | Is the market risk-on, neutral or risk-off? | "Using my index file, what is the market regime?" |
| `stock-screen` | Which names in my folder of price files have the strongest 6-month momentum? | "Screen the price files in this folder and give me the top three." |
| `chart-read` | What do trend, averages, ATR, support and resistance say about one stock? | "Read the chart of ALFA.csv and draw it." |
| `position-size` | How many shares fit my risk per trade? | "I have 100,000 and risk 1% per trade. Entry 50, stop 47. How many shares?" |
| `backtest-check` | Does a simple long-or-flat rule hold up after costs? | "Does a 20 and 50 day moving-average cross work on ALFA.csv?" |
| `trade-journal` | How have my closed trades done, in R? | "Log this trade and show my stats." |

Each skill runs a Python script (standard library only) and quotes its output.

## Agent trials

Six trials, one per skill, were run by subtasks (fresh sub-agents working in copies of this repository, not owner-run sessions with the pack loaded as a plugin). 6 of 6 passed: the answers used only numbers from the script output. Details in `docs/trials.md`.

## One real answer

Made from invented sample data (`data/sample/`, produced by a seeded generator; it is not market data). Source: `docs/sample-answers/backtest-check.md`.

> Command: `python skills/backtest-check/scripts/backtest.py data/sample/ALFA.csv --rule sma-cross --fast 20 --slow 50 --cost-bps 5`
> File: `data/sample/ALFA.csv` (invented sample data, not market data), 750 rows. `as_of`: 2026-11-13.
>
> | Measure | `strategy` | `buy_hold` |
> | --- | ---: | ---: |
> | total_return | 0.157 | 0.3517 |
> | cagr | 0.0503 | 0.1067 |
> | max_drawdown | -0.2738 | -0.3608 |
> | sharpe | 0.3498 | 0.5277 |
>
> The strategy made 7 trades and was invested for 0.6027 of the time (`exposure`). Cost check on total return: 0.1651 with no cost, 0.157 with cost, 0.1489 with doubled cost.
>
> Flags:
>
> - `beats_buy_hold` is false: holding the stock did better.
> - `survives_double_cost` is true: the result still held with doubled trading cost.
> - `both_halves_positive` is false: the first half returned 0.1998 and the second half returned -0.0357, so the result came from one part of the history.
>
> Notes from the script:
>
> - signals use the close of day t and trade at the close of day t+1
> - one price file and one rule: this is a sanity check, not proof of an edge
>
> A rule that fails any flag is not ready to trust, and this one fails two. A backtest is not proof. This is analysis for learning, not financial advice. No orders are placed.

## A chart

Candlestick chart from `chart.py`, made from the same invented sample data (not market data).

![ALFA sample chart](docs/alfa.svg)

## Your own data

- A CSV file per symbol with exactly this header: `date,open,high,low,close,volume`.
- One row per trading day, oldest first. Dates look like `2026-11-13` and must increase.
- `open` and `close` must lie between `low` and `high`.
- A file that breaks a rule makes the script print a line starting with `ERROR:` and exit with code 1.

## How the benchmark works

- Listing: the names and descriptions of all installed skills, which the agent always holds in context. Each entry is capped (1536 characters, from the Claude Code documentation).
- Body: the rest of a `SKILL.md`, loaded only when that skill is used.
- Budget: 8000 characters, derived as 1% of an assumed 200,000-token window at 4 characters per token. The documentation gives only the 1% fraction.
- Task rows: for each of six tasks, the body tokens of the one reference skill whose own description fits the task (`bench/task-notes.md`).

Repeat it:

```text
python bench/skillbench.py measure skills
python bench/skillbench.py compare skills .cache/reference/skills --budget-chars 8000 --cap 1536 --tasks bench/tasks.json --md bench/results.md
```

The second command needs the reference pack cloned at the commit above into `.cache/reference`.

## Measure your own pack

Point `measure` at any folder of skills. It prints the listing size, the body tokens (estimates) and any problems. Output for this pack:

```text
python bench/skillbench.py measure skills
{
  "pack": "skills",
  "skills": 6,
  "listing_chars": 1391,
  "descriptions_over_cap": 0,
  "body_tokens": 1652,
  "largest_bodies": [
    [
      "backtest-check",
      300
    ],
    [
      "stock-screen",
      294
    ],
    [
      "market-regime",
      286
    ]
  ],
  "errors": []
}
```

To compare two packs, use the `compare` command shown above. If you share numbers for another pack, they can go in `bench/community.md` with the commit you measured.

## About the reference pack

[tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) is an MIT-licensed workflow toolkit for time-constrained individual investors. Its README says it is built around long-term investing, ETFs and dividend stocks, with disciplined swing trading as a satellite, and says it is not a signal service. It has 84 skills in its `skills/` folder at the measured commit.

It covers market breadth, relative-strength ranking, portfolio review, trade planning and performance coaching, and many topics this pack does not touch. This pack does six things only.

## Limits

- Daily bars only.
- Long-or-flat backtests on one file.
- No news, no fundamentals, no live data.
- No orders, no broker connection, no advice on what to buy or sell.

## Licence

MIT. See `LICENSE`.
