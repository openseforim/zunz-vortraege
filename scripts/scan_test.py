"""Scan test (NEW_READER.md, step 2): the Kraken OCR of a page against the checked German page file.
Word error rate of the Latin-letter words, and how many of the Hebrew and Greek words the OCR has.

    py -3.13 -I scripts/scan_test.py 18-22"""
import difflib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
OCR = Path(r"D:\Claude\judaica\openseforim-scans\kaggle\merged\vortraege")
lo, _, hi = sys.argv[1].partition("-")
tot = {"lat": 0, "err": 0, "heb": 0, "heb_ok": 0, "br": 0, "br_ocr": 0}
for p in range(int(lo), int(hi or lo) + 1):
    good = (ROOT / "data" / "de" / f"p{p:03d}.txt").read_text(encoding="utf-8")
    good = re.sub(r"^@.*\n", "", good)
    good = re.sub(r"⟦[^⟧]*⟧", " ", good).replace("¦", " ").replace("*", "").replace("---", " ")
    good = re.sub(r"(?m)^(# |[a-z]{1,3}\) |\d{1,2}\) )", " ", good)
    raw = "\n".join((OCR / f"p{p:04d}.txt").read_text(encoding="utf-8").splitlines()[1:])
    import unicodedata
    raw = unicodedata.normalize("NFC", re.sub(r"[-¬]\n", "", raw))
    def words(s):
        return re.findall(r"[^\W\d_]+", s)
    g, r = words(good), words(raw)
    lat = lambda w: re.fullmatch(r"[A-Za-zÀ-ÿ]+", w) is not None
    gl, rl = [w for w in g if lat(w) and len(w) > 2], [w for w in r if lat(w) and len(w) > 2]
    sm = difflib.SequenceMatcher(None, gl, rl, autojunk=False)
    same = sum(b.size for b in sm.get_matching_blocks())
    gh = [w for w in g if not lat(w)]
    rset = set(r)
    hok = sum(1 for w in gh if w in rset)
    br, bro = good.count("[") + good.count("]"), raw.count("[") + raw.count("]")
    print(f"p{p:03d}: {len(gl)} German words, {len(gl) - same} not in the OCR as printed "
          f"({100 * (len(gl) - same) / len(gl):.1f}%); Hebrew and Greek words {hok}/{len(gh)}; brackets {bro}/{br}")
    tot["lat"] += len(gl); tot["err"] += len(gl) - same; tot["heb"] += len(gh); tot["heb_ok"] += hok
    tot["br"] += br; tot["br_ocr"] += bro
print(f"all: German word error rate {100 * tot['err'] / tot['lat']:.1f}% ({tot['err']}/{tot['lat']}); "
      f"Hebrew and Greek words right {tot['heb_ok']}/{tot['heb']}; brackets {tot['br_ocr']}/{tot['br']}")
if "--diff" in sys.argv:
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            print(tag, gl[i1:i2], "<-", rl[j1:j2])
