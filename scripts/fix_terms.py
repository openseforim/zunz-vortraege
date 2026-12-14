"""Owner's term rules of 14-Dec-2026, applied to the English of the units (data/work/uNN/*.txt):
"the Law" (das Gesetz = the Pentateuch) -> "the Torah"; "scroll of the Law" -> "Torah scroll"; and so on.
Run again after new units come in; it changes nothing the second time.   py -3.13 -I scripts/fix_terms.py"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
RULES = [
    (r"\bscrolls of the Law\b", "Torah scrolls"),
    (r"\b(a correct |the |a )scroll of the Law\b", r"\1Torah scroll"),
    (r"\bRejoicing of the Law, or festival of the Torah \[Simḥat Torah\]", "Rejoicing of the Torah, or Torah festival [Simḥat Torah]"),
    (r"\bRejoicing of the Law\b", "Rejoicing of the Torah"),
    (r"\bdiscourses of the Law\b", "Torah readings"),
    (r"\bthe written Law\b", "the written Torah"),
    (r"\bthe oral Law\b", "the oral Torah"),
    (r"\b(the transmitted )Law\b", r"\1Torah"),
    (r"\b([Tt])he Law\b", r"\1he Torah"),
]
n = 0
for f in sorted((ROOT / "data" / "work").glob("u*/*.txt")):
    s = f.read_text(encoding="utf-8")
    t = s
    for a, b in RULES:
        t = re.sub(a, b, t)
    if t != s:
        k = sum(1 for x, y in zip(s.split(), t.split()) if x != y)
        f.write_text(t, encoding="utf-8"); n += 1
        print(f.relative_to(ROOT), "changed")
    left = re.findall(r".{30}\bLaw\b.{20}", t)
    for x in left:
        print("  still 'Law':", x)
print(n, "files changed")
