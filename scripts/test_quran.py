# Tests scripts/build_quran.py: the Quran book keeps every source verse, unchanged and in order.
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_quran  # noqa: E402

verses = build_quran.load_verses(build_quran.SOURCE)
index = json.loads((build_quran.ROOT / "content/sources-index/quran-pickthall.json").read_text(encoding="utf-8"))
book = build_quran.build(verses, index)
flat = [v for c in book["chapters"] for v in c["verses"]]
assert len(book["chapters"]) == 114
assert flat == verses, "every source verse, unchanged, in order"
assert book["chapters"][111]["verses"][0] == "Say: He is Allah, the One!"
assert book["chapters"][0]["title"] == "Surah 1: Al-Fatihah"
print("test_quran: ok")
