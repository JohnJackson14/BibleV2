# Checks ledger parsing and collision flags; run `python3 -I scripts/test_ledger.py`.
import importlib.util
import pathlib
import sys
import tempfile

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("ledger", pathlib.Path(__file__).with_name("build_ledger.py"))
ledger = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ledger)

with tempfile.TemporaryDirectory() as tmp:
    books = pathlib.Path(tmp)
    for name in ("a", "b", "c"):
        (books / f"{name}.notes.md").write_text(
            "# n\n- not | a | ledger | line\n## Ledger\n"
            f"joke | Coin | ch.1 | own\nimage | wheel | ch.2 | shared\nnumber | n{name} | ch.3 | own\n"
            + ("image | two-only | ch.4 | shared\n" if name != "c" else "")
            + "## After\nignored\n"
        )
    entries = ledger.read_entries(books)
    assert [e["key"] for e in entries][:3] == ["coin"] * 3
    found = ledger.collisions(entries)
    assert len(found) == 2 and "coin" in found[0] and "wheel" in found[1], found
    (books / "d.notes.md").write_text("## Ledger\njoke | x | y | mine\n")
    try:
        ledger.read_entries(books)
    except ValueError:
        pass
    else:
        raise AssertionError("bad claim accepted")

root = pathlib.Path(__file__).resolve().parent.parent
real = ledger.read_entries(root / "content/books")
assert ledger.collisions(real) == []
assert (root / "content/LEDGER.md").read_text(encoding="utf-8") == ledger.render(real), "run build_ledger.py"
print("ledger tests passed")
