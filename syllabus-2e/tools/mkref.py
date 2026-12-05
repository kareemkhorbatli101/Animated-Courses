# -*- coding: utf-8 -*-
"""Build the reference.docx that gives every syllabus its look."""
import copy, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY  = RGBColor(0x1B, 0x36, 0x5D)
TEAL  = RGBColor(0x0E, 0x6B, 0x63)
SLATE = RGBColor(0x3A, 0x47, 0x55)
RULE  = '9FB3C8'

d = Document(sys.argv[1])

# ---- page ---------------------------------------------------------------
for s in d.sections:
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2.1)
    s.top_margin = Cm(2.0); s.bottom_margin = Cm(2.0)
    s.header_distance = Cm(1.1); s.footer_distance = Cm(1.1)

def font(st, name=None, size=None, bold=None, italic=None, colour=None,
         before=None, after=None, spacing=None, keep_next=None, caps=None):
    f = st.font
    if name:
        f.name = name
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
            rf.set(qn(a), name)
    if size is not None:   f.size = Pt(size)
    if bold is not None:   f.bold = bold
    if italic is not None: f.italic = italic
    if colour is not None: f.color.rgb = colour
    if caps is not None:
        rpr = st.element.get_or_add_rPr()
        e = OxmlElement('w:caps'); e.set(qn('w:val'), '1' if caps else '0'); rpr.append(e)
    if not hasattr(st, 'paragraph_format'):
        return st
    p = st.paragraph_format
    if before is not None:  p.space_before = Pt(before)
    if after is not None:   p.space_after = Pt(after)
    if spacing is not None:
        p.line_spacing = spacing
    if keep_next is not None:
        p.keep_with_next = keep_next
    return st

# pandoc names its heading styles 'Heading 1'; python-docx translates that
# lookup to Word's internal 'heading 1' and then fails to find it. Index the
# collection ourselves, by the name each style actually carries.
S = {st.name: st for st in d.styles}
BODY = 'Georgia'
SANS = 'Calibri'

font(S['Normal'],      BODY, 10.0, after=6,  spacing=1.14, colour=RGBColor(0x1A,0x1A,0x1A))
font(S['Body Text'],   BODY, 10.0, after=6,  spacing=1.14)
font(S['First Paragraph'], BODY, 10.0, after=6, spacing=1.14)
font(S['Compact'],     BODY, 10.0, after=2,  spacing=1.10)

font(S['Title'],    BODY, 30, bold=True,  colour=NAVY,  before=0,  after=4,  spacing=1.0)
font(S['Subtitle'], BODY, 13, italic=True, colour=SLATE, before=0, after=18, spacing=1.0)
font(S['Author'],   BODY, 10, colour=SLATE, after=2)
font(S['Date'],     BODY, 10, colour=SLATE, after=24)

font(S['Heading 1'], BODY, 19, bold=True, colour=NAVY,  before=26, after=10, spacing=1.0, keep_next=True)
font(S['Heading 2'], BODY, 14, bold=True, colour=TEAL,  before=18, after=7,  spacing=1.0, keep_next=True)
font(S['Heading 3'], BODY, 11.5, bold=True, colour=NAVY, before=13, after=5, spacing=1.0, keep_next=True)
font(S['Heading 4'], BODY, 10, bold=True, italic=True, colour=SLATE, before=10, after=4, keep_next=True)
font(S['Heading 5'], SANS, 9.5, bold=True, colour=SLATE, before=8, after=3, caps=True, keep_next=True)
font(S['Heading 6'], SANS, 9.5, bold=True, italic=True, colour=SLATE, before=8, after=3, keep_next=True)

font(S['Block Text'], BODY, 9.5, italic=True, colour=SLATE, before=6, after=8)
font(S['Caption'],       SANS, 8.5, italic=True, colour=SLATE, before=2, after=10)
font(S['Image Caption'], SANS, 8.5, italic=True, colour=SLATE, before=2, after=10)
font(S['Table Caption'], SANS, 8.5, italic=True, colour=SLATE, before=8, after=3)
font(S['Verbatim Char'], 'Consolas', 9)
font(S['Footnote Text'], BODY, 8.5, after=2)
font(S['TOC Heading'],   BODY, 19, bold=True, colour=NAVY, before=0, after=12)

# ---- a rule under Heading 1 --------------------------------------------
pbdr = OxmlElement('w:pBdr')
bot = OxmlElement('w:bottom')
bot.set(qn('w:val'), 'single'); bot.set(qn('w:sz'), '8')
bot.set(qn('w:space'), '4');    bot.set(qn('w:color'), RULE)
pbdr.append(bot)
S['Heading 1'].element.get_or_add_pPr().append(pbdr)

# Each Part starts on a fresh page: in a 300-page specification the reader
# navigates by part, and a part that begins half-way down a page is lost.
S['Heading 1'].paragraph_format.page_break_before = True
S['Heading 1'].paragraph_format.space_before = Pt(0)

# ---- table look ---------------------------------------------------------
tbl = S['Table']
font(tbl, SANS, 9.0)
tblpr = tbl.element.find(qn('w:tblPr'))
if tblpr is None:
    tblpr = OxmlElement('w:tblPr'); tbl.element.append(tblpr)
borders = OxmlElement('w:tblBorders')
for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
    e = OxmlElement('w:' + edge)
    e.set(qn('w:val'), 'single')
    e.set(qn('w:sz'), '6' if edge.startswith('inside') else '8')
    e.set(qn('w:space'), '0')
    e.set(qn('w:color'), 'C8D4E0')
    borders.append(e)
tblpr.append(borders)
cellmar = OxmlElement('w:tblCellMar')
for side, w in (('top', 60), ('left', 90), ('bottom', 60), ('right', 90)):
    e = OxmlElement('w:' + side); e.set(qn('w:w'), str(w)); e.set(qn('w:type'), 'dxa')
    cellmar.append(e)
tblpr.append(cellmar)

# Header row. A navy fill with white text loses the text: pandoc writes the
# header cells with its own run properties and the style's colour does not
# reach them. A pale fill with dark type reads either way.
first = OxmlElement('w:tblStylePr'); first.set(qn('w:type'), 'firstRow')
rpr = OxmlElement('w:rPr')
b = OxmlElement('w:b'); b.set(qn('w:val'), '1'); rpr.append(b)
col = OxmlElement('w:color'); col.set(qn('w:val'), '1B365D'); rpr.append(col)
first.append(rpr)
tcpr = OxmlElement('w:tcPr')
shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear')
shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), 'DCE6F2')
tcpr.append(shd)
first.append(tcpr)
tbl.element.append(first)

# Word fills a table-of-contents field only when the fields are updated.
# Ask for that on open, so the reader does not meet an empty Contents page.
st = d.settings.element
uf = OxmlElement('w:updateFields'); uf.set(qn('w:val'), 'true')
st.append(uf)

# ---- footer with a page number -----------------------------------------
def fld(par, instr):
    r = par.add_run()
    for kind, val in (('begin', None), ('instrText', instr), ('end', None)):
        e = OxmlElement('w:fldChar') if kind != 'instrText' else OxmlElement('w:instrText')
        if kind == 'instrText':
            e.set(qn('xml:space'), 'preserve'); e.text = val
        else:
            e.set(qn('w:fldCharType'), kind)
        r._r.append(e)
    return r

for s in d.sections:
    f = s.footer
    p = f.paragraphs[0] if f.paragraphs else f.add_paragraph()
    p.text = ''
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fld(p, ' PAGE ')
    r.font.name = SANS; r.font.size = Pt(8.5); r.font.color.rgb = SLATE
    h = s.header
    hp = h.paragraphs[0] if h.paragraphs else h.add_paragraph()
    hp.text = ''

d.save(sys.argv[2])
print('reference written:', sys.argv[2])
