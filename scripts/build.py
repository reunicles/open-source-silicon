#!/usr/bin/env python3
"""Render data/catalog.csv into the Markdown tables under catalog/ and the
category index in README.md. Standard library only: python3 scripts/build.py"""
import csv
import re
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = "| IP/Tool | Name | Description | Maturity | Link | LicenseType |\n|---|---|---|---|---|---|\n"


def cell(text):
    return text.replace("|", "\\|")


def link(url):
    label = re.sub(r"^https?://(www\.)?(github\.com/)?", "", url).rstrip("/")
    return f"[{label}]({url})"


def table(rows):
    return HEADER + "".join(
        f"| {r['type']} | {cell(r['name'])} | {cell(r['description'])} | {r['maturity']} "
        f"| {link(r['link'])} | {cell(r['license'])} |\n"
        for r in rows
    )


def main():
    with open(ROOT / "data" / "catalog.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    index = ["| Category | Entries | Covers |\n|---|---|---|\n"]
    for (slug, title), group in groupby(rows, key=lambda r: (r["category"], r["category_title"])):
        group = list(group)
        page = [f"# {title}\n\n[Back to index](../README.md) · [Maturity and license terms](../README.md#how-to-read-the-tables)\n"]
        sections = []
        for section, items in groupby(group, key=lambda r: r["section"]):
            sections.append(section)
            page.append(f"\n## {section}\n\n{table(list(items))}")
        (ROOT / "catalog" / f"{slug}.md").write_text("".join(page))
        index.append(f"| [{title}](catalog/{slug}.md) | {len(group)} | {'; '.join(sections)} |\n")
    readme = ROOT / "README.md"
    text = readme.read_text()
    block = f"<!-- index:start -->\n{''.join(index)}<!-- index:end -->"
    readme.write_text(re.sub(r"<!-- index:start -->.*<!-- index:end -->", lambda _: block, text, flags=re.S))
    print(f"{len(rows)} entries, {len({r['link'] for r in rows})} distinct links")


if __name__ == "__main__":
    main()
