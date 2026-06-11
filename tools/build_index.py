#!/usr/bin/env python3
"""Render the volume index tables in README.md from tools/manifest.json
(between the INDEX:START / INDEX:END markers)."""

import json
import re
from pathlib import Path

DST = Path(__file__).resolve().parent.parent
README = DST / "README.md"


def label(e):
    s = f"Volume {e['volume']}"
    if e["part"]:
        s += f", Part {e['part']}"
    if e["supplement"]:
        s += " (Supplement)"
    return s


def table(entries):
    rows = ["| Volume | Period covered | File | PDF pages |",
            "|---|---|---|---|"]
    for e in entries:
        rows.append(f"| {label(e)} | {e['period_covered'] or ''} "
                    f"| [{Path(e['md']).name}]({e['md'].replace(' ', '%20')}) "
                    f"| {e['pdf_pages']} |")
    return "\n".join(rows)


def main():
    manifest = json.loads((DST / "tools" / "manifest.json").read_text())
    first = [e for e in manifest if e["series"] == 1]
    second = [e for e in manifest if e["series"] == 2]
    pages = sum(e["pdf_pages"] for e in manifest)
    chars = sum(e["chars"] for e in manifest)

    block = (
        f"<!-- INDEX:START -->\n"
        f"**{len(manifest)} files · {pages:,} PDF pages · "
        f"{chars / 1e6:.0f} million characters of text**\n\n"
        f"### First Series ({len(first)} volumes)\n\n{table(first)}\n\n"
        f"### Second Series ({len(second)} files)\n\n{table(second)}\n"
        f"<!-- INDEX:END -->"
    )

    text = README.read_text(encoding="utf-8")
    text = re.sub(r"<!-- INDEX:START -->.*<!-- INDEX:END -->", block,
                  text, flags=re.S)
    README.write_text(text, encoding="utf-8")
    print(f"README index rebuilt: {len(first)} + {len(second)} entries")


if __name__ == "__main__":
    main()
