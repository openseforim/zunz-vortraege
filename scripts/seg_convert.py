"""One-time conversion of data/seg/part-NN.align.txt after the rule for an em dash changed (14-Dec-2026): the
pieces were cut at a spaced em dash too; now only at sentence ends. A boundary between two groups of the old
alignment is kept when it is a sentence end on both sides; the groups between two kept boundaries are joined.

    py -3.13 -I scripts/seg_convert.py 1 2"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import seg_align as sa  # noqa: E402
import seg_agent as ag  # noqa: E402


def both(he, en, dash):
    sa.DASH = dash
    r = sa.split_row(he, en)
    sa.DASH = False
    return r


for num in map(int, sys.argv[1:]):
    f = sa.SEG / f"part-{num:02d}.align.txt"
    old = ag.read_lines(f)
    out, changed = [], 0
    for rid, he, en in sa.rows_of(num):
        oh, oe = both(he, en, True)
        nh, ne = both(he, en, False)
        if not nh and not ne:
            continue
        line = old.get(rid)
        pairs = []          # (he offset, en offset) of the old group boundaries
        if line and ag.check_line(line, len(oh) + 1, len(oe) + 1) is None:
            hb, eb = oh + [len(he)], oe + [len(en)]
            for g in [x for x in line.split("|") if x.strip()][:-1]:
                l, r = g.split("=", 1)
                hz = int(l.replace("H", "").split("-")[-1]); ez = int(r.replace("E", "").split("-")[-1])
                pairs.append((hb[hz - 1], eb[ez - 1]))
        keep = [(a, b) for a, b in pairs if a in nh and b in ne]
        groups, ph, pe = [], 1, 1
        for a, b in keep + [(None, None)]:
            h2 = nh.index(a) + 1 if a is not None else len(nh) + 1
            e2 = ne.index(b) + 1 if b is not None else len(ne) + 1
            groups.append(f"H{ph}{'-' + str(h2) if h2 > ph else ''}=E{pe}{'-' + str(e2) if e2 > pe else ''}")
            ph, pe = h2 + 1, e2 + 1
        new = " | ".join(groups)
        changed += new != (line or "").strip()
        out.append(f"{rid}: {new}")
    f.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"part {num}: {len(out)} rows written, {changed} lines changed")
