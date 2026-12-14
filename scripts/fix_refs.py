"""Rule G of the brief (short modern reference forms) applied to the note files of the units given:
'ch. 5 § 1' -> '5:1', 'ch. 4' after Mishnah / Jerusalem Talmud / Tosefta / tractate -> '4', 'fol. 94b' -> '94b'.
    py -3.13 -I scripts/fix_refs.py 1 [2 ...]      (changes nothing the second time)"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
for n in sys.argv[1:]:
    for name in ("en.txt", "fn.en.txt"):
        f = ROOT / "data" / "work" / f"u{int(n):02d}" / name
        s = f.read_text(encoding="utf-8")
        t = re.sub(r"\bch\. (\d+),? §§? (\d+)", r"\1:\2", s)
        t = re.sub(r"((?:Mishnah|Tosefta|Jerusalem Talmud,|tractate) (?:[A-Z][\w'’]+ ?){1,2}),? ch\. (\d+)", r"\1 \2", t)
        t = re.sub(r"\bfol\. (?=\d+[a-d]\b)", "", t)
        t = re.sub(r"\bA\.D\. (\d+)", r"\1 CE", t)
        if t != s:
            f.write_text(t, encoding="utf-8")
            print(f.relative_to(ROOT), "changed")
