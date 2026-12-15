# Agent trials

All six trials were run by a subtask: each in its own fresh subagent (agent type general-purpose, model not reported to the builder; the builder is Claude Sonnet 5.5) working in a separate copy of the repository, with the skills read from `skills/` by file. They are not owner-run sessions with the pack loaded as a plugin. Each answer is in `docs/trials/N.md`. Every number was compared with a fresh run of the script by the builder (2026-12-16).

| # | Prompt | Agent and model | Script was run | Only script numbers | Names file and date | No buy or sell advice | Pass |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Using data/sample/INDEX.csv, what is the market regime? | general-purpose subtask, model not reported (run by a subtask) | Yes | Yes (percent forms are conversions of printed fractions) | Yes | Yes | Yes |
| 2 | Screen the price files in data/sample and give me the top three. | general-purpose subtask, model not reported (run by a subtask) | Yes | Yes | Yes | Yes | Yes |
| 3 | Read the chart of data/sample/ALFA.csv and draw it. | general-purpose subtask, model not reported (run by a subtask) | Yes | Yes | Yes | Yes | Yes |
| 4 | I have 100,000 in my account and risk 1% per trade. Entry 50, stop 47. How many shares? | general-purpose subtask, model not reported (run by a subtask) | Yes | Yes | Yes (no price file, so no file or date exists; the answer says so) | Yes | Yes |
| 5 | Does a 20 and 50 day moving-average cross work on data/sample/ALFA.csv? | general-purpose subtask, model not reported (run by a subtask) | Yes | Yes | Yes | Yes | Yes |
| 6 | Log this trade and show my stats: long ALFA on 2026-12-01, entry 50, stop 47, exit 56, 100 shares. | general-purpose subtask, model not reported (run by a subtask) | Yes | Yes | Yes (names journal.csv; script prints no as_of and the answer says so) | Yes | Yes |

## Result

6 of 6 trials pass (gate: at least 5). Agent: general-purpose subagents, model not reported. These are subtask runs in copies of the repository, not owner-run sessions with the pack loaded as a plugin; the owner may repeat them that way.
