# Selected Works of Jawaharlal Nehru — Full-Text Corpus

A machine-readable, full-text Markdown edition of the **Selected Works of Jawaharlal Nehru (SWJN)** — the collected speeches, writings, letters, notes, cables and interviews of India's first Prime Minister, published by the Jawaharlal Nehru Memorial Fund. One Markdown file per published volume, extracted from the freely distributed PDF volumes, with YAML metadata and per-page markers.

> **Unofficial research corpus.** The text was extracted automatically from the published PDFs for non-commercial scholarly research and text analysis. All rights in the underlying works remain with the **Jawaharlal Nehru Memorial Fund**. Always cite the printed volumes (see [Citing](#citing-the-selected-works)).

This corpus was assembled as primary-source data for research on **India's nuclear policy**, but it is equally usable for any research on Nehru and the political history of modern India.

## About the *Selected Works*

The *Selected Works of Jawaharlal Nehru* is the standard scholarly edition of Nehru's papers, published by the Jawaharlal Nehru Memorial Fund, New Delhi:

- **First Series** — 15 volumes covering Nehru's life and writings from his childhood up to **early September 1946**, edited under the general editorship of S. Gopal.
- **Second Series** — 85 volumes (Volumes 14, 15 and 16 in two parts each, plus a supplement to Volume 66) covering **1 September 1946 to May 1964**, i.e. Nehru's years in government up to his death, edited under the general editorship of S. Gopal and later Madhavan K. Palat.

The volumes reproduce primary documents: public speeches, articles, parliamentary statements, press conferences, correspondence with chief ministers and world leaders, file notings, telegrams and interviews — annotated by the editors.

## Repository structure

```
first_series/    SWJLN_S1_V01.md … SWJLN_S1_V15.md
second_series/   SWJLN_S2_V01.md … SWJLN_S2_V85.md
                 (Volumes 14–16 as *_Part1/_Part2, Volume 66 supplement as *_Supplement)
tools/           extract_text.py   — PDF → Markdown conversion script
                 add_periods.py    — detects each volume's period covered
                 build_index.py    — regenerates the volume index below
                 manifest.json     — per-volume extraction metadata
```

The source PDFs are **not** included in the repository (several exceed GitHub's 100 MB file limit); see [Sources](#sources--attribution) for where to obtain them.

## File format

Each volume file begins with YAML frontmatter:

```yaml
---
title: "Selected Works of Jawaharlal Nehru — Second Series, Volume 40"
series: 2
series_name: "Second Series"
volume: 40
period_covered: "..."        # detected from the volume's front matter, when present
source_pdf: "SWJLN 2.40.pdf"
pdf_pages: 849
extracted_with: "pypdf 6.12.2"
extraction_date: "2026-06-11"
---
```

The body contains the volume's text with a marker for every PDF page:

```markdown
### [PDF p. 384]

384
your Government's viewpoint...
```

**Page markers refer to positions in the PDF file, not to the printed book pages.** The printed page number usually appears in the extracted text at the top of each page (as in the example above), so locating a passage for citation is straightforward.

## Using the corpus

Clone and search locally — every file is plain text:

```bash
# Where does Nehru discuss atomic energy across his premiership?
grep -rin "atomic energy" second_series/ | head

# Search for nuclear-policy themes
grep -rinE "atomic|nuclear|Bhabha|disarmament|test ban|fissionable" second_series/ > nuclear_hits.txt

# Which volumes mention Hiroshima?
grep -ril "Hiroshima" first_series/ second_series/
```

Useful starting search terms for nuclear-policy research: `atomic energy`, `Atomic Energy Commission`, `Bhabha`, `Trombay`, `disarmament`, `test ban`, `nuclear test`, `peaceful uses`, `Hiroshima`, `fissionable`.

Notes for GitHub use:

- Volume files are 1–3 MB, larger than GitHub's ~512 KB Markdown rendering limit, so GitHub shows them via the *raw*/plain view. The intended workflow is to **clone the repo and search locally**, or use GitHub code search.
- The YAML frontmatter is machine-readable — load `tools/manifest.json` for the same metadata across all volumes at once.

## Volume index

Generated from `tools/manifest.json` by `tools/build_index.py`. *Period covered* is auto-detected from each volume's front matter and is left blank where the volume does not print a simple date range.

<!-- INDEX:START -->
**104 files · 74,172 PDF pages · 165 million characters of text**

### First Series (15 volumes)

| Volume | Period covered | File | PDF pages |
|---|---|---|---|
| Volume 1 |  | [SWJLN_S1_V01.md](first_series/SWJLN_S1_V01.md) | 446 |
| Volume 2 |  | [SWJLN_S1_V02.md](first_series/SWJLN_S1_V02.md) | 501 |
| Volume 3 |  | [SWJLN_S1_V03.md](first_series/SWJLN_S1_V03.md) | 480 |
| Volume 4 |  | [SWJLN_S1_V04.md](first_series/SWJLN_S1_V04.md) | 654 |
| Volume 5 |  | [SWJLN_S1_V05.md](first_series/SWJLN_S1_V05.md) | 639 |
| Volume 6 |  | [SWJLN_S1_V06.md](first_series/SWJLN_S1_V06.md) | 558 |
| Volume 7 |  | [SWJLN_S1_V07.md](first_series/SWJLN_S1_V07.md) | 738 |
| Volume 8 |  | [SWJLN_S1_V08.md](first_series/SWJLN_S1_V08.md) | 952 |
| Volume 9 |  | [SWJLN_S1_V09.md](first_series/SWJLN_S1_V09.md) | 747 |
| Volume 10 | 15 July 1939 – 10 March 1940 | [SWJLN_S1_V10.md](first_series/SWJLN_S1_V10.md) | 735 |
| Volume 11 |  | [SWJLN_S1_V11.md](first_series/SWJLN_S1_V11.md) | 872 |
| Volume 12 |  | [SWJLN_S1_V12.md](first_series/SWJLN_S1_V12.md) | 765 |
| Volume 13 | 9 August 1942 – 15 June 1945 | [SWJLN_S1_V13.md](first_series/SWJLN_S1_V13.md) | 785 |
| Volume 14 |  | [SWJLN_S1_V14.md](first_series/SWJLN_S1_V14.md) | 699 |
| Volume 15 | 19 February – 2 September 1946 | [SWJLN_S1_V15.md](first_series/SWJLN_S1_V15.md) | 724 |

### Second Series (89 files)

| Volume | Period covered | File | PDF pages |
|---|---|---|---|
| Volume 1 |  | [SWJLN_S2_V01.md](second_series/SWJLN_S2_V01.md) | 713 |
| Volume 2 |  | [SWJLN_S2_V02.md](second_series/SWJLN_S2_V02.md) | 708 |
| Volume 3 | 2 June – 15 August 1947 | [SWJLN_S2_V03.md](second_series/SWJLN_S2_V03.md) | 573 |
| Volume 4 |  | [SWJLN_S2_V04.md](second_series/SWJLN_S2_V04.md) | 760 |
| Volume 5 | 1 January – 6 April 1948 | [SWJLN_S2_V05.md](second_series/SWJLN_S2_V05.md) | 652 |
| Volume 6 |  | [SWJLN_S2_V06.md](second_series/SWJLN_S2_V06.md) | 605 |
| Volume 7 | 1 July – 5 October 1948 | [SWJLN_S2_V07.md](second_series/SWJLN_S2_V07.md) | 813 |
| Volume 8 |  | [SWJLN_S2_V08.md](second_series/SWJLN_S2_V08.md) | 529 |
| Volume 9 | 20 December 1948 – 15 February 1949 | [SWJLN_S2_V09.md](second_series/SWJLN_S2_V09.md) | 549 |
| Volume 10 | 16 February – 30 April 1949 | [SWJLN_S2_V10.md](second_series/SWJLN_S2_V10.md) | 585 |
| Volume 11 | 1 May – 20 June 1949 | [SWJLN_S2_V11.md](second_series/SWJLN_S2_V11.md) | 476 |
| Volume 12 | 21 June – 15 August 1949 | [SWJLN_S2_V12.md](second_series/SWJLN_S2_V12.md) | 550 |
| Volume 13 | 16 August – 14 November 1949 | [SWJLN_S2_V13.md](second_series/SWJLN_S2_V13.md) | 535 |
| Volume 14, Part 1 | 15 November 1949 – 8 April 1950 | [SWJLN_S2_V14_Part1.md](second_series/SWJLN_S2_V14_Part1.md) | 660 |
| Volume 14, Part 2 | 8 April – 31 July 1950 | [SWJLN_S2_V14_Part2.md](second_series/SWJLN_S2_V14_Part2.md) | 572 |
| Volume 15, Part 1 | 1 August – 25 October 1950 | [SWJLN_S2_V15_Part1.md](second_series/SWJLN_S2_V15_Part1.md) | 635 |
| Volume 15, Part 2 | 26 October 1950 – 28 February 1951 | [SWJLN_S2_V15_Part2.md](second_series/SWJLN_S2_V15_Part2.md) | 741 |
| Volume 16, Part 1 | 1 March 1951 – 30 June 1951 | [SWJLN_S2_V16_Part1.md](second_series/SWJLN_S2_V16_Part1.md) | 714 |
| Volume 16, Part 2 | 1 July 1951 – 31 October 1951 | [SWJLN_S2_V16_Part2.md](second_series/SWJLN_S2_V16_Part2.md) | 834 |
| Volume 17 | 1 November 1951 – 31 March 1952 | [SWJLN_S2_V17.md](second_series/SWJLN_S2_V17.md) | 721 |
| Volume 18 | 1 April – 15 July 1952 | [SWJLN_S2_V18.md](second_series/SWJLN_S2_V18.md) | 735 |
| Volume 19 | 16 July 1952 – 18 October 1952 | [SWJLN_S2_V19.md](second_series/SWJLN_S2_V19.md) | 836 |
| Volume 20 | 19 October 1952 – 31 December 1952 | [SWJLN_S2_V20.md](second_series/SWJLN_S2_V20.md) | 662 |
| Volume 21 | 1 January 1953 – 31 March 1953 | [SWJLN_S2_V21.md](second_series/SWJLN_S2_V21.md) | 690 |
| Volume 22 | 1 April 1953 – 30 June 1953 | [SWJLN_S2_V22.md](second_series/SWJLN_S2_V22.md) | 660 |
| Volume 23 | 1 July – 30 September 1953 | [SWJLN_S2_V23.md](second_series/SWJLN_S2_V23.md) | 678 |
| Volume 24 | 1 October 1953 – 31 January 1954 | [SWJLN_S2_V24.md](second_series/SWJLN_S2_V24.md) | 782 |
| Volume 25 | 1 February – 31 May 1954 | [SWJLN_S2_V25.md](second_series/SWJLN_S2_V25.md) | 652 |
| Volume 26 | 1 June 1954 – 30 September 1954 | [SWJLN_S2_V26.md](second_series/SWJLN_S2_V26.md) | 694 |
| Volume 27 | 1 October 1954 – 31 January 1955 | [SWJLN_S2_V27.md](second_series/SWJLN_S2_V27.md) | 658 |
| Volume 28 | 1 February – 31 May 1955 | [SWJLN_S2_V28.md](second_series/SWJLN_S2_V28.md) | 686 |
| Volume 29 | 1 June 1955 – 31 August 1955 | [SWJLN_S2_V29.md](second_series/SWJLN_S2_V29.md) | 541 |
| Volume 30 | 1 September – 17 November 1955 | [SWJLN_S2_V30.md](second_series/SWJLN_S2_V30.md) | 603 |
| Volume 31 | 18 November 1955 – 31 January 1956 | [SWJLN_S2_V31.md](second_series/SWJLN_S2_V31.md) | 620 |
| Volume 32 | 1 February – 30 April 1956 | [SWJLN_S2_V32.md](second_series/SWJLN_S2_V32.md) | 666 |
| Volume 33 | 1 May – 20 June 1956 | [SWJLN_S2_V33.md](second_series/SWJLN_S2_V33.md) | 668 |
| Volume 34 | 21 June – 31 August 1956 | [SWJLN_S2_V34.md](second_series/SWJLN_S2_V34.md) | 542 |
| Volume 35 | 1 September – 30 November 1956 | [SWJLN_S2_V35.md](second_series/SWJLN_S2_V35.md) | 709 |
| Volume 36 | 1 December 1956 – 21 February 1957 | [SWJLN_S2_V36.md](second_series/SWJLN_S2_V36.md) | 798 |
| Volume 37 | 22 February – 30 April 1957 | [SWJLN_S2_V37.md](second_series/SWJLN_S2_V37.md) | 682 |
| Volume 38 | 1 May – 31 July 1957 | [SWJLN_S2_V38.md](second_series/SWJLN_S2_V38.md) | 915 |
| Volume 39 | 1 August – 31 October 1957 | [SWJLN_S2_V39.md](second_series/SWJLN_S2_V39.md) | 928 |
| Volume 40 | 1 November – 31 December 1957 | [SWJLN_S2_V40.md](second_series/SWJLN_S2_V40.md) | 849 |
| Volume 41 | 1 January – 31 March 1958 | [SWJLN_S2_V41.md](second_series/SWJLN_S2_V41.md) | 991 |
| Volume 42 | 1 April – 30 June 1958 | [SWJLN_S2_V42.md](second_series/SWJLN_S2_V42.md) | 980 |
| Volume 43 | 1 July – 31 August 1958 | [SWJLN_S2_V43.md](second_series/SWJLN_S2_V43.md) | 738 |
| Volume 44 | 1 September – 31 October 1958 | [SWJLN_S2_V44.md](second_series/SWJLN_S2_V44.md) | 782 |
| Volume 45 | 1 November – 31 December 1958 | [SWJLN_S2_V45.md](second_series/SWJLN_S2_V45.md) | 955 |
| Volume 46 | 1 January – 28 February 1959 | [SWJLN_S2_V46.md](second_series/SWJLN_S2_V46.md) | 763 |
| Volume 47 | 1 – 31 March 1959 | [SWJLN_S2_V47.md](second_series/SWJLN_S2_V47.md) | 663 |
| Volume 48 | 1 – 30 April 1959 | [SWJLN_S2_V48.md](second_series/SWJLN_S2_V48.md) | 653 |
| Volume 49 | 1 May – 30 June 1959 | [SWJLN_S2_V49.md](second_series/SWJLN_S2_V49.md) | 793 |
| Volume 50 | 1 – 31 July 1959 | [SWJLN_S2_V50.md](second_series/SWJLN_S2_V50.md) | 365 |
| Volume 51 | 1 – 31 August 1959 | [SWJLN_S2_V51.md](second_series/SWJLN_S2_V51.md) | 733 |
| Volume 52 | 1 – 30 September 1959 | [SWJLN_S2_V52.md](second_series/SWJLN_S2_V52.md) | 367 |
| Volume 53 | 1 – 31 October 1959 | [SWJLN_S2_V53.md](second_series/SWJLN_S2_V53.md) | 608 |
| Volume 54 | 1 – 30 November 1959 | [SWJLN_S2_V54.md](second_series/SWJLN_S2_V54.md) | 728 |
| Volume 55 | 1 – 31 December 1959 | [SWJLN_S2_V55.md](second_series/SWJLN_S2_V55.md) | 524 |
| Volume 56 | 1 – 25 January 1960 | [SWJLN_S2_V56.md](second_series/SWJLN_S2_V56.md) | 486 |
| Volume 57 | 26 January – 28 February 1960 | [SWJLN_S2_V57.md](second_series/SWJLN_S2_V57.md) | 588 |
| Volume 58 | 1 March – 25 March 1960 | [SWJLN_S2_V58.md](second_series/SWJLN_S2_V58.md) | 557 |
| Volume 59 | 26 March – 14 April 1960 | [SWJLN_S2_V59.md](second_series/SWJLN_S2_V59.md) | 535 |
| Volume 60 | 15 April – 31 May 1960 | [SWJLN_S2_V60.md](second_series/SWJLN_S2_V60.md) | 765 |
| Volume 61 | 1 June – 31 July 1960 | [SWJLN_S2_V61.md](second_series/SWJLN_S2_V61.md) | 958 |
| Volume 62 |  | [SWJLN_S2_V62.md](second_series/SWJLN_S2_V62.md) | 716 |
| Volume 63 | 1 September – 31 October 1960 | [SWJLN_S2_V63.md](second_series/SWJLN_S2_V63.md) | 786 |
| Volume 64 | 1 – 30 November 1960 | [SWJLN_S2_V64.md](second_series/SWJLN_S2_V64.md) | 635 |
| Volume 65 | 1 – 31 December 1960 | [SWJLN_S2_V65.md](second_series/SWJLN_S2_V65.md) | 847 |
| Volume 66 | 1 January – 14 February 1961 | [SWJLN_S2_V66.md](second_series/SWJLN_S2_V66.md) | 744 |
| Volume 66 (Supplement) |  | [SWJLN_S2_V66_Supplement.md](second_series/SWJLN_S2_V66_Supplement.md) | 610 |
| Volume 67 | 15 February – 31 March 1961 | [SWJLN_S2_V67.md](second_series/SWJLN_S2_V67.md) | 726 |
| Volume 68 | 1 April – 15 May 1961 | [SWJLN_S2_V68.md](second_series/SWJLN_S2_V68.md) | 892 |
| Volume 69 | 16 May – 30 June 1961 | [SWJLN_S2_V69.md](second_series/SWJLN_S2_V69.md) | 860 |
| Volume 70 | 1 July – 20 August 1961 | [SWJLN_S2_V70.md](second_series/SWJLN_S2_V70.md) | 909 |
| Volume 71 | 21 August – 14 October 1961 | [SWJLN_S2_V71.md](second_series/SWJLN_S2_V71.md) | 875 |
| Volume 72 | 15 October – 30 November 1961 | [SWJLN_S2_V72.md](second_series/SWJLN_S2_V72.md) | 854 |
| Volume 73 | 1 – 31 December 1961 | [SWJLN_S2_V73.md](second_series/SWJLN_S2_V73.md) | 719 |
| Volume 74 | 1 January – 6 February 1962 | [SWJLN_S2_V74.md](second_series/SWJLN_S2_V74.md) | 745 |
| Volume 75 | 7 February – 15 March 1962 | [SWJLN_S2_V75.md](second_series/SWJLN_S2_V75.md) | 752 |
| Volume 76 | 16 March – 31 May 1962 | [SWJLN_S2_V76.md](second_series/SWJLN_S2_V76.md) | 721 |
| Volume 77 | 1 June – 19 July 1962 | [SWJLN_S2_V77.md](second_series/SWJLN_S2_V77.md) | 961 |
| Volume 78 | 20 July – 30 September 1962 | [SWJLN_S2_V78.md](second_series/SWJLN_S2_V78.md) | 922 |
| Volume 79 | 1 October – 30 November 1962 | [SWJLN_S2_V79.md](second_series/SWJLN_S2_V79.md) | 915 |
| Volume 80 | 1 December 1962 – 31 January 1963 | [SWJLN_S2_V80.md](second_series/SWJLN_S2_V80.md) | 900 |
| Volume 81 | 1 February – 30 April 1963 | [SWJLN_S2_V81.md](second_series/SWJLN_S2_V81.md) | 912 |
| Volume 82 | 1 May – 31 July 1963 | [SWJLN_S2_V82.md](second_series/SWJLN_S2_V82.md) | 938 |
| Volume 83 | 1 August – 31 October 1963 | [SWJLN_S2_V83.md](second_series/SWJLN_S2_V83.md) | 928 |
| Volume 84 | 1 November – 31 December 1963 | [SWJLN_S2_V84.md](second_series/SWJLN_S2_V84.md) | 747 |
| Volume 85 | 1 January – 26 May 1964 | [SWJLN_S2_V85.md](second_series/SWJLN_S2_V85.md) | 552 |
<!-- INDEX:END -->

## How this corpus was built

1. The published PDF volumes were obtained from the Jawaharlal Nehru Memorial Fund's distribution site.
2. `tools/extract_text.py` extracted the embedded text layer of every page with [pypdf](https://pypi.org/project/pypdf/) and wrote one Markdown file per volume (no OCR was performed — the source PDFs already carry a text layer).
3. `tools/add_periods.py` detected each volume's *period covered* from its cover, title page and editor's blurb (a frequency vote across all date ranges in the front matter, since dust jackets sometimes advertise the adjacent volume's range).
4. `tools/build_index.py` generated the volume index above from the extraction manifest.

To regenerate from the PDFs, adjust the `SRC`/`DST` paths at the top of `tools/extract_text.py` and run the three scripts in that order.

## Known limitations

- **Extraction fidelity.** The text is as good as the PDFs' embedded text layer. The early First Series volumes are scans with OCR, so occasional character errors, broken words and stray spacing occur (e.g. letter-spaced headings). Later Second Series volumes are essentially clean.
- **Layout is flattened.** Footnotes are interleaved with body text at the bottom of each page; multi-column passages and tables lose their structure.
- **Pages without a text layer** (plates, photographs, maps, blank pages) are skipped; `tools/manifest.json` records how many pages were skipped per volume.
- **Non-Latin scripts** (Devanagari, Urdu) in the originals may be garbled or absent.
- This is an **unofficial** conversion; for quotation in published work, verify wording against the printed volume or the source PDF.

## Citing the *Selected Works*

Cite the printed edition, not this repository, e.g.:

> Jawaharlal Nehru, *Selected Works of Jawaharlal Nehru*, Second Series, vol. 40, ed. Madhavan K. Palat (New Delhi: Jawaharlal Nehru Memorial Fund, 2010), p. 384.

(Adjust volume editor and year to the volume used — they are printed on each volume's title page, reproduced in the first pages of each Markdown file.)

## Sources & attribution

- **Publisher / rights holder:** [Jawaharlal Nehru Memorial Fund](https://nehruselectedworks.com/), New Delhi.
- **Source PDFs:** the Fund distributes the complete *Selected Works* for free download at [nehruselectedworks.com](https://nehruselectedworks.com/); volumes are also mirrored on the [Internet Archive](https://archive.org/) (uploads sourced from the Nehru Portal / Nehru Memorial Museum and Library, Ministry of Culture, Government of India).
- This repository adds only the mechanical text extraction and metadata; no editorial changes were made to the content.

If you are the rights holder and have concerns about this corpus, please open an issue.
