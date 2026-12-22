# 0006: Revision and final passes return edits; Fable reads flagged chapters only

- Status: Accepted
- Date: 2026-12-22

## Context
Rewriting books through three passes costs mostly output tokens (about 80%), and the Fable pass alone is about
55%. When Opus and Fable rewrite whole books, they re-type text they don't change. In the pilot, Fable changed
17 of 68 chapters. The owner asked for the cheaper pipeline everywhere.

## Decision
- The Sonnet draft still writes the whole book. The Opus revision and Fable final passes return edit lists
  (format in `scripts/edits.py`), applied by `scripts/edits.py apply`, which refuses an edit that doesn't fit.
- The revision lists in `flag_for_final` the chapters that still need work. Fable reads only those chapters,
  plus an outline of the book. A book with nothing flagged skips the final pass.
- When the passes run through the API, they go through the Message Batches API (`scripts/batch_passes.py`),
  at 50% off, with the charter as a cached system prompt.
- Rejected: dropping the Fable pass (the owner wants the final polish), and Fable sampling chapters at random
  (it would miss the ones that need it).

## Consequences
Estimated cost for the canon falls from about $220 to about $35 at API prices. Fable never sees unflagged chapters,
so a weak chapter that Opus misses is not polished. Edit lists need `was` guards and a dry-run check.
Results from a batch take up to 24 hours.
