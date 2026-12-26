#!/usr/bin/env python3
"""Render the Book 2 case packs into one book, with covers.

    python3 build_packbook.py [out/AlHasan_Book2_Case_Packs.docx]

The unit pages are what each unit's own build_docx.py produces; everything
added here is front and back matter. Only the units that exist are included.
"""
import importlib
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

HERE = os.path.dirname(os.path.abspath(__file__))

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)

COURSE = "Al-Hasan International"
BOOK = "Student Book 2 — Case Packs"
STRAP = "Six units of cases, conversations and answer keys"
AUTHOR = "Mohamad Khorbatli"
PHONE = "+963-955785033"

_NUMWORDS = {3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven",
             8: "Eight"}


def _num(n):
    return _NUMWORDS.get(n, str(n))


def units():
    """The unit numbers that actually have a pack on disk."""
    out = []
    for n in range(1, 11):
        if os.path.isfile(os.path.join(HERE, f"unit{n}", "pack.py")):
            out.append(n)
    return out


def load(n):
    path = os.path.join(HERE, f"unit{n}")
    sys.path.insert(0, path)
    sys.modules.pop("pack", None)
    mod = importlib.import_module("pack")
    sys.path.remove(path)
    return mod


# --------------------------------------------------------------- helpers
# These match unit*/build_docx.py exactly, so the unit pages are unchanged.

def style_base(doc):
    n = doc.styles["Normal"]
    n.font.name = "Calibri"
    n.font.size = Pt(11)
    n.paragraph_format.space_after = Pt(6)
    n.paragraph_format.line_spacing = 1.12


def para(doc, text="", size=11, bold=False, italic=False, color=INK,
         before=0, after=6, align=None, indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if indent:
        p.paragraph_format.left_indent = Inches(indent)
    if align:
        p.alignment = align
    if text:
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = color
    return p


def lead(doc, label, text, size=11):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(label + " ")
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = ACCENT
    r2 = p.add_run(text)
    r2.font.size = Pt(size)
    return p


def heading(doc, text, size=16, color=ACCENT, before=18, after=8, rule=False):
    p = para(doc, text, size=size, bold=True, color=color, before=before,
             after=after)
    if rule:
        pPr = p._p.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "8")
        bottom.set(qn("w:space"), "4")
        bottom.set(qn("w:color"), "1F4E79")
        bdr.append(bottom)
        pPr.append(bdr)
    return p


def numbered(doc, items):
    for i, it in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(f"{i}.  ")
        r.bold = True
        p.add_run(it)


def centred(doc, text, **kw):
    return para(doc, text, align=WD_ALIGN_PARAGRAPH.CENTER, **kw)


# ------------------------------------------------------------- unit body

def pack_body(doc, pack, n):
    para(doc, f"Unit {n}", size=11, bold=True, color=MUTED, after=2)
    para(doc, pack.TITLE, size=20, bold=True, color=ACCENT, after=4)
    para(doc, pack.COURSE, size=12, bold=True, after=2)
    para(doc, pack.STRAP, size=10.5, italic=True, color=MUTED, after=14)

    heading(doc, "Teacher's note", size=14, before=6, rule=True)
    for label, text in pack.TEACHER_NOTE:
        lead(doc, label, text, size=10.5)

    doc.add_page_break()
    heading(doc, f"Part A — {_num(len(pack.TEXTS))} texts", size=17,
            before=0, rule=True)
    for t in pack.TEXTS:
        heading(doc, f"{t['n']} — {t['title']}", size=14)
        lead(doc, "Before you read.", t["before"])
        para(doc, after=2)
        for b in t["body"]:
            para(doc, b, after=7)
        heading(doc, "Comprehension", size=11.5, before=8, after=4)
        numbered(doc, t["comp"])
        lead(doc, "Words in the text.",
             "Find the word or phrase that means: " + t["words"])
        lead(doc, "Talk about it.", t["talk"])

    doc.add_page_break()
    heading(doc, f"Part B — {_num(len(pack.CONVS))} conversations", size=17,
            before=0, rule=True)
    for c in pack.CONVS:
        heading(doc, f"{c['n']} — {c['title']}", size=14)
        para(doc, c["who"], size=10.5, italic=True, color=MUTED, after=8)
        for who, line in c["lines"]:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.95)
            p.paragraph_format.first_line_indent = Inches(-0.95)
            p.paragraph_format.space_after = Pt(5)
            r = p.add_run(who + ":  ")
            r.bold = True
            r.font.color.rgb = ACCENT
            p.add_run(line)
        heading(doc, "Comprehension", size=11.5, before=8, after=4)
        numbered(doc, c["comp"])
        lead(doc, "Useful phrases.", c["phrases"])
        lead(doc, "Role-play.", c["role"])

    doc.add_page_break()
    heading(doc, f"Answer Key — Unit {n}", size=17, before=0, rule=True)
    para(doc, "Comprehension answers accept any wording that carries the "
              "same meaning.", size=10.5, italic=True, color=MUTED, after=10)
    for t in pack.TEXTS:
        heading(doc, f"{t['n']} — {t['title']}", size=12, before=10, after=4)
        numbered(doc, t["key"])
        lead(doc, "Words.", t["wordskey"])
    for c in pack.CONVS:
        heading(doc, f"{c['n']} — {c['title']}", size=12, before=10, after=4)
        numbered(doc, c["key"])

    words = sum(len(b.split()) for t in pack.TEXTS for b in t["body"])
    words += sum(len(l.split()) for c in pack.CONVS for _, l in c["lines"])
    return len(pack.TEXTS), len(pack.CONVS), words


# ----------------------------------------------------------- front / back

def front_cover(doc, ns, packs):
    for _ in range(4):
        para(doc, "", size=11)
    centred(doc, COURSE, size=15, bold=True, color=MUTED, after=4)
    centred(doc, BOOK, size=34, bold=True, color=ACCENT, after=6)
    centred(doc, f"Units {ns[0]}–{ns[-1]}", size=13, italic=True,
            color=MUTED, after=16)

    t = sum(len(p.TEXTS) for p in packs)
    c = sum(len(p.CONVS) for p in packs)
    centred(doc, f"{len(ns)} units  ·  {t} texts  ·  {c} conversations",
            size=12, after=3)
    centred(doc, "Comprehension, word work and role-play on every piece",
            size=12, after=3)
    centred(doc, "Full answer key for each unit", size=12, after=26)

    centred(doc, "Cases drawn from the work of the Al-Hasan Group",
            size=11, italic=True, color=MUTED, after=30)

    centred(doc, AUTHOR, size=13, bold=True, after=2)
    centred(doc, PHONE, size=11, color=MUTED, after=2)
    centred(doc, "First edition", size=10, italic=True, color=MUTED)
    doc.add_page_break()


def how_to_use(doc, ns):
    heading(doc, "How to use these packs", size=17, before=0, rule=True)
    para(doc, "Each pack belongs to one unit of Student Book 2 and is meant "
              "to be used after it. The language is the unit's language; the "
              "situations are new, and every one of them turns on a single "
              "problem the Group has actually had to answer.", after=8)
    for line in [
        "Part A — six texts. A short briefing to read before each one, the "
        "text itself, comprehension questions, word work, and a question to "
        "talk about.",
        "Part B — six conversations. Who is speaking and where, the "
        "conversation in full, comprehension questions, the useful phrases "
        "it contains, and a role-play that reuses them.",
        "Answer Key — every comprehension question and every word-work "
        "item, with the note that any wording carrying the same meaning is "
        "accepted.",
    ]:
        para(doc, "·  " + line, indent=0.28, after=5)
    para(doc, "The teacher's note at the head of each unit says what the "
              "case is about, what to watch for, and where the unit's "
              "grammar shows itself in the material.", before=6)
    doc.add_page_break()


def contents(doc, ns, packs):
    heading(doc, "Contents", size=17, before=0, rule=True)
    for n, p in zip(ns, packs):
        title = p.TITLE.split("—", 1)[-1].strip()
        para(doc, f"Unit {n} · {title}", size=12.5, bold=True, color=ACCENT,
             before=10, after=2)
        para(doc, f"{len(p.TEXTS)} texts · {len(p.CONVS)} conversations · "
                  f"answer key", size=10, italic=True, color=MUTED,
             indent=0.28, after=2)
    doc.add_page_break()


def back_cover(doc, ns, packs, words):
    doc.add_page_break()
    for _ in range(3):
        para(doc, "", size=11)
    centred(doc, BOOK, size=24, bold=True, color=ACCENT, after=4)
    centred(doc, f"Units {ns[0]}–{ns[-1]}", size=12, italic=True,
            color=MUTED, after=18)
    centred(doc, "Cases to read, conversations to play, questions that have "
                 "an answer", size=13, bold=True, after=12)

    t = sum(len(p.TEXTS) for p in packs)
    c = sum(len(p.CONVS) for p in packs)
    for line in [
        f"{t} texts and {c} conversations — about {words:,} words of reading "
        "and dialogue in all.",
        "Every piece comes with comprehension questions, word work and "
        "something to say or act out.",
        "A teacher's note opens each unit; a full answer key closes it.",
        "Written for staff who already have Student Book 2, and meant to be "
        "used after each unit of it.",
    ]:
        para(doc, "·  " + line, size=11, indent=0.5, after=6)

    para(doc, "", size=11, after=18)
    centred(doc, AUTHOR, size=13, bold=True, after=2)
    centred(doc, PHONE, size=11, color=MUTED, after=2)
    centred(doc, "Al-Hasan International", size=10, italic=True, color=MUTED)


def main(out):
    ns = units()
    packs = [load(n) for n in ns]

    doc = Document()
    style_base(doc)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.9)
        s.left_margin = s.right_margin = Inches(0.95)

    front_cover(doc, ns, packs)
    how_to_use(doc, ns)
    contents(doc, ns, packs)

    words = 0
    for i, (n, p) in enumerate(zip(ns, packs)):
        if i:
            doc.add_page_break()
        _, _, w = pack_body(doc, p, n)
        words += w

    back_cover(doc, ns, packs, words)

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    doc.save(out)
    print(f"[docx] {out}")
    print(f"       units {ns[0]}–{ns[-1]} ({len(ns)}), "
          f"{sum(len(p.TEXTS) for p in packs)} texts, "
          f"{sum(len(p.CONVS) for p in packs)} conversations, "
          f"~{words} words of reading/dialogue")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1
         else "out/AlHasan_Book2_Case_Packs.docx")
