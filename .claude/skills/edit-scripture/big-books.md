# Brief for the 46 big-text books (read with SKILL.md)

- Your source is ONLY `build/slices/<slug>.txt` (one verse per line with a reference). Build it first if missing:
  `python3 -I scripts/slice_sources.py <slug>`. Lines starting with `~` are margin: never use them.
  Hard-limit verses listed in `content/PLAN-big-books.md` are already removed; anything else that breaks a hard
  limit (killing shown as commanded by God, curses on groups, laws against women, racial curses) you cut or rewrite.
- Read `content/LEDGER.md` before writing. Never reuse an `own` or `retired` item; `shared` at most once.
  End your notes with a `## Ledger` section claiming ≤3 new `own` items (`kind | key | where | claim`).
- Your book's sources and scope are in the plan's "Books" list. Output `content/books/<slug>.json` + `.notes.md`
  with the slug without its `bNN-` prefix (e.g. `first-week`) and `"sources"` naming the base(s):
  `web` for Bible books, `quran-pickthall`, `mormon-lds`.
- Names: everyone keeps their real names. God may be called many things; don't invent a single new V2 name.
- Muhammad is never given lines, never depicted, never the butt of a joke. In Quran books the humour falls on the
  narrator. Never mock any tradition or its followers; the joke is the cosmos and the narrator.
- Cut hard: keep roughly 30–50% of the slice. Plain modern English, charter voice, real teaching underneath.
- Parallel agents share the repo: touch only your two files; run no git commands that change state.

## Pass 2 (Opus revision) checklist
- Read CHARTER, SKILL.md, this file, LEDGER, the plan's "Hard-limit handling", then the book, its notes and its slice.
- Re-check every hard limit verse by verse. Resolve each open item in the notes.
- Fix lost meaning against the slice, weak or repetitive verses, jokes that collide with the ledger or a neighbouring book.
- If the draft is under 30% of the slice, add back the strongest missing lines.
- Add `## Pass 2` (≤10 lines) to the notes; keep notes ≤45 lines and `## Ledger` valid.
- Touch only your two files; no git; don't run build_ledger.py. Validate with `python3 -m json.tool`.
- Report in ≤4 lines: what changed, counts, anything left for the final pass.

## Pass 3 (Fable final) checklist
- Read CHARTER, this file, LEDGER, then the book and its notes (all sections). Use the slice only to settle a doubt.
- Read the whole book as a reader would, aloud in your head. Tighten language and rhythm; cut flab, keep the voice.
- Resolve every item the notes leave for the final pass. No new structure unless something is broken.
- Re-check hard limits once more; when in doubt, cut.
- Add `## Pass 3` (≤6 lines) to the notes; keep notes ≤45 lines and `## Ledger` valid.
- Touch only your two files; no git; don't run build_ledger.py. Validate with `python3 -m json.tool`.
- Report in ≤3 lines: what changed, counts, anything for the owner.
