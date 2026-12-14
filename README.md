# Leopold Zunz, *Die gottesdienstlichen Vorträge der Juden*

An Open Seforim reader: the German text of the second edition (Frankfurt am Main 1892) of Zunz's history of the
midrash and of the synagogue sermon, with an English translation beside it, row by row. The reader is a pilot:
it is built on this computer and is not published.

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
| References | `scripts/refcheck.py` → `data/REFCHECK.md`. |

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
