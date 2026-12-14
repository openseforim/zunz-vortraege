# Second reading E3: unit 13 (pp. 56–61, scan images 73–78)

Reviewer E3, 14-Dec-2026. All pages read on the colour crops (`crops2`). Every doubtful place was cut from both
scans (crops in `data\work\review\E3\`). Check: `py -3.13 -I scripts\build_site.py --check-unit 13` → check passed
(2 units, 25 notes, 4 ⚠ notes).

## Counts

- German: 1 change (`p073.txt`).
- English: 2 changes in `fn.en.txt`, plus the ⚠ notes: ⚠1 removed (solved), ⚠2, ⚠3, ⚠4, ⚠5 notes rewritten.

## Changes

| Place | Old | New | Why |
|---|---|---|---|
| p073 (p. 56) note f | `in כפתור ופרח f. 15 a` | `in כפתר ופרח f. 15 a` | Both scans, enlarged (`m73c.png`, `g73kaf.png`): no vav between ת and ר on p. 56. On p. 57 note e and p. 58 note c the print has כפתור with a vav (`m74k.png`): those stay. |
| fn 56g | `R. *Nathan*, loc. cit., הלמי ⚠1;` | `R. *Nathan*, loc. cit., הלמי [*Arukh*, s.v. *helmi*, "brine"];` | The Google scan shows a clear ה (`g73h.png`). The *Arukh* has the headword הלמי (Letter Heh 96), and there R. Nathan writes וכן פי׳ בגמ׳ שלנו ("our Gemara"), which is Zunz's point. ⚠1 and its note removed (no renumbering). |
| fn 59a | `*Neziqin*` | `*Nezikin*` | The site's transliteration (k for ק). |
| notes.json ⚠2 | | rewritten | הלכות מכות 27, 8 is clear on both scans. Added: the only treatise of 27 chapters with the Maggid Mishneh is Malveh ve-Loveh (a possible misprint for מלוה; not checked). |
| notes.json ⚠3 | | rewritten | מרכף with final pe is clear on both scans (`m75m.png`, `g75c.png`), and it is the *Arukh* entry מרכוף (Letter Mem 549) on Kelim 15. "H. u. Leyd. ms." is clear on both scans; "H." stays open (probably Hamburg). |
| notes.json ⚠4, ⚠5 | | wording | "Berichtiguugen" (`g76b.png`) and גאוגים (`m77g.png`, `g77g.png`) confirmed on both scans, enlarged. Kept as misprints. |

## Checks that found no fault

- **Order of the Hebrew words.** I cut the LEFT part of every Hebrew phrase of two or more words in the notes of
  pp. 56–60 (`m73.png`, `m73b.png`, `m74.png`, `m75.png`, `m75b.png`). In every case the left piece holds the last
  word, so the first word is at the right end, and the files have the right order: מאור עינים, the Maimonides
  sentence (ends חרבן / הבית … שנה), כפתר ופרח, צדה לדרך (twice), שלשלת הקבלה, רבינו נסים, ובני מערבא, ס׳ הזכות,
  שבט יהודה, ספר הקבלה, ס׳ כריתות, ס׳ הקבלה, כפתור ופרח, חדושי הרשב״ץ, פחד יצחק, מגיד משנה, הלכות מכות, רבינו חננאל,
  תלמ׳ כלים, ירושלמי ריש כלים, נזיקין דבי קרנא, רבנן סבוראי, תשובת הגאונים, הלכות גדולות (twice), רבינו נתן
  (twice), סליק סיפרא דרב יהודאי גאון, פרשת ויקהל. Phrases broken at a line end (ס׳ / חסידים, כפתור / ופרח,
  פרשת / ויחל, פרשת / ויקרא) go on at the start of the next line, as set. In "Im Sefer התרומה (הלכות שופר)" the
  bracket stands at the left of the Hebrew in parentheses, so the German order of the file is right; inside the
  bracket הלכות comes first.
- **Fractions on p. 58:** 80½, 8½, 3½, 7½, 60½ are right on both scans (`g75d.png`). The sum is right: 80½ − (6 + 3½ + 3 + 7½) = 60½.
- **Leaf and column numbers:** 34 cd, 11 c, 49 d, 254 c, 21 c, 36 d, 38 ab and all the a/b leaves of pp. 56–60 are
  right on the Google scan.
- Brackets, calls and spaced type of pp. 56–61: right. The rest of p078 (chapter 4, not mine): no clear fault.
- English of the 2 paragraphs and 25 notes: complete and right. The numbers are the same as in the German. The 6 ` ¦ ` marks are at the same places.

## For other reviewers (not changed by me)

- **Unit 12 (D3), `data\work\u12\fn.en.txt`, note 56f:** it has `כפתור ופרח [*Kaftor va-Feraḥ*]`. The German of p. 56
  is now `כפתר ופרח` (the print). The Hebrew in the English must follow (keep the transliteration).

## Not sure, not changed

- "H." in "H. u. Leyd. ms." (⚠3): probably Hamburg.
- הלכות מכות 27, 8 (⚠2): kept as printed. The possible reading מלוה is not checked.
- 60d לפוריא: no gloss (I could not identify the work).
- "R. Simeon of Kahira" (Zunz's Kahira for Qayyara): kept as printed.

The unit is in good condition: the German is faithful to the print, and the Hebrew is in the right order. The
English is complete and correct. The second reading made one German change (כפתר on p. 56) and solved the
uncertainty of הלמי and of the final letter of מרכף.
