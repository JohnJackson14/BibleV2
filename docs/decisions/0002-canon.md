# 0002: Which sources make up Bible V2

- Status: Accepted
- Date: 2026-12-21

## Context
Editing all 82 source translations (~107 MB) through three model passes would cost thousands of dollars and
mostly repeat itself. The Tao Te Ching pilot showed the pipeline works, so the owner chose what to keep.

## Decision
One base translation per work; other translations are used only to check meaning.

| Work | Base | Scope |
|---|---|---|
| Tao Te Ching | `tao-legge` | Full (done: "The Book of the Unnamed Thing") |
| Hebrew Bible | World English Bible (see 0003) | Full |
| New Testament | World English Bible (public domain, to add) | Full |
| Quran | `quran-pickthall` | Full |
| Book of Mormon | `mormon-lds` | Full |
| Analects | `analects-legge` | Full |
| Dhammapada | `dhammapada-sujato` | Full |
| Bhagavad Gita | `gita-besant` | Full |
| Upanishads | `upanishads-muller` | Full |
| Talmud | `talmud-mishnah-sefaria` | Pirkei Avot only |
| Vedas | `vedas-rigveda-griffith` | Selected hymns |
| Avesta | `avesta-gathas-moulton` | Gathas only |
| Pali Canon | `palicanon-soma-thig` | Therigatha only |
| Guru Granth Sahib | `granth-macauliffe` | Selections (full file) |
| Bahá'í Writings | `bahai-hidden-words`, `bahai-seven-valleys` | These two only |

Rejected: everything (~$1,500+, weeks); highlights only (drops most of the Bible and Quran).

## Consequences
About 7.5 MB of source, roughly $500–750 in model usage. Cut material can be added later as new books.
