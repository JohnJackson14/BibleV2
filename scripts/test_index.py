# Checks the Book of Mormon index; run `python3 -I scripts/test_index.py`.
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, "-I", str(ROOT / "scripts/index_sources.py")], check=True)

idx = ROOT / "content/sources-index"
m = json.loads((idx / "mormon-lds.json").read_text())

assert m["Alma"] == [2473, 4447]
assert m["Moro"][0] == 6436
assert m["1Ne"][0] == 0 and m["Moro"][1] == 6598
assert m["Alma 32"][0] <= m["Alma 32"][1]
assert sum(1 for k in m if " " in k) == 239
print("index tests passed")
