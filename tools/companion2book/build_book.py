#!/usr/bin/env python3
"""Render all ten Companion units into one book, with covers.

    python3 build_book.py [out/AlHasan_Book2_Companion_Complete.docx]

The unit pages are the same ones build_docx.py produces, one after another;
everything added here is front and back matter.
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from docx import Document                     # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Inches                # noqa: E402

import render                                 # noqa: E402
from render import ACCENT, MUTED, para, _rule, sub  # noqa: E402

UNITS = list(range(1, 11))
COURSE = "Al-Hasan International"
BOOK = "Student Book 2 — Companion"
LEVEL = "Lower B1  ·  CEFR A2+/B1"
AUTHOR = "Mohamad Khorbatli"
PHONE = "+963-955785033"


def load(n):
    """Import unitN/unit.py under its own name."""
    path = os.path.join(HERE, f"unit{n}")
    sys.path.insert(0, path)
    for m in ("unit",):
        sys.modules.pop(m, None)
    mod = importlib.import_module("unit")
    sys.path.remove(path)
    return mod


def centred(doc, text, **kw):
    p = para(doc, text, **kw)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return p


def front_cover(doc, metas):
    for _ in range(4):
        para(doc, "", size=11)
    centred(doc, COURSE, size=15, bold=True, color=MUTED, after=4)
    centred(doc, BOOK, size=34, bold=True, color=ACCENT, after=6)
    p = centred(doc, LEVEL, size=13, italic=True, color=MUTED, after=16)
    _rule(p)

    centred(doc, "Ten units  ·  710 exercises  ·  40 audio scripts",
            size=12, after=3)
    centred(doc, "Every listening printed in full  ·  Complete answer key",
            size=12, after=3)
    centred(doc, "Seventy companion videos, one for every listening, "
                 "grammar, vocabulary and writing lesson",
            size=12, after=26)

    centred(doc, "Written for the staff of the Al-Hasan Group",
            size=11, italic=True, color=MUTED, after=30)

    p = centred(doc, AUTHOR, size=13, bold=True, after=2)
    _rule(p)
    centred(doc, PHONE, size=11, color=MUTED, after=2)
    centred(doc, "First edition", size=10, italic=True, color=MUTED)
    doc.add_page_break()


def how_to_use(doc):
    render.head(doc, "How to use this book", before=0)
    para(doc, "This Companion runs unit for unit beside Student Book 2. "
              "Unit 1 here answers Unit 1 there, and so on to Unit 10. The "
              "topics are the same; the cases, the conversations and the "
              "people are new, so a class can work through both without "
              "meeting the same material twice.", after=8)
    sub(doc, "What a unit contains")
    for line in [
        "An opener — the themes, the objectives, and three questions to "
        "ask before anything is read.",
        "Four lessons: vocabulary, listening, grammar and reading, each "
        "built from the work the Group actually does.",
        "Seventy-one lettered exercises, graded from recognition to "
        "production.",
        "A Discuss set and an Ask your classmates set at the close of "
        "every section, so no section ends without talk.",
        "The writing lesson last, where the unit's language is used to "
        "produce one real document.",
        "Four audio scripts, printed in full — there is no separate "
        "script booklet and no teacher's book.",
        "A complete answer key for the unit.",
    ]:
        para(doc, "·  " + line, indent=0.28, after=4)

    sub(doc, "The audio")
    para(doc, "Every audio script in this book has a video of its own: the "
              "scene is played out, the speech runs at ninety per cent of "
              "normal speed, key words appear as cards as they are said, "
              "and English and Arabic subtitles run together. Each video "
              "previews the situation before the conversation and asks "
              "review questions after it.", indent=0.28, after=6)
    para(doc, "The grammar, vocabulary and writing lessons have videos too "
              "— seventy in all, seven for each unit.", indent=0.28)

    sub(doc, "A note on the answer key")
    para(doc, "Comprehension answers accept any wording that carries the "
              "same meaning. Where an exercise asks for the learner's own "
              "work, the key says so rather than inventing an answer.",
         indent=0.28)
    doc.add_page_break()


def contents(doc, metas):
    render.head(doc, "Contents", before=0)
    for n, M in zip(UNITS, metas):
        p = para(doc, f"{M['number']} · {M['title']}", size=12.5, bold=True,
                 color=ACCENT, before=10, after=2)
        para(doc, " · ".join(M["themes"]), size=10, italic=True,
             color=MUTED, indent=0.28, after=2)
        para(doc, M["header"], size=9.5, color=MUTED, indent=0.28, after=2)
    doc.add_page_break()


def back_cover(doc):
    doc.add_page_break()
    for _ in range(3):
        para(doc, "", size=11)
    centred(doc, BOOK, size=24, bold=True, color=ACCENT, after=4)
    p = centred(doc, LEVEL, size=12, italic=True, color=MUTED, after=18)
    _rule(p)

    centred(doc, "A companion course for the people who run the Group's "
                 "trade", size=13, bold=True, after=12)

    for line in [
        "Ten units that follow Student Book 2 unit for unit, at lower B1, "
        "with new cases and new conversations throughout.",
        "Buying and selling, suppliers and prices, payment and shipping, "
        "goods and claims, quoting, credit, delays, and the figures at the "
        "end of a year.",
        "Seven hundred and ten exercises, forty printed audio scripts, and "
        "an answer key for every one of them.",
        "Writing last in every unit: an enquiry, a counter-offer, an "
        "instruction to the bank, a claim, a quotation, a reminder, a "
        "letter about a delay, a one-page proposal.",
        "Seventy videos, one for every listening, grammar, vocabulary and "
        "writing lesson, at ninety per cent speech speed with English and "
        "Arabic subtitles.",
    ]:
        para(doc, "·  " + line, size=11, indent=0.5, after=6)

    para(doc, "", size=11, after=18)
    p = centred(doc, AUTHOR, size=13, bold=True, after=2)
    _rule(p)
    centred(doc, PHONE, size=11, color=MUTED, after=2)
    centred(doc, "Al-Hasan International", size=10, italic=True,
            color=MUTED)


def main(out):
    mods = [load(n) for n in UNITS]
    metas = [m.META for m in mods]

    doc = Document()
    render._style(doc)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.85)
        s.left_margin = s.right_margin = Inches(0.9)

    front_cover(doc, metas)
    how_to_use(doc)
    contents(doc, metas)

    total = 0
    for i, mod in enumerate(mods):
        if i:
            doc.add_page_break()
        total += render.unit_body(doc, mod)

    back_cover(doc)

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    doc.save(out)
    print(f"[docx] {out}")
    print(f"       {len(mods)} units, {total} lettered exercises, "
          f"{sum(len(m.AUDIO) for m in mods)} audio scripts")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1
         else "out/AlHasan_Book2_Companion_Complete.docx")
