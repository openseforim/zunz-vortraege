# Leopold Zunz, *Die gottesdienstlichen Vorträge der Juden*

An Open Seforim reader: the German text of the second edition (Frankfurt am Main 1892) of Zunz's history of the
midrash and of the synagogue sermon, with an English translation beside it, row by row. Live at <https://openseforim.org/zunz-vortraege/> since 14-Dec-2026.

## State (14-Dec-2026)

| Step | State |
|---|---|
| Source survey | `RESEARCH.md` (editions, scans, typed texts, translations, scholarship, open questions); `GPT-SEARCH-PROMPT.md` for a second search by another model. |
| Scan | archive.org [bub_gb_INgLAAAAYAAJ](https://archive.org/details/bub_gb_INgLAAAAYAAJ) (Harvard copy, Google scan, 8-bit greyscale, about 2500 px wide, 537 images). Printed page = image − 17. On disk: `openseforim-scans\scans\zunz-gottesdienstliche-vortraege\`. |
| Raw text | Kraken OCR of all 546 page files: `D:\Claude\judaica\openseforim-scans\kaggle\merged\vortraege\`. The German is good; the Hebrew and Greek words, the brackets and some call marks are lost. |
| Scan test | See "Scan test" below. |
| Checked German | Chapter 1, pp. 1–13 (`data/de/p018.txt`–`p030.txt`), read against the scan. |
| Translation | Chapter 1 (Part 1). |
| Notes | The notes follow the text of the part on the same page (owner, 14-Dec-2026: not mixed into the text); a call jumps to its note and ↩ goes back. |
| Sentence view | Part 1 (`data/seg/`, `scripts/seg_align.py`, `scripts/seg_agent.py`). |
| Page images | `docs/scans/pNNN.jpg`: 900 px wide, greyscale, made by `scripts/make_scans.py` from the zip. |
| References | `scripts/refcheck.py` → `data/REFCHECK.md` (pp. 1–5: 18 of 18 at the place). References to the Babylonian Talmud and the Bible are links to Sefaria (`scripts/cite.py`); references to the Jerusalem Talmud, the Mishnah, the Tosefta and tractate Soferim too (`link_more` in `scripts/build_site.py`: chapter, and the halakhah where Sefaria has it; 31 in chapter 1). |
| Second reading | Chapter 1, 14-Dec-2026, by two fresh agents (German against the scan enlarged from the zip, English against the German): 7 changes in the German, 6 in the English. Reports: `data/work/review-u01.md`, `review-u02.md`. The brief is the last section of `scripts/BRIEF.md`. |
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
