# Sources

## Skill listing cap and budget (looked up 2026-12-16)

- Cap. URL: https://code.claude.com/docs/en/skills (frontmatter table, and "Skill descriptions are cut short"). Quote: "each entry's combined text is capped at 1,536 characters regardless of budget." Settings reference (https://code.claude.com/docs/en/settings-reference#skilllistingmaxdescchars): "Default: `1536`". Looked up 2026-12-16.
- Budget. URL: https://code.claude.com/docs/en/skills ("Skill descriptions are cut short"). Quote: "The budget scales at 1% of the model's context window." Settings reference (#skilllistingbudgetfraction): "Default: `0.01`, which reserves 1% of the context window". It can be raised with the `skillListingBudgetFraction` setting or the `SLASH_COMMAND_TOOL_CHAR_BUDGET` environment variable "to a fixed character count". Looked up 2026-12-16.
- The documentation names NO fallback number of characters. The plan says to ask the owner; see plan/OWNER_QUEUE.md row 4. Value used meanwhile: 8000, derived (not documented) as 1% of a 200,000-token window at 4 characters per token (the benchmark's own chars/4 rule).
