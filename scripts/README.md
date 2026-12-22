# Scripts

Small dev helpers. One script per job, a one-line comment at the top saying what it does,
and a line in the table below.

| Script | What it does |
|---|---|
| `export_md.py <dir>` | Writes every book in `content/books/` as readable Markdown into `<dir>` |
| `index_sources.py` | Writes `content/sources-index/`: Book of Mormon positions in the flat source |
| `slice_sources.py <slug>\|--all` | Writes `build/slices/<slug>.txt` for the big-text books, per `slices.json` |
| `build_ledger.py` | Writes `content/LEDGER.md` from the notes' `## Ledger` sections |
| `edits.py apply <book> <edits>` / `extract <book> <edits\|3,9>` | Applies a pass's edit list to a book; prints the chapters flagged for the final pass |
| `batch_passes.py build\|submit\|collect` | Sends the editing passes for many books through the Message Batches API (needs `pip install anthropic` and a key) |
| `test_index.py`, `test_slices.py`, `test_ledger.py`, `test_edits.py`, `test_batch_passes.py` | Tests for the scripts above |
