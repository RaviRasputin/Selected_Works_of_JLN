#!/usr/bin/env python3
"""Post-pass: detect the period covered by each volume from the first pages
of the already-extracted Markdown, and write it into the YAML frontmatter
and tools/manifest.json.

Title pages print the range in several forms, e.g.
    (1 November 1957 – 31 January 1958)
    Volume Forty (1 November – 31 December 1957)
    Volume Fifty (1 – 31 July 1959)
    ... from 1 January to 6 April 1948, covered by this volume ...

Because dust jackets sometimes also advertise the *adjacent* volume's range,
all candidate ranges in the front matter are collected and the most frequent
one wins (the volume's own range normally appears on the cover, the title
page and in the editor's blurb).

Usage: python3 add_periods.py [--redo]   (--redo re-detects all volumes)
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

DST = Path(__file__).resolve().parent.parent
MANIFEST = DST / "tools" / "manifest.json"

MONTH = (r"(?:January|February|March|April|May|June|July|August|"
         r"September|October|November|December)")
DASH = r"\s*[–—-]+\s*"
DAY = r"(?<!\d)\d{1,2}"  # 1-2 digits not preceded by a digit (volume numbers
                         # sometimes run into the date on OCR'd covers)

# priority order: full range, year-once range, "from … to …" blurb,
# day-only range, e.g. "(1 – 31 July 1959)"
PATTERNS = [
    re.compile(rf"({DAY}\s+{MONTH}\s+\d{{4}}){DASH}({DAY}\s+{MONTH}\s+\d{{4}})"),
    re.compile(rf"({DAY}\s+{MONTH}){DASH}({DAY}\s+{MONTH}\s+\d{{4}})"),
    re.compile(rf"from\s+({DAY}\s+{MONTH}(?:\s+\d{{4}})?)\s+(?:to|till)\s+"
               rf"({DAY}\s+{MONTH}\s+\d{{4}})", re.I),
    re.compile(rf"({DAY}){DASH}({DAY}\s+{MONTH}\s+\d{{4}})"),
]

YEAR_RE = re.compile(r"\b(\d{4})\b")
DAY_RE = re.compile(r"(?<!\d)(\d{1,2})\b(?!\d)")

# ranges verified by hand where the cover text is too garbled to parse
# (e.g. vol. 39's cover OCR runs the volume number into the date: "391 August")
MANUAL = {
    "SWJLN 2.39.pdf": "1 August – 31 October 1957",
}


def years_ok(s: str) -> bool:
    return (all(1900 <= int(y) <= 1964 for y in YEAR_RE.findall(s))
            and all(1 <= int(d) <= 31 for d in DAY_RE.findall(s)))


def detect(md_text: str, series: int):
    pages = md_text.split("### [PDF p. ")[1:13]  # first 12 pages
    blob = " ".join(re.sub(r"\s+", " ", p) for p in pages)
    # the day-only form ("1 – 31 July 1959") is printed only on Second Series
    # covers; in First Series front matter it false-positives on event dates
    patterns = PATTERNS if series == 2 else PATTERNS[:3]
    cands = []  # (normalized period, pattern priority, position)
    for prio, pat in enumerate(patterns):
        for m in pat.finditer(blob):
            period = f"{m.group(1).strip()} – {m.group(2).strip()}"
            if years_ok(period):
                cands.append((period, prio, m.start()))
    if not cands:
        return None
    counts = Counter(c[0] for c in cands)
    best = min(cands, key=lambda c: (-counts[c[0]], c[1], c[2]))
    return best[0]


def set_frontmatter(md_file: Path, period):
    text = md_file.read_text(encoding="utf-8")
    head, sep, body = text.partition("\n---\n")  # end of frontmatter
    head = re.sub(r'period_covered: "[^"]*"\n', "", head + "\n")[:-1]
    if period:
        line = f'period_covered: "{period}"'
        head = head.replace("\nsource_pdf:", f"\n{line}\nsource_pdf:")
    md_file.write_text(head + sep + body, encoding="utf-8")


def main():
    redo = "--redo" in sys.argv[1:]
    manifest = json.loads(MANIFEST.read_text())
    found = updated = 0
    for entry in manifest:
        md_file = DST / entry["md"]
        old = entry.get("period_covered")
        if entry["pdf"] in MANUAL:
            period = MANUAL[entry["pdf"]]
            tag = " (manual)"
        elif old and not redo:
            found += 1
            continue
        else:
            period = detect(md_file.read_text(encoding="utf-8"),
                            entry["series"])
            tag = ""
        if period != old:
            set_frontmatter(md_file, period)
            entry["period_covered"] = period
            updated += 1
            print(f"{entry['pdf']}: {old or '(none)'} -> {period}{tag}")
        if period:
            found += 1
    MANIFEST.write_text(json.dumps(manifest, indent=2))
    print(f"\n{found}/{len(manifest)} volumes have a detected period "
          f"({updated} changed)")


if __name__ == "__main__":
    main()
