# Phase 0: Go or no-go

All searches run on 2026-12-16 with the GitHub CLI.

## Check A

Command: `gh search repos "QUERY" --sort stars --limit 10 --json fullName,stargazersCount,createdAt,description`

- `lean trading skills`: no results.
- `minimal trading skills`: no results.
- `trading skills lite`: no results.
- `skill pack benchmark`: 1 result: ababushkin/skillbench (0 stars, created 2026-06-23, "Skill pack benchmark").

No repository with 300 or more stars offers a small trading skill pack with a measured comparison. Pass.

## Check B

Command: `gh search repos "trading skills" --sort stars --limit 30 --json fullName,stargazersCount,createdAt`

Results created in the last 45 days (since 2026-11-01) with 1,000 or more stars: **0**.
Newest results: roan-maverick/MIT-trader-skill (42 stars, 2026-11-23), AlphaGBM/alphagbm-trading-skills (165, 2026-11-11), byttrade-org/bytx-skills (83, 2026-11-18).
The wave is older: tradermonty/claude-trading-skills has 10994 stars (created 2025-10-19), agiprolabs/claude-trading-skills 647, staskh/trading_skills 437.
Count 0: the plan says to ask the owner. No owner was available, so this is queued in plan/OWNER_QUEUE.md. The numeric gate in step 2.4 decides.

## Check C

Command: `gh api repos/tradermonty/claude-trading-skills --jq ".stargazers_count, .license.spdx_id, .pushed_at"`

- stars: 10994
- licence: MIT
- last push: 2026-12-15T19:19:27Z

The repository exists and is active. Pass.

## Check D

checked (confirmed by the owner in chat, 2026-12-16)

## Decision

- Check A: pass (no competing small measured pack with 300+ stars).
- Check B: pass on the owner's decision to go on (2026-12-16). The count was 0, and the plan asks the owner at 0; the reference pack itself is still very active.
- Check C: pass (reference pack exists, MIT, pushed 2026-12-15).
- Check D: pass (checked by the owner).
- Result: GO to Phase 1 on the builder's decision allowed by START.md. The real gate is the size gate in step 2.4.

## Check E

Date: 2026-12-16. Reference commit 7e64ef42464868355fb5a9313ea2ea6a28e01521. CAP 1536, BUDGET 8000.

The reference repository holds the same skills several times (a `skills/` folder, plugin copies and examples). Measuring the whole repository counts those copies, which inflates its cost. The fair figure uses the single `skills/` folder, so the benchmark uses `.cache/reference/skills`. Both are shown.

| Measured | Skills | Listing characters | Ratio to lean pack (1391) |
| --- | ---: | ---: | ---: |
| Lean pack (`skills`) | 6 | 1391 | 1.0 |
| Reference, `skills/` folder only (used) | 84 | 35968 | 25.86 |
| Reference, whole repository (for the record) | 192 | 82723 | 59.47 |

Outputs: `bench/lean.json`, `bench/reference.json`, `bench/reference-whole-repo.json`.

Gate: 84 reference skills (40 or more) and ratio 25.86 (5 or more). Decision: **GO**. The whole-repository figures also give GO.
