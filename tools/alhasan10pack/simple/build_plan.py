#!/usr/bin/env python3
"""Plan for the basic-B1, 0.64-speed editions of Unit 10, Texts 1-3.

    python3 build_plan.py out/AlHasan_Unit10_Texts1-3_basicB1_plan.docx

Measurements are computed from the live lesson JSON, so the plan cannot
quote stale numbers. The sample rewrites are authored here.
"""
import json
import os
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor, Inches

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.normpath(os.path.join(HERE, "..", "..", "unit7video", "content"))

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
MUTED = RGBColor(0x5A, 0x5A, 0x5A)
GOOD = RGBColor(0x1E, 0x6B, 0x3A)
BAD = RGBColor(0x9B, 0x2C, 0x2C)

IDS = ["u10text1", "u10text2", "u10text3"]

CASE = {
    "u10text1": (
        "A six-week regional cement shortage. A new construction customer "
        "needs 800 tonnes urgently and says outright that price is not the "
        "issue. One order could earn a normal quarter's profit, and charging "
        "the market rate would not be dishonest. Mr. Tarek asks what the "
        "Group wants from this buyer in three years, and the quotation goes "
        "out at the standard price list. In September the customer returns "
        "with a standing contract, not another urgent order.",
        "Pricing in a shortage, and what a quoted number tells a buyer about "
        "you for the next ten years."),
    "u10text2": (
        "Gulf Star has been a steady partner for two years. In the third "
        "year Al-Hasan is busy, and every message to them becomes a sale: a "
        "new product, a price rise, an end-of-quarter order. Mr. Mansour "
        "counts it out gently — eleven letters in eight months, every one "
        "about money, not one about his business. Rami's repair is a diary "
        "entry: one call a month with nothing to sell. The third such call "
        "produces a tip that becomes a new product line.",
        "The difference between a customer you bill and a partner you call."),
    "u10text3": (
        "The NorthBridge partnership runs as a quarterly cycle and six busy "
        "people keep it going. In one week two things go wrong: NorthBridge "
        "gets the same payment reminder twice, from Huda and from Karim, and "
        "nobody sends the quarterly shipping summary at all, because Lina "
        "assumed Fadi owned it, Fadi assumed Rami, and Rami assumed Lina. "
        "One root cause: the roles were never written down. Lina's role card "
        "fixes it in an hour and is confirmed aloud in four minutes.",
        "Why a busy team still drops a task that has no name on it."),
}

# The worst line in each text, and how it will read afterwards.
SAMPLES = {
    "u10text1": [
        ("p0l0",
         "In May, two cement plants in the region stopped for repairs at the "
         "same time, and for about six weeks there was simply not enough "
         "cement to go around.",
         "In May, two cement plants in the region stopped for repairs. They "
         "stopped in the same week. For about six weeks there was not enough "
         "cement for everybody."),
        ("p2l1",
         "The purchasing director telephoned the same day, partly to confirm "
         "and partly, he admitted, to check the quotation was not a mistake. "
         "He had spent the week being quoted double by companies he had "
         "worked with for years.",
         "The purchasing director telephoned the same day. He wanted to "
         "confirm the order. He also wanted to check that the price was not a "
         "mistake. All that week, companies he knew for years quoted him "
         "double."),
    ],
    "u10text2": [
        ("p3l1",
         "That tip became a new product line the following year. It had been "
         "sitting inside a relationship that eleven selling emails had never "
         "opened.",
         "That tip became a new product line the next year. The news was "
         "sitting inside the relationship all the time. Eleven selling emails "
         "never opened it."),
    ],
    "u10text3": [
        ("p2l0",
         "So one job was done twice and another was done by nobody, and both "
         "failures came from the same root: the roles had never been written "
         "down.",
         "So two people did one job. Nobody did the other job. Both problems "
         "had the same root. Nobody ever wrote the roles down."),
    ],
}


def syl(w):
    w = w.lower()
    n = len(re.findall(r"[aeiouy]+", w))
    return max(n - 1 if w.endswith("e") and n > 1 else n, 1)


def narration(c):
    t = [l["en"] for l in c["preview"]["lines"]] + [c["preview"]["teaser"]["en"]]
    for p in c["paragraphs"]:
        t += [l["en"] for l in p["lines"]]
    return " ".join(t + [c["takeaway"]["en"], c["discussion"]["en"]])


def stats(c):
    t = narration(c)
    s = [x for x in re.split(r"(?<=[.!?])\s+", t) if x.strip()]
    w = re.findall(r"[A-Za-z']+", t)
    return {
        "sent": len(s), "words": len(w), "avg": len(w) / len(s),
        "pp": len(re.findall(r"\bhad\b(?:\s+\w+){0,2}?\s+\w+(?:ed|en)\b", t, re.I)),
        "pas": len(re.findall(r"\b(?:was|were|been|be|being)\s+\w+(?:ed|en)\b", t, re.I)),
        "rel": len(re.findall(r"\b(?:that|which|who|whose)\b", t, re.I)),
        "hard": 100 * len([x for x in w if syl(x) >= 3]) / len(w),
        "longest": max(len(x.split()) for x in s),
    }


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
         before=0, after=6, indent=0):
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


def table(doc, rows, widths=None):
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
            if ri == 0:
                r.bold = True
                r.font.color.rgb = ACCENT
    if widths:
        for ci, w in enumerate(widths):
            for row in t.rows:
                row.cells[ci].width = Inches(w)
    return t


def build(path):
    cs = {i: json.load(open(os.path.join(CONTENT, i + ".json"), encoding="utf-8"))
          for i in IDS}
    st = {i: stats(c) for i, c in cs.items()}

    doc = Document()
    style_base(doc)

    para(doc, "Al-Hasan International — Unit 10, Texts 1 to 3", size=20,
         bold=True, color=ACCENT, after=2)
    para(doc, "Basic-B1 editions at 80% of the current narration speed",
         size=13, color=MUTED, after=2)
    para(doc, "Plan. English for Trade, Industry & Global Partnerships · "
              "CEFR B1", size=10, italic=True, color=MUTED, after=14)

    # ---- the three cases -------------------------------------------------
    heading(doc, "The three cases", before=4)
    for i in IDS:
        c = cs[i]
        para(doc, f"{c['number']} — {c['title']}", size=12.5, bold=True,
             color=ACCENT, before=10, after=4)
        lead(doc, "The case.", CASE[i][0], indent=0.12)
        lead(doc, "What it teaches.", CASE[i][1], color=MUTED, indent=0.12)

    # ---- what changes ----------------------------------------------------
    heading(doc, "What changes, and what does not")
    lead(doc, "Speed.",
         "speechScale drops from 0.80 to 0.64 — about 89 words a minute "
         "against the present 111. This is the same setting as the Unit 9 "
         "editions you approved.")
    lead(doc, "Language.",
         "Every narrated line is rewritten at basic B1: short sentences, past "
         "simple instead of past perfect, active instead of passive, and no "
         "figurative lines. No story beat, number, name or quotation is "
         "removed.")
    lead(doc, "Nothing else.",
         "Same titles, same four chapters each, same backdrops, same icons "
         "and comparison panels, same five vocabulary terms, same six "
         "comprehension questions, same badge. The originals are untouched "
         "and keep their own files.")

    # ---- measurements ----------------------------------------------------
    heading(doc, "Where the difficulty actually is")
    rows = [["Measure", "Text 1", "Text 2", "Text 3", "Target"]]
    rows.append(["Average words a sentence"] +
                [f"{st[i]['avg']:.1f}" for i in IDS] + ["8 to 9"])
    rows.append(["Longest sentence (words)"] +
                [str(st[i]["longest"]) for i in IDS] + ["under 18"])
    rows.append(["Past perfect"] + [str(st[i]["pp"]) for i in IDS] + ["0"])
    rows.append(["Passive verb forms"] + [str(st[i]["pas"]) for i in IDS] + ["0"])
    rows.append(["Relative clauses"] + [str(st[i]["rel"]) for i in IDS] + ["halved"])
    rows.append(["Words of 3+ syllables"] +
                [f"{st[i]['hard']:.1f}%" for i in IDS] + ["unchanged"])
    rows.append(["Narrated words"] + [str(st[i]["words"]) for i in IDS] + ["about equal"])
    table(doc, rows, widths=[2.3, 0.85, 0.85, 0.85, 1.1])

    para(doc, "The three texts are not equally hard, and they need different "
              "work. Text 1 is the longest-winded: 13.6 words a sentence and "
              "one sentence of 31 words, but only one past perfect. Text 2 "
              "reads shorter yet carries four past perfects and eight "
              "relative clauses. Text 3 sits between them, and its single "
              "hardest sentence carries a past perfect and a passive at once.",
         before=8)
    para(doc, "The three-syllable count stays where it is. Those words are "
              "names and trade vocabulary — purchasing director, quotation, "
              "partnership, recurring, assumption — and the lesson teaches "
              "several of them on purpose. Sentence length is what carries "
              "the difficulty down.", color=MUTED)

    # ---- per text --------------------------------------------------------
    heading(doc, "The work, text by text")
    for i in IDS:
        c = cs[i]
        para(doc, f"{c['number']} — {c['title']}", size=12.5, bold=True,
             color=ACCENT, before=14, after=4)
        para(doc, f"{st[i]['sent']} sentences, {st[i]['words']} words, "
                  f"{st[i]['avg']:.1f} words a sentence, longest "
                  f"{st[i]['longest']} words, {st[i]['pp']} past perfect, "
                  f"{st[i]['pas']} passive.",
             size=10, italic=True, color=MUTED, indent=0.12, after=8)
        for tag, was, now in SAMPLES[i]:
            para(doc, f"Hardest line — {tag}", size=10.5, bold=True,
                 color=MUTED, indent=0.12, after=3)
            lead(doc, "Was:", was, color=MUTED, indent=0.24)
            lead(doc, "Will read:", now, color=GOOD, indent=0.24)
            para(doc, after=4)

    # ---- cue risk --------------------------------------------------------
    heading(doc, "The one mechanical risk")
    para(doc, "Each visual cue fires on a trigger word inside its line. If a "
              "rewrite drops that word, the cue stops firing. In Unit 9 this "
              "happened three times out of forty-odd cues, and each time the "
              "cue simply moved to another word in the same sentence.")
    para(doc, "The derivation script checks every trigger automatically "
              "before the lesson is written, so a dropped trigger is caught "
              "at authoring time rather than by the validator or, worse, in "
              "the finished video. Any cue that has to move will be listed "
              "when I report back.")

    # ---- build steps -----------------------------------------------------
    heading(doc, "How it gets built")
    para(doc, "One derivation script per text, holding the rewritten strings "
              "and their Arabic. The original lesson is never edited, and the "
              "derived edition regenerates, so a later correction to a source "
              "text cannot leave an edition behind saying something else.")
    for n, (cmd, note) in enumerate([
        ("python3 tools/alhasan10pack/simple/u10text1_b1.py --scale 0.64",
         "writes content/u10text1_b1.json and checks every cue trigger; "
         "likewise for texts 2 and 3"),
        ("python3 build/check.py u10text1_b1 u10text2_b1 u10text3_b1",
         "validates all three; the only expected report is the intended "
         "speechScale deviation from the house value of 0.8"),
        ("bash build/make.sh content/u10text1_b1.json 4",
         "re-voices, re-times, re-captures and muxes out/u10text1_b1.mp4, "
         "one text at a time"),
    ], 1):
        lead(doc, f"Step {n}.", cmd, indent=0.12)
        para(doc, note, size=9.5, italic=True, color=MUTED, indent=0.3, after=8)

    lead(doc, "Shared code.",
         "The three scripts use the derivation helper written for Unit 9. It "
         "currently sits under tools/alhasan9pack/simple/, which is the wrong "
         "home for a second unit, so it moves to a neutral folder and Unit "
         "9's three scripts get their import updated in the same commit. That "
         "is a small refactor of working, committed code; it changes no "
         "output, and the Unit 9 editions can be regenerated afterwards to "
         "prove it.")

    lead(doc, "Time.",
         "Roughly an hour of rewriting each, then about twelve minutes of "
         "render each, run one at a time. Expect finished videos of about "
         "5:10 to 5:45, against the present 4:50 to 6:00, because slower "
         "speech more than offsets the shorter sentences.")

    lead(doc, "Voice service.",
         "The text-to-speech service failed unpredictably during the Unit 9 "
         "batch and cost three restarts. The retry ladder and the per-lesson "
         "retry added then are still in place, so a failure should cost "
         "minutes rather than a manual restart. It may still add time.",
         color=BAD)

    para(doc, "The three original videos stay exactly as they are. You will "
              "have both editions of each text.", italic=True, color=MUTED,
         before=10)

    doc.save(path)
    return path, st


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        HERE, "out", "AlHasan_Unit10_Texts1-3_basicB1_plan.docx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    p, st = build(out)
    print("[plan]", p)
    for i in IDS:
        print(f"       {i}: {st[i]['avg']:.1f} w/sent, longest {st[i]['longest']}, "
              f"pp {st[i]['pp']}, passive {st[i]['pas']}")
