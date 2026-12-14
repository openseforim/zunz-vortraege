# Second reading D3: unit 12 (pp. 53–55, images 70–72), and a read-through of chapter 3

Reviewer D3, 14-Dec-2026. Crops and measuring scripts: `data\work\review\D3\`.

## Counts

- German: 2 changes (both in `data\de\p072.txt`, note b).
- English: 5 changes (`fn.en.txt` 4, `en.txt` 1); `notes.json` now has only note 3 (notes 1 and 2 solved and removed with their marks; nothing renumbered).
- `py -3.13 -I scripts\build_site.py --check-unit 12`: "unit 12: 3 units, 19 notes, 1 ⚠ notes / check passed".

## Changes

| Place | Old | New | Why |
|---|---|---|---|
| p072 (55b) German | שערי שבועות | שערי שבועית | Both scans: the letter before ת is a short yod (colour scan: its bottom is at 47 against 58 for the vav in the same word; Google: 36 against 57). A misprint of the print for שבועות; kept as printed. |
| p072 (55b) German | לקוטי הפרדם | לקוטי הפרדס | Both scans: the last letter has the rounded bottom right corner of samekh (the bottom stroke stops before the right stroke), as the ס of סומכין on p. 54; the final mem of מהר״ם and פרקים on the same page has a square bottom that reaches the right stroke. |
| 54a English | Zera (Ḥullin 141 ⚠1). | Zera (Ḥullin 141). | Solved: both scans print "Cholin 141" with no side. The reference is right: R. Zera's saying "every baraita that was not taught in the house of R. Ḥiyya and R. Oshaya is faulty" begins at the end of Ḥullin 141a and runs on to 141b (Sefaria `Chullin.json` index 280–281), so a leaf without side is Zunz's own form. |
| 55b English | שערי שבועות [*Sha'arei Shevu'ot*] | שערי שבועית ⚠3 [*Sha'arei Shevu'ot*] | Follows the German; new note 3 explains the misprint. |
| 55b English | לקוטי הפרדם ⚠2 | לקוטי הפרדס | Follows the German; note 2 solved and removed. |
| 56f English | כפתור ופרח | כפתר ופרח | Both scans print כפתר (no vav between ת and ר; the letters measured on both scans). |
| en.txt block 2 | was given the power to close them for all time | was given the power to conclude for all time | "abzuschliessen" has no object; "them" was added. |

## Points settled without a change

- **The bracket on p. 53 that opens twice:** both scans print `ben Jose [die unbekannten Auslegungsregeln Rabs [a¹)] und mehrere` with ONE closing bracket. The `]` after the call closes both the call bracket and the addition. The German file has it as printed (`[die unbekannten Auslegungsregeln Rabs [⟦aa⟧] und`); the English of unit 11 (⟨the unknown rules of interpretation of Rav ⟨{aa}⟩⟩) gives the sense correctly.
- **דבבלאי (note aa of p. 53):** the last letter is a yod on both scans (colour scan: bottom at 50, the yod of דאוריתא at 47, the vav at 58; Google: 61 against yod 57 and vav 71). Sefaria's Bereshit Rabbah has the same phrase: כללייא דאוריתא הלכתא דבבלאי. The file is right.
- **נכנס (note d of p. 54):** the print has נכנס (the last letter is a samekh, the same shape as the ס of סומכין in the same line; not a final mem). The Jerusalem Talmud (Sefaria, Eruvin 1:6) has נכנסה; Zunz quotes it shortened. Kept as printed.
- **Order of the Hebrew pieces in note a of p. 53:** checked by slices of the line on the Google scan. The line reads from left: `[` ישמעאל ר׳ מדרש `(` חיים ארחות `5c`. The `(` is a normal opening parenthesis (its middle is to the left), so the pieces follow in German (left-to-right) order, each read from its right end: `[מדרש ר׳ ישמעאל (ארחות חיים 5c 6a, כלבו § 2. 4. מרפא לנפש ed. Amst. 4 a. בתורת כהנים בתחלתו באותה בריתא המתחלת ר׳ ישמעאל אומר בי״ג מדות וכ׳).]`. The file is right.
- **Order of the Hebrew pieces in note b of p. 55:** all pieces are in the order of the print (גמרא דבני מערבא oder תלמוד ארץ ישראל; Aruch אמן 2, [תלת]; ס׳ המכריע § 6, 47, ראב״ן f. 127 c.; שו״ת מהר״ם 855; the last bracket). No change.
- Rest of pp. 53–55 read line by line against the colour crops: no other fault. The holam in הוֹשיעא (53e) is in the print.

## Not sure, not changed

- p. 55 note b: after "ed. Amsterdam f. 25 b" both scans have a small raised mark (like an apostrophe or a broken comma) before "und". Not in the file; probably a displaced comma. Left out.
- Samekh against final mem (הפרדס, נכנס) rests on the shape of the bottom right corner. Two scans agree, but the two letters are very close in this type.

## Faults seen in files that are not mine

- `data\de\p073.txt` (reviewer E3), note f: the file has `כפתור ופרח`; the print (both scans) has `כפתר ופרח`. The rest of p073 agrees with the colour crops as far as I read it (body, notes aa, a–h).

## Read-through of the whole chapter (`data\en\part-03.en.txt`, without the German)

Blocks counted from the top of the file: 1 "Chapter Three.", 2 "Midrash.", 3 = file line 5, 4 = line 7, 5 = line 9, 6 = line 11, 7 = line 13, 8 = line 15, 9 = line 17, 10 = line 19, 11 = line 21, 12 = line 23, 13 = line 25, 14 = line 27, 15 = line 29.

### Sentences that are not clear modern English, or where the sense breaks

1. Block 14: "it explains why the expounders of the law ceased as an immediate succession of the sources of the received tradition" — the sense is not clear.
2. Block 15: "was probably compiled from both ⟨as well as from the *She'iltot*⟩ about ⟨{1}⟩ around 800 CE" — "about … around" doubled; the call seems to stand on the wrong word.
3. Block 8: "This proves that the distinctions between the oral and the written [Torah] were considerably older." — older than what? The sense breaks.
4. Block 4: "the more convulsively the intelligence of the people clung to its palladium" — "intelligence" (German Intelligenz) means "the educated class"; in English it reads as "cleverness".
5. Block 3: "Those learned in Scripture and the teachers of the people are called *sages* …, but instead they take the more modest title" — "instead" does not join; the subject of "take" is not clear (they themselves?).
6. Block 3: "the first head of the court (אב בית דין)" — "first" is unclear (first in rank? the first one?).
7. Block 3: "The two together are the representatives in the series of authorities on the Torah that from this period on is no longer interrupted." — hard to read.
8. Block 3: "*Chronicles* does work for conscious purposes"; "which, mastering minds, broke new paths"; "the basic features appear of that system"; "the learning student" — awkward word order or literal German.
9. Block 3: tenses change inside one passage: "develops … The former end … flourish, while … grew stronger".
10. Block 5: "and that too much writing was, to some extent, criticised"; "People made a show of the titles of books" — unclear.
11. Block 6: "as if time were to be left to the barbarians who had come from the north to found a new civilisation"; "deep interpretation and secret wisdom were searched out of the plain letter" — unclear.
12. Block 7: "the working of the national writings in the form of the midrash" — "working" is not clear (the working-over? the treatment?).
13. Block 12: "the establishing of a disputed reception" — unclear (the settling of disputed traditions?); "dying-out" (hyphen).
14. Block 3: "Antigonus of Socho ⟨c. 190⟩" — no BCE; the reader cannot tell the era.
15. Block 9: "R. Judah ha-Nasi (219 CE)" — a bare year after a name; "died 219"? Same for "R. Simeon ben Gamaliel (about 166 CE)".
16. Block 15: "Niddah, which people also commonly count with the third order" — check against the German (Niddah belongs to the sixth order; is "third" right?).
17. Block 14: "the 60 orders ⟨{2}⟩ that R. Ashi had already taught" — "orders" for 60 is unclear to a reader (tractates?); check the German and the numbered note.

### Terms and names not used the same way

1. *Sifra* / *Sifrei* (fixed: italic): italic in block 9 (first mention), roman in block 9 ("mentions the Sifra and the Sifrei") and block 10 ("the Sifra, the Sifreis"); "Sifreis" is an odd plural.
2. Mekhilta (fixed: roman): italic "*Mekhilta*{d}" in block 9; plural "the Mekhiltas" in block 10 but "*mekhiltot*" in block 12.
3. Tosefta (fixed term): "*Toseftas*" (block 11), "Toseftas" (block 11), "toseftas" (block 12).
4. Mishnah plural: "Mishnahs" (blocks 10, 11), "mishnahs" (block 12), "mishnayot" (block 15).
5. R. Judah ha-Nasi: "R. Judah ha-Nasi" (block 9), "the patriarch R. Judah", "R. Judah" (blocks 10, 11), "Rabbi" (block 11, without gloss).
6. Name systems mixed: English forms "R. Johanan", "R. Simeon", "R. Judah", "R. Akiba" beside Hebrew forms "R. Yose", "R. Yehudai", "R. Ḥiyya", "R. Hoshaya", "R. Aḥa". Decide one rule for the site (e.g. Johanan/Yoḥanan).
7. "*Great Halakhot*" and "*Halakhot Gedolot*" in the same passage (block 15) for one title.
8. "R. Simeon of Kahira" (block 15): a German spelling; the usual English is Simeon Kayyara (or Qayyara).
9. Sofer: "Soferim" roman, "*Sofer*" italic capital (block 4), "*sofer* [scribe]" italic lower case (block 5), "*sofer*" (block 8).
10. Scripture: "the holy Scriptures" (block 3), "Holy Scripture" (blocks 6, 9, 15), "the holy books", "the holy writings".
11. Pentateuch / Torah (rule C): "the Pentateuch, which in any case did not provide the whole civil code" (block 7) and "in contrast to the books of Moses" (block 8) speak of the law, so "the (written) Torah" by rule C; "the partly theoretical Pentateuch" (block 8) likewise.
12. Sanhedrin: "Sanhedrins" (blocks 7, 8), "sanhedrins" (block 15). Patriarch: "the Patriarch Hillel" (block 13), "the patriarch R. Simeon", "the patriarch R. Judah".
13. "the heathen" (block 8): elsewhere the book uses "gentiles"? Decide one word.
14. Numbered calls: "⟨{1}⟩" in most places, but "{2}" (block 3, "persecutions favoured.{2}") and "{1}" (block 15, "Europe and Africa{1}") without the brackets of the print.
15. Block 7: "Jonathan, … Philo and … the apostles" — which Jonathan (Jonathan ben Uzziel?) is not clear to a reader.

## Judgement

Unit 12 was good: the German matched the scans except for two Hebrew letters in note b of p. 55, and the English was close and complete; all ⚠ points of the unit are now settled except the kept misprint שבועית. The joined chapter reads well in most places, but it needs one pass for the forms of the fixed terms (Sifra, Sifrei, Mekhilta, Tosefta), for the names of the sages, and for the unclear sentences in blocks 3, 8 and 14.
