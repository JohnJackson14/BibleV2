# Checks applying edit lists and extracting flagged chapters; run `python3 -I scripts/test_edits.py`.
import importlib.util
import pathlib
import sys

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("edits", pathlib.Path(__file__).with_name("edits.py"))
edits = importlib.util.module_from_spec(spec)
spec.loader.exec_module(edits)

BOOK = {"slug": "b", "title": "B", "sources": ["x"], "chapters": [
    {"n": 1, "title": "One", "verses": ["Alpha first.", "Beta second.", "Gamma third."]},
    {"n": 2, "title": "Two", "verses": ["Delta."]},
]}


def fails(edit_list, needle):
    try:
        edits.apply_edits(BOOK, edit_list)
    except edits.EditError as e:
        assert needle in str(e), (needle, str(e))
        return
    raise AssertionError(f"expected failure: {needle}")


# Edits address the original numbering, so they don't shift each other.
out = edits.apply_edits(BOOK, {"book": "b", "edits": [
    {"op": "delete", "chapter": 1, "verse": 1, "was": "alpha"},
    {"op": "replace", "chapter": 1, "verse": 3, "was": "Gamma  third", "text": "Gamma new."},
    {"op": "insert_after", "chapter": 1, "verse": 0, "text": "Zero."},
    {"op": "insert_after", "chapter": 1, "verse": 2, "text": "After beta."},
    {"op": "retitle", "chapter": 2, "title": "Deux"},
]})
assert out["chapters"][0]["verses"] == ["Zero.", "Beta second.", "After beta.", "Gamma new."], out
assert out["chapters"][1] == {"n": 2, "title": "Deux", "verses": ["Delta."]}
assert BOOK["chapters"][0]["verses"][0] == "Alpha first.", "input must not change"

out = edits.apply_edits(BOOK, {"edits": [{"op": "rewrite_chapter", "chapter": 2, "verses": ["New."]}]})
assert out["chapters"][1]["verses"] == ["New."]

fails({"book": "other", "edits": []}, "not 'b'")
fails({"edits": [{"op": "replace", "chapter": 1, "verse": 2, "was": "Gamma", "text": "x"}]}, "does not start")
fails({"edits": [{"op": "delete", "chapter": 1, "verse": 2}]}, "does not start")
fails({"edits": [{"op": "replace", "chapter": 1, "verse": 9, "was": "a", "text": "x"}]}, "out of range")
fails({"edits": [{"op": "replace", "chapter": 7, "verse": 1, "was": "a", "text": "x"}]}, "no such chapter")
fails({"edits": [{"op": "move", "chapter": 1}]}, "unknown op")
fails({"edits": [{"op": "delete", "chapter": 2, "verse": 1, "was": "Delta"}]}, "empty")
fails({"edits": [{"op": "replace", "chapter": 1, "verse": 1, "was": "Alpha", "text": "x"},
                 {"op": "delete", "chapter": 1, "verse": 1, "was": "Alpha"}]}, "already edited")
fails({"edits": [{"op": "rewrite_chapter", "chapter": 1, "verses": ["x"]},
                 {"op": "insert_after", "chapter": 1, "verse": 1, "text": "y"}]}, "cannot be mixed")

ex = edits.extract(BOOK, [2])
assert [c["n"] for c in ex["chapters"]] == [2] and len(ex["outline"]) == 2
try:
    edits.extract(BOOK, [5])
    raise AssertionError("expected failure")
except edits.EditError:
    pass
print("test_edits: ok")
