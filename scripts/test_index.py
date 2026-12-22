# Checks the Quran and Book of Mormon indexes; run `python3 -I scripts/test_index.py`.
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, "-I", str(ROOT / "scripts/index_sources.py")], check=True)

idx = ROOT / "content/sources-index"
q = json.loads((idx / "quran-pickthall.json").read_text())
m = json.loads((idx / "mormon-lds.json").read_text())
raw = pathlib.Path("/mnt/project-files/quran-pickthall.js").read_text(encoding="utf-8")
verses = json.loads(raw[raw.index("=[") + 1:].rstrip().rstrip(";"))

assert list(q) == [str(n) for n in range(1, 115)]
assert q["1"][0] == 0
assert q["114"] == [6122, 6127]
assert q["109"][0] == 6099
assert all(q[str(n)][1] + 1 == q[str(n + 1)][0] for n in range(1, 114))
assert m["Alma"] == [2473, 4447]
assert m["Moro"][0] == 6436
assert m["1Ne"][0] == 0 and m["Moro"][1] == 6598
assert m["Alma 32"][0] <= m["Alma 32"][1]
assert sum(1 for k in m if " " in k) == 239
for n, (start, end) in q.items():
    print(f"Q{n:<4}{start:>5} {verses[start][:60]}")
print("index tests passed")
