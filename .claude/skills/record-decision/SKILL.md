---
name: record-decision
description: Write a short decision record in docs/decisions/ for a lasting choice (stack, data model, text source, licensing, major trade-off), or supersede an old one.
---
# Record a decision

1. Check `docs/decisions/README.md`; if an existing record covers this, supersede it instead of duplicating.
2. Create `docs/decisions/NNNN-short-title.md` with the next free number, using this shape (keep it under ~30 lines):

   ```
   # NNNN: Title

   - Status: Accepted            (or Proposed, until the owner approves)
   - Date: YYYY-MM-DD

   ## Context
   The problem and constraints, 2–4 sentences.

   ## Decision
   What we chose, plus the options rejected and why, one line each.

   ## Consequences
   What this makes easier or harder.
   ```
3. Add a row to the table in `docs/decisions/README.md`. If superseding, change the old record's status to
   `Superseded by NNNN` and update its row.
4. Update `docs/architecture.md` or `docs/product-brief.md` if the decision changes what they say.
