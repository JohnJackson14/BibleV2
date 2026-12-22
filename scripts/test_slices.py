# Checks that all 46 slices build and that cuts hold; run `python3 -I scripts/test_slices.py`.
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, "-I", str(ROOT / "scripts/slice_sources.py"), "--all"], check=True)

table = json.loads((ROOT / "scripts/slices.json").read_text())
assert [s[:3] for s in table["slices"]] == [f"b{n:02}" for n in range(1, 47)]
text = {s: (ROOT / f"build/slices/{s}.txt").read_text().splitlines() for s in table["slices"]}
assert all(text.values())


def refs(slug):
    """References of the slice proper, without the '~' margin lines."""
    return [" ".join(line.split()[:1 if line.startswith("Q") else 2]) for line in text[slug] if line[0] != "~"]


assert refs("b46-oaths")[0] == "Q67:1"
assert refs("b46-oaths")[-1] == "Q114:6"
assert refs("b02-tent-people")[0] == "GEN 12:1"
assert not any(r.startswith("GEN 19:") for r in refs("b02-tent-people"))
assert not any(r.startswith(("NEH 3:", "EZR 2:")) for r in refs("b11-far-country"))
assert all(line[0] != "~" for line in text["b42-thunder"])
assert "JOB 1:1" in refs("b12-whirlwind")
assert "MAT 5:3" in refs("b22-carpenter-1")
assert "1CO 14:34" not in refs("b26-letters-1") and "1CO 14:33" in refs("b26-letters-1")
assert "Alma 32:21" in refs("b35-seed")
assert "1Ne 4:18" not in refs("b30-iron-rod") and "1Ne 4:9" in refs("b30-iron-rod")
assert any("Fasting is prescribed" in line for line in text["b39-opening"])

banned = re.compile(table["cut_bom_pattern"] + "|Men are in charge of women|Take not the Jews and the Christians"
                    "|As for the thief, both male and female|slay the idolaters|His blood be on us|May his blood be on us"
                    "|scourge ye each one|synagogue of Satan|darkness of their skins")
for slug, lines in text.items():
    bad = [line[:80] for line in lines if banned.search(line)]
    assert not bad, (slug, bad)
print("slice tests passed")
