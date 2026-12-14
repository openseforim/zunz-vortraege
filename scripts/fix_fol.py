"""'Megillah fol. 29b' -> 'Megillah 29b' in the English of the units, for the tractates of the Babylonian Talmud
(the citation linker and the other readers have no 'fol.' there); 'fol.' stays for printed books.
    py -3.13 -I scripts/fix_fol.py"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
names = sorted((p.stem for p in (ROOT.parent / "corpora" / "sefaria" / "Bavli").glob("*.json")), key=len, reverse=True)
pat = re.compile(r"(?<!Talmud, )(?<!Tosefta )\b(" + "|".join(map(re.escape, names)) + r") fol\. (?=\d+[ab]\b)")
n = 0
for f in (ROOT / "data" / "work").glob("u*/*.txt"):
    s = f.read_text(encoding="utf-8")
    t, k = pat.subn(r"\1 ", s)
    t, k2 = re.subn(r"(?<=\d[ab], )ibid\. fol\. (?=\d+[ab]\b)", "ibid. ", t)
    if k:
        f.write_text(t, encoding="utf-8")
    n += k
print(n, "changed")
