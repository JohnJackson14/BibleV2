# Applies a pass's edit list to a book (`apply`) and extracts the chapters flagged for the final pass (`extract`).
"""Edit-list format (one JSON file per book per pass, e.g. build/edits/<slug>.revision.json):

{
  "book": "the-way",
  "pass": "revision",                      # or "final"
  "edits": [
    {"op": "replace", "chapter": 3, "verse": 2, "was": "first words of the old verse", "text": "new verse"},
    {"op": "insert_after", "chapter": 3, "verse": 2, "text": "new verse"},   # verse 0 = before verse 1
    {"op": "delete", "chapter": 3, "verse": 4, "was": "first words"},
    {"op": "retitle", "chapter": 3, "title": "New Title"},
    {"op": "rewrite_chapter", "chapter": 9, "verses": ["...", "..."]}
  ],
  "flag_for_final": [3, 9],                # revision only: chapters the final pass must read
  "notes": ["one line per change worth telling the owner"]
}

Verse numbers always refer to the book as it was before this edit list, so edits never shift each other.
"was" guards replace/delete: the old verse must start with it, or nothing is applied.
"""
import json
import pathlib
import sys

OPS = {"replace", "insert_after", "delete", "retitle", "rewrite_chapter"}


class EditError(ValueError):
    pass


def _norm(s):
    return " ".join(s.split()).casefold()


def apply_edits(book, edit_list):
    """Return a new book dict with every edit applied; raise EditError and change nothing on any bad edit."""
    if edit_list.get("book") not in (None, book["slug"]):
        raise EditError(f"edit list is for {edit_list.get('book')!r}, not {book['slug']!r}")
    chapters = {c["n"]: c for c in book["chapters"]}
    plan = {}  # chapter -> {"replace": {v: text}, "delete": set, "insert": {v: [texts]}, "title": str, "rewrite": list}
    for i, e in enumerate(edit_list.get("edits", [])):
        op, n = e.get("op"), e.get("chapter")
        where = f"edit {i} ({op} ch.{n})"
        if op not in OPS:
            raise EditError(f"{where}: unknown op")
        if n not in chapters:
            raise EditError(f"{where}: no such chapter")
        p = plan.setdefault(n, {"replace": {}, "delete": set(), "insert": {}, "title": None, "rewrite": None})
        verses = chapters[n]["verses"]
        if op == "retitle":
            p["title"] = str(e["title"])
            continue
        if op == "rewrite_chapter":
            if not e.get("verses") or not all(isinstance(v, str) and v.strip() for v in e["verses"]):
                raise EditError(f"{where}: verses must be non-empty strings")
            p["rewrite"] = list(e["verses"])
            continue
        v = e.get("verse")
        lo = 0 if op == "insert_after" else 1
        if not isinstance(v, int) or not lo <= v <= len(verses):
            raise EditError(f"{where}: verse {v!r} out of range 1..{len(verses)}")
        if op in ("replace", "delete"):
            was = e.get("was")
            if not was or not _norm(verses[v - 1]).startswith(_norm(was)):
                raise EditError(f"{where}: verse {v} does not start with {was!r}")
            if v in p["replace"] or v in p["delete"]:
                raise EditError(f"{where}: verse {v} already edited")
        if op in ("replace", "insert_after") and not str(e.get("text", "")).strip():
            raise EditError(f"{where}: empty text")
        if op == "replace":
            p["replace"][v] = e["text"]
        elif op == "delete":
            p["delete"].add(v)
        else:
            p["insert"].setdefault(v, []).append(e["text"])
    for n, p in plan.items():
        if p["rewrite"] is not None and (p["replace"] or p["delete"] or p["insert"]):
            raise EditError(f"ch.{n}: rewrite_chapter cannot be mixed with verse edits")

    out = json.loads(json.dumps(book))
    for c in out["chapters"]:
        p = plan.get(c["n"])
        if not p:
            continue
        if p["title"] is not None:
            c["title"] = p["title"]
        if p["rewrite"] is not None:
            c["verses"] = p["rewrite"]
            continue
        new = list(p["insert"].get(0, []))
        for v, text in enumerate(c["verses"], 1):
            if v not in p["delete"]:
                new.append(p["replace"].get(v, text))
            new.extend(p["insert"].get(v, []))
        if not new:
            raise EditError(f"ch.{c['n']}: edits would leave the chapter empty")
        c["verses"] = new
    return out


def extract(book, chapter_numbers):
    """The flagged chapters plus an outline of the rest, so the final pass reads only what Opus flagged."""
    wanted = set(chapter_numbers)
    missing = wanted - {c["n"] for c in book["chapters"]}
    if missing:
        raise EditError(f"no such chapters: {sorted(missing)}")
    return {
        "slug": book["slug"],
        "title": book["title"],
        "outline": [{"n": c["n"], "title": c.get("title", "")} for c in book["chapters"]],
        "chapters": [c for c in book["chapters"] if c["n"] in wanted],
    }


def main(argv):
    if len(argv) >= 3 and argv[0] == "apply":
        book_path, edits_path = pathlib.Path(argv[1]), pathlib.Path(argv[2])
        book = json.loads(book_path.read_text(encoding="utf-8"))
        edit_list = json.loads(edits_path.read_text(encoding="utf-8"))
        new = apply_edits(book, edit_list)
        book_path.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"applied {len(edit_list.get('edits', []))} edits to {book_path.name}")
        if edit_list.get("flag_for_final"):
            print("flagged for final pass:", ",".join(map(str, edit_list["flag_for_final"])))
        return 0
    if len(argv) == 3 and argv[0] == "extract":
        book = json.loads(pathlib.Path(argv[1]).read_text(encoding="utf-8"))
        arg = argv[2]
        if arg.endswith(".json"):
            nums = json.loads(pathlib.Path(arg).read_text(encoding="utf-8")).get("flag_for_final", [])
        else:
            nums = [int(x) for x in arg.split(",") if x]
        print(json.dumps(extract(book, nums), ensure_ascii=False, indent=2))
        return 0
    print("usage: edits.py apply <book.json> <edits.json> | extract <book.json> <edits.json|3,9,12>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except EditError as err:
        print(f"error: {err}", file=sys.stderr)
        sys.exit(1)
