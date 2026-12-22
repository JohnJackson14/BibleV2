# 0004: Quran unchanged, one name for God, no jokes

- Status: Accepted; its Quran parts are superseded by 0005 (supersedes the "funny" line of the charter's voice)
- Date: 2026-12-22

## Context
After the 46 big-text books were written, the owner answered the open questions: "do one name for god",
"do not rewrite the quran. keep it as is", cross-scripture merges "yes", book order "mixed", and
"do not add jokes or make it comical, keep it schizoid".

## Decision
- **Quran:** one book, `content/books/quran.json`, the Pickthall text verbatim, one chapter per surah, built by
  `scripts/build_quran.py`. No cuts, no narrator. The eight rewritten Quran books are removed. Where another V2 book
  merges a Quran passage (Joseph, Mary, Noah, Hagar), that passage is quoted from Pickthall word for word.
- **God:** every V2 book calls God "God" (not LORD, Yahweh, Elohim, the Holy One, Brahman as a name for God, and so on).
  Quoted Quran text keeps Pickthall's "Allah", because the Quran is kept as is.
- **Voice:** no jokes, gags or comic bits. The schizo voice stays: ecstatic, urgent, pattern-seeing, ALL-CAPS
  epiphanies, brackets. Intense, never comical.
- **Merges** (Joseph + Surah 12, Mary + Surah 19, Noah + Surahs 71/11, Daniel + Revelation) stay. App book order: mixed.
- People keep their real names (Jesus, Moses, Nephi and the rest).

## Consequences
Every non-Quran book needs a tone pass to remove comedy and unify the name of God. The ledger of jokes becomes a ledger
of images and echoes. Hard limits still bind V2's own writing; the verbatim Quran is reproduced, not rewritten.
