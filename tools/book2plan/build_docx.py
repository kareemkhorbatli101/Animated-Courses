#!/usr/bin/env python3
"""Render the Book 2 video production plan to a Word document.

    python3 build_docx.py out/AlHasan_Book2_video_plan.docx
"""
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.shared import Pt, RGBColor, Inches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan  # noqa: E402

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)
CODE = RGBColor(0x20, 0x3A, 0x1F)


def style_base(doc):
    n = doc.styles["Normal"]
    n.font.name = "Calibri"
    n.font.size = Pt(11)
    n.font.color.rgb = INK
    pf = n.paragraph_format
    pf.space_after = Pt(6)
    pf.line_spacing = 1.12
    for s in doc.sections:
        s.left_margin = s.right_margin = Inches(0.9)
        s.top_margin = s.bottom_margin = Inches(0.8)


def para(doc, text="", size=11, bold=False, italic=False, color=INK,
         before=0, after=6, indent=0, align=None, font=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if indent:
        pf.left_indent = Inches(indent)
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    r.font.size = Pt(size)
    r.font.color.rgb = color
    if font:
        r.font.name = font
    return p


def lead(doc, label, text, size=11, indent=0):
    """A bold lead-in followed by running text, in one paragraph."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(7)
    if indent:
        pf.left_indent = Inches(indent)
    r = p.add_run(label + "  ")
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = ACCENT
    r2 = p.add_run(text)
    r2.font.size = Pt(size)
    r2.font.color.rgb = INK
    return p


def heading(doc, text, size=15, color=ACCENT, before=20, after=7):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = color
    return p


def bullets(doc, items, size=11):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(it)
        r.font.size = Pt(size)
        r.font.color.rgb = INK


def code(doc, text, size=9):
    for line in text.rstrip("\n").split("\n"):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.left_indent = Inches(0.25)
        r = p.add_run(line if line else " ")
        r.font.name = "Consolas"
        r.font.size = Pt(size)
        r.font.color.rgb = CODE


def table(doc, headers, rows, widths=None, size=10):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(size)
        r.font.color.rgb = ACCENT
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(str(v))
            r.font.size = Pt(size)
            r.font.color.rgb = INK
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t


def build(path):
    doc = Document()
    style_base(doc)

    # ---- cover
    para(doc, plan.TITLE, size=22, bold=True, color=ACCENT, after=4)
    para(doc, plan.SUB, size=11, color=MUTED, after=3)
    para(doc, plan.STRAP, size=11, italic=True, color=MUTED, after=14)

    heading(doc, "1 · Orientation", before=10)
    for label, text in plan.ORIENTATION:
        lead(doc, label, text)

    # ---- scope
    heading(doc, "2 · What is being made")
    para(doc, plan.SCOPE_INTRO)
    para(doc, "Family A — the unit's own videos, straight from the Student Book",
         bold=True, before=8, after=4)
    table(doc,
          ["Video", "Lesson id", "Treatment", "Source in the unit"],
          [[a, b, c, d] for a, b, c, d in plan.FAMILY_A],
          widths=[1.9, 1.25, 1.0, 2.6])
    para(doc, "Family B — the case-pack videos", bold=True, before=4, after=4)
    para(doc, plan.FAMILY_B)
    para(doc, "Totals", bold=True, before=8, after=4)
    table(doc, ["", "Count"], [[a, b] for a, b in plan.TOTALS],
          widths=[1.6, 5.15])

    # ---- treatments
    heading(doc, "3 · Treatment A — readings and conversations")
    for label, text in plan.TREATMENT_A:
        lead(doc, label, text)

    heading(doc, "4 · Treatment B — the interactive sections")
    for label, text in plan.TREATMENT_B:
        lead(doc, label, text)

    # ---- naming
    heading(doc, "5 · Naming")
    para(doc, "Every id is lower-case, no separators, and encodes the book, the unit "
              "and the piece. <N> is the unit number with no leading zero.")
    table(doc,
          ["Piece", "Id pattern", "Example (Unit 1)"],
          [["Reading 1 (unit Read)", "b2u<N>read1", "b2u1read1"],
           ["Reading 2 (Extended Reading)", "b2u<N>read2", "b2u1read2"],
           ["Conversation 1", "b2u<N>conv1", "b2u1conv1"],
           ["Conversation 2", "b2u<N>conv2", "b2u1conv2"],
           ["Vocabulary", "b2u<N>vocab", "b2u1vocab"],
           ["Grammar", "b2u<N>gram", "b2u1gram"],
           ["Review", "b2u<N>review", "b2u1review"],
           ["Case-pack texts", "b2u<N>ctext1–6", "b2u1ctext1"],
           ["Case-pack conversations", "b2u<N>cconv1–6", "b2u1cconv1"],
           ["Case-pack document", "AlHasan_Book2_Unit<N>_case_pack.docx",
            "AlHasan_Book2_Unit1_case_pack.docx"]],
          widths=[2.2, 2.4, 2.15])

    # ---- renderer feature
    heading(doc, "6 · The one renderer change this project needs")
    for label, text in plan.FEATURE:
        lead(doc, label, text)

    # ---- pipeline
    heading(doc, "7 · Build pipeline")
    for label, text in plan.PIPELINE:
        lead(doc, label, text)
    para(doc, "Driver script — copy, edit IDS, launch in the background", bold=True,
         before=8, after=4)
    code(doc, plan.DRIVER)
    para(doc, "Launch it with setsid so it survives the calling shell: "
              "setsid nohup ./build.sh >> build.log 2>&1 < /dev/null & disown. "
              "A plain nohup ... & inside a backgrounded wrapper exits immediately; "
              "verify with pgrep.", size=10, color=MUTED, before=6)

    # ---- schema
    heading(doc, "8 · The lesson file schema")
    para(doc, plan.SCHEMA_INTRO)
    para(doc, "Top-level fields", bold=True, before=8, after=4)
    table(doc, ["Field", "Type", "Notes"],
          [[a, b, c] for a, b, c in plan.SCHEMA_COMMON],
          widths=[1.5, 1.0, 4.25], size=9)
    para(doc, "A quiz block (Treatment B)", bold=True, before=4, after=4)
    table(doc, ["Field", "Type", "Notes"],
          [[a, b, c] for a, b, c in plan.SCHEMA_QUIZ],
          widths=[1.5, 1.0, 4.25], size=9)
    para(doc, "Speaker object (dialogue only)", bold=True, before=4, after=4)
    code(doc, '"rami": {\n'
              '  "name": "Rami", "role": "Import Manager, Bashak",\n'
              '  "roleAr": "مدير الاستيراد",\n'
              '  "place": "Damascus", "placeAr": "دمشق",\n'
              '  "backdrop": "damascus", "side": "L", "look": "rami",\n'
              '  "color": "teal", "voice": "en-GB-RyanNeural", "rate": "-4%"\n'
              '}')
    para(doc, "Badge object — identical in every lesson", bold=True, before=6, after=4)
    code(doc, '"badge": {\n'
              '  "avatar": "badge/avatar.png", "label": "Created By:",\n'
              '  "name": "Mohamad Khorbatli", "phone": "+963-955785033"\n'
              '}')

    # ---- assets
    heading(doc, "9 · Asset vocabularies")
    for label, text in plan.ASSETS:
        lead(doc, label, text)

    # ---- QA
    heading(doc, "10 · Quality gates and known traps")
    for label, text in plan.QA:
        lead(doc, label, text)

    # ---- case pack
    heading(doc, "11 · The case pack")
    for label, text in plan.PACK:
        lead(doc, label, text)

    # ---- units
    heading(doc, "12 · The ten units")
    table(doc, ["#", "Title", "Grammar", "Function"],
          [[n, t, g, f] for n, t, g, f in plan.UNITS],
          widths=[0.35, 1.85, 3.0, 1.55], size=9)
    para(doc, "Every unit has the same eleven parts. Which ones become video:",
         bold=True, before=6, after=4)
    table(doc, ["Part", "Use"],
          [[a, b] for a, b in plan.UNIT_PARTS],
          widths=[2.5, 4.25], size=9)

    # ---- pilot
    heading(doc, "13 · The pilot: Unit 1")
    for label, text in plan.PILOT:
        lead(doc, label, text)

    # ---- handoff
    heading(doc, "14 · Working across sessions")
    for label, text in plan.HANDOFF:
        lead(doc, label, text)

    doc.save(path)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out/AlHasan_Book2_video_plan.docx"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    print(build(out))
