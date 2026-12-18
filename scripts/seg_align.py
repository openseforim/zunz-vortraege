"""Sentence alignment of a part: the reader can show each row as sentence pairs, the German beside the
English that translates it. The code is in the build kit (openseforim/kit, module oskit.seg: its first lines
describe the commands, the file data/seg/part-NN.align.txt and the settings).

  py -3.13 -I scripts/seg_align.py dump NN | check NN | apply NN | refjobs NN | refapply NN

This reader: the source is German, so its pieces are cut by the rules of the English, with German
abbreviations. A spaced em dash sets off a clause INSIDE a sentence; it does not end a piece (owner, 14-Dec-2026).
The rows are the pieces of paragraphs and notes; the row ids are those of build_site.part_page.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
import build_site as B  # noqa: E402
from oskit import seg  # noqa: E402

import re  # noqa: E402


class Align(seg.Aligner):
    SRC = "de"
    STARTERS = seg.Aligner.STARTERS[:2] + "„" + seg.Aligner.STARTERS[2:] + "⟨"
    ABBR = seg.ABBR | {
        "vgl", "vergl", "ib", "tr", "tos", "targ", "midr", "bab", "mez", "sabb", "jes", "deut", "ezech", "chron",
        "ps", "num", "ex", "gen", "levit", "joh", "anf", "vened", "hasch", "synag", "menach", "taan", "bzw", "resp",
        "u.s.w", "usw", "d.h", "z.b", "cap", "jerus", "babyl", "maccab", "apostelgesch", "sanhedr", "berach"}

    def rows_of(self, num):
        rows, _ = B.part_rows(num)
        return [(f"u{i}", r["de"], r["en"]) for i, r in enumerate(rows, 1) if r["kind"] in ("p", "n")]

    def norm(self, w):  # German source: Latin letters count
        return re.sub(r"[^\wא-ת]", "", seg.TOKEN.sub("", w)).lower()


A = Align(ROOT, B)

if __name__ == "__main__":
    A.cli()
