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
- The Quran is never rewritten (decision 0004): it lives verbatim in `quran.json`. A Quran passage merged into another
  book is quoted from Pickthall word for word. Never mock any tradition or its followers.
- No jokes or comic bits anywhere; God is always "God" (decision 0004).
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

## Tone pass (decision 0004) checklist
- Read CHARTER and decision 0004, then the whole book and its notes.
- Remove every joke, gag, punchline, pun, comic aside, deadpan bit and modern comic image (kettles, buses, receipts,
  parking). Replace with the same insight said straight: ecstatic, urgent, pattern-seeing, ALL-CAPS epiphanies and
  brackets stay. Intense and strange, never funny. Keep every teaching and every hard-limit fix.
- God is "God" everywhere: replace LORD, Yahweh, the Holy One, the Most High, Elohim, Adonai and the like when they name
  God. Keep other people's real names.
- Any Quran passage: replace it with Pickthall's exact words from `content/books/quran.json` (keep "Allah" there).
- Notes: add `## Tone pass` (≤6 lines); turn `## Ledger` jokes into images or echoes, or set the claim (4th field) to `retired`, e.g. `joke | key | ch.3 | retired`; keep the
  format `kind | key | where | claim` and notes ≤45 lines. Touch only your two files; no git; validate with
  `python3 -m json.tool`. Report in ≤3 lines.
