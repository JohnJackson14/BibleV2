# Checks batch request building and reply parsing offline (no API calls); run `python3 -I scripts/test_batch_passes.py`.
import importlib.util
import json
import pathlib
import sys
import tempfile

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("batch", pathlib.Path(__file__).with_name("batch_passes.py"))
batch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(batch)

BOOK = {"slug": "comfort", "title": "Comfort", "sources": ["web"], "chapters": [
    {"n": 1, "title": "A", "verses": ["One.", "Two."]},
    {"n": 2, "title": "B", "verses": ["Three."]},
]}

with tempfile.TemporaryDirectory() as tmp:
    root = pathlib.Path(tmp)
    (root / "content/books").mkdir(parents=True)
    (root / "build/slices").mkdir(parents=True)
    (root / "build/edits").mkdir(parents=True)
    (root / "content/CHARTER.md").write_text("Be kind.", encoding="utf-8")
    (root / "content/books/comfort.json").write_text(json.dumps(BOOK), encoding="utf-8")
    (root / "build/slices/b17-comfort.txt").write_text("ISA 40:1 Comfort ye", encoding="utf-8")
    batch.ROOT, batch.BUILD = root, root / "build"

    r = batch.build_request("draft", "comfort")
    p = r["params"]
    assert r["custom_id"] == "comfort" and p["model"] == "claude-sonnet-5-5"
    assert "ISA 40:1" in p["messages"][0]["content"] and "Be kind." in p["system"][0]["text"]
    assert p["system"][0]["cache_control"] == {"type": "ephemeral"}

    r = batch.build_request("revision", "comfort")
    assert r["params"]["model"] == "claude-opus-5-5" and '"verses"' in r["params"]["messages"][0]["content"]
    assert "flag_for_final" in r["params"]["system"][0]["text"]

    # Final pass: only flagged chapters; nothing flagged means no request.
    (root / "build/edits/comfort.revision.json").write_text(json.dumps({"flag_for_final": [2]}))
    content = batch.build_request("final", "comfort")["params"]["messages"][0]["content"]
    assert "Three." in content and "One." not in content
    assert batch.build_request("final", "comfort")["params"]["model"] == "claude-fable-5-2"
    (root / "build/edits/comfort.revision.json").write_text(json.dumps({"flag_for_final": []}))
    assert batch.build_request("final", "comfort") is None

    reply = {"stop_reason": "end_turn", "content": [{"type": "thinking", "thinking": ""}, {"type": "text", "text":
             '```json\n{"edits": [{"op": "replace", "chapter": 1, "verse": 2, "was": "Two", "text": "2."}],'
             ' "flag_for_final": [1]}\n```'}]}
    data = batch.parse_reply("revision", "comfort", reply)
    assert data["book"] == "comfort" and data["pass"] == "revision" and data["flag_for_final"] == [1]

    for bad in ({"stop_reason": "refusal", "content": []}, {"stop_reason": "max_tokens", "content": []}):
        try:
            batch.parse_reply("revision", "comfort", bad)
            raise AssertionError("expected failure")
        except ValueError:
            pass
    wrong = {"stop_reason": "end_turn", "content": [{"type": "text", "text":
             '{"edits": [{"op": "delete", "chapter": 1, "verse": 1, "was": "Nope"}]}'}]}
    try:
        batch.parse_reply("final", "comfort", wrong)
        raise AssertionError("expected failure")
    except batch.edits.EditError:
        pass

print("test_batch_passes: ok")
