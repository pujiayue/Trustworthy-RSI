#!/usr/bin/env python3
"""Generate the literature explorer assets in an existing gh-pages checkout."""
import argparse
import hashlib
import json
import re
from pathlib import Path

from build_readme import ROOT, clean


def bibtex_record(paper):
    fields = "\n".join(
        f"  {key} = {{{value}}}," for key, value in paper.items()
        if key not in {"ID", "ENTRYTYPE"}
    )
    return f'@{paper["ENTRYTYPE"]}{{{paper["ID"]},\n{fields}\n}}'


def update_html(source, pattern, replacement, expected=1):
    result, count = re.subn(pattern, replacement, source)
    if count != expected:
        raise ValueError(f"Expected {expected} website match(es) for {pattern!r}, found {count}")
    return result


def main(pages, check):
    papers = json.loads((ROOT / "data/papers.json").read_text())
    taxonomy = json.loads((ROOT / "data/taxonomy.json").read_text())
    old_data = (pages / "data.js").read_text()
    old_taxonomy = json.loads(old_data.strip().removeprefix("window.SURVEY_DATA = ").removesuffix(";"))["taxonomy"]
    display_titles = {
        node["id"]: node["title"]
        for chapter in old_taxonomy for node in [chapter, *chapter["subsections"]]
    }
    placements = {}
    for number, chapter in enumerate(taxonomy, 1):
        for node in [chapter, *chapter["subsections"]]:
            node["title"] = display_titles.get(node["id"], node["title"])
            for item in node["papers"]:
                placements.setdefault(item["id"], []).append(
                    {"chapter": number, "section": node["id"], "label": item["label"]}
                )
    records = [
        {
            **paper,
            "title": " ".join(clean(paper["title"]).split()),
            "venue": " ".join(clean(paper.get("booktitle") or paper.get("journal") or
                                   ("arXiv" if paper.get("eprint") else "")).split()),
            "placements": placements.get(paper["ID"], []),
            "bibtex": bibtex_record(paper),
        }
        for paper in papers
    ]
    # Store one paper per line. In future updates, Git diffs show changed records clearly.
    encode = lambda value: json.dumps(value, ensure_ascii=False)
    js = ('window.SURVEY_DATA = {"papers": [\n' +
          ",\n".join(map(encode, records)) + '\n], "taxonomy": ' +
          encode(taxonomy) + "};\n")
    digest = hashlib.sha256(js.encode()).hexdigest()[:12]
    total, classified = len(papers), len(placements)
    html = (pages / "index.html").read_text()
    for pattern, replacement in [
        (r"an explorable library of \d+ references", f"an explorable library of {total} references"),
        (r'<strong>\d+</strong><span>Classified records</span>', f'<strong>{classified}</strong><span>Classified records</span>'),
        (r"Browse \d+ records →", f"Browse {total} records →"),
        (r"Search \d+ bibliography records, including \d+ classified records", f"Search {total} bibliography records, including {classified} classified records"),
        (r"All records <span>\d+</span>", f"All records <span>{total}</span>"),
        (r'src="data\.js(?:\?v=[a-f0-9]+)?"', f'src="data.js?v={digest}"'),
    ]:
        html = update_html(html, pattern, replacement)
    html = update_html(
        html, r'href="assets/references\.bib(?:\?v=[a-f0-9]+)?"',
        f'href="assets/references.bib?v={digest}"', expected=2,
    )
    outputs = {
        "data.js": js.encode(),
        "index.html": html.encode(),
        "assets/references.bib": (ROOT / "bibliography/references.bib").read_bytes(),
    }
    for name, data in outputs.items():
        path = pages / name
        if check:
            if path.read_bytes() != data:
                raise SystemExit(f"Out of sync: {path}")
        else:
            path.write_bytes(data)
    print(f'{"Verified" if check else "Generated"} Pages data: {total} records, {classified} classified.')


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", type=Path, help="Path to the gh-pages checkout")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    main(args.pages, args.check)
