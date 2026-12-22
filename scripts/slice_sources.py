# Writes build/slices/<slug>.txt (one referenced verse per line, hard-limit cuts applied); `--all` prints sizes.
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCES = pathlib.Path("/mnt/project-files")
TABLE = json.loads((ROOT / "scripts/slices.json").read_text(encoding="utf-8"))
MARGIN = 10  # lines of neighbouring text around the outer edges, marked "~", in unmarked sources
REF = re.compile(r"(\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?")


def parse_ref(text):
    """'3', '3-5', '3:2', '3:2-9', '3:2-5:1' -> ((ch, verse), (ch, verse)), inclusive."""
    a, av, b, bv = (int(x) if x else None for x in REF.fullmatch(text).groups())
    if b is None:
        return (a, av or 1), (a, av or 9999)
    if av and bv is None:
        return (a, av), (a, b)
    return (a, av or 1), (b, bv or 9999)


def load_flat(source_id):
    text = (SOURCES / f"{source_id}.js").read_text(encoding="utf-8")
    return json.loads(text[text.index("=[") + 1:].rstrip().rstrip(";"))


def load_index(source_id):
    return json.loads((ROOT / f"content/sources-index/{source_id}.json").read_text(encoding="utf-8"))


def web_lines(spec):
    code, _, ref = spec.partition(" ")
    book = json.loads((SOURCES / f"sources-structured/web/{code}.json").read_text(encoding="utf-8"))
    start, end = parse_ref(ref) if ref else ((1, 1), (9999, 9999))
    cuts = [(c.split()[0], parse_ref(c.split()[1])) for c in TABLE["cut_web"]]
    cuts = [span for cut_code, span in cuts if cut_code == code]
    out = []
    for chapter in book["chapters"]:
        for number, text in enumerate(chapter["verses"], 1):
            at = (chapter["n"], number)
            if start <= at <= end and text.strip() and not any(a <= at <= b for a, b in cuts):
                out.append(f"{code} {at[0]}:{at[1]} {text}")
    assert out, spec
    return out


class Flat:
    """A marker-less source plus its index: turns line positions into references and applies cuts."""

    def __init__(self, kind):
        self.kind = kind
        source_id = {"q": "quran-pickthall", "bom": "mormon-lds"}[kind]
        self.verses = load_flat(source_id)
        self.index = load_index(source_id)
        offsets = TABLE["quran_verse_offset"]
        self.refs = [None] * len(self.verses)
        for unit, (start, end) in self.index.items():
            if kind == "bom" and " " not in unit:
                continue  # whole-book entries overlap the chapter entries
            for i in range(start, end + 1):
                verse = i - start + 1 + offsets.get(unit, 0) if kind == "q" else i - start + 1
                self.refs[i] = (f"Q{unit}:" if kind == "q" else f"{unit}:") + str(verse)
        self.cut = set()
        if kind == "q":
            for a, b, prefix in TABLE["cut_quran"]:
                assert self.verses[a].startswith(prefix), (a, prefix, self.verses[a][:40])
                self.cut.update(range(a, b + 1))
        else:
            wanted = set()
            for item in TABLE["cut_bom"]:
                chapter, _, verses = item.partition(":")
                first, _, last = verses.partition("-")
                wanted.update(f"{chapter}:{v}" for v in range(int(first), int(last or first) + 1))
            assert wanted <= set(self.refs), wanted - set(self.refs)
            pattern = re.compile(TABLE["cut_bom_pattern"])
            self.cut = {i for i, v in enumerate(self.verses) if self.refs[i] in wanted or pattern.search(v)}

    def span(self, spec):
        """Line positions for a spec, and whether it is a whole unit (so it gets a margin)."""
        if self.kind == "q":
            if spec.count(":"):
                surah, verses = spec.split(":")
                first, _, last = verses.partition("-")
                start = self.index[surah][0] - TABLE["quran_verse_offset"].get(surah, 0) - 1
                return range(start + int(first), start + int(last or first) + 1), False
            first, _, last = spec.partition("-")
            return range(self.index[first][0], self.index[last or first][1] + 1), True
        book, _, chapters = spec.partition(" ")
        if not chapters:
            return range(self.index[book][0], self.index[book][1] + 1), True
        first, _, last = chapters.partition("-")
        return range(self.index[f"{book} {first}"][0], self.index[f"{book} {last or first}"][1] + 1), True

    def lines(self, positions, mark=""):
        return [f"{mark}{self.refs[i]} {self.verses[i]}" for i in positions if i not in self.cut]


def build(slug, flats):
    specs = [s.split(":", 1) for s in TABLE["slices"][slug]]
    picked = {}
    for kind, spec in specs:
        if kind != "web":
            flats.setdefault(kind, Flat(kind))
            picked.setdefault(kind, []).append(flats[kind].span(spec))
    margins = {}
    for kind, spans in picked.items():
        whole = [s for s, is_whole in spans if is_whole]
        if len(whole) != len(spans):
            continue  # hand-picked verses: neighbours are exactly what was left out
        used = {i for s, _ in spans for i in s}
        lo, hi = min(s.start for s in whole), max(s.stop for s in whole)
        before = [i for i in range(max(0, lo - MARGIN), lo) if i not in used]
        after = [i for i in range(hi, min(len(flats[kind].verses), hi + MARGIN)) if i not in used]
        margins[kind] = (before, after)

    out = []
    done = {}
    for kind, spec in specs:
        if kind == "web":
            out += web_lines(spec)
            continue
        flat = flats[kind]
        n = done[kind] = done.get(kind, 0) + 1
        before, after = margins.get(kind, ([], []))
        if n == 1:
            out += flat.lines(before, "~ ")
        out += flat.lines(picked[kind][n - 1][0])
        if n == len(picked[kind]):
            out += flat.lines(after, "~ ")

    path = ROOT / "build/slices" / f"{slug}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return path


def main(args):
    if len(args) != 1 or (args[0] != "--all" and args[0] not in TABLE["slices"]):
        sys.exit("usage: slice_sources.py <slug>|--all\n" + " ".join(TABLE["slices"]))
    flats = {}
    slugs = TABLE["slices"] if args[0] == "--all" else args
    total = 0
    for slug in slugs:
        size = build(slug, flats).stat().st_size
        total += size
        print(f"{slug:<22}{size / 1024:7.0f} KB")
    if args[0] == "--all":
        print(f"{'total':<22}{total / 1024:7.0f} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
