---
name: edit-scripture
description: Turn a source scripture into a Bible V2 book through the three editing passes (Sonnet draft, Opus revision, Fable final). Use when creating or revising any Bible V2 book.
---
# Edit a scripture into Bible V2

Bible V2 is a new, original book, not the Bible (see `docs/product-brief.md`). Every edit serves the
charter in `content/CHARTER.md`. If the charter is missing or silent on a question that changes the text,
stop and use the `interview` skill.

## Inputs
- Source texts: `/mnt/project-files/<id>.js` (flat verse arrays; licenses in `docs/sources.md`).
  Use only sources whose edit status is **OK** or **Non-commercial** unless the owner has cleared another.
- One **base** translation per work; other translations of the same work are references for meaning only.

## Output format
`content/books/<book-slug>.json`:
```json
{ "slug": "the-way", "title": "The Way", "sources": ["tao-legge"],
  "chapters": [ { "n": 1, "title": "optional", "verses": ["...", "..."] } ] }
```
Plus `content/books/<book-slug>.notes.md`: a short log of what was cut, merged, added or changed and why
(under ~40 lines; the owner reviews this, so be concrete).

## The passes
Run them in order, one book at a time. Each pass reads the previous output, the charter and the sources.

1. **Draft** (`implementer`, Sonnet). Restructure into chapters and verses, apply the charter: rewrite
   teachings, cut, merge, and add new passages where the charter calls for it. Plain modern English.
   Big strokes; don't polish.
2. **Revision** (`architect`, Opus, then apply its notes). Check the draft against the charter: message
   consistency, contradictions with other V2 books, lost meaning, weak or repetitive passages.
   Fix them in the JSON and update the notes.
3. **Final** (`expert`, Fable). Read the whole book as a reader would. Tighten language and rhythm,
   resolve anything the revision flagged as open. No new structural changes unless something is broken.

After each pass: validate the JSON (`python3 -m json.tool`), commit with the pass name in the subject
(`Draft "The Way" (pass 1)`), and record token cost if known in the notes.

## Rules
- Never present V2 text as a faithful translation of the source, in the text or the app.
- Keep credits for every source used in `sources`; the app shows them.
- Don't edit sources marked "Edits not allowed" without the owner's confirmed permission.
- Read `content/LEDGER.md` first; claim at most 3 new `own` items in your notes' `## Ledger`; never reuse an `own` or
  `retired` item; use a `shared` item at most once.
