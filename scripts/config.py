"""Settings of the reader of Zunz, Die gottesdienstlichen Vorträge der Juden; used by build_site.py, make_scans.py
and the sentence scripts."""
from pathlib import Path

SLUG = "zunz-vortraege"
SHORT = "Zunz, Die gottesdienstlichen Vorträge der Juden"
TITLE_HE = "Die gottesdienstlichen Vorträge der Juden, historisch entwickelt"   # the title in the source language
TITLE_HTML = "Leopold Zunz, <i>Die gottesdienstlichen Vorträge der Juden</i>"
SUBTITLE = ("The Discourses of the Jews in Divine Worship, Historically Developed (1832; 2nd edition 1892): the "
            "first history of the midrash and of the synagogue sermon, with an English translation")
EDITION = "2nd edition, Frankfurt am Main 1892"
SCAN_NAME = "the colour scan of the Graduate Theological Union copy (archive.org)"
LANGS = "German and English"
SRC_NAME = "German"
NOTES_HEAD = "Zunz's notes"
REST = "Chapters 6 to 24, the two prefaces and the registers"

# Page files: data/de/pNNN.txt and docs/scans/pNNN.jpg = image NNN of the archive.org scan (leaves count from 0).
# Printed page = image - 17 (image 18 = p. 1).
IA = "https://archive.org/details/bub_gb_INgLAAAAYAAJ"
SCAN_ZIP = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\openseforim-scans\scans"
                r"\zunz-gottesdienstliche-vortraege\bub_gb_INgLAAAAYAAJ_jp2.zip")


# The page images of the reader (docs/scans) and the links of the page boxes are from a second scan, in colour:
# archive.org diegottesdienstl0000zunz (Graduate Theological Union copy, scanned 2023). Its image for the same
# printed page is the page-file number + 3 (checked at pp. 3, 100, 300, 480). The OCR is from the Google scan.
IA2 = "https://archive.org/details/diegottesdienstl0000zunz"
SCAN2_ZIP = SCAN_ZIP.with_name("diegottesdienstl0000zunz_jp2.zip")
SCAN2_OFFSET = 3


def scan_url(stem):
    return f"{IA2}/page/n{int(stem[1:4]) + SCAN2_OFFSET}/mode/1up"


def _pages(a, b):
    return [f"p{i:03d}" for i in range(a, b + 1)]


# number: (title, subtitle, page files). 'p030-1' = the page up to its 1st heading; 'p030+1' = from that heading.
PARTS = {
    1: ("Chapter 1: Introduction",
        "The synagogue as the bearer of Jewish nationality; the readings from the Torah and the Prophets, their "
        "translation and their exposition; the written and the oral Torah; the task of the book",
        _pages(18, 29) + ["p030-1"]),
    2: ("Chapter 2: Divrei ha-Yamim, or the Books of Chronicles",
        "The books of Chronicles, Ezra and Nehemiah as one work; its age, its sources and its manner; the "
        "beginnings of the midrash in the Bible itself",
        ["p030+1"] + _pages(31, 53)),
    3: ("Chapter 3: Midrash",
        "The study of the Torah and its two forms, halakhah and aggadah; the schools and their teachers; the "
        "Mishnah, the Tosefta, the halakhic midrashim and the two Talmuds",
        _pages(54, 77) + ["p078-1"]),
    4: ("Chapter 4: Aggadah",
        "The aggadah beside the halakhah: the free exposition of Scripture, its forms and its place in the "
        "life of the people",
        ["p078+1"] + _pages(79, 81) + ["p082-1"]),
    5: ("Chapter 5: Targumim",
        "The Aramaic translations of Scripture: Onkelos, Jonathan on the Prophets, the Jerusalem Targum on "
        "the Torah, and the Targumim on the Ketuvim",
        ["p082+1"] + _pages(83, 103)),
}

# The agents' units: number -> (part, first page image, last page image). A unit has the paragraphs that begin
# on its pages; its English is in data/work/uNN/ and build_site.py joins the units of a part.
UNITS = {1: (1, 18, 22), 2: (1, 23, 30),
         3: (2, 30, 34), 4: (2, 35, 39), 5: (2, 40, 44), 6: (2, 45, 49), 7: (2, 50, 53),
         # chapter 3: cut at paragraph starts found in the OCR (a unit has the paragraphs that begin on its pages)
         8: (3, 54, 57), 9: (3, 58, 59), 10: (3, 60, 64), 11: (3, 65, 69), 12: (3, 70, 72), 13: (3, 73, 78),
         # chapter 4 (one unit) and chapter 5. In chapter 5 two paragraphs run over 7 to 10 pages, so units 16,
         # 17 and 20 CONTINUE the paragraph of the unit before: their first English block begins with '+ ' and
         # the build joins it to the block before (see OPEN_UNITS).
         14: (4, 78, 81), 15: (5, 82, 85), 16: (5, 86, 88), 17: (5, 89, 91), 18: (5, 92, 96), 19: (5, 97, 99),
         20: (5, 100, 103)}
# Units whose English is a piece of a paragraph that runs over more than one unit: they are checked when the
# part is joined, not one by one.
OPEN_UNITS = {15, 16, 17, 19, 20}

# The mark of a note as the print has it, where the page file must use letters: on pp. 38 and 53 two added notes
# are marked with a letter and a raised number.
LABELS = {("p055", "aa"): "a¹", ("p055", "ab"): "a²", ("p070", "aa"): "a¹", ("p070", "ab"): "a²"}

ABOUT = """Leopold Zunz (1794–1886), the founder of the academic study of Judaism (<i>Wissenschaft des
Judentums</i>), published this book in Berlin in 1832. It is a history of the public teaching of the synagogue:
the reading and translation of Scripture, the midrash and its collections, the sermon, and the growth of the
liturgy, from the Bible to the author's own day, in 24 chapters. This reader gives the German text of the second
edition (1892), which was printed from Zunz's own copy with his changes and additions, beside a close English
translation."""

BACKGROUND_BLURB = ""

INDEX_BODY = """<h2>The German text</h2>
<ul>
<li><b>Base text:</b> the second edition, <i>Die gottesdienstlichen Vorträge der Juden, historisch entwickelt</i>
(Frankfurt am Main: J. Kauffmann, 1892), edited by N. Brüll from the author's own copy; the preface, by
M. Steinschneider, is dated November 1891. Two scans of two copies were used (both public domain): the Harvard
copy on <a href="https://archive.org/details/bub_gb_INgLAAAAYAAJ">archive.org</a>, for the OCR, and the copy of
the Graduate Theological Union on <a href="https://archive.org/details/diegottesdienstl0000zunz">archive.org</a>,
a colour scan, for the page images of this reader and for the reading of doubtful letters.</li>
<li><b>Square brackets.</b> The preface of 1892 says that the changes and additions of the author are marked by
brackets. They are kept here exactly as printed, in the text and in the notes.</li>
<li><b>The notes.</b> The print has the notes at the foot of each page: Zunz's notes of 1832 with a letter
(<i>a</i>, <i>b</i>, <i>c</i>; the letters begin again on each page), added notes with a double letter
(<i>cc</i>), and short numbered notes that give another wording for the words at their call. In this reader the
notes follow the text of each chapter on the same page; a call jumps to its note, and ↩ goes back.</li>
<li><b>How the text was made:</b> the pages were read by OCR (Kraken); then every page was read against the scan
for the Hebrew, Aramaic and Greek words, which the OCR loses, for the brackets and for the notes. Spelling is as
printed.</li>
<li><b>Pages of the first edition.</b> After each page box, "1832: N" gives the page of the first edition (Berlin
1832) that begins there, from the concordance of pages printed at the end of the 1892 edition. The literature
mostly cites the first edition.</li>
<li><b>Rows:</b> one row for each printed paragraph; a long paragraph is divided into rows at sentence ends by
the editor.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>English.</b> Close to the German, and literal. Hebrew and Greek words stand in their own letters, with a
transliteration or gloss in gray brackets where it helps. Zunz's references are kept as he gives them, with
English words for the German abbreviations (see the page of his sources and abbreviations); a reference to the
Bible, the Mishnah, the Tosefta or one of the two Talmuds opens the passage from Sefaria.</li>
<li><b>Brackets.</b> <span class="ref">[Gray brackets]</span> are the translator's. Plain square brackets are
those of the print.</li>
<li><b>Uncertain renderings and readings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>"""

WORK = {"schema": 1, "slug": SLUG, "order": 41, "kind": "translation",
        "title": "Leopold Zunz, *Die gottesdienstlichen Vorträge der Juden*",
        "short_title": "*Die gottesdienstlichen Vorträge der Juden*", "title_he": "",
        "author": "Leopold Zunz (1794–1886)",
        "source_lang": "German",
        "status_label": "In progress · chapters 1–5 of 24 (pp. 1–86)",
        "start": "part-01.html", "start_label": "Chapter 1",
        "summary": "The first history of the midrash and of the synagogue sermon, from the Bible to 1832, with "
                   "an English translation.",
        "base_edition": {"label": "2nd edition, Frankfurt am Main 1892; scans of the Harvard copy and of the "
                                  "Graduate Theological Union copy (archive.org)",
                         "scan_url": IA2,
                         "scan_rights": {"name": "public domain"}},
        "method": "German at the left and English at the right in aligned rows, the notes after the text of "
                  "each chapter; German from OCR, with the Hebrew and Greek words, the brackets and the notes read "
                  "from the scan.",
        "cite": "Leopold Zunz, *Die gottesdienstlichen Vorträge der Juden*, German text with English "
                "translation, ed. Ezra Brand. Open Seforim",
        "url": f"https://openseforim.org/{SLUG}/", "repo": f"https://github.com/openseforim/{SLUG}", "doi": "10.5281/zenodo.25419262",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
