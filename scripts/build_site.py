"""Build the reader of Zunz, Die gottesdienstlichen Vorträge der Juden (from the builders of zunz-namen, for the
German source text, and rapoport-toladot, for the notes under the text and the sentence view):
docs/part-NN.html per part, docs/index.html, docs/background.html (if any), docs/work.json.

  py -3.13 -I scripts/build_site.py                  the whole reader (joins the units of each part first)
  py -3.13 -I scripts/build_site.py --check-unit 2   for an agent: checks data/work/u02 against the German pages
  py -3.13 -I scripts/build_site.py --show 1         the rows of part 1 as the build sees them

German: data/de/pNNN.txt (NNN = image number of the scan), in a reading form:
  '@ N'       the printed page number (first line)
  '# text'    a heading, one unit
  one paragraph on one line; a blank line between paragraphs. A paragraph runs on across pages when the next
              file has no blank line after its '@' line.
  '*word*'    spaced-out type or italics of the print
  ' ¦ '       in a long paragraph: the end of a row (the same marks stand in the English block)
  '⟦a⟧'       a call to a note of the page: a letter (Zunz's notes), a double letter (added notes), a number
              (the short numbered notes)
  '---'       then the notes of the page, one line each: 'a) text', 'cc) [text]', '1) [text]'
English: data/work/uNN/en.txt (one block per German unit; a call is {a}; [..] the translator's; ⟨..⟩ the square
brackets of the print; ⚠n uncertain), fn.en.txt (one block per note, '3a) ...', '3.1) ...' = printed page and
mark), notes.json (the ⚠ notes). The build joins the units of a part into data/en/part-NN.en.txt,
part-NN.fn.en.txt and part-NN.notes.json (⚠ numbered through the part) and reads those.
Layout (owner, 14-Dec-2026): the notes are rows of their own after the text of the part, not mixed into it (the
row ids u1.. keep the order of the print, a note right after the row that calls it, so the sentence pairs do
not depend on where the notes are shown); the
target of a call and the link back are inside the text, so they work in the sentence view and on a phone.
Sentence pairs: data/seg/part-NN.seg.json (scripts/seg_align.py). Page images: docs/scans (scripts/make_scans.py)."""
import html
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import cite  # noqa: E402  (citations -> Sefaria links: openseforim/kit, module oskit.cite)
DOCS = ROOT / "docs"
e = html.escape
TOK = re.compile(r"\{page:(p\d{3})\}")
CALL_DE = re.compile(r"⟦([a-z]{1,3}|\d{1,2})⟧")
CALL_KEY = re.compile(r"⟦(p\d{3}):([a-z]{1,3}|\d{1,2})⟧")
CALL_EN = re.compile(r"\{([a-z]{1,3}|\d{1,2})\}")
NOTE_LINE = re.compile(r"^([a-z]{1,3}|\d{1,2})\)\s+(.*)")
FN_HEAD = re.compile(r"^(\d+|[IVXLC]+)(?:\.(\d{1,2})|([a-z]{1,3}))\)\s+")
HEB = re.compile(r"[֑-ׇא-ת][֑-ׇא-ת׳״'\" ־]*[֑-ׇא-ת׳״]|[א-ת]")
GRK = re.compile(r"[Ͱ-Ͽἀ-῿’]*[Ͱ-Ͽἀ-῿]+(?:[ ,][Ͱ-Ͽἀ-῿’]+)*")
# a part is built when the English of all its units is there (an agent's check uses C.PARTS)
PARTS = {k: v for k, v in C.PARTS.items() if all(
    (ROOT / "data" / "work" / f"u{n:02d}" / "en.txt").exists() for n, u in C.UNITS.items() if u[0] == k)}
PRINTED = {}  # page file -> printed page number (from the first line '@ N')

from oskit import oslib  # noqa: E402  # the shared build kit (openseforim/kit, module oskit.oslib)
HEAD = oslib.HEAD_OWN_CSS
read_blocks, split_spec, italics = oslib.read_blocks, oslib.split_spec, oslib.italics
seg_hash, seg_split = oslib.seg_hash, oslib.seg_split

STYLE = """/* Zunz, Vorträge: the source column is German (left to right, Latin type) with Hebrew and Greek words inside.
   The rules name '.row p.he.src' (not '.row > p.he.src'): in the Sentences view os.js puts the paragraphs of a
   row inside div.os-pair, and the German must keep its type, its side and its alignment there too. */
.row p.he.src{font-family:"Noto Serif",Georgia,serif!important;direction:ltr!important;text-align:left!important;line-height:1.65!important}
/* the German has the muted colour and a slightly smaller size, as in the other German readers */
.row p.he.src{color:var(--os-muted,var(--muted,#6b665e));font-size:.96rem!important}
.row p.he.src [lang="he"]{font-size:1.15em;unicode-bidi:isolate}
.row p.en [lang="he"]{font-size:1.12em;unicode-bidi:isolate}
p.title-he.src{font-family:"Noto Serif",Georgia,serif!important;direction:ltr;text-align:left;font-style:italic}
/* Sentences view: the German stays at the left and the English at the right (the shared rule puts the English
   in column 2 for the Hebrew readers); 'dense' lets the German, which comes second in a pair, go back into the
   row of its English */
@media (min-width:721px){
  html.os-sent main .row.segd{grid-auto-flow:row dense}
  html.os-sent main .row.segd .os-pair > p.he.src{grid-column:2}
  html.os-sent main .row.segd .os-pair > p.en{grid-column:3}
}
/* Phone (the columns stack): a clear space between the German and its English, and a larger space with a line
   before the next sentence pair, so that the eye sees which English belongs to which German (owner, 14-Dec-2026) */
@media (max-width:760px){
  main .row > p.en,main .row .os-pair > p.en{margin-top:.7em!important}
  main .row > p.he.src,main .row .os-pair > p.he.src{margin-bottom:0!important}
  html.os-sent main .row.segd .os-pair + .os-pair{margin-top:1.15em!important;padding-top:1.05em!important}
  main .row{padding-top:.9em;padding-bottom:.9em}
}
/* the notes, after the text of the part: smaller */
.row.fnrow b.mk .pg{font-style:normal;font-weight:400;color:var(--os-muted,var(--muted,#6b665e))}
h2.fnhead{margin-top:2.2em}
.row.fnrow p{font-size:.9rem!important;line-height:1.55!important}
.row.fnrow p.he.src{font-size:.86rem!important}
.row.fnrow b.mk{font-weight:600;font-style:italic;margin-right:.25em}
.row.fnrow a.fnback{text-decoration:none;margin-right:.3em}
/* the calls to the notes: larger than the shared .7rem, upright, bold, in the accent colour, on a light ground
   (owner, 14-Dec-2026: the small italic letters were hard to read); also a larger target for a finger */
table.srcs{border-collapse:collapse;width:100%;font-size:.95rem;margin:.4em 0 1.6em;table-layout:fixed}
table.srcs th,table.srcs td{text-align:left;vertical-align:top;padding:.3em .6em .3em 0;border-bottom:1px solid var(--rule,rgba(128,128,128,.3));overflow-wrap:anywhere}
table.srcs th{font:600 .72rem/1.4 system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--muted,#888)}
table.srcs th:first-child{width:30%}
table.srcs th:nth-child(2){width:26%}
.basis{color:var(--muted,#888)}
.p1832{font:500 .68rem/1 system-ui,sans-serif;color:var(--os-muted,var(--muted,#6b665e));white-space:nowrap;margin-right:.3em}
sup.fn{line-height:0;vertical-align:.45em;font-size:1em}
main sup.fn a{font:600 .82rem/1 system-ui,sans-serif!important;font-style:normal!important;color:var(--os-accent,#7a4b12)!important;
  background:color-mix(in srgb,var(--os-accent,#7a4b12) 13%,transparent);border-radius:.35em;padding:.12em .32em;margin:0 .1em;
  text-decoration:none!important;letter-spacing:.01em}
main sup.fn a:hover,main sup.fn a:focus-visible{background:color-mix(in srgb,var(--os-accent,#7a4b12) 28%,transparent)}
"""


def page_label(stem):
    return oslib.page_label(stem, PRINTED)


def spans(text):
    """Escaped text: the Hebrew and Greek runs get a lang attribute (font, and no mixing of directions)."""
    text = HEB.sub(lambda m: f'<span lang="he" dir="rtl">{m.group(0)}</span>', text)
    return GRK.sub(lambda m: f'<span lang="grc">{m.group(0)}</span>', text)


def spans_outside_tags(text):
    return "".join(p if p.startswith("<") else spans(p) for p in re.split(r"(<[^>]+>)", text))


def fn_id(stem, lab):
    return f"{stem}-{lab}"


def show_label(stem, lab):
    """The mark of a note as the print has it, where the page file needs another one (config.LABELS)."""
    return getattr(C, "LABELS", {}).get((stem, lab), lab)


def call_html(stem, lab, anchor):
    """A call to the note `lab` of page `stem`. The call in the English carries the id that the note's back link
    goes to."""
    ident = f' id="fnref-{fn_id(stem, lab)}"' if anchor else ""
    return (f'<sup class="fn"{ident}><a href="#fn-{fn_id(stem, lab)}" title="note {lab} of p. {page_label(stem)}">'
            f'{show_label(stem, lab)}</a></sup>')


from oskit import paths  # noqa: E402
CORPUS = paths.corpus()   # corpora/sefaria (OSKIT_CORPORA in CI); not ROOT.parent: CI has no such folder
if CORPUS is None:
    raise SystemExit("corpora/sefaria not found (set OSKIT_CORPORA)")
_works = {}


def _plain_name(s):
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    return s.replace("'", "").replace("’", "").lower().replace("ch", "h")      # Pesaḥim = Pesachim


def _work(kind, name):
    """(Sefaria title, text) of a tractate of the Jerusalem Talmud, the Mishnah or the Tosefta that is on disk."""
    if kind not in _works:
        folder, pre = {"Jerusalem Talmud": ("Yerushalmi", "Jerusalem Talmud "), "Mishnah": ("Mishnah", "Mishnah "),
                       "Tosefta": ("Tosefta", "Tosefta "), "tractate": ("Minor Tractates", "Tractate ")}[kind]
        _works[kind] = {}
        for p in sorted((CORPUS / folder).glob("*.json")):
            if "(" in p.stem:
                continue
            _works[kind][_plain_name(p.stem[len(pre):] if p.stem.startswith(pre) else p.stem)] = p
    if kind == "Mishnah" and _plain_name(name) == "avot":
        name = "Pirkei Avot"      # the file of Mishnah Avot
    p = _works[kind].get(_plain_name(name))
    if not p:
        return None, None
    if isinstance(p, Path):
        _works[kind][_plain_name(name)] = p = (p.stem, json.loads(p.read_text(encoding="utf-8"))["text"])
    return p


MORE = re.compile(r"\b(Jerusalem Talmud|Mishnah|Tosefta|tractate),? ((?:[A-Z][A-Za-zḥḤ'’]+)(?: [A-Z][A-Za-zḥḤ'’]+)?),? "
                  r"(?:ch\. )?(\d{1,2})(?:(?: §§? |:)(\d{1,2}))?")
AVOT = re.compile(r"\bAvot (?:ch\. )?(\d)\b(?!:\d)")
more_stats = {"linked": 0, "not found": []}


def link_more(text):
    """References to the Jerusalem Talmud, the Mishnah, the Tosefta and tractate Soferim (chapter, or chapter and
    halakhah) become links to Sefaria, if the tractate and the place are in the texts on disk. Zunz counts the
    sections of the Jerusalem Talmud as the old prints do; where Sefaria has no such halakhah the link goes to
    the chapter."""
    def one(m):
        kind, name, ch, h = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        title, body = _work(kind, name)
        if not title or not 1 <= ch <= len(body):
            more_stats["not found"].append(m.group(0))
            return m.group(0)
        ref = f"{title.replace(' ', '_')}.{ch}"
        if h and 1 <= int(h) <= len(body[ch - 1]):
            ref += f".{int(h)}"
        more_stats["linked"] += 1
        return f'<a class="ref" href="https://www.sefaria.org/{ref}">{m.group(0)}</a>'
    text = MORE.sub(one, text)
    # a leaf of the Babylonian Talmud in a tractate that the English spells with ḥ (Sefaria: ch)
    text = re.sub(r"(?<![\w,] )\b(Pesaḥim|Menaḥot|Zevaḥim|Ḥagigah|Ḥullin) (\d{1,3}[ab])\b(?![^<]*</a>)",
                  lambda m: f'<a class="ref" href="https://www.sefaria.org/{m.group(1).replace("ḥ", "ch").replace("Ḥ", "Ch")}.'
                            f'{m.group(2)}">{m.group(0)}</a>', text)
    return AVOT.sub(lambda m: f'<a class="ref" href="https://www.sefaria.org/Pirkei_Avot.{m.group(1)}">{m.group(0)}</a>', text)


CONC = {}      # page of the 2nd edition -> pages of the 1st edition (1832) that begin on it (scripts/concordance.py)
_cf = ROOT / "data" / "concordance.json"
if _cf.exists():
    CONC = json.loads(_cf.read_text(encoding="utf-8"))["second_to_first"]


def first_edition(out):
    """After each page box: the page of the first edition (1832) that begins on that page, from the concordance
    printed at the end of the 1892 edition."""
    def add(m):
        ks = CONC.get(m.group(2))
        if not ks:
            return m.group(0)
        lab = str(ks[0]) if len(ks) == 1 else f"{ks[0]}–{ks[-1]}"
        return (m.group(0) + f' <span class="p1832" title="Page {lab} of the first edition (Berlin 1832), by the '
                f'concordance of pages at the end of the 1892 edition">1832: {lab}</span>')
    return re.sub(r'(<a class="scanlink"[^>]*data-scan-label="p\. (\d+)"[^>]*>[^<]*</a>)', add, out)


def fmt_de(text):
    out = first_edition(oslib.fmt_he(text, TOK, page_label, C.scan_url, C.SCAN_NAME))   # escapes; page boxes
    out = CALL_KEY.sub(lambda m: call_html(m.group(1), m.group(2), False), out)
    return spans_outside_tags(italics(out))


def fmt_en(text, before="", keys=None):
    """English: italics, citations as Sefaria links, [translator's additions] in gray, ⟨brackets of the print⟩ as
    plain square brackets, calls, ⚠ marks. `keys`: the calls of the German row, [(stem, mark)], for the calls."""
    text = cite.link_outside_osv(link_more(italics(e(text, quote=False))), before)
    text = re.sub(r"\[([^\]]+)\]", r'<span class="ref">[\1]</span>', text)
    text = text.replace("⟨", "[").replace("⟩", "]")
    left = list(keys or [])

    def call(m):
        hit = next((k for k in left if k[1] == m.group(1)), None)
        if not hit:
            return m.group(0)
        left.remove(hit)
        return call_html(hit[0], hit[1], True)
    text = CALL_EN.sub(call, text)
    text = re.sub(r"\s*⚠(\d+)", r' <a class="warn" href="#n\1" id="r\1" title="uncertain rendering">⚠\1</a>', text)
    return spans_outside_tags(text)


def parse_pages(stems, upto=None):
    """Units [(kind 'h'|'p', text, page on which it begins)] and notes {(stem, mark): text} of a run of pages.
    A call ⟦a⟧ becomes ⟦p020:a⟧. `upto`: stop before the first page file that is not there (an agent's check)."""
    units, notes, order = [], {}, []
    open_par = False
    for spec in stems:
        stem, mode, kth = split_spec(spec)
        f = ROOT / "data" / "de" / f"{stem}.txt"
        if not f.exists():
            if upto:
                break
            sys.exit(f"no page file {f}")
        lines = f.read_text(encoding="utf-8").splitlines()
        if lines and lines[0].startswith("@"):
            PRINTED[stem] = lines[0][1:].strip().strip("[]"); lines = lines[1:]
        body, fn = lines, []
        marks = [l.strip() for l in lines]
        if "---" in marks:
            k = marks.index("---")
            body, fn = lines[:k], lines[k + 1:]
        if mode:      # a part that ends or begins at the kth heading of the page
            heads = [i for i, l in enumerate(body) if l.strip().startswith("# ")]
            cut = heads[kth - 1]
            body = body[:cut] if mode == "-" else [""] + body[cut:]
        while body and not body[-1].strip():
            body = body[:-1]
        first, called = True, []
        for l in body:
            s = l.strip()
            if not s:
                open_par = False
                continue
            called += CALL_DE.findall(s)
            s = CALL_DE.sub(lambda m: f"⟦{stem}:{m.group(1)}⟧", s)
            tok = ""
            if first:
                tok, first = f"{{page:{stem}}} ", False
            if s.startswith("#"):
                units.append(["h", tok + s.lstrip("# ").strip(), stem]); open_par = False
                continue
            if open_par and units and units[-1][0] == "p":
                units[-1][1] += " " + tok + s
            else:
                units.append(["p", tok + s, stem])
            open_par = True
        if mode == "-":
            open_par = False
        for l in fn:
            s = l.strip()
            if not s:
                continue
            m = NOTE_LINE.match(s)
            if not m:
                sys.exit(f"{stem}: a note line must begin with its mark ('a) ', 'cc) ', '1) '): {s[:50]}")
            if m.group(1) not in called:
                if mode:      # the call is in the other half of a divided page
                    continue
                sys.exit(f"{stem}: note {m.group(1)}) has no call ⟦{m.group(1)}⟧ in the text of the page")
            if (stem, m.group(1)) in notes:
                sys.exit(f"{stem}: two notes {m.group(1)})")
            notes[(stem, m.group(1))] = m.group(2)
            order.append((stem, m.group(1)))
        for lab in called:
            if (stem, lab) not in notes:
                sys.exit(f"{stem}: the call ⟦{lab}⟧ has no note line '{lab}) ...' after '---'")
            if called.count(lab) > 1:
                sys.exit(f"{stem}: the call ⟦{lab}⟧ stands more than once")
    return [tuple(u) for u in units], notes, order


def fn_key(block):
    """('3', 'a') of an English note block '3a) ...' or ('3', '1') of '3.1) ...'; and the text."""
    m = FN_HEAD.match(block)
    if not m:
        return None, block
    return (m.group(1), m.group(2) or m.group(3)), block[m.end():]


def check_english(name, units, notes, order, en, fn_en, warn):
    """The English of a run of units against the German: counts, marks ¦, calls, note marks, ⚠ notes."""
    errs = []
    if len(units) != len(en):
        errs.append(f"German {len(units)} units (headings and paragraphs), English {len(en)} blocks")
    for u, ((kind, h, _), x) in enumerate(zip(units, en), 1):
        hs, xs = h.split("¦"), x.split("¦")
        if len(hs) != len(xs):
            errs.append(f"unit {u}: {len(hs)} German pieces and {len(xs)} English pieces (marks ¦): {x[:40]}")
            continue
        for k, (a, b) in enumerate(zip(hs, xs), 1):
            hc, xc = sorted(m[1] for m in CALL_KEY.findall(a)), sorted(CALL_EN.findall(b))
            if hc != xc:
                errs.append(f"unit {u}, piece {k}: calls in the German {hc}, in the English {xc}: {b[:40]}")
    called = [k for _, h, _ in units for k in CALL_KEY.findall(h)]
    want = [k for k in order if k in called]
    got = [fn_key(b)[0] for b in fn_en]
    want_p = [(page_label(s), lab) for s, lab in want]
    if got != want_p:
        errs.append(f"notes: the German has {len(want_p)}, the English {len(got)} blocks")
        for i in range(max(len(got), len(want_p))):
            a = want_p[i] if i < len(want_p) else None
            b = got[i] if i < len(got) else None
            if a != b:
                errs.append(f"  note block {i + 1}: expected {a}, found {b}")
                break
    marks = set(re.findall(r"⚠(\d+)", " ".join(en + fn_en)))
    if marks - set(warn):
        errs.append(f"no note in notes.json for ⚠{sorted(marks - set(warn), key=int)}")
    if set(warn) - marks:
        errs.append(f"notes.json has notes with no mark in the text: {sorted(set(warn) - marks, key=int)}")
    if errs:
        sys.exit(f"{name}:\n  " + "\n  ".join(errs))
    return want


def unit_slice(n):
    """The German units and notes of an agent's unit: the units of its part that begin on its pages."""
    part, a, b = C.UNITS[n]
    PARTS.setdefault(part, C.PARTS[part])
    # all the pages of the part that are there: the last paragraph of a unit can run over many pages (in
    # chapter 2 one paragraph runs from p. 22 to p. 29)
    stems = PARTS[part][2]
    units, notes, order = parse_pages(stems, upto=True)
    mine = [u for u in units if a <= int(u[2][1:]) <= b]
    return mine, notes, order


def unit_files(n):
    d = ROOT / "data" / "work" / f"u{n:02d}"
    return (read_blocks(d / "en.txt"), read_blocks(d / "fn.en.txt"),
            json.loads((d / "notes.json").read_text(encoding="utf-8")))


def check_unit(n):
    en, fn_en, warn = unit_files(n)
    if n in getattr(C, "OPEN_UNITS", ()):
        # a piece of a paragraph that runs over more than one unit: the units, the marks ¦ and the calls can be
        # compared only when the part is joined; here: the form of the note blocks and the ⚠ notes
        bad = [b[:30] for b in fn_en if fn_key(b)[0] is None]
        if bad:
            sys.exit(f"unit {n}: note blocks that do not begin with page and mark ('66a) ', '66.1) '): {bad}")
        marks = set(re.findall(r"⚠(\d+)", " ".join(en + fn_en)))
        if marks != set(warn):
            sys.exit(f"unit {n}: ⚠ marks {sorted(marks, key=int)} and notes.json {sorted(warn, key=int)} differ")
        print(f"unit {n}: {len(en)} blocks, {len(fn_en)} notes, {len(warn)} ⚠ notes (an open unit: units, marks ¦ "
              f"and calls are checked when the part is joined)")
        print("check passed")
        return
    units, notes, order = unit_slice(n)
    want = check_english(f"unit {n}", units, notes, order, en, fn_en, warn)
    print(f"unit {n}: {len(units)} units, {len(want)} notes, {len(warn)} ⚠ notes")
    print("check passed")


def assemble(num):
    """Join the units of a part into data/en/part-NN.*; the ⚠ marks are numbered through the part."""
    ns = sorted(n for n, v in C.UNITS.items() if v[0] == num)
    if not ns or not all((ROOT / "data" / "work" / f"u{n:02d}" / "en.txt").exists() for n in ns):
        return
    en, fn, warn, off = [], [], {}, 0
    for n in ns:
        a, b, w = unit_files(n)

        def shift(s, off=off):
            return re.sub(r"⚠(\d+)", lambda m: f"⚠{int(m.group(1)) + off}", s)
        for x in a:
            x = shift(x)
            if x.startswith("+ ") and en:      # the next piece of the paragraph of the unit before
                en[-1] = en[-1] + " ¦ " + x[2:]
            else:
                en.append(x)
        fn += [shift(x) for x in b]
        warn.update({str(int(k) + off): v for k, v in w.items()})
        off += max([int(k) for k in w] or [0])
    # the notes in the order of the print (page, then place on the page): a paragraph of one unit can call notes
    # on a page whose other notes belong to the next unit
    units, notes, order = parse_pages(PARTS[num][2])
    called = {k for _, h, _ in units for k in CALL_KEY.findall(h)}
    want = [(page_label(st), lab) for st, lab in order if (st, lab) in called]
    have = {}
    for x in fn:
        k = fn_key(x)[0]
        if k in have:
            sys.exit(f"part {num}: two units have a note block {k[0]}{k[1]})")
        have[k] = x
    if set(have) == set(want):
        fn = [have[k] for k in want]
    out = ROOT / "data" / "en"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"part-{num:02d}.en.txt").write_text("\n\n".join(en) + "\n", encoding="utf-8")
    (out / f"part-{num:02d}.fn.en.txt").write_text("\n\n".join(fn) + "\n", encoding="utf-8")
    (out / f"part-{num:02d}.notes.json").write_text(json.dumps(warn, ensure_ascii=False, indent=1) + "\n",
                                                    encoding="utf-8")


_cache = {}


def part_rows(num):
    """The rows of a part in the order of the page: [{'kind': 'h'|'p'|'n', 'de', 'en', 'page', ...}]. A row of
    the text is a heading or a piece of a paragraph (cut at ¦); after it come the notes that it calls ('n'), in
    the order of the calls."""
    if num in _cache:
        return _cache[num]
    units, notes, order = parse_pages(PARTS[num][2])
    d = ROOT / "data" / "en"
    en = read_blocks(d / f"part-{num:02d}.en.txt")
    fn_en = read_blocks(d / f"part-{num:02d}.fn.en.txt")
    warn = json.loads((d / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
    want = check_english(f"part {num}", units, notes, order, en, fn_en, warn)
    fn_text = {k: fn_key(b)[1] for k, b in zip(want, fn_en)}
    rows, cur = [], None
    for (kind, h, start), x in zip(units, en):
        for k, (a, b) in enumerate(zip(h.split("¦"), x.split("¦"))):
            a, b = a.strip(), b.strip()
            starts = TOK.findall(a)
            page = start if k == 0 else cur
            rows.append({"kind": kind, "de": a, "en": b, "page": page, "cont": k > 0,
                         "keys": CALL_KEY.findall(a)})
            cur = starts[-1] if starts else (page or cur)
            for key in CALL_KEY.findall(a):
                rows.append({"kind": "n", "de": notes[key], "en": fn_text[key], "page": key[0], "key": key})
    _cache[num] = rows, warn
    return _cache[num]


def part_page(num):
    title, subtitle, stems = PARTS[num]
    rows_in, warn = part_rows(num)
    for stem in dict.fromkeys(split_spec(s)[0] for s in stems):
        if not (DOCS / "scans" / f"{stem}.jpg").exists():
            sys.exit(f"part {num}: no page image docs/scans/{stem}.jpg; run scripts/make_scans.py {int(stem[1:])}")
    segs = oslib.seg_rows(ROOT, num)
    rows, note_rows, n_text, n_notes = [], [], 0, 0
    for i, r in enumerate(rows_in, 1):
        h, x, kind = r["de"], r["en"], r["kind"]
        sg = segs.get(f"u{i}")
        if sg and (sg["he"] != seg_hash(h) or sg["en"] != seg_hash(x)):
            print(f"part {num}: row u{i} changed since it was aligned; shown as one paragraph (run scripts/seg_align.py)")
            sg = None
        pre = up = ""
        if kind == "n":
            n_notes += 1
            stem, lab = r["key"]
            fid = fn_id(stem, lab)
            cls = "row fnrow"
            lab_txt = f"note {lab}, p. {page_label(stem)}"
            ln, href = f'{lab}<span aria-hidden="true"> ↩</span>', f"#fnref-{fid}"
            # the target of the call and the link back stand INSIDE the first sentence of each column: the
            # sentence view keeps only the sentence spans and the phone layout hides the row number
            up = (f'<a class="fnback" href="#fnref-{fid}" title="Back to the place of note {lab} in the text" '
                  f'aria-label="Back to the text">↩</a><b class="mk"><span class="pg">p. {page_label(stem)},</span> '
                  f'{show_label(stem, lab)})</b> ')
            pre = f'<span class="fntarget" id="fn-{fid}" style="scroll-margin-top:6rem"></span>' + up
        else:
            n_text += 1
            cls = "row head" if kind == "h" else "row cont" if r["cont"] else "row"
            starts = TOK.findall(h)
            pg = ([r["page"]] if r["page"] and not h.startswith("{page:") else []) + starts
            nums = [page_label(s) for s in pg]
            lab_txt = f"row {i}, " + (f"p. {nums[0]}" if len(nums) == 1 else f"pp. {nums[0]}–{nums[-1]}")
            ln, href = str(n_text), f"#u{i}"
        keys = r.get("keys")
        if sg:
            hp, ep = seg_split(h, sg["he_cuts"]), seg_split(x, sg["en_cuts"])
            de_html = " ".join(f'<span class="s" data-s="{k}">{pre if k == 1 else ""}{fmt_de(s)}</span>'
                               for k, s in enumerate(hp, 1))
            left = list(keys or [])
            parts = []
            for k, s in enumerate(ep, 1):
                mine = []
                for lab in CALL_EN.findall(s):
                    hit = next((q for q in left if q[1] == lab), None)
                    if hit:
                        left.remove(hit); mine.append(hit)
                parts.append(f'<span class="s" data-s="{k}">{up if k == 1 else ""}'
                             f'{fmt_en(s, " ".join(ep[:k - 1]), mine)}</span>')
            en_html = " ".join(parts)
            cls += " segd"
        else:
            de_html, en_html = pre + fmt_de(h), up + fmt_en(x, "", keys)
        (note_rows if kind == "n" else rows).append(
            f'<div class="{cls}" id="u{i}" data-label="{lab_txt}"><a class="ln" href="{href}">{ln}</a>'
            f'<p class="he src" lang="de" dir="ltr">{de_html}</p><p class="en">{en_html}</p></div>')
    if note_rows:      # owner, 14-Dec-2026: the notes are not mixed into the text; they follow it on the same page
        rows.append(f'<h2 class="fnhead" id="zunz-notes">{C.NOTES_HEAD}</h2>')
        rows += note_rows
    warn_rows = "\n".join(
        f'<li id="n{k}"><a href="#r{k}">⚠{k}</a> <span class="src-inline" lang="de">{spans(e(v["de"]))}</span>'
        f' — {spans_outside_tags(cite.link(italics(e(v["note"], quote=False))))}</li>' for k, v in warn.items())
    labels = [page_label(s) for s in dict.fromkeys(split_spec(x)[0] for x in stems)]
    pages = labels[0] if len(labels) == 1 else f"{labels[0]}–{labels[-1]}"
    page = HEAD.format(title=f"{e(title)} — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Part {num}</span></nav>
<p class="title-he src" lang="de" dir="ltr">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
<p class="sub">{e(subtitle)}</p>
<details class="about"><summary>About this text</summary>
<p class="meta">Pp. {pages} ({C.EDITION}). One row is one heading or one paragraph; a long paragraph is divided
into rows at sentence ends by the editor. The small letters and numbers in the text are the calls of the print to
its notes at the foot of the page; here the notes follow the text of the chapter, in the order of the print,
each with its printed page and its mark, and ↩ goes back to the call. Notes with a single letter are Zunz's notes of 1832; notes with a double letter were added in the edition of
1892; a numbered note gives another wording for the words at its call. Plain square brackets are those of the
print, which mark the author's later changes and additions; <span class="ref">[gray brackets]</span> are the
translator's. Boxes marked "p. N" in the German show where a printed page begins; they link to {C.SCAN_NAME}, and
the <b>Scan</b> button at the top shows the page beside the text. <a class="warn" href="#notes">⚠</a> marks an
uncertain rendering or reading. Zunz's references are kept as he gives them. Spelling is as printed.</p>
</details>
</header>
<main class="prose">
{chr(10).join(rows)}
</main>
<footer id="notes">
{('<h2>Uncertain renderings</h2>' + chr(10) + '<ul class="notes">' + chr(10) + warn_rows + chr(10) + '</ul>') if warn_rows else ''}
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav>
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {n_text} rows of text, {n_notes} notes")


def sources_page():
    """docs/sources.html from data/abbreviations.json (scripts/make_abbr.py): Zunz's short references, the English
    short forms of the translation, and what each one is."""
    f = ROOT / "data" / "abbreviations.json"
    if not f.exists():
        return ""
    groups = [("general", "General abbreviations"), ("bible", "Books of the Bible and of the New Testament"),
              ("rabbinic", "Mishnah, Talmud and Midrash"), ("ancient", "Ancient authors and laws"),
              ("hebrew", "Medieval and later Hebrew books"),
              ("scholars", "Scholars and periodicals of the 17th to 19th centuries")]
    items = json.loads(f.read_text(encoding="utf-8"))
    body = []
    for g, label in groups:
        rows = [x for x in items if x.get("group") == g]
        if not rows:
            continue
        trs = []
        for x in rows:
            mark = {"probable": ' <span class="basis">(probable)</span>',
                    "guess": ' <span class="basis">(not certain)</span>'}.get(x.get("basis"), "")
            trs.append(f'<tr><td lang="de">{spans(e(x["zunz"]))}</td><td>{spans(italics(e(x.get("en", ""))))}</td>'
                       f'<td>{spans(italics(e(x.get("full", ""))))}{mark}</td></tr>')
        body.append(f'<h2>{label}</h2>\n<table class="srcs"><thead><tr><th>Zunz</th><th>In the English</th>'
                    f'<th>What it is</th></tr></thead><tbody>\n' + "\n".join(trs) + "\n</tbody></table>")
    page = HEAD.format(title=f"Sources and abbreviations — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Sources</span></nav>
<p class="title-he src" lang="de" dir="ltr">{C.TITLE_HE}</p>
<h1>Zunz's sources and abbreviations</h1>
<p class="sub">The short references and abbreviations of the book, the English forms that the translation uses for
them, and what each one is. The table covers the chapters that are in the reader and grows with them. The
identifications are the editor's; Zunz gives no list. "Probable" marks an identification that was not yet
checked against a catalogue; "not certain" marks a guess.</p>
</header>
<article class="bgnote">
{chr(10).join(body)}
</article>
</body>
</html>
"""
    (DOCS / "sources.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/sources.html: {len(items)} entries")
    return '<p class="about-link"><a href="sources.html">Zunz\'s sources and abbreviations →</a></p>\n'


def show(num):
    for i, r in enumerate(part_rows(num)[0], 1):
        print(f"--- u{i} [{r['kind']}] {r['page']}\n{r['de']}\n>> {r['en']}\n")


def main():
    if "--check-unit" in sys.argv:
        return check_unit(int(sys.argv[sys.argv.index("--check-unit") + 1]))
    for k in sorted(PARTS):
        assemble(k)
    if "--show" in sys.argv:
        return show(int(sys.argv[sys.argv.index("--show") + 1]))
    DOCS.mkdir(exist_ok=True)
    (DOCS / "style.css").write_text(STYLE, encoding="utf-8")
    for k in sorted(PARTS):
        part_page(k)
    oslib.index_page(ROOT, DOCS, C, sources_page() + oslib.toc_parts(PARTS, C.REST))
    oslib.background_page(ROOT, DOCS, C)
    oslib.work_json(DOCS, C.WORK)
    oslib.postbuild(C.WORK["slug"], DOCS)
    print(f"Jerusalem Talmud, Mishnah, Tosefta: {more_stats['linked']} linked; not found: {sorted(set(more_stats['not found']))}")


if __name__ == "__main__":
    main()
