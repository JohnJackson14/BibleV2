# Export every content/books/*.json to readable Markdown in the given output folder.
import json, sys, pathlib
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for p in sorted(pathlib.Path(__file__).resolve().parent.parent.glob('content/books/*.json')):
    b = json.loads(p.read_text())
    lines = [f"# {b['title']}\n", f"*Bible V2. Sources: {', '.join(b['sources'])}.*\n"]
    for c in b['chapters']:
        lines.append(f"## {c['n']}. {c.get('title', '')}\n")
        lines += [f"**{i}** {v}\n" for i, v in enumerate(c['verses'], 1)]
    (out / f"{p.stem}.md").write_text('\n'.join(lines))
    print(p.stem, len(b['chapters']), sum(len(c['verses']) for c in b['chapters']))
