# Writes content/books/quran.json: the Pickthall Quran, unchanged, one chapter per surah (owner: "keep it as is").
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = pathlib.Path("/mnt/project-files/quran-pickthall.js")
NAMES = """Al-Fatihah|Al-Baqarah|Al-Imran|An-Nisa|Al-Ma'idah|Al-An'am|Al-A'raf|Al-Anfal|At-Tawbah|Yunus|Hud|Yusuf|Ar-Ra'd|Ibrahim|Al-Hijr|An-Nahl|Al-Isra|Al-Kahf|Maryam|Ta-Ha|Al-Anbiya|Al-Hajj|Al-Mu'minun|An-Nur|Al-Furqan|Ash-Shu'ara|An-Naml|Al-Qasas|Al-Ankabut|Ar-Rum|Luqman|As-Sajdah|Al-Ahzab|Saba|Fatir|Ya-Sin|As-Saffat|Sad|Az-Zumar|Ghafir|Fussilat|Ash-Shura|Az-Zukhruf|Ad-Dukhan|Al-Jathiyah|Al-Ahqaf|Muhammad|Al-Fath|Al-Hujurat|Qaf|Adh-Dhariyat|At-Tur|An-Najm|Al-Qamar|Ar-Rahman|Al-Waqi'ah|Al-Hadid|Al-Mujadilah|Al-Hashr|Al-Mumtahanah|As-Saff|Al-Jumu'ah|Al-Munafiqun|At-Taghabun|At-Talaq|At-Tahrim|Al-Mulk|Al-Qalam|Al-Haqqah|Al-Ma'arij|Nuh|Al-Jinn|Al-Muzzammil|Al-Muddaththir|Al-Qiyamah|Al-Insan|Al-Mursalat|An-Naba|An-Nazi'at|Abasa|At-Takwir|Al-Infitar|Al-Mutaffifin|Al-Inshiqaq|Al-Buruj|At-Tariq|Al-A'la|Al-Ghashiyah|Al-Fajr|Al-Balad|Ash-Shams|Al-Layl|Ad-Duha|Ash-Sharh|At-Tin|Al-Alaq|Al-Qadr|Al-Bayyinah|Az-Zalzalah|Al-Adiyat|Al-Qari'ah|At-Takathur|Al-Asr|Al-Humazah|Al-Fil|Quraysh|Al-Ma'un|Al-Kawthar|Al-Kafirun|An-Nasr|Al-Masad|Al-Ikhlas|Al-Falaq|An-Nas""".split("|")


def load_verses(path):
    text = path.read_text(encoding="utf-8")
    start = text.index("=[") + 1
    end = text.rindex("]") + 1
    return json.loads(text[start:end])


def build(verses, index):
    assert len(NAMES) == 114 and len(index) == 114
    chapters = []
    for n in range(1, 115):
        lo, hi = index[str(n)]
        chapters.append({"n": n, "title": f"Surah {n}: {NAMES[n - 1]}", "verses": verses[lo:hi + 1]})
    return {"slug": "quran", "title": "The Quran", "sources": ["quran-pickthall"], "verbatim": True,
            "chapters": chapters}


def main():
    verses = load_verses(SOURCE)
    index = json.loads((ROOT / "content/sources-index/quran-pickthall.json").read_text(encoding="utf-8"))
    book = build(verses, index)
    out = ROOT / "content/books/quran.json"
    out.write_text(json.dumps(book, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    total = sum(len(c["verses"]) for c in book["chapters"])
    print(f"wrote {out.relative_to(ROOT)}: 114 surahs, {total} verses of {len(verses)} in the source")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print("Usage: python3 -I scripts/build_quran.py  (no arguments)")
        sys.exit(0)
    main()
