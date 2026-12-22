# 0005: The Quran is removed from Bible V2

- Status: Accepted (supersedes the Quran parts of 0002 and 0004)
- Date: 2026-12-22

## Context
Decision 0004 kept the Quran as one verbatim Pickthall book and quoted it word for word inside merged books.
The owner then said: "remove the quran fully".

## Decision
- No Quran book: `content/books/quran.json`, `scripts/build_quran.py` and its test are deleted.
- No Quran text anywhere in V2: no quotes, paraphrases, echoes or surah references. The Joseph, Mary and Noah
  books keep only their Bible material. Quran-derived figures and traditions (Khidr, the "other telling" of the
  sacrifice) are cut too.
- Other scriptures that merely mention Muslims or the Quran in their own words (the Guru Granth in The One Name)
  keep those words: they are that book's text, not the Quran's.
- The Quran sources stay in the owner's uploads but are not used; their index and slice code are removed.
- The rest of 0004 stands: one name for God ("God"), no jokes, merges between the other scriptures, mixed order.

## Consequences
Dreamer, First Week and Carpenter I lose their Quran passages and are rebuilt from their Bible material.
