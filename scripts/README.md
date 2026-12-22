# Scripts

Small dev helpers. One script per job, a one-line comment at the top saying what it does,
and a line in the table below.

| Script | What it does |
|---|---|
| `export_md.py <dir>` | Writes every book in `content/books/` as readable Markdown into `<dir>` |
| `index_sources.py` | Writes `content/sources-index/`: surah and Book of Mormon positions in the flat sources |
| `slice_sources.py <slug>\|--all` | Writes `build/slices/<slug>.txt` for the big-text books, per `slices.json` |
| `build_ledger.py` | Writes `content/LEDGER.md` from the notes' `## Ledger` sections |
| `build_quran.py` | Writes `content/books/quran.json`: the Pickthall Quran, verbatim, one chapter per surah |
| `test_index.py`, `test_slices.py`, `test_ledger.py`, `test_quran.py` | Tests for the scripts above |
