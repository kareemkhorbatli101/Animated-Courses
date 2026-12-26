# -*- coding: utf-8 -*-
"""Shared renderer for the Book 2 Companion units.

A unit module supplies META, SECTIONS and AUDIO; this turns them into the
Word document. Every unit uses the same renderer, so a new unit is content
only.

SECTIONS is a list of dicts:
    {"head": "Lesson 1 · Vocabulary",
     "intro": "one italic line under the heading"   (optional)
     "blocks": [...]                                 (optional)
     "ex": [ exercise, ... ]}

A block is a tuple whose first item names its kind:
    ("title",  text)                 a bold sub-title, e.g. a reading's name
    ("lead",   text)                 an italic instruction line
    ("figure", caption)              "Figure · ..." placeholder for the artist
    ("prose",  [paragraph, ...])     a reading
    ("dialogue", [(speaker, line)])  a conversation
    ("words",  title, [(w, gloss)])  a word list
    ("box",    title, body)          a shaded Form / Watch out! box
    ("table",  [headers], [rows])    a workplace document
    ("model",  [line, ...])          a model email, indented

An exercise is a dict with a rubric and one body:
    {"r": rubric,
     "i": [line, ...]                plain lines, printed as written
     "bank": "word bank line"        printed above "i" in italics
     "left"/"right": match columns   ("start": 0 where item 0 is the example)
     "cols": [col, col, col]         a classify grid, with "rows" blank rows
     "text": "a gapped paragraph"
     "k": answer key, a string or a list}
"""
import os

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)
BOX = RGBColor(0x7A, 0x3B, 0x12)


def _style(doc):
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


def _shade(p, fill):
    pPr = p._p.get_or_add_pPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), fill)
    pPr.append(sh)


def _rule(p):
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), "8")
    b.set(qn("w:space"), "4")
    b.set(qn("w:color"), "1F4E79")
    bdr.append(b)
    pPr.append(bdr)


def head(doc, text, before=0):
    p = para(doc, text, size=15, bold=True, color=ACCENT, before=before,
             after=7)
    _rule(p)
    return p


def sub(doc, text, before=11):
    return para(doc, text, size=12, bold=True, color=ACCENT, before=before,
                after=4)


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


def _match(doc, left, right, start=1):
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


def _grid(doc, cols, blank_rows=4):
    t = doc.add_table(rows=1, cols=len(cols))
    t.style = "Table Grid"
    for i, h in enumerate(cols):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = ACCENT
    for _ in range(blank_rows):
        for c in t.add_row().cells:
            c.text = ""
    return t


def _doc_table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = ACCENT
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            cells[i].paragraphs[0].add_run(str(v)).font.size = Pt(9.5)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths):
                r.cells[i].width = Inches(w)
    return t


def block(doc, b):
    kind = b[0]
    if kind == "title":
        para(doc, b[1], size=13, bold=True, before=11, after=3)
    elif kind == "lead":
        para(doc, b[1], italic=True, color=MUTED, after=7)
    elif kind == "figure":
        para(doc, "Figure · " + b[1], size=9.5, italic=True, color=MUTED,
             before=7, after=3)
    elif kind == "prose":
        for p in b[1]:
            para(doc, p, after=7)
    elif kind == "dialogue":
        dialogue(doc, b[1])
    elif kind == "words":
        sub(doc, b[1])
        for w, g in b[2]:
            para(doc, f"{w} — {g}", indent=0.28, after=2)
    elif kind == "pairs":
        sub(doc, b[1])
        for t, lst in b[2]:
            para(doc, f"{t}:  {lst}", indent=0.28, after=3)
    elif kind == "box":
        p = para(doc, b[1], size=11, bold=True, color=BOX, before=9, after=2,
                 indent=0.1)
        _shade(p, "FDF6EC")
        q = para(doc, b[2], size=11, after=5, indent=0.1)
        _shade(q, "FDF6EC")
    elif kind == "table":
        _doc_table(doc, b[1], b[2], b[3] if len(b) > 3 else None)
    elif kind == "model":
        for line in b[1]:
            para(doc, line, indent=0.3, after=4)
    elif kind == "note":
        para(doc, b[1], size=9.5, italic=True, color=MUTED, after=6)
    else:
        raise ValueError("unknown block: " + kind)


def exercise(doc, e):
    para(doc, e["r"], size=11, bold=True, before=9, after=4)
    if "bank" in e:
        para(doc, "Word bank:  " + e["bank"], italic=True, color=MUTED,
             indent=0.28, after=4)
    if "left" in e:
        _match(doc, e["left"], e["right"], e.get("start", 1))
    elif "cols" in e:
        if e.get("i"):
            for line in e["i"]:
                para(doc, line, indent=0.28, after=3)
        _grid(doc, e["cols"], e.get("rows", 4))
    elif "text" in e:
        para(doc, e["text"], indent=0.28)
    else:
        for line in e.get("i", []):
            para(doc, line, indent=0.28, after=3)


def letters(n):
    return [chr(65 + i) for i in range(n)]


def unit_body(doc, mod):
    """Render one unit into an existing document."""
    M = mod.META
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.85)
        s.left_margin = s.right_margin = Inches(0.9)

    # ---------------------------------------------------------- opener
    para(doc, f"{M['number']}: {M['title']}", size=20, bold=True,
         color=ACCENT, after=3)
    para(doc, M["course"], size=11, bold=True, after=2)
    para(doc, M["header"], size=9.5, italic=True, color=MUTED, after=2)
    p = para(doc, M["sb2"], size=9.5, italic=True, color=MUTED, after=12)
    _rule(p)

    sub(doc, "Themes", before=4)
    para(doc, " · ".join(M["themes"]), indent=0.28)
    sub(doc, "Key Objectives")
    for i, o in enumerate(M["objectives"], 1):
        para(doc, f"{i}.  {o}", indent=0.28, after=3)
    sub(doc, "Before you start")
    for i, q in enumerate(M["opener"], 1):
        para(doc, f"{i}.  {q}", indent=0.28, after=3)
    for f in M.get("figures", []):
        para(doc, "Figure · " + f, size=9.5, italic=True, color=MUTED,
             before=6, after=2)

    # -------------------------------------------------------- sections
    for sec in mod.SECTIONS:
        doc.add_page_break()
        head(doc, sec["head"], before=0)
        if sec.get("intro"):
            para(doc, sec["intro"], italic=True, color=MUTED, after=8)
        for b in sec.get("blocks", []):
            block(doc, b)
        for e in sec["ex"]:
            exercise(doc, e)
        for b in sec.get("after", []):
            block(doc, b)

    # ---------------------------------------------------- audio scripts
    doc.add_page_break()
    head(doc, "Audio Scripts for this unit", before=0)
    para(doc, "Every piece of audio in this unit is printed here in full. "
              "There is no separate script booklet and no teacher's book.",
         italic=True, color=MUTED, after=8)
    for title, setting, turns in mod.AUDIO:
        p = para(doc, title, size=11, bold=True, color=BOX, before=11,
                 after=2, indent=0.1)
        _shade(p, "F2F6FA")
        q = para(doc, setting, size=10, italic=True, color=MUTED, after=4,
                 indent=0.1)
        _shade(q, "F2F6FA")
        dialogue(doc, turns)

    # ------------------------------------------------------ answer key
    doc.add_page_break()
    head(doc, f"Answer Key — {M['number']}", before=0)
    para(doc, "Comprehension answers accept any wording that carries the "
              "same meaning.", size=10, italic=True, color=MUTED, after=8)
    for sec in mod.SECTIONS:
        sub(doc, sec["head"])
        for i, e in enumerate(sec["ex"]):
            label = f"{chr(65 + i)}."
            k = e.get("k", "Learners' own answers.")
            if isinstance(k, list):
                para(doc, label, size=11, bold=True, indent=0.1, after=2)
                for j, v in enumerate(k, 1):
                    para(doc, f"{j}.  {v}", indent=0.35, after=2)
            else:
                para(doc, f"{label}  {k}", indent=0.1, after=3)

    return sum(len(s["ex"]) for s in mod.SECTIONS)


def build(mod, path):
    """Render a unit module to `path`."""
    doc = Document()
    _style(doc)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.85)
        s.left_margin = s.right_margin = Inches(0.9)
    n = unit_body(doc, mod)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    doc.save(path)

    n = sum(len(s["ex"]) for s in mod.SECTIONS)
    print(f"[docx] {path}")
    print(f"       {n} lettered exercises, {len(mod.AUDIO)} audio scripts")
    return n


def check(mod):
    """Report anything that breaks the plan's rules for a unit."""
    import re
    problems = []
    counts = {s["head"].split(" ·")[0].split(" &")[0]: len(s["ex"])
              for s in mod.SECTIONS}
    total = sum(len(s["ex"]) for s in mod.SECTIONS)
    if total != 71:
        problems.append(f"{total} exercises, expected 71 — {counts}")
    for s in mod.SECTIONS:
        rs = [e["r"] for e in s["ex"]]
        if not any(r.split(". ", 1)[-1].startswith(("Discuss", "Think about"))
                   for r in rs):
            problems.append(f"{s['head']}: no Discuss set")
        if not any("Ask your classmates" in r for r in rs):
            problems.append(f"{s['head']}: no Ask your classmates set")
        for i, e in enumerate(s["ex"]):
            want = chr(65 + i) + "."
            if not e["r"].startswith(want):
                problems.append(f"{s['head']}: item {i} is '{e['r'][:12]}', "
                                f"expected {want}")
    SPLIT = re.compile(r'(?<=[.!?])["\u201d]?\s+')
    texts = [b[1] for s in mod.SECTIONS for b in s.get("blocks", [])
             if b[0] == "prose"]
    for ps in texts:
        for t in ps:
            for sent in SPLIT.split(t):
                if len(sent.split()) > 18:
                    problems.append(f"{len(sent.split())}-word sentence: "
                                    f"{sent[:60]}")
    allprose = " ".join(p for ps in texts for p in ps)
    pp = re.findall(r'\bhad (?:always |never |just |already )?'
                    r'(?:\w+ed|been|gone|seen|done|drawn|sent|sold|made|'
                    r'written|spoken|taken|given)\b', allprose)
    if pp:
        problems.append(f"past perfect: {pp}")
    if len(mod.AUDIO) != 4:
        problems.append(f"{len(mod.AUDIO)} audio scripts, expected 4")
    return problems
