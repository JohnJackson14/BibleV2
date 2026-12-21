# 0001: Project structure and model tiers

- Status: Accepted
- Date: 2026-12-21

## Context
The app will be built mostly with Claude Code across many sessions. Each session starts with no memory,
so the repo has to carry the working rules, and model use should match the difficulty of the work.

## Decision
- `CLAUDE.md` holds only the rules every session needs (< 100 lines).
- Procedures live in `.claude/skills/`, path-specific rules in `.claude/rules/`.
- Five subagents with fixed model tiers: `explorer` (Haiku), `implementer` (Sonnet),
  `architect` and `reviewer` (Opus), and `expert` (Fable) as a last resort.
- Docs are a short brief, an architecture page and these decision records, edited in place.

## Consequences
Cheap models do most of the volume; Opus is used where mistakes are costly, Fable only when Opus fails. Docs stay small,
but someone has to prune them: every PR that changes behavior updates or deletes the doc it affects.
