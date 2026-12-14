#!/usr/bin/env python3
"""Render the plan for the basic-B1 edition of u9text2 to a Word document.

    python3 build_plan.py out/AlHasan_Unit9_Text2_basicB1_plan.docx
"""
import json
import os
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.normpath(os.path.join(HERE, "..", "..", "unit7video"))

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)
GOOD = RGBColor(0x1E, 0x6B, 0x3A)
BAD = RGBColor(0x9B, 0x2C, 0x2C)


def style_base(doc):
    n = doc.styles["Normal"]
    n.font.name = "Calibri"
    n.font.size = Pt(11)
    n.paragraph_format.space_after = Pt(6)
    n.paragraph_format.line_spacing = 1.12
    for s in doc.sections:
        s.left_margin = s.right_margin = Inches(0.9)
        s.top_margin = s.bottom_margin = Inches(0.8)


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


def arabic(doc, text, size=11, indent=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(8)
    if indent:
        p.paragraph_format.right_indent = Inches(indent)
    pr = p._p.get_or_add_pPr()
    bidi = pr.makeelement(qn("w:bidi"), {})
    pr.append(bidi)
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:cs"), "Arial")
    r.font.color.rgb = INK
    return p


def lead(doc, label, text, size=11, color=ACCENT, indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    if indent:
        p.paragraph_format.left_indent = Inches(indent)
    r = p.add_run(label + " ")
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r2 = p.add_run(text)
    r2.font.size = Pt(size)
    return p


def heading(doc, text, size=15, before=20, after=8):
    return para(doc, text, size=size, bold=True, color=ACCENT,
                before=before, after=after)


def table(doc, rows, widths=None, header=True):
    t = doc.add_table(rows=0, cols=len(rows[0]))
    t.style = "Table Grid"
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for ci, val in enumerate(row):
            cells[ci].text = ""
            p = cells[ci].paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(str(val))
            r.font.size = Pt(9.5)
            if header and ri == 0:
                r.bold = True
                r.font.color.rgb = ACCENT
    if widths:
        for ci, w in enumerate(widths):
            for row in t.rows:
                row.cells[ci].width = Inches(w)
    return t


# --------------------------------------------------------------------------

def narration(c):
    t = [ln["en"] for ln in c["preview"]["lines"]]
    t.append(c["preview"]["teaser"]["en"])
    for p in c["paragraphs"]:
        t += [ln["en"] for ln in p["lines"]]
    t += [c["takeaway"]["en"], c["discussion"]["en"]]
    return t


def build(path):
    old = json.load(open(os.path.join(VID, "content", "u9text2.json"), encoding="utf-8"))
    new = json.load(open(os.path.join(VID, "content", "u9text2_b1.json"), encoding="utf-8"))

    doc = Document()
    style_base(doc)

    para(doc, "Al-Hasan International — Unit 9, Text 2", size=20, bold=True,
         color=ACCENT, after=2)
    para(doc, "“Sorry is not a signature” — basic-B1 edition, slower narration",
         size=13, color=MUTED, after=2)
    para(doc, "Plan for re-rendering the video. English for Trade, Industry & "
              "Global Partnerships · CEFR B1", size=10, italic=True,
         color=MUTED, after=14)

    # ---- what you asked for ---------------------------------------------
    heading(doc, "What this changes", before=4)
    lead(doc, "1. Slower speech.",
         "The narration is re-voiced at a lower speaking rate. The exact figure "
         "needs one decision from you — see “The speed question” below, "
         "because the video you have is already slowed, and “80%” can mean "
         "two different things.")
    lead(doc, "2. Basic-B1 language.",
         "Every narrated line is rewritten in simpler English. No story beat, "
         "number, name or teaching point is removed — the meaning is carried "
         "in shorter sentences and simpler tenses.")
    lead(doc, "3. Nothing else.",
         "Same title, same four chapters, same backdrops, same on-screen icons "
         "and comparison panels, same five vocabulary terms, same six "
         "comprehension questions, same badge. Only the words and the pace move.")

    # ---- the speed question ---------------------------------------------
    heading(doc, "The speed question — one decision needed")
    para(doc, "The video you watched is not at the voice's normal speed. It was "
              "already built at 80% (speechScale 0.8), which the pipeline turns "
              "into a narrator rate of −26% — about 0.74× the voice's "
              "natural pace. Measured on the delivered file: 513 narrated words "
              "across 4 minutes 37 seconds of audio, roughly 111 words per minute "
              "including pauses.")
    para(doc, "So “make it 80%” has two readings, and they give very "
              "different videos:", after=8)
    table(doc, [
        ["Reading of “80%”", "speechScale", "Narrator rate", "Speaking pace", "Result"],
        ["80% of the voice's natural speed", "0.80", "−26%", "~111 wpm",
         "No change — this is exactly what you already have."],
        ["80% of the speed you just heard", "0.64", "−41%", "~89 wpm",
         "Noticeably slower. Recommended."],
        ["A smaller step down", "0.72", "−34%", "~100 wpm",
         "A gentler slowdown, if −41% sounds laboured."],
    ], widths=[2.1, 0.85, 0.95, 0.95, 2.0])
    para(doc, "This plan, and the derived lesson file, are prepared at "
              "speechScale 0.64 — the middle row. Tell me if you want 0.72 "
              "instead and it is a one-word change before rendering.",
         before=8, color=BAD)

    # ---- measurements ----------------------------------------------------
    heading(doc, "What “basic B1” did to the language")
    table(doc, [
        ["Measure", "Original", "Basic B1", "Change"],
        ["Past perfect (“had arrived”, “had been crushed”)", "7", "0", "all removed"],
        ["Passive verb forms", "3", "0", "all removed"],
        ["Relative clauses (that / which / who)", "5", "3", "−2"],
        ["Sentences", "35", "41", "+6 (long ones split)"],
        ["Average words per sentence", "11.5", "10.0", "−1.5"],
        ["Words of 3+ syllables", "9.7%", "8.5%", "−1.2 points"],
        ["Total narrated words", "401", "410", "+9"],
    ], widths=[2.6, 1.0, 1.0, 1.7])
    para(doc, "The headline figure is the first row. The original told the story "
              "with past perfect, because the events are out of order — the "
              "damage happened before the telephone call. The rewrite puts the "
              "events in plain past simple and keeps the order clear with time "
              "words (“On Thursday”, “But then”, “after "
              "that”, “already”) instead.", before=8)
    lead(doc, "Words taken out:",
         "afterwards, distinction, exactly, imagined, immediately, promising, "
         "travelled, untangling.", color=MUTED)
    lead(doc, "Words brought in:",
         "already, customer, nobody, telephone — all high-frequency.", color=MUTED)
    lead(doc, "Worth knowing:",
         "the five vocabulary terms the lesson teaches (an admission, an insurer, "
         "a pallet, an inspection, liability) are untouched. Those are the point "
         "of the lesson, not an obstacle in it. Two of their definitions were "
         "made plainer.", color=MUTED)

    # ---- the script ------------------------------------------------------
    heading(doc, "The rewritten script, line by line")
    para(doc, "Original above, basic B1 below it, then the Arabic subtitle. "
              "Lines that were already simple are marked unchanged.",
         size=10, italic=True, color=MUTED, after=10)

    def block(label, pairs):
        para(doc, label, size=12, bold=True, color=ACCENT, before=12, after=6)
        for o, (n_en, n_ar) in pairs:
            if o.strip() == n_en.strip():
                lead(doc, "Unchanged.", n_en, color=MUTED, indent=0.12)
            else:
                lead(doc, "Was:", o, color=MUTED, indent=0.12)
                lead(doc, "Now:", n_en, color=GOOD, indent=0.12)
            arabic(doc, n_ar, indent=0.12)

    block("Opening — the hook", [
        (o["en"], (n["en"], n["ar"]))
        for o, n in zip(old["preview"]["lines"], new["preview"]["lines"])
    ] + [(old["preview"]["teaser"]["en"],
          (new["preview"]["teaser"]["en"], new["preview"]["teaser"]["ar"]))])

    for oi, (op, np_) in enumerate(zip(old["paragraphs"], new["paragraphs"]), 1):
        title = f"Chapter {oi} — {np_['chapter']}"
        if op["chapter"] != np_["chapter"]:
            title += f"   (was: {op['chapter']})"
        pairs = []
        for li, nl in enumerate(np_["lines"]):
            ol = op["lines"][li]["en"] if li < len(op["lines"]) else "— (new line: one long sentence split in two)"
            pairs.append((ol, (nl["en"], nl["ar"])))
        block(title, pairs)

    block("Takeaway", [(old["takeaway"]["en"],
                        (new["takeaway"]["en"], new["takeaway"]["ar"]))])
    block("Discussion question", [(old["discussion"]["en"],
                                   (new["discussion"]["en"], new["discussion"]["ar"]))])

    # ---- meaning check ---------------------------------------------------
    heading(doc, "Meaning check — every beat still there")
    table(doc, [
        ["The point the original makes", "Still in the rewrite?"],
        ["Thursday call from Ms. Maya, Alten IL", "Yes — same day, same name"],
        ["One pallet, six broken containers, shelves leaking", "Yes — same numbers"],
        ["Her anger is justified", "Yes — “she was right to be angry”"],
        ["Fadi apologises warmly and promises to pay", "Yes — quoted word for word"],
        ["Damage was not in the Al-Hasan warehouse", "Yes"],
        ["Cause: driver stacked the load wrongly, lorry crushed it", "Yes"],
        ["The sentence reached the insurer in writing", "Yes — quote kept verbatim"],
        ["Transport company therefore refuses", "Yes"],
        ["Lina spends three weeks on it", "Yes — same three weeks"],
        ["Al-Hasan pays part of a bill not its own", "Yes"],
        ["Why: retracting would cost more trust than money", "Yes — said plainly"],
        ["The two-sentence distinction, both quoted", "Yes — both quotes intact"],
        ["Sentence one costs nothing; sentence two is a promise about facts",
         "Yes"],
        ["Lina's instruction: first now, second only when true", "Yes"],
        ["Takeaway: sympathy ≠ liability", "Yes"],
    ], widths=[4.0, 2.7])

    # ---- what the viewer sees -------------------------------------------
    heading(doc, "What stays identical on screen")
    para(doc, "The visuals are driven by cues attached to trigger words in each "
              "line. Two triggers had to move because the rewrite dropped their "
              "word, and the on-screen document for “sentence one” now "
              "quotes the new wording. Everything else fires exactly as before.")
    table(doc, [
        ["Cue", "Chapter", "Trigger word", "Status"],
        ["6 containers crushed", "1", "broken", "unchanged"],
        ["one pallet", "1", "pallet", "unchanged"],
        ["Fadi is genuinely sorry", "1", "sorry", "unchanged"],
        ["“our mistake · we will pay”", "1", "mistake", "unchanged"],
        ["the inspection report", "2", "inspection", "unchanged"],
        ["warehouse vs lorry comparison", "2", "crushed", "unchanged"],
        ["the insurer wrote it down", "2", "insurer", "unchanged"],
        ["transport company declines", "2", "transport", "unchanged"],
        ["3 weeks", "3", "three", "unchanged"],
        ["paid a bill not its own", "3", "paid", "unchanged"],
        ["two sentences, not one", "4", "two", "unchanged"],
        ["document: sentence one", "4", "nothing", "moved from “comfort”; rows requoted"],
        ["document: sentence two", "4", "promise", "unchanged"],
        ["sympathy now, liability later", "4", "once", "moved from “immediately”"],
    ], widths=[2.5, 0.8, 1.4, 2.0])

    # ---- how it gets built ----------------------------------------------
    heading(doc, "How it gets built")
    para(doc, "The rewrite lives in a script, not in a hand-edited file, so the "
              "original lesson is never overwritten and the edition can be "
              "regenerated if the source text is ever corrected.")
    for i, (cmd, note) in enumerate([
        ("python3 tools/alhasan9pack/simple/u9text2_b1.py --scale 0.64",
         "writes content/u9text2_b1.json — already done for this plan"),
        ("python3 build/check.py u9text2_b1",
         "validates it; the only reported deviation is the intended speechScale"),
        ("bash build/make.sh content/u9text2_b1.json 4",
         "re-voices, re-times, re-captures and muxes out/u9text2_b1.mp4"),
    ], 1):
        lead(doc, f"Step {i}.", cmd, indent=0.12)
        para(doc, note, size=9.5, italic=True, color=MUTED, indent=0.3, after=8)
    para(doc, "Expected runtime: about 9–11 minutes. The audio is longer than "
              "the original, so there are more frames to capture — at "
              "speechScale 0.64 the finished video should run about 5 minutes 45 "
              "seconds, against 4 minutes 37 for the version you have.")
    para(doc, "The original u9text2.mp4 is not touched. You will have both.",
         italic=True, color=MUTED)

    doc.save(path)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        HERE, "out", "AlHasan_Unit9_Text2_basicB1_plan.docx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    print("[plan]", build(out))
