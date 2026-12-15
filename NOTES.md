# NOTES

CAP = 1536
BUDGET = 8000   (derived, not documented: 1% of an assumed 200,000-token window x 4 chars per token; docs name no character fallback; owner row 4 asks to confirm)

Started 2026-12-16.

- 2026-12-16 Set up the working folder (steps 2-8): git init, .venv (Python 3.14.6), pytest and pyyaml installed without error, NOTES.md and docs/sources.md created, .gitignore kept as is. 29 passed. Committed 'chore: start from the tested kit'. Planning files not committed.
- 2026-12-16 Phase 0 steps 0.1-0.3, 0.5: checks run, docs/phase0.md written. A pass, B count 0 (queued), C pass (10994 stars, MIT). GO decided by builder per START.md; real gate is step 2.4. 0.4 waits for owner (row 1).
- 2026-12-16 Step 1.1: all five sample commands match the table. regime.py: CSV of daily prices in, JSON regime (risk-on/off), trend and drawdown out. screen.py: folder of CSVs in, JSON ranking of liquid symbols plus skipped list out. chart.py: one CSV in, JSON with trend stack, support/resistance, ATR (optional SVG) out. size.py: account, risk %, entry and stop in, JSON with shares, max loss and R targets out. backtest.py: one CSV in, JSON with SMA-cross strategy vs buy and hold, cost check and flags out.
- 2026-12-16 Step 1.2: make_sample_data.py printed six wrote lines; git status --porcelain data empty.
- 2026-12-16 Step 1.3: test edit gave 1 failed, 28 passed; sync_lib.py then 29 passed; undone with git checkout -- lib skills (tree clean).
- 2026-12-16 Step 1.4: out/bad.csv gives "ERROR: out/bad.csv: the header must be date,open,high,low,close,volume", exit 1. Note: the plan's example file uses header "day", the script wants "date".
- 2026-12-16 Step 1.5: out/alfa.svg written (20626 bytes), 120 candles (60 green, 60 red), blue and orange lines present. Visual check queued as owner row 3. Phase 1 exit: 29 passed, git status clean.
- 2026-12-16 Step 2.1: CAP 1536 (documented), BUDGET 8000 (derived; docs give 1% of window, no char fallback; owner row 4). Sources in docs/sources.md.
- 2026-12-16 Step 2.2: REFERENCE_COMMIT = 7e64ef42464868355fb5a9313ea2ea6a28e01521 (shallow clone, 83 MB, in ignored .cache/reference). Measured 2026-12-16.
- 2026-12-16 Step 2.3: lean = 6 skills, listing_chars 1391, over cap 0 (matches plan). Reference whole repo (.cache/reference) = 192 skills, 82723 chars, body_tokens 487401; it holds duplicate copies (skills/, plugins/*/skills, examples/). Errors there: economic-calendar-fetcher listed twice, "front matter is not valid YAML: mapping values are not allowed here" (copies in examples/ and plugins/analysis; report neutrally). For fairness the benchmark uses .cache/reference/skills: 84 skills, 35968 chars, 0 errors, body_tokens 204355. Whole-repo output kept as bench/reference-whole-repo.json.
- 2026-12-16 Step 2.4: lean 1391, reference (skills/) 35968, ratio 25.86 (whole repo 82723, ratio 59.47). 84 skills. GATE: GO.
- 2026-12-16 Steps 2.5-2.6: bench/tasks.json (no FILL_IN), bench/task-notes.md, bench/results.md with header. Repeat: python bench/skillbench.py compare skills .cache/reference/skills --budget-chars 8000 --cap 1536 --tasks bench/tasks.json --md bench/results.md (the plan's .cache/reference path would count duplicate copies: 192 skills). Phase 2 exit: Check E shows GO; 29 passed.
- 2026-12-16 Step 3.1: description lengths backtest-check 230, chart-read 230, market-regime 215, position-size 227, stock-screen 201, trade-journal 213. Matches; all <= 240, no colon-space.
- 2026-12-16 Step 3.2: all six scripts run; every key the Steps name is present: market-regime ok, stock-screen ok, chart-read ok, position-size ok, backtest-check ok, trade-journal ok. Journal used five invented trades in the session scratchpad (the contracts section gives no journal numbers). Note: journal stats prints no as_of and size.py prints none (no price file); sample answers say so. Six files in docs/sample-answers, no buy/sell advice, numbers only from script output (percent forms are conversions of printed fractions). Committed 'docs: sample answers for all six skills'.
- 2026-12-16 Step 3.3: no SKILL.md text changed (all under 40 lines, 24 to 31), so step 2.6 was not repeated and bench/results.md is unchanged. 29 passed.
- 2026-12-16 Step 3.4: owner step, needs real market data; queued as owner row 5. Not answered by START.md.
- 2026-12-16 Step 4.1: no paid calls (START.md answer: Paid model or API calls: no). bench/live/summary.md says 'live measurement not run'; queued as owner row 6 (needs plugin manifest from 5.1 for point 3). Committed 'bench: live measurement not run'.
- 2026-12-16 Step 4.2: START.md answer: each trial in its own fresh subtask. Six general-purpose subagents ran in copies of the repo; builder re-ran every script and compared numbers: 6 of 6 pass. docs/trials.md and docs/trials/1-6.md written, marked 'run by a subtask'. Committed 'docs: agent trials'. Phase 4 exit left unticked: 4.1 still waits for the owner.
