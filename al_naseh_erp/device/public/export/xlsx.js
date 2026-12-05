// v17.9: the .xlsx writer of the Excel export (decisions_17_9.md, package section 4.3). Hand-written, no
// dependency: an .xlsx file is a zip of XML parts. Two pure functions, shared by every export edition and
// never changed for a later one: buildParts(model) -> Map(path -> bytes), and zipParts(parts) -> bytes.
// A later edition adds what it needs by transforming the parts between the two (a "part transformer").
//
// The model:
//   { sheets: [ { name, rtl, cols: [width…], rows: [[cell|null…]…], merges: ['A1:D1'…],
//                 freeze: rowsAbove, table: { name, headerRow, firstRow, lastRow, columns } | null,
//                 print: { landscape, fitToWidth, titleRows: [first, last] } | null } … ],
//     styles: [ { numFmt, bold, size, wrap, align, fill } … ]  (index 0 is the default) }
//   cell: { v, t, s }   t: 's' text | 'n' number (v: a decimal STRING, written as it is) | 'b' boolean |
//                        'd' a date serial (v: a decimal string) ;  s: a style index
// Basic writes no formula, ever: there is no formula cell type here (an export never writes a formula).

const enc = new TextEncoder();

// ---------------------------------------------------------------- text
// XML 1.0 cannot hold most control characters, and a parser turns CR into LF, so both are written in
// OOXML's _xHHHH_ escape; a literal _xHHHH_ already in the text has its underscore escaped (_x005F_),
// or Excel would decode it and change the value (package 6.4).
const XML_CTRL = /[\u0000-\u0008\u000B\u000C\u000D\u000E-\u001F￾￿]|[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]/g;
const hex4 = c => '_x' + c.charCodeAt(0).toString(16).toUpperCase().padStart(4, '0') + '_';
export function escapeText(s) {
  return String(s).replace(/_(x[0-9A-Fa-f]{4}_)/g, '_x005F_$1').replace(XML_CTRL, hex4);
}
const xmlAttr = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const xmlText = s => xmlAttr(s);

// ---------------------------------------------------------------- references
export function colName(i) {            // 0 -> A
  let s = '';
  for (i += 1; i > 0; i = Math.floor((i - 1) / 26)) s = String.fromCharCode(65 + (i - 1) % 26) + s;
  return s;
}
export const ref = (r, c) => colName(c) + (r + 1);       // 0-based row and column
const quoteSheet = n => "'" + String(n).replace(/'/g, "''") + "'";

// ---------------------------------------------------------------- styles
// numFmt: a format code; 'General' and '@' are built in (0 and 49). align: 'general' | 'center' |
// 'left' | 'right'. "general" aligns text to the start and numbers to the end, in either direction,
// which is what the declared start/end alignments mean.
function stylesXml(styles) {
  const BUILTIN = { 'General': 0, '0': 1, '@': 49 };
  const fmts = [], fmtId = {};
  for (const st of styles) {
    const f = st.numFmt || 'General';
    if (f in BUILTIN || f in fmtId) continue;
    fmtId[f] = 164 + fmts.length;
    fmts.push(f);
  }
  const idOf = f => (f || 'General') in BUILTIN ? BUILTIN[f || 'General'] : fmtId[f];
  const fonts = [], fontId = {};
  const fills = ['<fill><patternFill patternType="none"/></fill>', '<fill><patternFill patternType="gray125"/></fill>'],
        fillId = {};
  const xfs = styles.map(st => {
    const fk = (st.bold ? 'b' : '') + '|' + (st.size || 11);
    if (!(fk in fontId)) {
      fontId[fk] = fonts.length;
      fonts.push('<font>' + (st.bold ? '<b/>' : '') + '<sz val="' + (st.size || 11) + '"/><name val="Calibri"/><family val="2"/></font>');
    }
    let fill = 0;
    if (st.fill) {
      if (!(st.fill in fillId)) {
        fillId[st.fill] = fills.length;
        fills.push('<fill><patternFill patternType="solid"><fgColor rgb="FF' + st.fill + '"/><bgColor indexed="64"/></patternFill></fill>');
      }
      fill = fillId[st.fill];
    }
    const al = (st.align && st.align !== 'general') || st.wrap
      ? '<alignment' + (st.align && st.align !== 'general' ? ' horizontal="' + st.align + '"' : '') +
        (st.wrap ? ' wrapText="1"' : '') + ' vertical="top"/>' : '';
    return '<xf numFmtId="' + idOf(st.numFmt) + '" fontId="' + fontId[fk] + '" fillId="' + fill + '" borderId="0" xfId="0"' +
      (idOf(st.numFmt) ? ' applyNumberFormat="1"' : '') + (st.bold || st.size ? ' applyFont="1"' : '') +
      (fill ? ' applyFill="1"' : '') + (al ? ' applyAlignment="1">' + al + '</xf>' : '/>');
  });
  return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
    '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">' +
    (fmts.length ? '<numFmts count="' + fmts.length + '">' +
      fmts.map(f => '<numFmt numFmtId="' + fmtId[f] + '" formatCode="' + xmlAttr(f) + '"/>').join('') + '</numFmts>' : '') +
    '<fonts count="' + fonts.length + '">' + fonts.join('') + '</fonts>' +
    '<fills count="' + fills.length + '">' + fills.join('') + '</fills>' +
    '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>' +
    '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>' +
    '<cellXfs count="' + xfs.length + '">' + xfs.join('') + '</cellXfs>' +
    '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>' +
    '</styleSheet>';
}

// ---------------------------------------------------------------- parts
const NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main';
const RNS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships';
const PKG = 'http://schemas.openxmlformats.org/package/2006/relationships';
const OD = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships';
const CT = 'application/vnd.openxmlformats-officedocument.spreadsheetml';

export function buildParts(model) {
  const parts = new Map();
  const put = (p, s) => parts.set(p, enc.encode(s));
  const sst = [], sstId = new Map();
  let sstCount = 0;
  const str = s => {
    sstCount++;
    if (!sstId.has(s)) { sstId.set(s, sst.length); sst.push(s); }
    return sstId.get(s);
  };
  const names = new Set();
  model.sheets.forEach(sh => {
    const k = String(sh.name).toLowerCase();
    if (!sh.name || names.has(k)) throw new Error('xlsx: sheet names must be present and unique: ' + sh.name);
    names.add(k);
  });
  let tableNo = 0;
  const defined = [];
  model.sheets.forEach((sh, si) => {
    const n = si + 1;
    const rows = sh.rows || [];
    const width = Math.max(1, ...rows.map(r => (r || []).length), (sh.cols || []).length);
    const dim = rows.length ? 'A1:' + ref(rows.length - 1, width - 1) : 'A1';
    let x = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<worksheet xmlns="' + NS + '" xmlns:r="' + RNS + '">';
    if (sh.print && sh.print.fitToWidth) x += '<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>';
    x += '<dimension ref="' + dim + '"/>';
    x += '<sheetViews><sheetView' + (sh.rtl ? ' rightToLeft="1"' : '') + (si === 0 ? ' tabSelected="1"' : '') + ' workbookViewId="0">';
    if (sh.freeze) x += '<pane ySplit="' + sh.freeze + '" topLeftCell="A' + (sh.freeze + 1) + '" activePane="bottomLeft" state="frozen"/>' +
      '<selection pane="bottomLeft" activeCell="A' + (sh.freeze + 1) + '" sqref="A' + (sh.freeze + 1) + '"/>';
    x += '</sheetView></sheetViews><sheetFormatPr defaultRowHeight="15"/>';
    if (sh.cols && sh.cols.length)
      x += '<cols>' + sh.cols.map((w, i) => '<col min="' + (i + 1) + '" max="' + (i + 1) + '" width="' + w + '" customWidth="1"/>').join('') + '</cols>';
    x += '<sheetData>';
    rows.forEach((row, ri) => {
      if (!row || !row.some(c => c)) return;
      x += '<row r="' + (ri + 1) + '">';
      row.forEach((c, ci) => {
        if (!c) return;
        const s = c.s ? ' s="' + c.s + '"' : '';
        const r = ref(ri, ci);
        if (c.t === 's') x += '<c r="' + r + '"' + s + ' t="s"><v>' + str(escapeText(c.v)) + '</v></c>';
        else if (c.t === 'b') x += '<c r="' + r + '"' + s + ' t="b"><v>' + (c.v ? 1 : 0) + '</v></c>';
        else if (c.t === 'n' || c.t === 'd') {
          if (!/^-?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$/.test(String(c.v))) throw new Error('xlsx: not a number at ' + r + ': ' + c.v);
          x += '<c r="' + r + '"' + s + '><v>' + c.v + '</v></c>';
        } else if (c.t === 'e') x += '<c r="' + r + '"' + s + '/>';      // a styled empty cell
        else throw new Error('xlsx: unknown cell type ' + c.t + ' at ' + r);
      });
      x += '</row>';
    });
    x += '</sheetData>';
    if (sh.merges && sh.merges.length)
      x += '<mergeCells count="' + sh.merges.length + '">' + sh.merges.map(m => '<mergeCell ref="' + m + '"/>').join('') + '</mergeCells>';
    x += '<pageMargins left="0.5" right="0.5" top="0.6" bottom="0.6" header="0.3" footer="0.3"/>';
    if (sh.print) x += '<pageSetup orientation="' + (sh.print.landscape ? 'landscape' : 'portrait') + '"' +
      (sh.print.fitToWidth ? ' fitToWidth="1" fitToHeight="0"' : '') + '/>';
    if (sh.print && sh.print.titleRows)
      defined.push('<definedName name="_xlnm.Print_Titles" localSheetId="' + si + '">' + xmlText(quoteSheet(sh.name)) +
                   '!$' + sh.print.titleRows[0] + ':$' + sh.print.titleRows[1] + '</definedName>');
    if (sh.table) {
      tableNo++;
      const t = sh.table;
      const tref = ref(t.headerRow, 0) + ':' + ref(t.lastRow, t.columns.length - 1);
      x += '<tableParts count="1"><tablePart r:id="rId1"/></tableParts>';
      put('xl/worksheets/_rels/sheet' + n + '.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
        '<Relationships xmlns="' + PKG + '"><Relationship Id="rId1" Type="' + OD + '/table" Target="../tables/table' + tableNo + '.xml"/></Relationships>');
      put('xl/tables/table' + tableNo + '.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
        '<table xmlns="' + NS + '" id="' + tableNo + '" name="' + t.name + '" displayName="' + t.name + '" ref="' + tref + '" totalsRowShown="0">' +
        '<autoFilter ref="' + tref + '"/><tableColumns count="' + t.columns.length + '">' +
        t.columns.map((c, i) => '<tableColumn id="' + (i + 1) + '" name="' + xmlAttr(escapeText(c)) + '"/>').join('') +
        '</tableColumns><tableStyleInfo name="TableStyleLight9" showFirstColumn="0" showLastColumn="0" showRowStripes="1" showColumnStripes="0"/></table>');
    }
    x += '</worksheet>';
    put('xl/worksheets/sheet' + n + '.xml', x);
  });
  const S = model.sheets;
  put('[Content_Types].xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">' +
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>' +
    '<Default Extension="xml" ContentType="application/xml"/>' +
    '<Override PartName="/xl/workbook.xml" ContentType="' + CT + '.sheet.main+xml"/>' +
    S.map((_, i) => '<Override PartName="/xl/worksheets/sheet' + (i + 1) + '.xml" ContentType="' + CT + '.worksheet+xml"/>').join('') +
    Array.from({ length: tableNo }, (_, i) => '<Override PartName="/xl/tables/table' + (i + 1) + '.xml" ContentType="' + CT + '.table+xml"/>').join('') +
    '<Override PartName="/xl/styles.xml" ContentType="' + CT + '.styles+xml"/>' +
    '<Override PartName="/xl/sharedStrings.xml" ContentType="' + CT + '.sharedStrings+xml"/>' +
    '</Types>');
  put('_rels/.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
    '<Relationships xmlns="' + PKG + '"><Relationship Id="rId1" Type="' + OD + '/officeDocument" Target="xl/workbook.xml"/></Relationships>');
  put('xl/workbook.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
    '<workbook xmlns="' + NS + '" xmlns:r="' + RNS + '"><bookViews><workbookView activeTab="0"/></bookViews><sheets>' +
    S.map((sh, i) => '<sheet name="' + xmlAttr(sh.name) + '" sheetId="' + (i + 1) + '" r:id="rId' + (i + 1) + '"/>').join('') +
    '</sheets>' + (defined.length ? '<definedNames>' + defined.join('') + '</definedNames>' : '') + '</workbook>');
  put('xl/_rels/workbook.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
    '<Relationships xmlns="' + PKG + '">' +
    S.map((_, i) => '<Relationship Id="rId' + (i + 1) + '" Type="' + OD + '/worksheet" Target="worksheets/sheet' + (i + 1) + '.xml"/>').join('') +
    '<Relationship Id="rId' + (S.length + 1) + '" Type="' + OD + '/styles" Target="styles.xml"/>' +
    '<Relationship Id="rId' + (S.length + 2) + '" Type="' + OD + '/sharedStrings" Target="sharedStrings.xml"/></Relationships>');
  put('xl/styles.xml', stylesXml(model.styles && model.styles.length ? model.styles : [{}]));
  put('xl/sharedStrings.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' +
    '<sst xmlns="' + NS + '" count="' + sstCount + '" uniqueCount="' + sst.length + '">' +
    sst.map(s => '<si><t xml:space="preserve">' + xmlText(s) + '</t></si>').join('') + '</sst>');
  return parts;
}

// ---------------------------------------------------------------- zip
const CRC = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; }
  return t;
})();
export function crc32(b) {
  let c = 0xFFFFFFFF;
  for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 0xFF] ^ (c >>> 8);
  return (c ^ 0xFFFFFFFF) >>> 0;
}
async function deflateRaw(bytes) {
  const cs = new CompressionStream('deflate-raw');
  const out = new Response(new Blob([bytes]).stream().pipeThrough(cs));
  return new Uint8Array(await out.arrayBuffer());
}
export function canDeflate() {
  try { new CompressionStream('deflate-raw'); return true; } catch { return false; }
}
// The zip, in path order, with a fixed date (1980-01-01): the same parts always give the same bytes.
// deflate: true where the browser offers deflate-raw (package 6.4), stored otherwise.
export async function zipParts(parts, { deflate = canDeflate() } = {}) {
  const files = [...parts.keys()].sort((a, b) => a === '[Content_Types].xml' ? -1 : b === '[Content_Types].xml' ? 1 : a < b ? -1 : a > b ? 1 : 0);
  const chunks = [], central = [];
  let off = 0;
  const u16 = v => [v & 0xFF, (v >>> 8) & 0xFF];
  const u32 = v => [v & 0xFF, (v >>> 8) & 0xFF, (v >>> 16) & 0xFF, (v >>> 24) & 0xFF];
  for (const name of files) {
    const raw = parts.get(name);
    const data = deflate ? await deflateRaw(raw) : raw;
    const method = deflate ? 8 : 0, crc = crc32(raw), nm = enc.encode(name);
    const head = [...u32(0x04034b50), ...u16(20), ...u16(0x0800), ...u16(method), ...u16(0), ...u16(0x21),
                  ...u32(crc), ...u32(data.length), ...u32(raw.length), ...u16(nm.length), ...u16(0)];
    chunks.push(new Uint8Array(head), nm, data);
    central.push(new Uint8Array([...u32(0x02014b50), ...u16(20), ...u16(20), ...u16(0x0800), ...u16(method), ...u16(0), ...u16(0x21),
      ...u32(crc), ...u32(data.length), ...u32(raw.length), ...u16(nm.length), ...u16(0), ...u16(0), ...u16(0), ...u16(0),
      ...u32(0), ...u32(off)]), nm);
    off += head.length + nm.length + data.length;
  }
  const cdSize = central.reduce((a, c) => a + c.length, 0);
  const end = new Uint8Array([...u32(0x06054b50), ...u16(0), ...u16(0), ...u16(files.length), ...u16(files.length),
                              ...u32(cdSize), ...u32(off), ...u16(0)]);
  const all = [...chunks, ...central, end];
  const out = new Uint8Array(all.reduce((a, c) => a + c.length, 0));
  let p = 0;
  for (const c of all) { out.set(c, p); p += c.length; }
  return out;
}
