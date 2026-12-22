# Writes content/sources-index/*.json: where each surah and Book of Mormon book/chapter sits in the flat sources.
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCES = pathlib.Path("/mnt/project-files")

# The sources carry no markers. Surah starts were located by reading the text; some Pickthall lines
# (mostly opening letters and repeated refrains) are missing, so standard verse counts do not add up.
SURAH_STARTS = [
    0, 7, 292, 492, 668, 788, 953, 1159, 1234, 1363, 1472, 1595, 1706, 1749, 1801, 1900, 2028, 2139, 2247,
    2345, 2479, 2591, 2669, 2786, 2850, 2927, 3132, 3225, 3311, 3379, 3438, 3471, 3500, 3573, 3627, 3672,
    3753, 3928, 4015, 4090, 4173, 4226, 4278, 4366, 4424, 4459, 4493, 4531, 4560, 4578, 4623, 4683, 4731,
    4793, 4843, 4891, 4986, 5015, 5037, 5061, 5074, 5087, 5098, 5109, 5127, 5139, 5151, 5180, 5232, 5283,
    5327, 5355, 5383, 5403, 5459, 5499, 5530, 5570, 5610, 5656, 5697, 5726, 5745, 5780, 5805, 5827, 5844,
    5863, 5889, 5918, 5938, 5953, 5974, 5985, 5993, 6001, 6020, 6025, 6033, 6041, 6052, 6061, 6068, 6071,
    6080, 6085, 6089, 6096, 6099, 6105, 6108, 6113, 6117, 6122,
]
# First characters of each start, so a changed source file fails loudly instead of shifting every slice.
SURAH_OPENINGS = [
    'In the name of', 'Alif. Lam. Mim', 'Alim. Lam. Mim', 'O mankind! Be ', 'O ye who belie',
    'Praise be to A', 'Alif. Lam. Mim', 'They ask thee ', 'Freedom from o', 'Alif. Lam. Ra.',
    'Alif. Lam. Ra.', 'Alif. Lam. Ra.', 'Alif. Lam. Mim', 'Alif. Lam. Ra.', 'Alif. Lam. Ra.',
    'The commandmen', 'Glorified be H', 'Praise be to A', 'Kaf. Ha. Ya. A', 'We have not re',
    'Their reckonin', 'O mankind! Fea', 'Successful ind', '(Here is) a su', 'Blessed is He ',
    'These are reve', 'Ta. Sin. These', 'We narrate unt', 'Do men imagine', 'The Romans hav',
    'These are reve', 'The revelation', 'O Prophet! Kee', 'Praise be to A', 'Praise be to A',
    'By the wise Qu', 'By those who s', 'Sad. By the re', 'The revelation', 'The revelation',
    'A revelation f', "A'in. Sin. Qaf", 'By the Scriptu', 'By the Scriptu', 'Lo! in the hea',
    'The revelation', 'Those who disb', 'Lo! We have gi', 'O ye who belie', 'Qaf. By the Gl',
    'By those that ', 'And a Scriptur', 'By the Star wh', 'The hour drew ', 'Hath made know',
    'When the event', 'All that is in', 'Allah hath hea', 'All that is in', 'O ye who belie',
    'O ye who belie', 'All that is in', 'When the hypoc', 'All that is in', 'O Prophet! Whe',
    'O Prophet! Why', 'Blessed is He ', 'Nun. By the pe', 'What is the Re', 'A questioner q',
    'Lo! We sent No', 'Say (O Muhamma', 'O thou wrapped', 'O thou envelop', 'Nay, I swear b',
    'Hath there com', 'By the emissar', 'Whereof do the', 'By those who d', 'He frowned and',
    'When the sun i', 'When the heave', 'Woe unto the d', 'When the heave', 'By the heaven,',
    'By the heaven ', 'Praise the nam', 'Hath there com', 'And ten nights', 'Nay, I swear b',
    'By the sun and', 'By the night e', 'By the morning', 'Have We not ca', 'By the fig and',
    'Read: In the n', 'Lo! We reveale', 'Those who disb', 'When Earth is ', 'By the snortin',
    'What is the Ca', 'Rivalry in wor', 'By the declini', 'Woe unto every', 'Hast thou not ',
    'For the taming', 'Hast thou obse', 'Lo! We have gi', 'Say: O disbeli', "When Allah's s",
    'The power of A', 'Say: He is All', 'Say: I seek re', 'Say: I seek re',
]

# Verses per chapter as they appear in this file (standard counts, corrected where the file differs).
MORMON_CHAPTERS = {
    "1Ne": "20 24 31 38 22 6 22 38 6 22 36 23 42 30 36 39 55 25 24 22 26 31",
    "2Ne": "32 30 25 35 34 18 11 25 54 25 8 22 26 6 30 13 25 22 21 34 16 6 22 32 30 33 35 32 14 18 21 9 13",
    "Jacob": "19 35 14 18 77 13 27",
    "Enos": "27",
    "Jarom": "15",
    "Omni": "30",
    "WoM": "18",
    "Mosiah": "18 41 27 30 15 7 33 21 19 22 29 37 35 12 31 15 20 35 29 26 36 16 39 25 24 39 37 20 47",
    "Alma": "33 38 27 20 62 8 27 32 34 32 46 37 31 29 19 21 39 43 36 30 23 35 18 30 17 37 30 14 17 60 38 43 23 41 16 30 47 15 19 26 15 31 54 24 24 41 36 25 30 40 37 40 23 24 35 57 36 41 13 36 21 52 17",
    "Hel": "34 14 37 26 52 41 29 28 41 19 38 26 39 31 17 25",
    "3Ne": "30 19 26 33 26 30 26 25 22 19 41 48 34 27 24 19 25 39 36 45 29 17 14 18 6 21 33 40 9 2",
    "4Ne": "49",
    "Morm": "19 29 22 23 24 22 10 41 37",
    "Ether": "42 25 28 19 6 30 27 26 35 34 23 41 31 31 34",
    "Moro": "4 3 4 3 2 9 48 30 26 34",
}
MORMON_BOOK_STARTS = [0, 618, 1395, 1598, 1625, 1640, 1670, 1688, 2473, 4448, 4945, 5728, 5777, 6004, 6436]


def load(source_id):
    text = (SOURCES / f"{source_id}.js").read_text(encoding="utf-8")
    return json.loads(text[text.index("=[") + 1:].rstrip().rstrip(";"))


def quran_index(verses):
    for start, opening in zip(SURAH_STARTS, SURAH_OPENINGS, strict=True):
        assert verses[start].startswith(opening), (start, opening, verses[start][:40])
    ends = SURAH_STARTS[1:] + [len(verses)]
    return {str(n): [s, e - 1] for n, (s, e) in enumerate(zip(SURAH_STARTS, ends), 1)}


def mormon_index(verses):
    out = {}
    pos = 0
    for (book, counts), start in zip(MORMON_CHAPTERS.items(), MORMON_BOOK_STARTS, strict=True):
        assert pos == start, (book, pos, start)
        for n, count in enumerate(map(int, counts.split()), 1):
            out[f"{book} {n}"] = [pos, pos + count - 1]
            pos += count
        out[book] = [start, pos - 1]
    assert pos == len(verses), (pos, len(verses))
    return out


def main():
    out = ROOT / "content/sources-index"
    out.mkdir(parents=True, exist_ok=True)
    for source_id, build in (("quran-pickthall", quran_index), ("mormon-lds", mormon_index)):
        entries = build(load(source_id))
        body = ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in entries.items())
        (out / f"{source_id}.json").write_text("{\n" + body + "\n}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
