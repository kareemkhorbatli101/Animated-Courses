#!/usr/bin/env python3
"""Drop media files no longer referenced after a unit extraction, and put a
page break before the answer key.

Usage: slim.py <in.docx> <out.docx> [unit-number]
"""
import re, shutil, sys, zipfile, os
from lxml import etree

src, dst = sys.argv[1], sys.argv[2]
unit = sys.argv[3] if len(sys.argv) > 3 else None
zin = zipfile.ZipFile(src)
names = zin.namelist()
parts = {n: zin.read(n) for n in names}
zin.close()

NS = {"r": "http://schemas.openxmlformats.org/package/2006/relationships"}

# every r:embed / r:link / r:id used in any xml part
used = set()
for n, b in parts.items():
    if n.endswith(".xml"):
        for m in re.finditer(rb'r:(?:embed|link|id|pict)="([^"]+)"', b):
            used.add(m.group(1).decode())

keep_media, drop_rels = set(), {}
for n in list(parts):
    if not n.endswith(".rels"):
        continue
    root = etree.fromstring(parts[n])
    changed = False
    for rel in list(root):
        rid = rel.get("Id")
        tgt = rel.get("Target") or ""
        if "image" not in (rel.get("Type") or ""):
            continue
        base = os.path.normpath(os.path.join(os.path.dirname(n.replace("/_rels", "")), tgt))
        if rid in used:
            keep_media.add(base.replace("\\", "/"))
        else:
            root.remove(rel); changed = True
    if changed:
        parts[n] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

media = {n for n in parts if n.startswith("word/media/")}
dropped = media - keep_media

# page break before the answer key heading (when a unit number is given)
doc = etree.fromstring(parts["word/document.xml"])
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
for p in (doc.iter(W + "p") if unit else ()):
    txt = "".join(t.text or "" for t in p.iter(W + "t"))
    if re.search(rf"Answer Key\s*[—–-]\s*Unit {unit}\b", txt):
        pPr = p.find(W + "pPr")
        if pPr is None:
            pPr = etree.SubElement(p, W + "pPr"); p.insert(0, pPr)
        if pPr.find(W + "pageBreakBefore") is None:
            etree.SubElement(pPr, W + "pageBreakBefore")
        break
parts["word/document.xml"] = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)

# strip Override entries for dropped media extensions? not needed (Default by ext)
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for n in names:
        if n in dropped:
            continue
        z.writestr(n, parts[n])
print(f"kept {len(keep_media)} images, dropped {len(dropped)}")
