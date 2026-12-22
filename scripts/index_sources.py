# Writes content/sources-index/*.json: where each Book of Mormon book/chapter sits in the flat source.
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCES = pathlib.Path("/mnt/project-files")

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
    entries = mormon_index(load("mormon-lds"))
    body = ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in entries.items())
    (out / "mormon-lds.json").write_text("{\n" + body + "\n}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
