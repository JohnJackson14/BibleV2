# BibleV2

A free Android app for reading **Bible V2**: a new, original book that succeeds the Bible. It is *not* the Bible
or a translation of it; never describe it that way. Details: `docs/product-brief.md`.
Tech stack not chosen yet: see `docs/architecture.md`. Fill in **Commands** once it is.

## Commands
<!-- Add build / test / lint / run commands here once the stack is chosen. -->
- (none yet)

## Repo map
- `docs/` – product brief, architecture, decision records. Start at `docs/README.md`.
- `.claude/agents/` – subagents, each pinned to a model tier.
- `.claude/skills/` – repeatable procedures (interviewing the owner, recording decisions, editing scripture).
- `content/` – the Bible V2 text and its charter. Start at `content/README.md`.
- `.claude/rules/` – (add when code exists) one rule file per topic, scoped with `paths:` frontmatter so it loads only for matching files.
- `scripts/` – dev helper scripts. Each script starts with a one-line comment saying what it does.

## How we work
1. **Ask before guessing.** If a requirement, UX choice or trade-off is unclear and changes what gets built,
   use the `interview` skill instead of assuming. Small reversible choices: decide, then mention it.
2. **Plan before coding** anything bigger than a single small change. Write the plan in the PR description, not in `docs/`.
3. **Record lasting decisions** (stack, data model, Bible text source, licensing) with the `record-decision` skill.
   Don't re-argue a decision that has a record; supersede it with a new one.
4. **Test what you build.** Every feature ships with tests; run only the failing tests while fixing.
5. **Small commits**, imperative subject line (`Add chapter reader`), one concern per PR.

## Model tiers (use the cheapest that can do the job)
| Work | Who |
|---|---|
| Finding files, reading docs, quick lookups | `explorer` (Haiku) |
| Writing code and tests from a clear plan | `implementer` (Sonnet) |
| Architecture, hard bugs, ambiguous problems | `architect` (Opus) |
| Reviewing a finished change before merge | `reviewer` (Opus) |
| Last resort: Opus already failed, or very long research/design | `expert` (Fable, ~2x Opus cost) |

- Do small tasks directly; a subagent only pays off when its output would flood the main context or work can run in parallel.
- Escalate to Opus after one failed attempt at a fix, or when a choice is hard to reverse.
  Escalate to `expert` only after Opus has failed too; say what was tried.
- Give a subagent a narrow brief: the goal, the files, what's already ruled out.

## Documentation rules
- Docs describe **what is true now**. Edit in place; don't append history (git has it).
- One topic per file, no duplication: link instead of repeating. Code comments explain *why*, not *what*.
- Keep each doc short (aim < 150 lines). If one grows past that, split it or cut it.
- Delete docs that no longer match the code. A stale doc is worse than none.
- This file stays under 100 lines. Procedures go in skills; path-specific rules go in `.claude/rules/`.
