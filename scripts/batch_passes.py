# Runs the edit-scripture passes through the Message Batches API (50% off): build requests, submit, collect results.
"""Usage:
  batch_passes.py build <draft|revision|final> <slug>...   -> build/batch/<pass>.jsonl
  batch_passes.py submit build/batch/<pass>.jsonl           -> prints and saves the batch id (needs `anthropic`, a key)
  batch_passes.py collect <batch_id> <pass>                 -> build/drafts/<slug>.json or build/edits/<slug>.<pass>.json

Revision and final passes return edit lists (format in scripts/edits.py), not whole books. The final pass reads only
the chapters the revision flagged. Apply results with `scripts/edits.py apply`, then review and commit as usual.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import edits  # noqa: E402

PASSES = {
    "draft": {"model": "claude-sonnet-5-5", "effort": "medium", "max_tokens": 64000},
    "revision": {"model": "claude-opus-5-5", "effort": "high", "max_tokens": 32000},
    "final": {"model": "claude-fable-5-2", "effort": "high", "max_tokens": 32000},
}

EDIT_FORMAT = edits.__doc__.split("Verse numbers")[0].strip()

INSTRUCTIONS = {
    "draft": (
        "Pass 1, draft. Turn the source below into one Bible V2 book. Restructure into chapters and verses and apply "
        "the charter: rewrite teachings, cut, merge, add new passages where it calls for it. Big strokes; don't polish. "
        'Reply with only the book as JSON: {"slug", "title", "sources", "chapters": [{"n", "title", "verses": [...]}]}.'
    ),
    "revision": (
        "Pass 2, revision. Check the draft against the charter: message consistency, lost meaning, weak or repetitive "
        "passages, anything the content rules forbid. Do NOT return the book. Reply with only an edit list as JSON, "
        "in this format, and list in flag_for_final every chapter whose language or rhythm still needs a final read "
        "(leave out chapters that are done):\n\n" + EDIT_FORMAT
    ),
    "final": (
        "Pass 3, final. You get only the chapters the revision flagged, plus an outline of the whole book. Read them as "
        "a reader would; tighten language and rhythm and resolve what was flagged. No structural changes unless "
        "something is broken. Do NOT return the chapters. Reply with only an edit list as JSON in this format "
        "(no flag_for_final):\n\n" + EDIT_FORMAT
    ),
}


def system_blocks(pass_name):
    charter = (ROOT / "content/CHARTER.md").read_text(encoding="utf-8")
    text = (
        "You edit Bible V2, a new, original book. It is not the Bible or a translation of any source; never present it "
        "as one.\n\n# Charter\n\n" + charter + "\n\n# This pass\n\n" + INSTRUCTIONS[pass_name]
    )
    # Same text for every request in a pass, so the cache serves it after the first request.
    return [{"type": "text", "text": text, "cache_control": {"type": "ephemeral"}}]


def find_slice(slug):
    slices = BUILD / "slices"
    hits = [p for p in slices.glob("*.txt") if p.stem == slug or p.stem.endswith("-" + slug)]
    if len(hits) != 1:
        raise SystemExit(f"{slug}: need exactly one build/slices/*{slug}.txt (run slice_sources.py), found {len(hits)}")
    return hits[0].read_text(encoding="utf-8")


def read_book(slug):
    return json.loads((ROOT / "content/books" / f"{slug}.json").read_text(encoding="utf-8"))


def user_content(pass_name, slug):
    if pass_name == "draft":
        return f"Book slug: {slug}\n\n# Source\n\n{find_slice(slug)}"
    book = read_book(slug)
    if pass_name == "revision":
        return (f"# Source\n\n{find_slice(slug)}\n\n# Draft\n\n"
                + json.dumps(book, ensure_ascii=False))
    flags_path = BUILD / "edits" / f"{slug}.revision.json"
    flags = json.loads(flags_path.read_text(encoding="utf-8")).get("flag_for_final", [])
    if not flags:
        return None  # nothing flagged: the final pass skips this book
    return "# Flagged chapters\n\n" + json.dumps(edits.extract(book, flags), ensure_ascii=False)


def build_request(pass_name, slug):
    content = user_content(pass_name, slug)
    if content is None:
        return None
    cfg = PASSES[pass_name]
    return {
        "custom_id": slug,
        "params": {
            "model": cfg["model"],
            "max_tokens": cfg["max_tokens"],
            "output_config": {"effort": cfg["effort"]},
            "system": system_blocks(pass_name),
            "messages": [{"role": "user", "content": content}],
        },
    }


def parse_reply(pass_name, slug, message):
    """message: a dict with stop_reason and content blocks. Returns the parsed JSON or raises ValueError."""
    if message.get("stop_reason") != "end_turn":
        raise ValueError(f"{slug}: stopped with {message.get('stop_reason')}")
    text = "".join(b.get("text", "") for b in message.get("content", []) if b.get("type") == "text").strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    data = json.loads(text)
    if pass_name == "draft":
        if not data.get("chapters"):
            raise ValueError(f"{slug}: draft has no chapters")
    else:
        data.setdefault("book", slug)
        data["pass"] = pass_name
        edits.apply_edits(read_book(slug), data)  # dry run: rejects edits that don't fit the book
    return data


def output_path(pass_name, slug):
    if pass_name == "draft":
        return BUILD / "drafts" / f"{slug}.json"
    return BUILD / "edits" / f"{slug}.{pass_name}.json"


def main(argv):
    if len(argv) >= 3 and argv[0] == "build" and argv[1] in PASSES:
        reqs, skipped = [], []
        for slug in argv[2:]:
            r = build_request(argv[1], slug)
            (reqs.append(r) if r else skipped.append(slug))
        out = BUILD / "batch" / f"{argv[1]}.jsonl"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in reqs), encoding="utf-8")
        print(f"{len(reqs)} requests -> {out.relative_to(ROOT)}" + (f"; nothing flagged: {skipped}" if skipped else ""))
        return 0
    if len(argv) == 2 and argv[0] == "submit":
        import anthropic
        path = pathlib.Path(argv[1])
        reqs = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        batch = anthropic.Anthropic().messages.batches.create(requests=reqs)
        path.with_suffix(".id").write_text(batch.id + "\n")
        print(batch.id)
        return 0
    if len(argv) == 3 and argv[0] == "collect" and argv[2] in PASSES:
        import anthropic
        client = anthropic.Anthropic()
        status = client.messages.batches.retrieve(argv[1]).processing_status
        if status != "ended":
            print(f"batch is {status}; try again later")
            return 1
        failed = 0
        for res in client.messages.batches.results(argv[1]):
            slug = res.custom_id
            try:
                if res.result.type != "succeeded":
                    raise ValueError(f"{slug}: {res.result.type}")
                data = parse_reply(argv[2], slug, res.result.message.model_dump())
            except (ValueError, edits.EditError) as err:
                failed += 1
                print(f"FAILED {err}")
                continue
            out = output_path(argv[2], slug)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"ok {out.relative_to(ROOT)}")
        return 1 if failed else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
