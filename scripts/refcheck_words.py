"""Second reference check, for the chapters where Zunz cites single Hebrew words with their verses (chapter 2 on):
in the English of a part, every Hebrew word or phrase that stands in the same sentence as Bible references is
searched (without vowels) in the verses of those references, in the Tanakh on disk. It reports the words that are
in none of the verses of their sentence. A miss is a lead, not a fault: the word can belong to another reference,
or Zunz can give a root or another form.

    py -3.13 -I scripts/refcheck_words.py 2      -> data/REFCHECK-words-02.md"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
TAN = ROOT.parent / "corpora" / "sefaria" / "Tanakh"
num = int(sys.argv[1])
BOOKS = {"Gen": "Genesis", "Exod": "Exodus", "Lev": "Leviticus", "Num": "Numbers", "Deut": "Deuteronomy",
         "Josh": "Joshua", "Judg": "Judges", "1 Sam": "I Samuel", "2 Sam": "II Samuel", "1 Kgs": "I Kings",
         "2 Kgs": "II Kings", "Isa": "Isaiah", "Jer": "Jeremiah", "Ezek": "Ezekiel", "Hos": "Hosea", "Joel": "Joel",
         "Amos": "Amos", "Jonah": "Jonah", "Mic": "Micah", "Nah": "Nahum", "Hab": "Habakkuk", "Zeph": "Zephaniah",
         "Hag": "Haggai", "Zech": "Zechariah", "Mal": "Malachi", "Ps": "Psalms", "Prov": "Proverbs", "Job": "Job",
         "Song": "Song of Songs", "Ruth": "Ruth", "Lam": "Lamentations", "Eccl": "Ecclesiastes", "Esth": "Esther",
         "Dan": "Daniel", "Ezra": "Ezra", "Neh": "Nehemiah", "1 Chr": "I Chronicles", "2 Chr": "II Chronicles"}
_t = {}


def plain(s):
    s = re.sub(r"<[^>]+>|&nbsp;|\{[ספ]\}", " ", s)
    s = re.sub(r"[־׀׃]", " ", s)
    s = re.sub(r"[֑-ׇ]", "", s)
    return re.sub(r"\s+", " ", re.sub(r"[^א-ת ]", " ", s)).strip()


def verse(book, ch, v):
    if book not in _t:
        _t[book] = json.loads((TAN / f"{BOOKS[book]}.json").read_text(encoding="utf-8"))["text"]
    t = _t[book]
    return plain(t[ch - 1][v - 1]) if 0 < ch <= len(t) and 0 < v <= len(t[ch - 1]) else None


REF = re.compile(r"\b(" + "|".join(sorted(map(re.escape, BOOKS), key=len, reverse=True)) + r") (\d+):([\d,–\- ;:]+)")
HEB = re.compile(r"[א-ת][א-ת֑-ׇ ־]*[א-ת֑-ׇ]|[א-ת]")


def refs_of(sentence):
    out = []
    for m in REF.finditer(sentence):
        book, ch = m.group(1), int(m.group(2))
        for part in re.split(r";", m.group(3)):
            part = part.strip()
            if ":" in part:
                c, part = part.split(":", 1)
                if c.strip().isdigit():
                    ch = int(c)
            for x in part.split(","):
                x = x.strip()
                mm = re.fullmatch(r"(\d+)(?:[–-](\d+))?", x)
                if mm:
                    a, b = int(mm.group(1)), int(mm.group(2) or mm.group(1))
                    out += [(book, ch, v) for v in range(a, min(b, a + 40) + 1)]
    return out


d = ROOT / "data" / "en"
text = (d / f"part-{num:02d}.en.txt").read_text(encoding="utf-8") + "\n" + (d / f"part-{num:02d}.fn.en.txt").read_text(encoding="utf-8")
hit = miss = bad = 0
lines = [f"# Hebrew words and their verses, part {num}", "",
         "Made by `scripts/refcheck_words.py`. A Hebrew word or phrase of the English that stands in one sentence with "
         "Bible references is searched in the verses of those references (Tanakh on disk, no vowels). Listed: the "
         "words that are in none of the verses of their sentence, and references to verses that do not exist.", "",
         "| Word | References of the sentence | Sentence |", "|---|---|---|"]
for block in text.split("\n\n"):
    for sent in re.split(r"(?<=[.;])\s+(?=[A-Z⟨(\"])", block):
        rs = refs_of(sent)
        if not rs:
            continue
        vs = [(r, verse(*r)) for r in rs]
        for r, v in vs:
            if v is None:
                bad += 1
                lines.append(f"| (no such verse) | {r[0]} {r[1]}:{r[2]} | {sent[:90]} |")
        verses = " | ".join(v for _, v in vs if v)
        for w in HEB.findall(sent):
            pw = plain(w)
            if len(pw) < 3:
                continue
            if pw in verses or all(x in verses for x in pw.split()):
                hit += 1
            else:
                miss += 1
                refs = "; ".join(sorted({f"{b} {c}" for b, c, _ in rs}))
                lines.append(f"| {w} | {refs} | {sent[:90].replace('|', '/')} |")
lines += ["", f"{hit} words found in a verse of their sentence; {miss} not found; {bad} references to a verse that does not exist."]
(ROOT / "data" / f"REFCHECK-words-{num:02d}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[-1])
