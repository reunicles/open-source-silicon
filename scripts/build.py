#!/usr/bin/env python3
"""Render data/catalog.csv into the Markdown tables under catalog/, and the
latest AI-built table and category index in README.md. Standard library only:
python3 scripts/build.py"""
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


def description(r):
    note = f" (AI-built: {r['ai_built']})" if r["ai_built"] else ""
    return cell(r["description"] + note)


def newest_first(rows):
    """AI-built, then started since 2025, then established, then dormant.

    Sorting is stable, so established projects keep their order in the CSV.
    """
    def rank(r):
        if r["started"]:
            return 0 if r["ai_built"] else 1
        dormant = "archived" in r["maturity"] or "last push" in r["maturity"]
        proven = r["maturity"].startswith(("Production", "Silicon-proven"))
        return 3 if dormant and not proven else 2

    return sorted(sorted(rows, key=lambda r: r["started"], reverse=True), key=rank)


def replace_block(text, name, body):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    return re.sub(f"{start}.*{end}", lambda _: f"{start}\n{body}{end}", text, flags=re.S)


def table(rows):
    return HEADER + "".join(
        f"| {r['type']} | {cell(r['name'])} | {description(r)} | {r['maturity']} "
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
            page.append(f"\n## {section}\n\n{table(newest_first(items))}")
        (ROOT / "catalog" / f"{slug}.md").write_text("".join(page))
        index.append(f"| [{title}](catalog/{slug}.md) | {len(group)} | {'; '.join(sections)} |\n")
    readme = ROOT / "README.md"
    ai_built = {r["link"]: r for r in newest_first(rows) if r["ai_built"]}
    text = replace_block(readme.read_text(), "latest", table(ai_built.values()))
    readme.write_text(replace_block(text, "index", "".join(index)))
    print(f"{len(rows)} entries, {len({r['link'] for r in rows})} distinct links")


if __name__ == "__main__":
    main()
