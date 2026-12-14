# Brief: one unit of Zunz, *Die gottesdienstlichen Vorträge der Juden* (German page files and English)

Book: Leopold Zunz, *Die gottesdienstlichen Vorträge der Juden, historisch entwickelt*, 2nd edition (Frankfurt am
Main 1892; first edition Berlin 1832). The first history of the midrash and of the synagogue sermon. German in
Antiqua type, with Hebrew, Aramaic and Greek words inside the lines, and many footnotes at the foot of each page.
The repository is `C:\Users\ezrab\Ezra Brandt\Claude\judaica\zunz-vortraege` (below: REPO).

The 2nd edition was printed from Zunz's own copy. What the preface (by M. Steinschneider) says: the changes and
additions of the author are marked by **square brackets**. So the square brackets of the print are part of the text
and must be kept exactly, in the text and in the footnotes. The page has three kinds of notes at its foot:

- lettered footnotes `a)`, `b)`, `c)` ... (Zunz's notes of 1832; the letters begin again on each page);
- added footnotes with a double letter, in brackets: `[cc) ... ]`, `[bb) ... ]` (the call in the text is also in
  brackets: `[cc)]`);
- numbered notes with small raised numbers, all in one bracket at the head of the notes: `[¹) neunten Tage.
  ²) letzte Festtag.]`. Each gives another wording for the words at its call (`f.` = für, `l.` = lies).

You get a range of scan images (page files are named by the image number: printed page = image − 17). You make
two things: the German text of each page in a reading form, and a close English translation of the paragraphs
that begin on your pages. Other agents work on other pages at the same time: write only the files named here.

Use `py -3.13 -I` for Python (never `python`), with `sys.stdout.reconfigure(encoding="utf-8")` at the top of every
script; write a script to a file in `REPO\data\work\uNN\` and run the file. Do not run git, do not use the
network, do not start subagents, do not run `scripts\build_site.py` without `--check`.

## Inputs

- `D:\Claude\judaica\openseforim-scans\kaggle\hebpass\vortraege\lines\pNNNN.txt` (four digits): the OCR lines of the
  page with numbers. The German is good. **Most Hebrew and Greek words are lost or broken** (`w`, `DN`, a gap),
  brackets are often read as `(`, `|`, `J` or lost, and the raised numbers and call letters are sometimes wrong.
- `D:\Claude\judaica\openseforim-scans\kaggle\hebpass\vortraege\crops\pNNNN_0.jpg`, `_1.jpg`, `_2.jpg`: the top,
  middle and foot of the page scan (they overlap). Read all three of EVERY page with the Read tool, at most 6
  images in one message. The scan is the authority. If a word is too small, cut it larger yourself: the full page
  is image NNNN of `D:\Claude\judaica\openseforim-scans\scans\zunz-gottesdienstliche-vortraege\bub_gb_INgLAAAAYAAJ_jp2.zip`
  (JPEG 2000, about 2500 px wide; open with PIL, crop, save as PNG into your unit folder).
- Models: `REPO\data\de\p020.txt` and `p021.txt` (finished pages), and `REPO\data\work\u01\` (the English of
  pp. 1–5: `en.txt`, `fn.en.txt`, `notes.json`). Read them before you start.

## Output 1: the German page files `REPO\data\de\pNNN.txt` (three digits, UTF-8), one per page

```
@ 4
Talmud die Rede ist⟦a⟧. ¦ Aus eben diesem Talmud⟦b⟧ erhellt ... in [53⟦cc⟧ oder] 54 Parascha’s ...

# A heading, if the page has one

The next paragraph, on one line.
---
1) [neunten Tage.]
a) j. Sabbath c. 16. §. 1; Tr. Soferim 16, 10 [s. aber Midr. B. 22 f. 17 a].
cc) [Wenn nämlich וילך und נצבים ... ].
```

- Line 1: `@ ` and the printed page number.
- **One paragraph = one line. A blank line between paragraphs.** Join the printed lines; resolve the hyphen at a
  line end (`Vor-` + `trag` = `Vortrag`), but keep a hyphen that belongs to the word (`Sabbat-Vorlesungen`). A word
  divided between two pages goes whole on the earlier page.
- **A paragraph that runs on from the page before:** its text starts right after the `@` line with NO blank
  line. A page that starts with a new paragraph has one blank line after the `@` line. Do not end the body with a
  blank line when the last paragraph runs on to the next page.
- **Long paragraphs:** divide a paragraph of more than about 150 words into rows: put ` ¦ ` at the end of a
  sentence, about every 80 to 150 words, where the thought turns. Never inside a sentence or a bracket. The
  English block of the paragraph gets the same count of ` ¦ ` at the same sentence ends.
- **Headings:** `# ` and the text (a chapter number and a chapter title are two headings).
- **Spaced-out type and italics** of the print: `*word*`. Not the call letters (they are italic in the print).
- **Calls:** write a call as `⟦a⟧`, `⟦cc⟧`, `⟦1⟧` right after the word it stands on, with no space before it and
  without the `)` of the print. Punctuation follows the call as printed (`vorzulesen⟦a⟧.`). A call that the print
  has in brackets keeps them: `angerufen [⟦cc⟧]`, `[53⟦cc⟧ oder]`.
- **Notes:** after the body a line `---`, then every note on ONE line, in the order of the print:
  `1) [text]` for each numbered note (give each its own line and its own brackets, as in the model), `a) text`,
  `cc) [text]`. Join the printed lines of a note as you do for a paragraph. A note that runs on to the next page:
  put its whole text on the page where it starts and say so in your report. Every call must have its note on the
  same page file, and every note its call.
- **Square brackets** exactly as printed (see above). Read each one on the crop: the OCR loses them.
- **Hebrew and Aramaic** in Hebrew letters, as printed, at their place in the sentence, in reading order (inside a
  German line the first word of a Hebrew phrase is the rightmost one in the print; a Hebrew phrase that runs over
  a line end goes on in the next printed line from its right end). Abbreviation marks as `׳` and `״`. Transcribe
  letter by letter; never complete or correct a word from memory. **Greek** in Greek letters as printed.
- Do not copy: the page number line, sheet signatures at the foot (`1`, `1*`), "Digitized by Google".
- Spelling and punctuation as printed (`Theil`, `Gesammte`, `giebt`, `citirt`). Do not modernise, do not correct
  Zunz. A clear misprint stays, with a ⚠ note in the English. The typographic apostrophe is `’`; quotation marks
  `„ … “` as printed; a long dash is `—`.

## Output 2: the English, in `REPO\data\work\uNN\`

You translate every paragraph that BEGINS on your pages (and its notes), and you finish the paragraph that is
open at the end of your last page only if the task says so. The lines at the top of your first page that end a
paragraph of the page before are not yours to translate (but they are in your German page file).

- `en.txt`: one block for each German unit (a heading or a paragraph) in order, a blank line between blocks.
  A paragraph that runs over a page break is ONE unit.
- `fn.en.txt`: one block for each note, in the order of the German page files. Each block begins with the printed
  page and the note's mark: `6a) ...`, `6bb) ...`, and for a numbered note `6.1) ...`.
- `notes.json`: `{"1": {"de": "the German or Hebrew words", "note": "what is uncertain"}, ...}` for the ⚠ marks
  (numbered from 1 through your unit, in `en.txt` and `fn.en.txt` together); `{}` if none.

Translation rules (the owner wants close, literal, academic English):

- Stay close to the German: keep the order of the clauses where English allows; do not smooth, shorten or add.
  Zunz's long sentences stay long. Plain words. No hedging, no "draft", no translator's comments in the text.
- **Calls** in the English: `{a}`, `{cc}`, `{1}` after the word, the same calls in the same order as in the German
  unit. Put the call after the punctuation where English style wants it (`the Law.{a}`).
- **Brackets:** square brackets `[ ]` in the English are ONLY the translator's (a gloss, a transliteration, a
  Bible reference, a word that English needs). Write the square brackets of the print as `⟨ ⟩`.
- **Hebrew and Greek words** stay in their own letters. After a Hebrew title or term add, where it helps, the
  transliterated title in italics or a gloss in square brackets: `נחלת יעקב [*Naḥalat Ya'akov*]`,
  `שמחים ["joyful"]`. Translate a Hebrew or Greek sentence that Zunz quotes, in square brackets after it.
  **A Greek word or short phrase gets its transliteration** in italics, and a gloss where it helps (owner,
  14-Dec-2026): `συναγωγή [*synagōgē*, "assembly"]`, `πατρίῳ φωνῇ [*patriō phōnē*, "in the ancestral speech"]`
  (ē for η, ō for ω, y for υ, ch for χ, h for the rough breathing, no accents). A long Greek quotation (a sentence
  or more) is only translated, not transliterated.
- **Terms of Zunz** that are Hebrew words in German spelling take the usual English scholarly form, in italics
  when not naturalised: Parascha → *parashah* (pl. *parashot*), Haftara → *haftarah* (pl. *haftarot*), Sedarim →
  *sedarim*, Midrasch → midrash, Hagada → aggadah, Halacha → halakhah, Mischna → Mishnah, Boraitha → baraita,
  Targum, Masora → Masorah, Thora → Torah, Karäer → Karaites,
  **Gesetz (the Pentateuch) → the Torah, never "the Law"** (owner, 14-Dec-2026): Gesetzrolle → Torah scroll,
  Gesetzes-Vorträge / Vorlesung des Gesetzes → Torah readings / the reading of the Torah, das geschriebene / mündliche
  Gesetz → the written / oral Torah, Gesetzfreude → Rejoicing of the Torah; "law" stays for a single law, for
  "die Gesetze" and for νόμος in a Greek author,
  Hüttenfest → Feast of Tabernacles, Erlassjahr → year of release,
  Tempelweihfest → festival of the Dedication of the Temple [Hanukkah], Wochenabschnitt → weekly section,
  Vortrag → discourse (the book's key word; "sermon" only where he means a sermon).
- **Names:** biblical and rabbinic names in the standard English form (Moses, Ezra, Solomon, R. Judah, R. Meir,
  Rashi, Maimonides); other Hebrew names in the site's transliteration (ḥ for ח, kh for soft כ, sh, tz for צ in
  tractates and common words, ẓ in names of people and other titles); Greek and Latin names in the usual English
  form (Antiochus Epiphanes, Josephus, Philo); modern scholars as printed (Vitringa, Voisin).
- **References:** keep Zunz's reference with his numbers, in English form: `f.` → `fol.`, `S.` → `p.`, `c.` → `ch.`,
  `vgl.` / `vergl.` → `cf.`, `s.` → `see`, `ib.` → `ibid.`, `l.` → `read`, `l. l.` → `loc. cit.`, `Anf.` → beginning,
  `Ende` → end, `oben` / `unten` → top / bottom (of a leaf) or above / below (in the book), `j.` → `Jerusalem
  Talmud,`, `Tr.` → tractate, `Tos.` → Tosafot, `Targ.` → Targum, `Midr.` → Midrash, `Jalkut` → *Yalkut*.
  A leaf of the Babylonian Talmud has NO `fol.` (`Megilla f. 29 b` → `Megillah 29b`: only this form becomes a
  link to Sefaria); `fol.` is for printed books and the Jerusalem Talmud (`*Yalkut*, Psalms fol. 94b`).
  Tractates as Sefaria spells them: `Megilla f. 29 b` → `Megillah 29b`, `Sabb.` → Shabbat, `Baba kama` → Bava
  Kamma, `Bab. mez.` → Bava Metzia, `Baba bathra` → Bava Batra, `Rosch hasch.` → Rosh Hashanah, `Aboth` → Avot,
  `Succa` → Sukkah, `Taanith` → Ta'anit, `Aboda sara` → Avodah Zarah, `Menach.` → Menaḥot, `Kidduschin` →
  Kiddushin, `Sanhedr.` → Sanhedrin, `Berachoth` → Berakhot. Bible: `Jes. 1, 12—15` → `Isa 1:12–15`, `Deut. 31,
  10—13` → `Deut 31:10–13`, `II. Chron. 7, 10` → `2 Chr 7:10`, `Ezech.` → Ezek, `Apostelgeschichte` → Acts,
  `Lucas` → Luke, `1. Maccab.` → 1 Macc. Titles of books in italics (`*Yam shel Shelomo*`, `*Pugio fidei*`).
  Do not correct his references; if one looks wrong, keep it and add a ⚠ note. A Bible verse that he quotes with
  no reference gets the reference in square brackets. You may look a reference up in
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\` (strip vowels and HTML before you search), but you
  need not.
- **Peoples, lands and eras:** a medieval name gets its plain modern name (Ishmaelites → Arabs or Muslims; medieval
  Edom → the Christians; the era of contracts → the Seleucid era; לשון הקודש → Hebrew). A date in a Jewish era
  gets the common-era year in square brackets (`4866 [1105/6]`). "Palästina" → Palestine (his word).
- **The numbered notes** are short wordings: translate them as they stand (`⟨ninth day.⟩`); `f. X: Y` → `⟨for "X":
  "Y".⟩` with the English words that your translation of the text has for X.
- **Uncertain:** where you are not sure of a reading or a rendering, put `⚠N` after the word and explain in
  `notes.json`. Use it sparingly and concretely (an unreadable letter, an abbreviation you cannot resolve).

## Checks before you finish

- Run `py -3.13 -I scripts\build_site.py --check-unit NN` from REPO and fix what it reports until it prints
  `check passed`: units and blocks, the calls of each unit in the German and in the English, the marks ` ¦ `,
  every call with its note, the note marks of `fn.en.txt`, every ⚠ with its note.
- Read your English once against the German, sentence by sentence, for a dropped clause or a wrong number.
- Count the printed lines of each page on the crops against your file: no line lost or doubled.

## Report (short)

The pages done; the number of units and notes; the count of Hebrew and Greek words you set; each place where you
changed the OCR's German; misprints kept; brackets you were not sure of; words you could not read for sure.

## Second reading of a unit (14-Dec-2026)

A fresh reader checks one finished unit: the German page files against the scan, and the English against the
German. You did not make this unit; do not trust it and do not rewrite it. Change only what is wrong.

- Files of your unit only: `data\de\pNNN.txt` of its pages (see `UNITS` in `scripts\config.py`), and
  `data\work\uNN\en.txt`, `fn.en.txt`, `notes.json`. No git, no other files, no subagents, no network. Do not edit
  `data\en\` (the build makes it) and do not run the build without `--check-unit`.
- **German against the scan** (crops `...\hebpass\vortraege\crops\pNNNN_0..2.jpg`; enlarge from the zip when a
  word is small, see "Inputs"): read every line. Look for: a wrong letter or digit in a reference (numbers are
  the most likely fault: 18 for 78, 3 for 8, a for b), a dropped line, a lost or added square bracket, a call at
  the wrong word, wrong Hebrew or Greek letters, missing `*…*` for spaced-out type, a wrong paragraph break.
  Greek: read each letter; set an accent or breathing only if you can see it, and say in the report what you
  could not see.
- **English against the German**, unit by unit and note by note: nothing left out, nothing added; every number
  of a reference equal to the German; the sense of each sentence (check the subject of each clause, negations,
  "nicht nur … sondern", "nichts weniger als", irony, old senses of words such as "idiotisch", "Behörde",
  "Vortrag"); the term and name rules of this brief; the brackets (`⟨ ⟩` for the print's, `[ ]` only for the
  translator's); a leaf of the Babylonian Talmud without `fol.`. Style: close and literal; do not polish English
  that is right.
- Keep the counts: one English block for each German unit, the same ` ¦ ` marks, the same calls. A ⚠ mark that
  you add needs a note (the next free number); a note that you solve may be removed with its mark only if you
  are certain (renumber nothing).
- Check: `py -3.13 -I scripts\build_site.py --check-unit NN` must end with "check passed".
- Write your report to `data\work\review-uNN.md`: the count of changes in the German and in the English; a table
  of every change (page or note, old, new, why); what you are not sure of and did not change; a judgement of the
  unit in two sentences. Reply with the counts and the five most important changes only.

## Plain modern English (owner, 14-Dec-2026): these rules come BEFORE the rules above where the two differ

The owner found the first English too archaic. The translation stays complete and faithful (nothing left out,
nothing added, every number and name as in the German), but it reads as modern academic English. The German row
beside it shows Zunz's own wording and his long sentences.

A. **Jewish terms in their usual modern form:** Gesetz (the Pentateuch) → the Torah (above); Hüttenfest → Sukkot;
   Pesach → Passover; Erlassjahr → the sabbatical year; Neumondstag → Rosh Ḥodesh; Tempelweihfest → Hanukkah;
   Gesetzfreude → Simḥat Torah (first time: "Rejoicing of the Torah [Simḥat Torah]"); Hagiographen → the Ketuvim
   (never "Hagiographa"); Propheten (the division of the Bible) → the Prophets; Mincha → Minḥah; Wochenabschnitt →
   weekly portion; Parascha → *parashah*; Haftara → *haftarah*; Fasttage → fast days.
B. **Current words for old ones.** Do not write: thither, whither, hither, therein, thereof, whereby, wherein,
   fatherland (→ homeland), unheard-of (→ unparalleled), earthly walk (→ life on earth), rabble (→ masses),
   divine service (→ worship, service), sensible (for "noticeable"), of blessed memory stays. "man" for "people"
   → people, one, they. Years: `850 CE`, `130 BCE` (not A.D.). "Jews of Palestine" stays (his word "Palästina").
C. **"Pentateuch" and "books of Moses"** → "the Torah" where he means the scroll, the text that is read, or the
   law; "the Pentateuch" only where he speaks of the book as a critic (its division into sections, its parts).
   "The fifth book of Moses" → Deuteronomy.
D. **Long sentences:** cut a sentence of more than about 60 English words into two or three, at a semicolon, a
   colon, "so that", "and", with the subject repeated. Do not cut a sentence so that a clause loses its link of
   cause or condition. The ` ¦ ` marks stay at the same places as in the German.
E. **Normal English word order:** subject, verb, object; the main clause first where English wants it. Not "The
   elements … we perceive", but "We can already see some of the elements …". Active voice where the German
   "man" or passive allows ("man las" → "people read" or "they read", "it was read" only where no agent fits).
F. **Vortrag:** "reading" where he means a reading from Scripture (Vorlesung, Gesetzes-Vorträge, prophetische
   Vorträge); "sermon" or "address" where he means a speech; "exposition" for Auslegung; "discourse" only for the
   general term of the book's title and task ("the discourses of worship").
G. **References, short modern form:** Mishnah and Jerusalem Talmud by chapter and section with a colon
   (`j. Megilla c. 1. §. 1` → `Jerusalem Talmud, Megillah 1:1`; `Mischna Megilla c. 4` → `Mishnah Megillah 4`;
   `Tosefta Megilla c. 3` → `Tosefta Megillah 3`); a leaf of a printed book with its side and no "fol."
   (`Jalkut Ps. f. 94 b` → `*Yalkut*, Psalms 94b`; `f. 22 b` → `22b`; a leaf with a column letter c or d also:
   `18d`); "fol." only before a bare leaf number (`fol. 52`). `p.` and `col.` stay.
H. Keep: the calls, the ` ¦ ` marks, `⟨ ⟩` and `[ ]`, the Hebrew and Greek with their glosses, the ⚠ marks, the
   italics of spaced-out words, and Zunz's own first person and his judgements. Do not soften what he says.

## Several units at the same time (chapter 2 on, 14-Dec-2026)

- Your unit has the page files of its pages (`UNITS` in `scripts\config.py`: part, first image, last image) and the
  English of every paragraph that BEGINS on those pages. The last paragraph of your unit usually ends on the first
  page of the next unit: read that page's crops, translate the paragraph to its end, and translate the notes that
  its end calls there. You do not write that page file: the next agent does.
- The lines at the top of YOUR first page that end a paragraph of the unit before go into your page file as its
  first lines (no blank line after `@`), with their calls and with all the notes of the page. **Put no ` ¦ ` mark
  in these top lines**: the agent before you translates them as the end of one piece.
- So the English of your last paragraph has no ` ¦ ` after the last mark of your own last page.
- The check `--check-unit NN` reads the first page of the next unit if its file is there. If it reports a
  difference in the calls of your last paragraph, or a missing note of the page after your last page, and that
  page file is not there yet or was just written, run the check again at the end of your work. If the difference
  stays, say so in your report: do not edit the other agent's file.
- New short references (an author, a book, a periodical that is not in `data\abbreviations.json`): list them in
  your report with the English short form you used, so that the table of sources can grow.
- Write the English in the plain modern style of the section "Plain modern English" from the start, and the
  references in the short forms of its rule G.

## Second reading from chapter 2 on: the two scans, and files by pages (14-Dec-2026)

- **Cutting a word at full size:** `py -3.13 -I scripts\crop.py IMAGE x0 y0 x1 y1 OUT.png` (IMAGE = the number of the
  page file; the region as fractions of the page; write OUT into your own folder `data\work\review\<your letter>\`).
  This is the Google scan. The reading crops in `...\hebpass\vortraege\crops\` are reduced: never decide a doubtful
  letter, digit, accent or bracket on them.
- **The second scan** (another copy of the book, in colour): the same command with `--scan 2`. Use it for every
  place that stays in doubt on the Google scan (a damaged letter, I. or II., 3 or 8, a faint bracket). Its margins
  differ, so give a larger region. If the command says that the zip is not on disk or is not a zip file, the
  download is not complete: go on with the Google scan and say in your report which places still need the second
  scan.
- A paragraph can run over many pages, so the English of a page is not always in the unit of that page. Your task
  names the German page files and the English files that are yours to edit; you read the neighbouring files but do
  not edit them, and you report faults that you see in them.
- Report file: `data\work\review-<name in your task>.md`.

## From chapter 3 on: read from the colour scan (owner, 14-Dec-2026)

This section replaces the "Inputs" above for the page images.

- **Read every page on the colour crops:**
  `D:\Claude\judaica\openseforim-scans\kaggle\hebpass\vortraege\crops2\pNNNN_0.jpg`, `_1.jpg`, `_2.jpg` (top, middle,
  foot; they overlap; full size, from the second scan, another copy of the book). Read all three of EVERY page,
  at most 6 images in one message. Thin strokes, small Hebrew, Greek accents and brackets are whole in this scan.
- The OCR lines are still `...\hebpass\vortraege\lines\pNNNN.txt` (made from the Google scan): a first reading of
  the German only.
- **A doubtful place:** cut it larger from both scans with `py -3.13 -I scripts\crop.py IMAGE x0 y0 x1 y1 OUT.png`
  (Google scan) and the same with `--scan 2` (colour scan); write OUT into your unit folder. Where the two copies
  differ, or a line of the colour scan is cut at the inner margin, the Google scan decides that line; say so in
  your report.
- **Vowel points** of a Hebrew word: set only the points that you see on the scan. Never add points from memory
  or from the Bible text (the second reading of chapter 2 had to remove many).
- **Long top lines:** when the lines at the top of your first page that end a paragraph of the unit before are
  more than about 12 printed lines, put ` ¦ ` marks in them at sentence ends as in any long paragraph. The agent
  before you translates them: it reads your page file when it is there and uses the same marks. If you are that
  agent and the neighbour's file is not there yet, translate from the crops, then read the file when it appears
  and set your marks to match it.
- A unit has the paragraphs that BEGIN on its pages, each to its end, even when the end is some pages into the
  next unit. The units of chapter 3 are cut so that every unit has paragraphs of its own.

## Second reading from chapter 3 on (14-Dec-2026)

- Read every page on the colour crops (`...\hebpass\vortraege\crops2\pNNNN_0..2.jpg`, full size). For a doubtful
  place cut it from BOTH scans with `scripts\crop.py` (see above); write crops into your folder
  `data\work\review\<your name>\`.
- **Hebrew in a line that mixes German and Hebrew:** the first reading set some two-word titles "in their natural
  order" and some vowel points from memory. Read the ORDER of the Hebrew words of each phrase on the scan (inside
  a German line a Hebrew phrase is read from its right end; when a phrase is broken over a line end, it goes on at
  the right end of the Hebrew in the next line), and keep only the vowel points that the scan shows.
- **Leaf and column numbers** (`45 d`, `189 c`, `f. 34 cd`): c and e, a and d, 3 and 8 are the most common
  faults. Check each against the scan.
- The English is plain modern English by the owner's rules; correct it only where it is wrong, leaves something
  out, or breaks a rule of this brief. Terms that are fixed across the chapters: the Torah; the Ketuvim; the
  Great Assembly; Bereshit / Vayikra / Bamidbar Rabbah; the *Arukh*; *Sifra*, *Sifrei*, Mekhilta; the *Semag*;
  *Yuḥasin*; halakhah, aggadah, midrash, baraita, Tosefta; Sukkot, Passover, Rosh Ḥodesh.

## A paragraph that runs over several units (chapter 5 on, 14-Dec-2026)

Some paragraphs of Zunz run over seven to ten pages. Such a paragraph is translated by two or three agents, each
for its own pages, and the build joins the pieces. Your task says if your unit is of this kind. Then:

- **Where your English begins.** If your task says that your unit CONTINUES a paragraph: your English begins with
  the first sentence that BEGINS on your first page (the words at the top of the page that finish a sentence from
  the page before belong to the agent before you). Your first block in `en.txt` begins with `+ ` (plus, space):
  it is the next piece of the paragraph of the unit before. In your German page file put a ` ¦ ` right before
  that first sentence (this is the one case where a ` ¦ ` stands in top lines).
- **Where your English ends.** If your task says that the paragraph goes on after your pages: your English ends
  with the last sentence that BEGINS on your last page; read the crops of the next page to finish that sentence
  (and translate the notes that the end of the sentence calls there). The next agent begins with the sentence
  after it and puts a ` ¦ ` before it.
- Inside your pages put ` ¦ ` marks as in any long paragraph (about every 80 to 150 words, at sentence ends), the
  same marks in the German page files and in the English.
- The notes: you translate every note that your sentences call. Note heads as always (`66a) `, `66.1) `).
- The check `--check-unit NN` for such a unit tests only the form of the note blocks and the ⚠ notes. So check by
  hand, with care, before you finish: for each piece between two ` ¦ ` marks, the calls of the German piece and
  of the English piece are the same; the German and the English have the same number of ` ¦ ` marks in the text
  of your pages; every call has its note block and every note block its call. Say in your report with which
  German words your English begins and ends.
