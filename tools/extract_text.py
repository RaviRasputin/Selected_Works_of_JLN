#!/usr/bin/env python3
"""Extract full text from the Selected Works of Jawaharlal Nehru PDF volumes
into one Markdown file per volume, with YAML frontmatter and per-page markers.

Source PDFs:  SWJLN <series>.<volume>[.<part>][(s)].pdf   (s) = supplement
Output:       first_series/SWJLN_S1_V01.md, second_series/SWJLN_S2_V40.md, ...

Usage:
    python3 extract_text.py [--force] [filename filter ...]

A JSON manifest (tools/manifest.json) records page counts, detected period
covered, and extraction stats for every volume; the README index is built
from it.
"""

import json
import logging
import re
import sys
import time
from datetime import date
from multiprocessing import Pool
from pathlib import Path

import pypdf
from pypdf import PdfReader

SRC = Path("/Users/ravikumar/Library/CloudStorage/OneDrive-Personal/SWJLN")
DST = Path("/Users/ravikumar/Library/CloudStorage/OneDrive-Personal/Selected_Works_of_JLN")

logging.getLogger("pypdf").setLevel(logging.ERROR)

FNAME_RE = re.compile(r"SWJLN (\d)\.(\d+)(?:\.(\d))?(\(s\))?\.pdf$")

SERIES_NAME = {1: "First Series", 2: "Second Series"}


def parse_name(pdf_name: str):
    m = FNAME_RE.match(pdf_name)
    if not m:
        return None
    series, vol = int(m.group(1)), int(m.group(2))
    part = int(m.group(3)) if m.group(3) else None
    supplement = m.group(4) is not None
    return series, vol, part, supplement


def out_path(series, vol, part, supplement) -> Path:
    sub = "first_series" if series == 1 else "second_series"
    name = f"SWJLN_S{series}_V{vol:02d}"
    if part:
        name += f"_Part{part}"
    if supplement:
        name += "_Supplement"
    return DST / sub / f"{name}.md"


def clean(txt: str) -> str:
    txt = txt.replace("\x00", "").replace("\r\n", "\n").replace("\r", "\n")
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    return txt.strip()


def convert(pdf_name: str):
    t0 = time.time()
    series, vol, part, supplement = parse_name(pdf_name)
    md_file = out_path(series, vol, part, supplement)

    title = f"Selected Works of Jawaharlal Nehru — {SERIES_NAME[series]}, Volume {vol}"
    if part:
        title += f", Part {part}"
    if supplement:
        title += " (Supplement)"

    reader = PdfReader(SRC / pdf_name)
    n_pages = len(reader.pages)
    pages_text, empty = [], 0
    for pg in reader.pages:
        try:
            t = pg.extract_text() or ""
        except Exception:
            t = ""
        t = clean(t)
        if not t:
            empty += 1
        pages_text.append(t)

    fm = [
        "---",
        f'title: "{title}"',
        f"series: {series}",
        f'series_name: "{SERIES_NAME[series]}"',
        f"volume: {vol}",
    ]
    if part:
        fm.append(f"part: {part}")
    if supplement:
        fm.append("supplement: true")
    # period_covered is added afterwards by add_periods.py
    fm += [
        f'source_pdf: "{pdf_name}"',
        f"pdf_pages: {n_pages}",
        f'extracted_with: "pypdf {pypdf.__version__}"',
        f'extraction_date: "{date.today().isoformat()}"',
        'note: "Machine-extracted text; OCR errors may be present. '
        'Page markers are PDF page positions, not printed book page numbers."',
        "---",
    ]

    body = [f"\n# {title}\n"]
    for i, t in enumerate(pages_text, 1):
        if not t:
            continue
        body.append(f"\n### [PDF p. {i}]\n")
        body.append(t + "\n")

    md = "\n".join(fm) + "\n".join(body)
    md_file.write_text(md, encoding="utf-8")

    return {
        "pdf": pdf_name,
        "md": str(md_file.relative_to(DST)),
        "series": series,
        "volume": vol,
        "part": part,
        "supplement": supplement,
        "pdf_pages": n_pages,
        "empty_pages": empty,
        "period_covered": None,  # filled in by add_periods.py
        "chars": sum(len(t) for t in pages_text),
        "md_bytes": md_file.stat().st_size,
        "seconds": round(time.time() - t0, 1),
    }


def main():
    args = [a for a in sys.argv[1:] if a != "--force"]
    force = "--force" in sys.argv[1:]

    pdfs = sorted(p.name for p in SRC.glob("SWJLN *.pdf") if parse_name(p.name))
    if args:
        pdfs = [p for p in pdfs if any(a in p for a in args)]
    if not force:
        todo = [p for p in pdfs if not out_path(*parse_name(p)).exists()]
    else:
        todo = pdfs
    print(f"{len(pdfs)} volumes matched, {len(todo)} to extract", flush=True)

    results = []
    if todo:
        with Pool(7) as pool:
            for i, r in enumerate(pool.imap_unordered(convert, todo), 1):
                print(f"[{i}/{len(todo)}] {r['pdf']}: {r['pdf_pages']} pages, "
                      f"{r['chars']:,} chars, {r['empty_pages']} empty, "
                      f"{r['seconds']}s", flush=True)
                results.append(r)

    manifest_file = DST / "tools" / "manifest.json"
    old = {}
    if manifest_file.exists():
        old = {e["pdf"]: e for e in json.loads(manifest_file.read_text())}
    for r in results:
        old[r["pdf"]] = r
    merged = sorted(old.values(),
                    key=lambda e: (e["series"], e["volume"],
                                   e["part"] or 0, e["supplement"]))
    manifest_file.write_text(json.dumps(merged, indent=2))
    print(f"Manifest: {len(merged)} entries -> {manifest_file}", flush=True)


if __name__ == "__main__":
    main()
