#!/usr/bin/env python3
"""Render Book 2 Companion Unit 1 to a Word document.

    python3 build_docx.py out/AlHasan_Book2_Companion_Unit1.docx
"""
import os
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unit as U  # noqa: E402

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)
BOX = RGBColor(0x7A, 0x3B, 0x12)


def style_base(doc):
    n = doc.styles["Normal"]
    n.font.name = "Calibri"
    n.font.size = Pt(11)
    n.paragraph_format.space_after = Pt(5)
    n.paragraph_format.line_spacing = 1.18


def para(doc, text="", size=11, bold=False, italic=False, color=INK,
         before=0, after=5, indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if indent:
        p.paragraph_format.left_indent = Inches(indent)
    if text:
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = color
    return p


def shade(p, hexfill):
    pPr = p._p.get_or_add_pPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), hexfill)
    pPr.append(sh)


def rule_under(p):
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), "8")
    b.set(qn("w:space"), "4")
    b.set(qn("w:color"), "1F4E79")
    bdr.append(b)
    pPr.append(bdr)


def lesson_head(doc, text, before=16):
    p = para(doc, text, size=15, bold=True, color=ACCENT, before=before,
             after=7)
    rule_under(p)
    return p


def sub(doc, text, before=11):
    return para(doc, text, size=12, bold=True, color=ACCENT, before=before,
                after=4)


def rubric(doc, text):
    return para(doc, text, size=11, bold=True, before=9, after=4)


def items(doc, lines, indent=0.28):
    for line in lines:
        para(doc, line, indent=indent, after=3)


def two_col(doc, left, right, start=1):
    """A match exercise: numbered stems beside lettered options.

    start is 0 only where the book works item 0 as the example.
    """
    rows = max(len(left), len(right))
    t = doc.add_table(rows=rows, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    for i in range(rows):
        for j, col in enumerate((left, right)):
            c = t.rows[i].cells[j]
            c.text = ""
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            if i < len(col):
                if j == 0:
                    r = p.add_run(f"{i + start}.  ")
                    r.bold = True
                    r.font.size = Pt(11)
                p.add_run(col[i]).font.size = Pt(11)
            c.width = Inches(3.1 if j == 0 else 3.6)
    return t


def boxed(doc, title, body, fill="FDF6EC"):
    p = para(doc, title, size=11, bold=True, color=BOX, before=9, after=2,
             indent=0.1)
    shade(p, fill)
    q = para(doc, body, size=11, after=5, indent=0.1)
    shade(q, fill)
    return q


def dialogue(doc, turns, indent=1.0):
    for who, line in turns:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(indent)
        p.paragraph_format.first_line_indent = Inches(-indent)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(who + ":  ")
        r.bold = True
        r.font.color.rgb = ACCENT
        r.font.size = Pt(11)
        p.add_run(line).font.size = Pt(11)


def audio_script(doc, title, setting, turns):
    p = para(doc, title, size=11, bold=True, color=BOX, before=11, after=2,
             indent=0.1)
    shade(p, "F2F6FA")
    q = para(doc, setting, size=10, italic=True, color=MUTED, after=4,
             indent=0.1)
    shade(q, "F2F6FA")
    dialogue(doc, turns, indent=1.0)


def ex(doc, e):
    """A generic exercise dict: r (rubric), i (items) or left/right."""
    rubric(doc, e["r"])
    if "left" in e:
        two_col(doc, e["left"], e["right"], e.get("start", 1))
    else:
        items(doc, e["i"])


def build(path):
    doc = Document()
    style_base(doc)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.85)
        s.left_margin = s.right_margin = Inches(0.9)

    # ------------------------------------------------------ unit opener
    para(doc, f"{U.NUMBER}: {U.TITLE}", size=20, bold=True, color=ACCENT,
         after=3)
    para(doc, U.COURSE, size=11, bold=True, after=2)
    para(doc, U.HEADER, size=9.5, italic=True, color=MUTED, after=2)
    p = para(doc, U.SB2, size=9.5, italic=True, color=MUTED, after=12)
    rule_under(p)

    sub(doc, "Themes", before=4)
    para(doc, " · ".join(U.THEMES), indent=0.28)
    sub(doc, "Key Objectives")
    for i, o in enumerate(U.OBJECTIVES, 1):
        para(doc, f"{i}.  {o}", indent=0.28, after=3)
    sub(doc, "Before you start")
    for i, q in enumerate(U.OPENER, 1):
        para(doc, f"{i}.  {q}", indent=0.28, after=3)
    para(doc, "Figure · The twelve companies of the Group, and the four jobs "
              "they do.", size=9.5, italic=True, color=MUTED, before=8)
    para(doc, "Figure · The seven people at head office in Damascus.",
         size=9.5, italic=True, color=MUTED)

    # --------------------------------------------------------- lesson 1
    doc.add_page_break()
    lesson_head(doc, "Lesson 1 · Vocabulary", before=0)
    para(doc, U.L1_INTRO, italic=True, color=MUTED, after=8)

    sub(doc, "Topic-Specific", before=4)
    for w, d in U.L1_TOPIC:
        para(doc, f"{w} — {d}", indent=0.28, after=2)
    sub(doc, "Al-Hasan Connection")
    for t, lst in U.L1_CONNECT:
        para(doc, f"{t}:  {lst}", indent=0.28, after=3)
    sub(doc, "Academic language")
    for w, d in U.L1_ACADEMIC:
        para(doc, f"{w} — {d}", indent=0.28, after=2)

    # Only A works item 0 as the example, so only A numbers from 0.
    for e, start in ((U.L1_A, 0), (U.L1_C, 1), (U.L1_G, 1)):
        rubric(doc, e["rubric"])
        two_col(doc, e["left"], e["right"], start)
    # B, D, E, F, H carry plain items
    rubric(doc, U.L1_B["rubric"])
    para(doc, "Word bank:  " + U.L1_B["bank"], italic=True, color=MUTED,
         indent=0.28, after=4)
    items(doc, U.L1_B["items"])
    rubric(doc, U.L1_D["rubric"]); items(doc, U.L1_D["items"])
    rubric(doc, U.L1_E["rubric"]); items(doc, U.L1_E["items"])
    rubric(doc, U.L1_F["rubric"])
    para(doc, "Word bank:  " + U.L1_F["bank"], italic=True, color=MUTED,
         indent=0.28, after=4)
    para(doc, U.L1_F["example"], indent=0.28, after=4)
    t = doc.add_table(rows=1, cols=3)
    t.style = "Table Grid"
    for i, h in enumerate(U.L1_F["cols"]):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = ACCENT
    for _ in range(4):
        for c in t.add_row().cells:
            c.text = ""
    rubric(doc, U.L1_H["rubric"])
    para(doc, "Box:  " + U.L1_H["bank"], italic=True, color=MUTED,
         indent=0.28, after=4)
    para(doc, U.L1_H["text"], indent=0.28)

    # --------------------------------------------------------- lesson 2
    doc.add_page_break()
    lesson_head(doc, "Lesson 2 · The Story", before=0)
    para(doc, U.L2_TITLE, size=13, bold=True, after=3)
    para(doc, U.L2_LEAD, italic=True, color=MUTED, after=7)
    for b in U.L2_BODY:
        para(doc, b, after=7)
    for e in (U.L2_A, U.L2_B, U.L2_C, U.L2_D):
        rubric(doc, e["rubric"]); items(doc, e["items"])

    # --------------------------------------------------------- lesson 3
    doc.add_page_break()
    lesson_head(doc, "Lesson 3 · Grammar — present perfect vs past simple",
                before=0)
    for title, body in U.L3_BOXES:
        para(doc, "Figure · " + title.rstrip("."), size=9.5, italic=True,
             color=MUTED, before=7, after=2)
        para(doc, body, after=4)
    boxed(doc, "Form", U.L3_FORM)
    boxed(doc, "Watch out!", U.L3_WATCH.replace("Watch out!  ", ""))
    for e in U.L3_EX:
        rubric(doc, e["r"]); items(doc, e["i"])

    # --------------------------------------------------------- lesson 4
    doc.add_page_break()
    lesson_head(doc, "Lesson 4 · Everyday Conversation at Work", before=0)
    para(doc, U.L4_C1_TITLE, size=13, bold=True, after=3)
    para(doc, U.L4_C1_SET, italic=True, color=MUTED, after=7)
    dialogue(doc, U.L4_C1)
    for e in U.L4_C1_EX:
        ex(doc, e)

    para(doc, U.L4_FL_TITLE, size=13, bold=True, before=14, after=3)
    para(doc, U.L4_FL_SET, italic=True, color=MUTED, after=7)
    for e in U.L4_FL_EX:
        ex(doc, e)
    para(doc, "The script for this listening is at the end of the unit, "
              "Audio 2.", size=9.5, italic=True, color=MUTED, after=6)

    sub(doc, "Speaking and Your Role", before=13)
    for e in U.L4_SPEAK:
        ex(doc, e)

    # --------------------------------------------------------- lesson 5
    doc.add_page_break()
    lesson_head(doc, "Lesson 5 · Real-Life Reading", before=0)
    para(doc, U.L5_TITLE, size=13, bold=True, after=3)
    para(doc, U.L5_LEAD, italic=True, color=MUTED, after=7)
    for b in U.L5_BODY:
        para(doc, b, after=7)
    for e in U.L5_EX:
        ex(doc, e)

    para(doc, U.L5_DOC_TITLE, size=13, bold=True, before=14, after=3)
    para(doc, U.L5_DOC_LEAD, italic=True, color=MUTED, after=7)
    t = doc.add_table(rows=1, cols=4)
    t.style = "Table Grid"
    for i, h in enumerate(["Company", "Ask", "They know about",
                           "Do NOT ask them"]):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = ACCENT
    for row in U.L5_DOC:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            cells[i].paragraphs[0].add_run(v).font.size = Pt(9.5)
    for r in t.rows:
        for i, w in enumerate((1.0, 1.25, 2.6, 1.6)):
            r.cells[i].width = Inches(w)
    for e in U.L5_DOC_EX:
        ex(doc, e)

    # ------------------------------------------------ teamwork & review
    doc.add_page_break()
    lesson_head(doc, "Teamwork & Language Review", before=0)
    para(doc, U.TW_CASE_TITLE, size=13, bold=True, after=3)
    for b in U.TW_CASE:
        para(doc, b, after=7)
    for e in U.TW_EX:
        ex(doc, e)
    rubric(doc, "N. Can-Do check. Tick what you can do.")
    for c in U.TW_CANDO:
        para(doc, "____  " + c, indent=0.28, after=3)
    rubric(doc, U.TW_THINK["title"])
    para(doc, U.TW_THINK["lead"], italic=True, color=MUTED, indent=0.28,
         after=4)
    items(doc, U.TW_THINK["items"])

    # --------------------------------------------------------- lesson 6
    doc.add_page_break()
    lesson_head(doc, U.L6_TITLE, before=0)
    para(doc, U.L6_LEAD, italic=True, color=MUTED, after=7)
    for line in U.L6_MODEL:
        para(doc, line, indent=0.3, after=4)
    for e in U.L6_EX:
        ex(doc, e)
    sub(doc, "Test Yourself", before=13)
    for i, t2 in enumerate(U.TEST_YOURSELF, 1):
        para(doc, f"{i}.  {t2}", indent=0.28, after=3)

    # ----------------------------------------------------- audio scripts
    doc.add_page_break()
    lesson_head(doc, "Audio Scripts for this unit", before=0)
    para(doc, "Every piece of audio in Unit 1 is printed here in full. There "
              "is no separate script booklet and no teacher's book.",
         italic=True, color=MUTED, after=8)
    for title, setting, turns in U.AUDIO:
        audio_script(doc, title, setting, turns)

    # --------------------------------------------------------- answer key
    doc.add_page_break()
    lesson_head(doc, "Answer Key — Unit 1", before=0)
    para(doc, "Comprehension answers accept any wording that carries the "
              "same meaning.", size=10, italic=True, color=MUTED, after=8)

    def key_block(title, pairs):
        sub(doc, title)
        for label, val in pairs:
            if isinstance(val, list):
                para(doc, label, size=11, bold=True, indent=0.1, after=2)
                for i, v in enumerate(val, 1):
                    para(doc, f"{i}.  {v}", indent=0.35, after=2)
            else:
                para(doc, f"{label}  {val}", indent=0.1, after=3)

    key_block("Lesson 1 · Vocabulary", [
        ("A.", U.L1_A["key"]), ("B.", U.L1_B["key"]), ("C.", U.L1_C["key"]),
        ("D.", U.L1_D["key"]), ("E.", U.L1_E["key"]), ("F.", U.L1_F["key"]),
        ("G.", U.L1_G["key"]), ("H.", U.L1_H["key"])])
    key_block("Lesson 2 · The Story", [
        ("A.", U.L2_A["key"]), ("B.", U.L2_B["key"]), ("C.", U.L2_C["key"]),
        ("D.", U.L2_D["key"])])
    key_block("Lesson 3 · Grammar", [
        (chr(65 + i) + ".", e["k"]) for i, e in enumerate(U.L3_EX)])
    key_block("Lesson 4 · Everyday Conversation", [
        (chr(65 + i) + ".", e["k"]) for i, e in
        enumerate(U.L4_C1_EX + U.L4_FL_EX + U.L4_SPEAK)])
    key_block("Lesson 5 · Real-Life Reading", [
        (chr(65 + i) + ".", e["k"]) for i, e in
        enumerate(U.L5_EX + U.L5_DOC_EX)])
    key_block("Teamwork & Language Review", [
        (chr(65 + i) + ".", e["k"]) for i, e in enumerate(U.TW_EX)]
        + [("N.", "Self-check."), ("O.", U.TW_THINK["k"])])
    key_block("Lesson 6 · Writing", [
        (chr(65 + i) + ".", e["k"]) for i, e in enumerate(U.L6_EX)])

    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    doc.save(path)

    n_ex = (8 + 4 + len(U.L3_EX) + len(U.L4_C1_EX) + len(U.L4_FL_EX)
            + len(U.L4_SPEAK) + len(U.L5_EX) + len(U.L5_DOC_EX)
            + len(U.TW_EX) + 2 + len(U.L6_EX))
    print(f"[docx] {path}")
    print(f"       {n_ex} lettered exercises, {len(U.AUDIO)} audio scripts")
    print(f"       story {sum(len(b.split()) for b in U.L2_BODY)}w · "
          f"reading {sum(len(b.split()) for b in U.L5_BODY)}w · "
          f"case {sum(len(b.split()) for b in U.TW_CASE)}w")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1
          else "out/AlHasan_Book2_Companion_Unit1.docx")
