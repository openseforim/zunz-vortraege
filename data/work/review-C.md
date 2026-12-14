# Second reading, reviewer C: pp. 29–34 (images 46–51), English of unit 6

Date: 14-Dec-2026. German read against the Google scan at full size (`scripts\crop.py`) and, where in doubt, the second scan (`--scan 2`; its zip was complete during this reading). Crops in `data\work\review\C\`.

Check: `py -3.13 -I scripts\build_site.py --check-unit 6` → "unit 6: 4 units, 20 notes, 4 ⚠ notes / check passed".

## Counts

- German: 19 changes (p048: 2; p050, note d: 17). p046 (from the list on), p047, p049, p051 (to "…Epoche des Chronisten." and notes 1, a, aa): no fault found.
- English: 25 changes (en.txt 5; fn.en.txt 20: note 31bb 2, note 33d 18); notes.json: notes 1–4 rewritten after the full-size reading, note 5 solved and removed with its mark (no renumbering).

## Changes

| Place | Old | New | Why |
|---|---|---|---|
| p048 bb) | Esra 8. 2 | Esra 8, 2 | comma in both scans |
| p048 bb) | ἱεροφαντηθέντα | ἱεροραντήθεντα | both scans: rho after ἱερο-, acute on the eta (misprint, kept; ⚠2) |
| p050 d) | הֵיךְ מְמַנֶּה מַרְעִיד | מַרְעִיד ממְנה הֵיך | order left to right (see below); the print has a sheva under the second mem only, no sheva in the final kaf (both scans) |
| p050 d) | נִבְעַת | נִבעת | only the hiriq is printed |
| p050 d) | מלְאֲכות | מלאֲכות | hataf patah under alef; nothing under lamed |
| p050 d) | אֲסֻפִּים | אסֻפים | only the qubbuts is printed |
| p050 d) | אַרְגָּוָן | אַרְגְוָן | sheva (not qamats/dagesh) under gimel |
| p050 d) | נוּפָה | גופָה | gimel (foot clear in the second scan); no dot by the vav; alphabetical place between בדק and גנזך; 1 Chr 10:12 גופת. ⚠5 solved |
| p050 d) | גַּנְזַךְ | גַנְזַךְ | no dagesh in the gimel |
| p050 d) | יצִאים | יצִיאים | the print has two yods (checked by pixel components and the second scan); cf. 2 Chr 32:21 kethiv יציאו |
| p050 d) | מִרְשַׁעַת | מִרשעת | only the hiriq is printed |
| p050 d) | סוֹפֵר | סופֵר | no holam |
| p050 d) | צֶפֶת] | צֶפת] | segol under tsade only |
| p050 d) | צֶרֶךְ | צרֶךְ | segol under resh only |
| p050 d) | חבְתים | חבִתים | one dot (hiriq) under bet; cf. 1 Chr 9:31 |
| p050 d) | (ח׳ כ׳ ב׳ del.) | (ב׳ כ׳ ח׳ del.) | order left to right (see below); the round brackets are the print's |
| p050 d) | רִשְׁיוֹן | רשְׁיון | sheva under shin, no hiriq, no holam |
| p050 d) | [שֶׁקֶט | [שֶׁקט | segol under shin only |
| p050 d) | תְבוּסָה | תְבוסָה | no shuruk dot |
| en, ¶ "Es ist wahrscheinlich" | of the own reports of Ezra{a} and of Nehemiah,{b} | of the reports of Ezra{a} and of Nehemiah{b} themselves, | wrong English |
| en, ¶ "Nunmehr" | the Mosaic law | the Torah of Moses | brief: Gesetz → Torah |
| en, ¶ "Das Zeitalter" | and the fact that for him Ezra had already become | for which Ezra had already become | "welchem" refers to the zeal; nothing added |
| en, ¶ "Das Zeitalter" | Iddo.{b}{1}; seems{1} | Iddo.{b}⟨{1}⟩; seems⟨{1}⟩ | the print has both calls in square brackets (form of u02) |
| fn 31bb | Ezra 8. 2 … ἱεροφαντηθέντα [*…hierophantēthenta*] | Ezra 8:2 … ἱεροραντήθεντα ⚠2 [*…hierorantēthenta*] | as the German |
| fn 33d | the 17 Hebrew forms above; (ח׳ כ׳ ב׳ ⟨delete⟩); ⚠5 | as the German; (ב׳ כ׳ ח׳ delete); ⚠5 removed | "del." there is in round brackets, not square ones |

## Note d) of p. 33: the decision

I cut every line of the note (p050, 9 lines; p051, 4 lines) at full size, in halves and at 4–8×, with a ruler of page pixels, and read the second scan for each doubtful place. The two scans are the same setting.

1. **Direction.** In this note the compositor set the Hebrew word by word in the German line: the comma after each word stands at its right; "(scientia)", "(verwerfen)", "(Lehrer)" stand at the right of their words; the brackets of the additions open at the left ("[" before אלף אלפים, before הזניח, before נבעת; checked on the serifs). Read so, the whole list of the Chronicler's words, old and added, is in alphabetical order (אלגמים, אספים, ארגון, בדק, גופה, גנזך, הזניח, חבתים, חזות, יסד, יציאים, כבש, כרבל, כרמיל, מבין, מדרש, מכלות … תלמיד). This settles the order of the words without a comma: אספים ארגון, גופה גנזך. I give the Daniel words (מרעיד ממנה היך) and the letters before "del." (ב׳ כ׳ ח׳) in the same left-to-right order. Real phrases (אלף אלפים, עצר כח, ספר משה, תורת אמת) are read from the right.
2. **Brackets.** As in the German file: [דחף]; [אלף אלפים … עצר כח]; [נִבעת … Ps. 73]; [תורת אמת … Maleachi]; [אלגמים]; [בדק]; [הזניח … כרבל]; [מבין (Lehrer)]; [מכלות … מִרשעת]; [נסבה]; [l. Schriftgelehrter]; the "]" after צֶפת has no opening bracket in either scan (kept, in ⚠4); [רפסד]; [שֶׁקט / שפוט] over the line end; [40—44].
3. **נוּפָה / גוּפָה**: the print has גופָה (the foot of the gimel is clear on the second scan; on the Google scan its foot is heavier on the left as in the gimel of גנזך, unlike the full base of the nun); the vav has no dot.
4. **(ח׳ כ׳ ב׳ del.)**: the print, from left: "(" ב׳ כ׳ ח׳ "del.)"; each geresh at the left of its letter; no square brackets. It deletes חבתים, בדק, כבש after צרך, which also stand, bracketed, in their alphabetical places. Read as one Hebrew run from the right the letters would be ח׳ כ׳ ב׳; I chose the left-to-right reading for the reason in 1.
5. **Bible checks** (Sefaria Tanakh, vowels stripped): גופת 1 Chr 10:12; ארגון 2 Chr 2:6; חבתים 1 Chr 9:31; רשיון Ezra 3:7; שקט 1 Chr 22:9 and 2 Chr; יציאו 2 Chr 32:21 (kethiv); מלאכותיך Ps 73:28; נבעת Esth 7:6, Dan 8:17; דחופים Esth 3:15. מנה (appoint) Dan 1:10–11; ממנה itself is not in Daniel; מרעיד Dan 10:11; היך Dan 10:17. They confirm the letters; the vowels follow the print, not the Bible.

## Not sure, not changed

- The left-to-right order of the Daniel words and of ב׳ כ׳ ח׳ is a judgement (point 1); a reader who takes them as one Hebrew run would write היך ממנה מרעיד and ח׳ כ׳ ב׳. Stated in ⚠4.
- p048 bb: rough or smooth breathing on the first iota of ἱεροραντήθεντα: too small on both scans; kept ἱ.
- p048 b: the breathing of ὡς looks rough on the second scan; kept.
- p049 a) דני: unpointed in both scans as far as I can see; kept.
- Nothing still needs the second scan: every doubtful place was read on it.

## Faults seen in neighbouring files

None outside my range. (The English 32a gloss of דני as "my Dan" is an interpretation; left.)

## Judgement

The German text and the English of unit 6 were sound, but note d) of p. 33 had many vowel points and two letters (גופה, יציאים) added or changed from memory, and two places of the Greek on p. 31 were normalised; these now follow the print. The English is faithful and in the plain style; four small faults were corrected.
