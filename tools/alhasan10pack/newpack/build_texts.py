#!/usr/bin/env python3
"""The three basic-B1 passages of Unit 10, and nothing else.

Reading only: no before-you-read, no comprehension, no vocabulary, no key.
The prose comes from pack.py, which reads the lesson JSON the videos are
built from, so this cannot drift from the videos either.

    python3 build_texts.py out/AlHasan_Unit10_Texts1-3_basicB1_reading.docx
"""
import os
import sys

from docx import Document
from docx.shared import Pt, RGBColor, Inches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_docx as B  # noqa: E402
import pack  # noqa: E402


def build(path):
    doc = Document()
    B.style_base(doc)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.9)
        s.left_margin = s.right_margin = Inches(1.05)

    B.para(doc, "Al-Hasan International — Unit 10", size=19, bold=True,
           color=B.ACCENT, after=3)
    B.para(doc, "Texts 1 to 3 · basic B1 edition · reading only",
           size=11, italic=True, color=B.MUTED, after=16)

    for i, t in enumerate(pack.TEXTS):
        if i:
            B.para(doc, after=10)
        B.heading(doc, f"{t['n']} — {t['title']}", size=15,
                  before=0 if not i else 10, after=8, rule=True)
        for b in t["body"]:
            B.para(doc, b, after=9)

    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    doc.save(path)
    print(f"[docx] {path}")
    for t in pack.TEXTS:
        print(f"       {t['n']}: {len(t['body'])} paragraphs, "
              f"{sum(len(b.split()) for b in t['body'])} words")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1
          else "out/AlHasan_Unit10_Texts1-3_basicB1_reading.docx")
