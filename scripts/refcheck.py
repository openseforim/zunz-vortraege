"""Check references of Zunz against the Sefaria texts on disk (judaica\\corpora\\sefaria): is the phrase that the
reference is about at the place that Zunz names? The table CHECKS is filled by hand, part by part: a reference, the
text file, the place, and one or more Hebrew or Aramaic phrases without vowels (any one is enough).

    py -3.13 -I scripts/refcheck.py            -> prints a line for each reference and writes data/REFCHECK.md

Places: Bavli 'Megillah 29a' (file Bavli/Megillah.json, index 2N-2 for side a, 2N-1 for side b); Bible
'Isaiah 1:12-15'; Mishnah 'Pirkei Avot 3'. A phrase that is not at the place is searched in the whole file, and
the place where it is found is printed."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SEF = ROOT.parent / "corpora" / "sefaria"

# (note or row of the reader, Zunz's reference, folder, file title, place, phrases)
CHECKS = [
    ("1a", "Gittin f. 39 b", "Bavli", "Gittin", "39b", ["בית תפלה", "תפלה"]),
    ("1b", "Sabb. f. 32 a", "Bavli", "Shabbat", "32a", ["בית עם"]),
    ("2a", "Aboth c. 3", "Mishnah", "Pirkei Avot", "3", ["בתי כנסיות של עמי הארץ"]),
    ("2a", "Bab. mez. 24 a", "Bavli", "Bava Metzia", "24a", ["בתי כנסיות של", "כנסיות"]),
    ("2a", "Rosch hasch. 17 a", "Bavli", "Rosh Hashanah", "17a", ["כנסת ישראל"]),
    ("2b", "Megilla f. 29 a", "Bavli", "Megillah", "29a", ["מקדש מעט"]),
    ("2b", "Targ. Ezech. 11, 16 (the verse)", "Tanakh", "Ezekiel", "11:16", ["למקדש מעט"]),
    ("2c", "Jes. 1, 12—15", "Tanakh", "Isaiah", "1:12-15", ["חדש ושבת קרא מקרא", "תרבו תפלה"]),
    ("3a", "Deut. 31, 10—13", "Tanakh", "Deuteronomy", "31:10-13", ["בחג הסכות", "תקרא את התורה הזאת"]),
    ("3b", "Baba Kama f. 82 a", "Bavli", "Bava Kamma", "82a", ["בשני ובחמישי"]),
    ("3e", "Megilla f. 29 b", "Bavli", "Megillah", "29b", ["בתלת שנין"]),
    ("4c", "Megillah f. 31 b", "Bavli", "Megillah", "31b", ["מקום שמפסיקין", "בשני ובחמישי"]),
    ("4e", "II. Chron. 7, 10", "Tanakh", "II Chronicles", "7:10", ["עשרים ושלשה לחדש השביעי", "שמחים וטובי לב"]),
    ("5c", "Megilla f. 31 b", "Bavli", "Megillah", "31b", ["במנחה", "בשני ובחמישי"]),
    ("5cc", "Megilla 22 b", "Bavli", "Megillah", "22b", ["קורין שלשה", "ביום הכפורים ששה", "ששה"]),
    ("5d", "Megilla f. 32 a", "Bavli", "Megillah", "32a", ["הקורא בלא נעימה"]),
    ("5d", "[Ezek 20:25] (translator's)", "Tanakh", "Ezekiel", "20:25", ["חקים לא טובים"]),
    ("5e", "Taanith f. 27 b", "Bavli", "Taanit", "27b", ["חנינא קרא"]),
]


def plain(s):
    s = re.sub(r"<[^>]+>|&nbsp;|\{[ספ]\}", " ", s)
    s = re.sub(r"[־׀׃]", " ", s)
    s = re.sub(r"[֑-ׇ]", "", s)
    return re.sub(r"\s+", " ", re.sub(r"[^א-ת ]", " ", s)).strip()


def flat(x):
    return " ".join(flat(y) for y in x) if isinstance(x, list) else (x or "")


def load(folder, title):
    f = SEF / folder / f"{title}.json"
    return json.loads(f.read_text(encoding="utf-8"))["text"] if f.exists() else None


def at_place(text, folder, place):
    if folder == "Bavli":
        n, side = int(place[:-1]), place[-1]
        i = 2 * n - 2 + (side == "b")
        return flat(text[i]) if i < len(text) else ""
    if ":" in place:
        ch, vv = place.split(":")
        a, _, b = vv.partition("-")
        return flat(text[int(ch) - 1][int(a) - 1:int(b or a)])
    return flat(text[int(place) - 1])


def where(text, folder, phrase):
    out = []
    for i, part in enumerate(text):
        if phrase in plain(flat(part)):
            out.append(f"{i // 2 + 1}{'ab'[i % 2]}" if folder == "Bavli" else str(i + 1))
    return out[:6]


def main():
    lines = ["# Reference check against the Sefaria texts on disk", "",
             "Made by `scripts/refcheck.py`. A reference is confirmed when a phrase of the matter stands at the place "
             "that Zunz names. References to works that are not on disk (the Jerusalem Talmud by leaf, Rashi, Tosafot, "
             "tractate Soferim, the Targum, the Yalkut, printed books by leaf) are not in the table.", "",
             "| Note | Zunz's reference | Result |", "|---|---|---|"]
    ok = 0
    for note, ref, folder, title, place, phrases in CHECKS:
        text = load(folder, title)
        if text is None:
            res = f"file not on disk: {folder}/{title}.json"
        else:
            here = plain(at_place(text, folder, place))
            hit = next((p for p in phrases if p in here), None)
            if hit:
                res, ok = f"confirmed: {hit}", ok + 1
            else:
                found = {p: where(text, folder, p) for p in phrases}
                res = "NOT at the place; found at: " + "; ".join(f"{p}: {', '.join(v) or 'nowhere'}" for p, v in found.items())
        print(f"{note:>4}  {ref:<34} {res}")
        lines.append(f"| {note} | {ref} | {res} |")
    lines += ["", f"{ok} of {len(CHECKS)} confirmed."]
    (ROOT / "data" / "REFCHECK.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{ok} of {len(CHECKS)} confirmed")


if __name__ == "__main__":
    main()
