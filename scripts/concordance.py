"""The concordance of page numbers at the end of the 1892 edition (pp. 515-516, images 532-533): page of the 1st
edition (1832) -> page of the 2nd edition on which that page begins. First reading from the OCR, which is noisy;
the gaps and doubts are settled by hand in FIX (read on the scan) and the result is data/concordance.json:
{"first_to_second": {"1": 1, ...}, "second_to_first": {"1": [1], ...}}.

    py -3.13 -I scripts/concordance.py"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
OCR = Path(r"D:\Claude\judaica\openseforim-scans\kaggle\merged\vortraege")
LAST = 481          # the last page of the 1st edition in the table
FIX = {}            # 1st-edition page -> 2nd-edition page, read on the scan (filled below from data/concordance_fix.json)
f = ROOT / "data" / "concordance_fix.json"
if f.exists():
    FIX = {int(k): v for k, v in json.loads(f.read_text(encoding="utf-8")).items()}

a = (OCR / "p0532.txt").read_text(encoding="utf-8").splitlines()[3:]
b = (OCR / "p0533.txt").read_text(encoding="utf-8").splitlines()[1:]
b = b[:next(i for i, l in enumerate(b) if l.startswith("Berichtigungen"))]
sup = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹sSτº", "0123456789887 ")
lines = [l.translate(sup) for l in a + b]
out, doubt, prev = {}, [], 0
k = 1
for line in lines:
    s = re.sub(r"[^0-9 ]", " ", line)
    pos = 0
    while k <= LAST:
        short = [str(k)] + ([str(k % 100)] if k > 100 else [])
        m = re.compile(r"\s*(" + "|".join(short) + r")").match(s, pos)
        if not m:
            break
        pos = m.end()
        got = None
        for d in (1, 2, 0, 3):
            v = prev + d
            for form in ([str(v)] if v < 100 else [str(v), str(v % 100)]):
                mm = re.compile(r"\s*" + form + r"(?!\d\d)").match(s, pos)
                if mm:
                    got, pos2 = v, mm.end()
                    break
            if got is not None:
                break
        if got is None:
            doubt.append(k); got = None
        else:
            pos = pos2
            prev = got
        out[k] = got
        if got is None:
            prev = prev + 1      # a guess, to go on; settled by FIX
            mm = re.compile(r"\s*\d+").match(s, pos)      # an unreadable value: pass over it
            nxt = [str(k + 1)] + ([str((k + 1) % 100)] if k + 1 > 100 else [])
            if mm and not re.compile(r"\s*(" + "|".join(nxt) + r")\s+\d").match(s, pos):
                pos = mm.end()
        k += 1
for kk, v in FIX.items():
    out[kk] = v
missing = [x for x in range(1, LAST + 1) if out.get(x) is None]
bad = [x for x in range(2, LAST + 1) if out.get(x) and out.get(x - 1) and not 0 <= out[x] - out[x - 1] <= 2]
print("read:", sum(1 for v in out.values() if v), "of", LAST, "| missing:", missing, "| jumps to look at:", bad)
if not missing:
    inv = {}
    for x in range(1, LAST + 1):
        inv.setdefault(out[x], []).append(x)
    (ROOT / "data" / "concordance.json").write_text(json.dumps(
        {"first_to_second": {str(x): out[x] for x in range(1, LAST + 1)},
         "second_to_first": {str(p): v for p, v in sorted(inv.items())}}, indent=0), encoding="utf-8")
    print("wrote data/concordance.json; last:", LAST, "->", out[LAST])
for x in missing:
    lo = next((out[y] for y in range(x - 1, 0, -1) if out.get(y)), None)
    hi = next((out[y] for y in range(x + 1, LAST + 1) if out.get(y)), None)
    print(f"  {x}: between {lo} and {hi}")
