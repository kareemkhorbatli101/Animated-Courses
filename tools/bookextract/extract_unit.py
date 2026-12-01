#!/usr/bin/env python3
"""Extract one unit (plus its answer key) from the Al-Hasan Student Book
into a standalone .docx, preserving the original formatting.

Method: copy the whole package (so styles, numbering, theme, images and
relationships survive untouched), then delete every body element that
falls outside the unit's range.

Usage: extract_unit.py <book.docx> <unit-number> <out.docx>
"""
import copy, shutil, sys, re
from docx import Document
from docx.oxml.ns import qn

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def el_text(el):
    if el.tag == W + "p":
        return "".join(t.text or "" for t in el.iter(qn("w:t")))
    if el.tag == W + "tbl":
        return " / ".join(t.text or "" for t in el.iter(qn("w:t")))
    return ""


def find(body, pattern, start=0):
    rx = re.compile(pattern)
    for i, el in enumerate(body):
        if i < start:
            continue
        if el.tag == W + "p" and rx.search(el_text(el).strip()):
            return i
    return None


def main():
    src, unit, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    shutil.copyfile(src, out)
    doc = Document(out)
    body = doc.element.body
    kids = list(body)

    u_start = find(kids, rf"^Unit {unit}\s*:")
    u_end = find(kids, rf"^Unit {unit + 1}\s*:", (u_start or 0) + 1)
    if u_end is None:
        u_end = find(kids, r"^\s*Answer Key", (u_start or 0) + 1)
    k_start = find(kids, rf"Answer Key\s*[—–-]\s*Unit {unit}\b")
    k_end = find(kids, rf"Answer Key\s*[—–-]\s*Unit {unit + 1}\b", (k_start or 0) + 1)
    if k_end is None:
        k_end = len(kids)

    if u_start is None or u_end is None:
        sys.exit(f"could not locate Unit {unit} (start={u_start} end={u_end})")

    keep = set(range(u_start, u_end))
    if k_start is not None:
        keep |= set(range(k_start, k_end))

    sectPr = body.find(qn("w:sectPr"))
    removed = 0
    for i, el in enumerate(kids):
        if i in keep or el is sectPr:
            continue
        body.remove(el)
        removed += 1

    # page break between the unit and its answer key
    if k_start is not None:
        print(f"kept unit {u_start}-{u_end-1}, key {k_start}-{k_end-1}")
    doc.save(out)
    print(f"removed {removed} of {len(kids)} body elements -> {out}")


if __name__ == "__main__":
    main()
