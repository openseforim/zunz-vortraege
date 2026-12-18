# Leopold Zunz, *Die gottesdienstlichen Vorträge der Juden*

An Open Seforim reader: the German text of the second edition (Frankfurt am Main 1892) of Zunz's history of the
midrash and of the synagogue sermon, with an English translation beside it, row by row. Live at <https://openseforim.org/zunz-vortraege/> since 14-Dec-2026.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/zunz-vortraege](https://openseforim.org/zunz-vortraege/)**

- **Status:** In progress · chapters 1–5 of 24 (pp. 1–86)
- **Cite:** Leopold Zunz, *Die gottesdienstlichen Vorträge der Juden*, German text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/zunz-vortraege/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/zunz-vortraege/issues) on this repository.
<!-- end of top block -->

## State (14-Dec-2026)

| Step | State |
|---|---|
| Source survey | `RESEARCH.md` (editions, scans, typed texts, translations, scholarship, open questions); `GPT-SEARCH-PROMPT.md` for a second search by another model. |
| Scan | archive.org [bub_gb_INgLAAAAYAAJ](https://archive.org/details/bub_gb_INgLAAAAYAAJ) (Harvard copy, Google scan, 8-bit greyscale, about 2500 px wide, 537 images). Printed page = image − 17. On disk: `openseforim-scans\scans\zunz-gottesdienstliche-vortraege\`. |
| Raw text | Kraken OCR of all 546 page files: `D:\Claude\judaica\openseforim-scans\kaggle\merged\vortraege\`. The German is good; the Hebrew and Greek words, the brackets and some call marks are lost. |
| Scan test | See "Scan test" below. |
| Checked German | Chapters 1 to 5, pp. 1–86 (`data/de/p018.txt`–`p103.txt`), read against the scan. |
| Translation | Chapter 1 (Part 1) and chapter 2 (Part 2, 14-Dec-2026: five Opus agents for pp. 13–36, about 1.2 million tokens, 7 to 12 minutes each; one more for the sentence pairs). Plain modern English by the owner's rules (last sections of `scripts/BRIEF.md`). Chapter 3 (Part 3, 14-Dec-2026): six Opus agents for pp. 37–61, read from the colour scan, units cut at the paragraph starts found in the OCR (two agents found one more paragraph start each on the scan); about 1.3 million tokens. Second reading of chapter 3, 14-Dec-2026: five reviewers on both scans (`data/work/review-A3.md` … `review-E3.md`; 6 changes in the German, 19 in the English, 11 ⚠ notes settled against the *Arukh*, the Talmud and the scans) and one editor agent for the read-through points (18 sentences reworded, one form for terms and for the names of the sages, years with BCE/CE). Solved with a text downloaded for it: "הלכות מכות 27, 8" (note f of p. 57) is a misprint for הלכות מכירה 27:8 (*Maggid Mishneh*). The print has "כפתר ופרח" on p. 56 and "כפתור ופרח" on pp. 57–58. |
| Notes | The notes follow the text of the part on the same page (owner, 14-Dec-2026: not mixed into the text); a call jumps to its note and ↩ goes back. |
| Sentence view | Parts 1 to 5 (`data/seg/`, `scripts/seg_align.py`, `scripts/seg_agent.py`; brief `data/seg/AGENT_BRIEF.md`). |
| Page images | `docs/scans/pNNN.jpg`: 900 px wide, in colour, made by `scripts/make_scans.py` from the zip of the second scan (`diegottesdienstl0000zunz`; its image = page-file number + 3). The page boxes link to that scan. Owner, 14-Dec-2026. |
| Reading crops | From chapter 3 on the agents read crops of the second scan at full size (`scripts/crops2.py` → `...\hebpass\vortraege\crops2\`); the OCR lines stay from the Google scan; a doubtful place is cut from both scans with `scripts/crop.py`. A line that is cut at the gutter in the second scan is read on the Google scan. |
| References | `scripts/refcheck.py` → `data/REFCHECK.md` (pp. 1–5: 18 of 18 at the place). References to the Babylonian Talmud and the Bible are links to Sefaria (`scripts/cite.py`); references to the Jerusalem Talmud, the Mishnah, the Tosefta and tractate Soferim too (`link_more` in `scripts/build_site.py`: chapter, and the halakhah where Sefaria has it; 31 in chapter 1). |
| Second reading | Chapter 1, 14-Dec-2026, by two fresh agents (German against the scan enlarged from the zip, English against the German): 7 changes in the German, 6 in the English. Reports: `data/work/review-u01.md`, `review-u02.md`. The brief is the last section of `scripts/BRIEF.md`. Chapter 2, 14-Dec-2026, by four fresh agents on both scans (`data/work/review-A.md` … `review-D.md`): 21 changes in the German (19 of them in the list of Hebrew words of note d on p. 33: order, one letter, vowel points set from memory) and 42 in the English; reviewer D also read the whole English as a reader, and its points on terms were applied across the chapter. Three doubts of the Google scan were settled on the colour scan (I./II. on p. 18, ע״ז on p. 26, גופה on p. 33). |
| Sources | `docs/sources.html` from `data/abbreviations.json` (`scripts/make_abbr.py`, kept by hand): 100 entries for chapter 1, 24 marked probable and 2 not certain. Add the new short references of each chapter. |
| 1832 pages | The concordance of pages at the end of the 1892 edition (pp. 515–516) is in `data/concordance.json` (`scripts/concordance.py`: read from the OCR, 28 values set by hand from the scan in `data/concordance_fix.json`, the whole table compared with the scan by eye). The page of the first edition shows after each page box. The table has 16→17, 17→17, 18→18 as printed. |
| Corrections of the print | The 1892 edition has a list "Berichtigungen" on p. 516 (image 533), from p. 120 on. It is not applied yet; none is in chapter 1. |

## Scan test (14-Dec-2026)

`py -3.13 -I scripts/scan_test.py 18-22` compares the Kraken OCR of pp. 1–5 with the German text that was checked
by eye against the scan:

- German words: 24 of 1,234 differ (1.9%); some of these are hyphens at a line end, not faults.
- Hebrew and Greek words: the OCR has 40 of 91.
- Square brackets (they mark Zunz's later additions): the OCR has 27 of 50.
- The OCR files have the umlauts as two characters (a letter and a combining mark): normalise to NFC before any
  comparison.

Result: the scan and the OCR are good enough for the German. Every page must still be read against the scan for
the Hebrew, the Greek, the brackets and the call marks. The Greek accents are at the limit of this scan. A second
scan of the 1892 edition that is not from Google (`diegottesdienstl0000zunz`, see `RESEARCH.md`) was not tested.

## The second scan (14-Dec-2026)

archive.org `diegottesdienstl0000zunz` (Graduate Theological Union copy, camera scan of 2023) was looked at through
its IIIF images, on pp. 3, 4 and 8 (its image number = printed page + 20):

- It is a colour scan, 1744 px wide (the Google scan is 2500 px wide, with harder contrast).
- The Greek accents and breathings and the small Hebrew of the notes read well; no text is lost at the gutter on
  these three pages.
- The Google scan is also enough when a word is cut from the zip at full size: the second reading read all Greek
  accents so. The doubts of the first reading came from the reading crops, which are made smaller (1900 px).

Result: the Google scan stays the base (the OCR is made from it). For a doubtful word, look at both scans. Address
of a region of the second scan: `https://iiif.archive.org/image/iiif/3/diegottesdienstl0000zunz%2Fdiegottesdienstl0000zunz_jp2.zip%2Fdiegottesdienstl0000zunz_jp2%2Fdiegottesdienstl0000zunz_NNNN.jp2/pct:x,y,w,h/max/0/default.jpg`.

## Lessons of chapter 2 (14-Dec-2026)

- One paragraph runs from p. 22 to p. 29. The rule "a unit translates each paragraph that begins on its pages, to
  its end" then gives one unit eight pages and the next unit nothing. Before the units of a chapter are cut, look
  for the paragraph breaks in the OCR (a short last line, an indented first line). Where a paragraph is longer than
  a unit, each agent translates its own pages of it, and the editor joins the pieces into one block
  (`data/work/join_u04.py` is the record of how it was done here).
- Two agents can read a paragraph break differently (p. 34): the scan decides; the build refuses a note that two
  units translate.
- `scripts/refcheck_words.py` (Hebrew words against the verses of their sentence) gives too many false misses to be
  a check; it found two real points: "Neh 7:73" is 7:72 in Sefaria's count, and "2 Chr 16:27" is a slip of the
  print for 1 Chr 16:27 (marked ⚠).
- `scripts/crop.py` cuts a region from either scan at full size; the second scan is `--scan 2`.

## Chapters 4 and 5 (14-Dec-2026)

Seven Opus agents (pp. 61–86, about 1.6 million tokens), read from the colour scan; one more for the sentence
pairs. No second reading yet.

- The OCR showed 5 paragraphs in chapter 5; the scan has 9. The agents found the other starts from the indents.
  Use the OCR only for a first cut of the units.
- A paragraph that runs over more than one unit: each agent translates the sentences that begin on its pages, a
  continuing unit begins its first block with `+ `, and `assemble` joins the pieces with a ` ¦ ` (`OPEN_UNITS` in
  `scripts/config.py`; the last section of `scripts/BRIEF.md`). Both parts passed the full check at the first join.
- Open for the second reading: samekh or final mem in the *Arukh* headwords and in the names of Aquila and
  Onkelos (the units did not follow one rule: the print decides, a probable misprint gets a ⚠ note); the unusual
  Aramaic words of notes 80dd and 81aa; note c of p. 75, which breaks off at a comma in both copies.

## Sentence pieces: no cut at an em dash (owner, 14-Dec-2026)

`scripts/seg_align.py` cut a piece at a spaced em dash, as the Frankel reader does. In Zunz a dash sets off a
clause inside a sentence, so the cut was wrong. `DASH = False` now; `scripts/seg_convert.py` (a one-time script, removed 18-Dec-2026) converted the
alignment files of parts 1 and 2 (a group boundary is kept when it is a sentence end on both sides), and part 3
was aligned again.

## Cross-references of the book

Zunz's references to his own pages ("s. oben S. 17", "unten S. 49") give pages of the 1832 edition up to sheet 24
(about p. 369); the heading of the concordance says so. `data/concordance.json` has the page of this edition for
each. Not yet shown in the reader.

## Method

- Units of about five printed pages. For each unit: the OCR lines are read against three crops of each page, the
  German page files are written in a reading form (one paragraph on one line), and the paragraphs that begin on
  those pages are translated. The brief is `scripts/BRIEF.md`; the check is
  `py -3.13 -I scripts/build_site.py --check-unit N`.
- `scripts/build_site.py` joins the units of a part (`data/work/uNN/` → `data/en/part-NN.*`) and writes `docs/`.
- After any change of text in a part: delete `data/seg/part-NN.refine.json`, then `seg_align.py apply NN`,
  `seg_agent.py refjobs NN`, `refapply NN`, `seg_align.py apply NN`.
- Preview: `py -3.13 scripts/serve_preview.py 8777`, then <http://localhost:8777/zunz-vortraege/>.

## Layout

- `data/de/` checked German, one file per scan image.
- `data/work/uNN/` the English of each unit; `data/en/` the joined part files (made by the build).
- `data/seg/` sentence pairs. `docs/` the built reader.

## Licence

Text and translation: CC BY-SA 4.0. The source text is in the public domain.

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit: `py -3.13 -m pip install -e ../openseforim-kit`).
