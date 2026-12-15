# Comparison with the reference pack

- Date: 2026-12-16
- REFERENCE_COMMIT: 7e64ef42464868355fb5a9313ea2ea6a28e01521 (measured on its `skills/` folder)
- CAP: 1536 characters per skill (documented default)
- BUDGET: 8000 characters (derived: 1% of an assumed 200,000-token window at 4 characters per token; the documentation gives only the 1% fraction)

Body tokens are estimates: characters divided by 4.
The task map and its reasons are in `bench/task-notes.md`.
The reference pack covers many more topics than this pack. This table compares cost, not breadth.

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
