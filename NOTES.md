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
