# Content

The text of Bible V2.

- `CHARTER.md` – what Bible V2 teaches and how sources may be changed. Every edit follows it.
- `books/<slug>.json` – one file per V2 book (format in `.claude/skills/edit-scripture/SKILL.md`).
- `books/<slug>.notes.md` – what changed from the sources and why.
- `books/quran.json` – the Quran, verbatim Pickthall (never edited by hand; `scripts/build_quran.py`).
- `LEDGER.md` – generated list of echoes and images already claimed, so books don't repeat each other.
- `sources-index/` – generated unit positions in the sources that have no chapter markers.
- `PLAN-big-books.md` – working plan for the 46 big-text books.

Books are produced with the `edit-scripture` skill.
