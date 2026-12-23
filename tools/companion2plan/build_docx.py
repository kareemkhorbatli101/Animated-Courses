#!/usr/bin/env python3
"""Render the Book 2 Companion syllabus to a Word document.

    python3 build_docx.py out/AlHasan_Book2_Companion_syllabus.docx
"""
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan  # noqa: E402

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)
NEW = RGBColor(0x8B, 0x2F, 0x1F)


def style_base(doc):
    n = doc.styles["Normal"]
    n.font.name = "Calibri"
    n.font.size = Pt(10.5)
    n.paragraph_format.space_after = Pt(5)
    n.paragraph_format.line_spacing = 1.1


def para(doc, text="", size=10.5, bold=False, italic=False, color=INK,
         before=0, after=5, align=None, indent=0):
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


def lead(doc, label, text, size=10.5, indent=0, color=ACCENT):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    if indent:
        p.paragraph_format.left_indent = Inches(indent)
    r = p.add_run(label + " ")
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r2 = p.add_run(text)
    r2.font.size = Pt(size)
    return p


def heading(doc, text, size=15, color=ACCENT, before=16, after=7, rule=False):
    p = para(doc, text, size=size, bold=True, color=color,
             before=before, after=after)
    if rule:
        pPr = p._p.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "8")
        bottom.set(qn("w:space"), "4")
        bottom.set(qn("w:color"), "1F4E79")
        bdr.append(bottom)
        pPr.append(bottom.getparent())
    return p


def numbered(doc, items, indent=0.3):
    for i, it in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(indent)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"{i}.  ")
        r.bold = True
        r.font.size = Pt(10.5)
        p.add_run(it).font.size = Pt(10.5)


def bullets(doc, items, indent=0.3):
    for it in items:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(indent)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run("•  ")
        r.font.color.rgb = ACCENT
        r.font.size = Pt(10.5)
        p.add_run(it).font.size = Pt(10.5)


def table(doc, headers, rows, widths=None, size=9.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(size)
        r.font.color.rgb = ACCENT
        c.paragraphs[0].paragraph_format.space_after = Pt(2)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.add_run(str(v)).font.size = Pt(size)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths):
                r.cells[i].width = Inches(w)
    return t


def build(path):
    doc = Document()
    style_base(doc)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.8)
        s.left_margin = s.right_margin = Inches(0.8)

    # ---------------------------------------------------------- cover
    para(doc, plan.TITLE, size=21, bold=True, color=ACCENT, after=3)
    para(doc, plan.SUBTITLE, size=13, bold=True, after=2)
    para(doc, plan.COURSE, size=11, after=2)
    para(doc, plan.STRAP, size=10, italic=True, color=MUTED, after=14)

    heading(doc, "The brief", size=14, before=4, rule=True)
    for label, text in plan.BRIEF:
        lead(doc, label, text)

    # ------------------------------------------------------ framework
    doc.add_page_break()
    heading(doc, "1 · The framework", size=16, before=0, rule=True)
    para(doc,
         "Step Forward 3 runs Lesson 1 to Lesson 5 and closes each unit with "
         "Teamwork & Language Review. The companion keeps that spine and "
         "hangs Student Book 2's eleven Parts on it. Writing becomes Lesson "
         "6 and comes last, as you asked.", after=9)
    table(doc,
          ["Step Forward 3", "Companion section",
           "Student Book 2 counterpart", "What is in it"],
          [[a, b, c, d] for a, b, c, d in plan.FRAMEWORK],
          widths=[0.95, 1.75, 1.95, 2.55])

    para(doc, after=10)
    heading(doc, "2 · The weight budget", size=16, rule=True)
    para(doc,
         "Measured from all ten units of Student Book 2. The companion "
         "carries the same load; only the language inside it is simpler.",
         after=9)
    table(doc, ["", "Student Book 2 (measured)", "Companion (target)"],
          [[a, b, c] for a, b, c in plan.WEIGHT],
          widths=[1.75, 2.6, 2.85])

    para(doc, after=10)
    heading(doc, "3 · What lower B1 means here", size=16, rule=True)
    for label, text in plan.LEVEL:
        lead(doc, label, text)

    # --------------------------------------------------- exercise map
    doc.add_page_break()
    heading(doc, "4 · The exercise map", size=16, before=0, rule=True)
    para(doc,
         "All 71 lettered exercises. The 61 that come from Student Book 2 are "
         "matched one for one and in the same order, so a learner moving "
         "between the two books never meets an unfamiliar instruction. The "
         "other 10 are the Discuss and Ask your classmates sets that close "
         "each of the seven sections.", after=9)
    table(doc, ["Section", "Companion task", "Student Book 2", "Items"],
          [[a, b, c, d] for a, b, c, d in plan.EXERCISES],
          widths=[0.95, 3.0, 1.75, 0.55], size=9)

    # ---------------------------------------------------- the units
    doc.add_page_break()
    heading(doc, "5 · The ten units", size=16, before=0, rule=True)
    para(doc,
         "Same unit, same topic, same grammar point, same can-do outcomes as "
         "Student Book 2. Every case, conversation, reading and document is "
         "new. The line marked NEW on each unit says what the main book does "
         "with that slot, so you can see the two do not overlap.",
         after=4)

    for u in plan.UNITS:
        doc.add_page_break()
        heading(doc, f"Unit {u['n']} · {u['title']}", size=15, before=0,
                rule=True)
        para(doc, f"Companion to Student Book 2, {u['sb2']}", size=9.5,
             italic=True, color=MUTED, after=7)

        lead(doc, "Themes.", " · ".join(u["themes"]))
        lead(doc, "Grammar.", u["grammar"])
        lead(doc, "How it is staged.", u["staging"])
        lead(doc, "Function.", u["functions"])

        para(doc, "Key Objectives", size=11, bold=True, color=ACCENT,
             before=7, after=3)
        numbered(doc, u["cando"])

        topic, conn, acad = u["vocab"]
        para(doc, "Lesson 1 · Vocabulary", size=11, bold=True, color=ACCENT,
             before=9, after=3)
        lead(doc, "Topic-Specific.", topic, indent=0.3)
        lead(doc, "Al-Hasan Connection.", conn, indent=0.3)
        lead(doc, "Academic language.", acad, indent=0.3)

        t, body = u["story"]
        para(doc, "Lesson 2 · The Story", size=11, bold=True, color=ACCENT,
             before=9, after=3)
        lead(doc, f"“{t}”", body, indent=0.3)

        para(doc, "Lesson 4 · Everyday Conversation at Work", size=11,
             bold=True, color=ACCENT, before=9, after=3)
        t, body = u["conv"]
        lead(doc, f"Conversation 1 — “{t}”.", body, indent=0.3)
        t, body = u["listen"]
        lead(doc, f"Focused Listening — “{t}”.", body, indent=0.3)

        para(doc, "Lesson 5 · Real-Life Reading", size=11, bold=True,
             color=ACCENT, before=9, after=3)
        t, body = u["reading"]
        lead(doc, f"Reading — “{t}”.", body, indent=0.3)
        t, body = u["doc"]
        lead(doc, f"Document — {t}.", body, indent=0.3)

        para(doc, "Teamwork & Language Review", size=11, bold=True,
             color=ACCENT, before=9, after=3)
        para(doc, u["team"], indent=0.3)

        t, body = u["writing"]
        para(doc, "Lesson 6 · Writing  (last in the unit)", size=11,
             bold=True, color=ACCENT, before=9, after=3)
        lead(doc, f"{t}.", body, indent=0.3)

        para(doc, "Audio printed in this unit", size=11, bold=True,
             color=ACCENT, before=9, after=3)
        bullets(doc, [
            f"1. Conversation 1 — “{u['conv'][0]}” (18–20 turns)",
            f"2. Focused Listening — “{u['listen'][0]}” (10–12 turns)",
            "3. Lesson 5 H — Listen and complete (8 gaps)",
            "4. Teamwork I — Listening review (4 questions)",
        ], indent=0.3)

    # --------------------------------------------------- matter + build
    doc.add_page_break()
    heading(doc, "6 · Front and back matter", size=16, before=0, rule=True)
    for label, text in plan.MATTER:
        lead(doc, label + ".", text)

    heading(doc, "7 · How to build it", size=16, rule=True)
    for label, text in plan.BUILD:
        lead(doc, label + ".", text)

    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    doc.save(path)
    print(f"[docx] {path}")
    print(f"       {len(plan.UNITS)} units, {len(plan.EXERCISES)} exercise "
          f"rows, {len(plan.FRAMEWORK)} framework rows")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1
          else "out/AlHasan_Book2_Companion_syllabus.docx")
