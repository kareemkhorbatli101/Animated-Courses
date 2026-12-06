// v17.9: Excel Export Basic, the page's half (v17_excel_export_package.docx sections 5-6; decisions_17_9.md).
// The tier answers one snapshot of rows (src/export_basic.js); this module turns it into a workbook model by the
// declared rules (sheet export_basic: heading_options, sheet_layout, cell_writing, export_limits) and writes the
// .xlsx with the shared writer (./xlsx.js). The same module runs on both stacks: the page is the same.
// buildWorkbook is pure (no screen), so a proof runs it in Node on the tier's answers; openPanel draws the panel.
// v17.10: the 17.9 audit's fixes (v17_9_audit_and_fix_plan.docx; decisions_17_10.md). ONE module serves every
// version's sheet as shipped (the compatibility rule): a fix that makes the module follow the version's OWN sheet
// applies to every version (AU-3 alignment, AU-4 the shared entities in About, AU-6 words, the About cut reported
// under cell_chars, AU-10's misnamed date, AU-12 numbers on the panel); a NEW report needs its row, so it applies only
// where the version declares it (AU-7 entities_not_read, AU-8 sheet_name_repeat / sheet_name_apostrophe, AU-9
// not_a_number, AU-10 latest_date / not_a_day, AU-11 kind_names, AU-12 about_time).
import { buildParts, zipParts, canDeflate, colName } from './xlsx.js';

// The rows THIS module implements (read_by 'export_page'); prove_v17_10.py compares them with the sheet both ways,
// and every word this module reads is listed here (the registry, two-way for words since 17.10: AU-6).
export const IMPLEMENTS = {
  export_rules: ['level', 'scopes', 'shared_entities', 'writes_file', 'formulas', 'compression', 'file_name',
                 'entities_not_read'],
  heading_options: ['language_ar', 'language_en', 'language_both', 'names_display', 'names_technical', 'names_both'],
  sheet_layout: ['first_sheets', 'title_lines', 'subtitle', 'blank_lines', 'first_language_of_both', 'direction',
                 'table_header', 'as_table', 'freeze', 'print_landscape_over', 'fit_to_width', 'repeat_headings',
                 'width_cap', 'about_time'],
  cell_writing: ['small_text', 'large_text', 'small_number', 'money_amount', 'exchange_rate', 'bookean', 'date_only',
                 'date_and_time'],
  kind_names: ['small_text', 'large_text', 'small_number', 'money_amount', 'exchange_rate', 'bookean', 'date_only',
               'date_and_time'],
  export_limits: ['export_max_rows', 'significant_digits', 'cell_chars', 'sheet_name_chars', 'sheet_name_forbidden',
                  'sheet_name_reserved', 'duplicate_heading', 'control_chars', 'earliest_date',
                  'sheet_name_repeat', 'sheet_name_apostrophe', 'not_a_number', 'latest_date', 'not_a_day'],
  definition_grammar: ['level', 'scope', 'headings.language', 'headings.names'],
  ui_words: ['export_title', 'export_scope', 'scope_person', 'scope_everything', 'export_heading_language', 'export_names',
             'export_counts', 'export_limit_note', 'export_over_limit', 'export_go', 'export_working', 'export_done',
             'about_sheet', 'dictionary_sheet', 'shared_mark', 'about_item', 'about_value', 'about_person', 'about_where',
             'stack_hosted', 'about_snapshot', 'about_definition', 'about_rows', 'about_withheld', 'about_rules_fired',
             'about_none', 'about_hash', 'about_blank', 'about_times', 'dict_entity', 'dict_column', 'dict_name_ar',
             'dict_name_en', 'dict_kind', 'dict_pg_type', 'dict_written_as',
             // v17.10 (AU-6): read here since 17.9, declared for the page; and the entities left out (AU-7)
             'company', 'loading', 'on_this_device', 'product', 'version', 'about_left_out'],
};
// a word read only under a rule the version declares (AU-6: a word needed by no declared rule is not needed)
const WORD_NEEDS = { about_left_out: ['export_rules', 'entities_not_read'] };

// ---------------------------------------------------------------- the declarations
// P: the version's /presentation (blocks of rows); a rule this module has one behaviour for is checked, never guessed
export function declarations(P) {
  const B = n => (P.blocks && P.blocks[n]) || [];
  const row = (b, k) => B(b).find(x => x.key === k);
  const val = (b, k) => {
    const r = row(b, k);
    if (!r) throw new Error(b + '.' + k + ' is not declared');
    return String(r.value);
  };
  const one = (b, k, v) => { if (val(b, k) !== v) throw new Error(b + '.' + k + ' ' + val(b, k) + ' is not implemented by this page'); return v; };
  // v17.10: a row a later sheet declares; absent on an older sheet (the compatibility rule), one behaviour if present
  const opt = (b, k, v) => { const r = row(b, k); if (!r) return false;
    if (v !== null && String(r.value) !== v) throw new Error(b + '.' + k + ' ' + r.value + ' is not implemented by this page');
    return true; };
  one('export_rules', 'shared_entities', 'included_marked');
  one('export_rules', 'writes_file', 'page');
  one('export_rules', 'formulas', 'never');          // xlsx.js has no formula cell at all
  one('export_rules', 'compression', 'deflate_where_offered');
  one('export_rules', 'file_name', 'alnaseh_<company>_<version>_<yyyymmdd-hhmm>.xlsx');
  one('sheet_layout', 'first_sheets', 'about, dictionary');
  one('sheet_layout', 'title_lines', 'entity_name_per_language');
  one('sheet_layout', 'subtitle', 'company_person_snapshot');
  one('sheet_layout', 'first_language_of_both', 'page_language');
  one('sheet_layout', 'direction', 'from_first_language');
  one('sheet_layout', 'table_header', 'last_heading_line');
  one('sheet_layout', 'as_table', 'when_rows');
  one('sheet_layout', 'freeze', 'below_header');
  one('sheet_layout', 'fit_to_width', 'yes');
  one('sheet_layout', 'repeat_headings', 'yes');
  one('export_limits', 'duplicate_heading', 'suffix_and_report');
  one('export_limits', 'control_chars', 'escape_xhhhh');       // xlsx.js escapeText
  const cells = Object.fromEntries(B('cell_writing').map(r => [r.key, r]));
  for (const [k, r] of Object.entries(cells))
    if (!['start', 'end', 'center'].includes(String(r.align))) throw new Error('cell_writing.' + k + ' align ' + r.align + ' is not implemented by this page');
  const heads = B('heading_options');
  const limitName = Object.fromEntries(B('export_limits').map(r => [r.key, { ar: r.display_name_ar, en: r.display_name_en }]));
  const latest = row('export_limits', 'latest_date');
  if (latest && !/^\d{4}-\d\d-\d\d$/.test(String(latest.value))) throw new Error('export_limits.latest_date ' + latest.value + ' is not a date');
  const D = {
    level: Number(val('export_rules', 'level')),
    scopes: val('export_rules', 'scopes').split(',').map(x => x.trim()),
    blank: Number(val('sheet_layout', 'blank_lines')),
    landscapeOver: Number(val('sheet_layout', 'print_landscape_over')),
    widthCap: Number(val('sheet_layout', 'width_cap')),
    maxRows: Number(val('export_limits', 'export_max_rows')),
    digits: Number(val('export_limits', 'significant_digits')),
    cellChars: Number(val('export_limits', 'cell_chars')),
    nameChars: Number(val('export_limits', 'sheet_name_chars')),
    forbidden: val('export_limits', 'sheet_name_forbidden').split(' ').filter(Boolean),
    reserved: val('export_limits', 'sheet_name_reserved'),
    earliest: val('export_limits', 'earliest_date'),
    cells, limitName,
    languages: heads.filter(h => h.group === 'language'), names: heads.filter(h => h.group === 'names'),
    grammar: B('definition_grammar'),
    // v17.10: the reports a sheet may declare (each its own row; absent on an older sheet)
    entitiesNotRead: opt('export_rules', 'entities_not_read', 'listed'),
    reportRepeat: opt('export_limits', 'sheet_name_repeat', 'suffix_and_report'),
    reportApostrophe: opt('export_limits', 'sheet_name_apostrophe', 'strip_and_report'),
    reportNotANumber: opt('export_limits', 'not_a_number', 'text_and_report'),
    reportNotADay: opt('export_limits', 'not_a_day', 'text_and_report'),
    latest: latest ? String(latest.value) : null,
    aboutTimeAsSubtitle: opt('sheet_layout', 'about_time', 'as_subtitle'),
    kindNames: Object.fromEntries(B('kind_names').map(r => [r.key, { ar: r.display_name_ar, en: r.display_name_en }])),
  };
  // AU-6: every word this module will read is declared by the version, before anything is drawn or written
  const words = new Set(B('ui_words').map(r => r.key));
  const need = IMPLEMENTS.ui_words.filter(k => !WORD_NEEDS[k] || row(...WORD_NEEDS[k]));
  const missing = need.filter(k => !words.has(k));
  if (missing.length) throw new Error('ui_words ' + missing.join(', ') + ' not declared by this version');
  return D;
}

// the definition, built by the declared grammar's own keys (definition_grammar)
export function definition(D, scope, language, names) {
  const def = {};
  const set = (path, v) => { const ks = path.split('.'); let o = def; ks.slice(0, -1).forEach(k => { o = (o[k] ||= {}); }); o[ks[ks.length - 1]] = v; };
  const given = { 'level': D.level, 'scope': scope, 'headings.language': language, 'headings.names': names };
  for (const g of D.grammar) if (given[g.key] !== undefined) set(g.key, given[g.key]);
  return def;
}

// ---------------------------------------------------------------- values
const EPOCH_DAYS = 25569;                                     // 1970-01-01 as an Excel 1900-system serial
const dayOf = iso => Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10)) / 86400000 + EPOCH_DAYS;
// '2026-12-05 09:14:03.123456+00' (UTC: the tier's sessions run in UTC) -> a serial with the time as a fraction
function instantOf(s) {
  const m = /^(\d{4})-(\d\d)-(\d\d)[ T](\d\d):(\d\d):(\d\d)(\.\d+)?(Z|[+-]\d\d(:?\d\d)?)?$/.exec(String(s));
  if (!m) return null;
  let ms = Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5], +m[6]) + (m[7] ? Number(m[7]) * 1000 : 0);
  if (m[8] && m[8] !== 'Z') {
    const sign = m[8][0] === '-' ? -1 : 1, hh = +m[8].slice(1, 3), mm = +(m[8].slice(-2) || 0);
    ms -= sign * (hh * 60 + (m[8].length > 3 ? mm : 0)) * 60000;
  }
  return ms / 86400000 + EPOCH_DAYS;
}
// significant digits of a decimal string: leading zeros, the sign, the point and trailing fractional zeros aside
export function significant(s) {
  let t = String(s).replace(/^[-+]/, '');
  if (t.includes('.')) t = t.replace(/0+$/, '').replace(/\.$/, '');
  return t.replace('.', '').replace(/^0+/, '').length;
}
const DECIMAL = /^[-+]?(\d+\.?\d*|\.\d+)$/;                   // what xlsx.js writes as a number (NaN, Infinity are not)
// v17.10 (AU-12): one way to write a number for a person, in either language (Latin digits, grouped)
export const fmtNumber = (n, L) => Number(n).toLocaleString(L === 'ar' ? 'ar-SA-u-nu-latn' : 'en-US');

// a declared word (presentation.ui_words) in a language; the module reads its own words, so nothing hands it others.
// v17.10 (AU-6): a word that is not declared is an error, never shown as its key
export function wordsOf(P) {
  const words = P.blocks.ui_words || [];
  return (word, l) => {
    const r = words.find(x => x.key === word);
    if (!r) throw new Error('ui_words ' + word + ' is not declared by this version');
    return r['display_name_' + l];
  };
}

// ---------------------------------------------------------------- the workbook
// ans: the tier's answer; ch: { language, names, pageLang }; local: on the device
export async function buildWorkbook(ans, ch, P, local) {
  const D = declarations(P);
  const w = wordsOf(P);
  const other = l => (l === 'ar' ? 'en' : 'ar');
  const L = ch.language === 'both' ? [ch.pageLang, other(ch.pageLang)] : [ch.language];
  const L1 = L[0];
  const rtl = L1 === 'ar';                                     // sheet_layout.direction = from_first_language
  // v17.10 (AU-3): a declared start or end is written as the PHYSICAL side for the sheet's direction. Measured in
  // Excel 16 (tools/xlsx_rtl_align_17_10.py): left and right are physical in both directions, and "general" follows
  // the value's own direction, so 17.9's "general" put Latin text and numbers on the wrong side of Arabic sheets
  const side = a => a === 'center' ? 'center' : (a === 'start') !== rtl ? 'left' : 'right';
  const fired = [];
  // a fired rule names WHERE it fired; a key quoted in About is shortened (it may itself be the long value: found by the
  // proof 5 Dec, when a 40,000-character key made About's own cell too long for Excel)
  const short = v => { const t = String(v); return t.length > 80 ? t.slice(0, 80) + '…' : t; };
  const fire = (rule, where, detail) => fired.push({ rule, name: D.limitName[rule], where,
    detail: detail && typeof detail === 'object' ? Object.fromEntries(Object.entries(detail).map(([k, v]) => [k, typeof v === 'string' ? short(v) : v])) : short(detail) });
  // the styles: 0 default, 1 title, 2 subtitle, 3 heading, then per declared kind its own and its text-written twin
  const styles = [{}, { bold: true, size: 14 }, { size: 10 }, { bold: true, fill: 'DDE5EE', wrap: true }];
  const kindStyle = {}, kindText = {};
  for (const [k, cw] of Object.entries(D.cells)) {
    kindStyle[k] = styles.length;
    styles.push({ numFmt: cw.number_format, align: side(String(cw.align)), wrap: cw.wrap === 'yes' });
    kindText[k] = styles.length;                                // a value of this kind written as text keeps its side
    styles.push({ numFmt: '@', align: side(String(cw.align)), wrap: cw.wrap === 'yes' });
  }
  const TEXT = styles.length; styles.push({ numFmt: '@' });   // a value of no declared kind, written as text
  const used = new Set();
  const sheetName = (want, where) => {                          // export_limits sheet_name_*
    let n = String(want);
    for (const ch_ of D.forbidden) if (n.includes(ch_)) { n = n.split(ch_).join('_'); fire('sheet_name_forbidden', where, want); }
    const bare = n.replace(/^'+|'+$/g, '');                     // Excel refuses a name starting with an apostrophe
    if (bare !== n && D.reportApostrophe) fire('sheet_name_apostrophe', where, want);
    n = bare.trim() || where;
    if (n.length > D.nameChars) { n = n.slice(0, D.nameChars); fire('sheet_name_chars', where, want); }
    if (n.toLowerCase() === D.reserved.toLowerCase()) { n = n.slice(0, D.nameChars - 4) + ' (2)'; fire('sheet_name_reserved', where, want); }
    let k = 2, base = n;
    if (used.has(n.toLowerCase()) && D.reportRepeat) fire('sheet_name_repeat', where, want);
    while (used.has(n.toLowerCase())) { const sfx = ' (' + k++ + ')'; n = base.slice(0, D.nameChars - sfx.length) + sfx; }
    used.add(n.toLowerCase());
    return n;
  };
  const textCell = (v, where, col, key) => {
    let s = typeof v === 'object' ? JSON.stringify(v) : String(v);
    if (s.length > D.cellChars) { fire('cell_chars', where, { key, column: col, length: s.length }); s = s.slice(0, D.cellChars); }
    return s;
  };
  const asText = (v, kind) => ({ v: String(v), t: 's', s: kind in kindText ? kindText[kind] : TEXT });
  const cellOf = (v, kind, where, col, key) => {
    if (v === null || v === undefined) return null;
    const cw = D.cells[kind];
    const st = kindStyle[kind];
    if (!cw) return { v: textCell(v, where, col, key), t: 's', s: TEXT };
    if (cw.cell_type === 'text') return { v: textCell(v, where, col, key), t: 's', s: st };
    if (cw.cell_type === 'boolean') return { v: v === true || v === 'true' || v === 't', t: 'b', s: st };
    if (cw.cell_type === 'number') {
      const s = String(v);
      // v17.10 (AU-9): a value that is not a decimal (NaN, Infinity) is written as text, never fails the file
      if (!DECIMAL.test(s)) { if (D.reportNotANumber) fire('not_a_number', where, { key, column: col, value: s }); return asText(s, kind); }
      if (significant(s) > D.digits) { fire('significant_digits', where, { key, column: col, value: s }); return asText(s, kind); }
      return { v: s.replace(/^\+/, ''), t: 'n', s: st };
    }
    if (cw.cell_type === 'date' || cw.cell_type === 'date_time') {
      const s = String(v);
      // v17.10 (AU-10): a date with a year of 4 digits is compared with the earliest and the latest; a value that is not
      // a calendar day (infinity), or a year past 9999, is text, each under its own rule where declared, never earliest
      const m = /^(\d+)-(\d\d)-(\d\d)/.exec(s);
      if (!m) { if (D.reportNotADay) fire('not_a_day', where, { key, column: col, value: s }); return asText(s, kind); }
      const day = s.slice(0, 10);
      if (m[1].length > 4 || (D.latest && m[1].length === 4 && day > D.latest)) {
        if (D.latest) fire('latest_date', where, { key, column: col, value: s });
        return asText(s, kind);
      }
      if (m[1].length === 4 && day < D.earliest) { fire('earliest_date', where, { key, column: col, value: s }); return asText(s, kind); }
      const serial = cw.cell_type === 'date' ? dayOf(s) : instantOf(s);
      if (serial === null || !isFinite(serial)) { if (D.reportNotADay) fire('not_a_day', where, { key, column: col, value: s }); return asText(s, kind); }
      return { v: String(serial), t: 'd', s: st };
    }
    return { v: textCell(v, where, col, key), t: 's', s: TEXT };
  };
  const nameOf = (x, l) => (x && x[l]) || '';
  const sheets = [];
  const counts = [];
  const sharedNames = [];
  let tableNo = 0;
  const utc = at => at.replace('T', ' ').replace(/\.\d+Z$/, ' UTC');
  for (const e of ans.entities) {
    const where = e.entity;
    const cols = e.columns;
    const tech = ch.names !== 'display', disp = ch.names !== 'technical';
    const sname = sheetName(ch.names === 'technical' ? e.entity : nameOf(e.name, L1) || e.entity, e.entity);
    if (e.shared) sharedNames.push(sname);
    const rows = [];
    const shared = e.shared ? ' · ' + w('shared_mark', L1) : '';   // export_rules.shared_entities = included_marked
    for (const l of L) rows.push([{ v: nameOf(e.name, l) + (l === L1 ? shared : ''), t: 's', s: 1 }]);   // title_lines
    rows.push([{ v: [ans.company || '—', ans.person || w('scope_everything', L1), utc(ans.snapshot_at)]
                     .join(' · '), t: 's', s: 2 }]);                                                        // subtitle
    for (let i = 0; i < D.blank; i++) rows.push([]);                                                         // blank_lines
    const lines = [];
    if (disp) for (const l of L) lines.push(cols.map(c => (c.label && c.label[l]) || c.name));
    if (tech) lines.push(cols.map(c => c.name));
    const firstHead = rows.length;
    // sheet_layout.table_header = last_heading_line: its names unique (Excel refuses a repeat, ignoring case)
    const header = lines[lines.length - 1].slice();
    const seen = new Map();
    header.forEach((h, i) => {
      const k = String(h).toLowerCase();
      if (seen.has(k)) { let n = 2; while (seen.has((h + ' (' + n + ')').toLowerCase())) n++; header[i] = h + ' (' + n + ')'; fire('duplicate_heading', where, h); }
      seen.set(String(header[i]).toLowerCase(), true);
    });
    lines[lines.length - 1] = header;
    for (const ln of lines) rows.push(ln.map(h => ({ v: String(h), t: 's', s: 3 })));
    const headerRow = rows.length - 1;
    for (const r of e.rows) {
      const key = (e.key || []).map(k => r[k]).join(' · ');
      rows.push(cols.map(c => cellOf(r[c.name], c.model_type, where, c.name, key)));
    }
    // widths: the heading and the contents, up to width_cap
    const widths = cols.map((c, i) => {
      let m = Math.max(...lines.map(ln => String(ln[i]).length));
      for (let ri = headerRow + 1; ri < rows.length; ri++) { const x = rows[ri][i]; if (x) m = Math.max(m, x.t === 's' ? String(x.v).length : 12); }
      return Math.min(Math.max(m + 2, 8), D.widthCap);
    });
    const n = Math.max(cols.length, 1);
    const lastCol = colName(n - 1);
    sheets.push({
      name: sname, rtl, cols: widths, rows,
      merges: n > 1 ? rows.slice(0, L.length + 1).map((_, i) => 'A' + (i + 1) + ':' + lastCol + (i + 1)) : [],
      freeze: headerRow + 1,                                                                                  // below_header
      table: e.rows.length && cols.length ? { name: 'Table_' + (++tableNo), headerRow, lastRow: rows.length - 1, columns: header } : null,
      print: { landscape: cols.length > D.landscapeOver, fitToWidth: true, titleRows: [firstHead + 1, headerRow + 1] },
    });
    counts.push([sname, e.rows.length]);
  }
  // the data's hash: sha256 of the answer's data, canonical (entity, columns, rows in order)
  const canon = JSON.stringify(ans.entities.map(e => [e.entity, e.columns.map(c => c.name), e.rows.map(r => e.columns.map(c => r[c.name] ?? null))]));
  const hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(canon))))
    .map(b => b.toString(16).padStart(2, '0')).join('');
  // the Dictionary: every exported column, both names, its kind, how it was written. v17.10 (AU-11): the kind by its
  // declared name where the sheet names kinds (kind_names); the code itself (bookean is the model's canary) otherwise
  const kindOf = k => (k && D.kindNames[k] && D.kindNames[k][L1]) || k || '';
  const dict = [[w('dict_entity', L1), w('dict_column', L1), w('dict_name_ar', L1), w('dict_name_en', L1), w('dict_kind', L1),
                 w('dict_pg_type', L1), w('dict_written_as', L1)].map(v => ({ v, t: 's', s: 3 }))];
  for (const e of ans.entities) for (const c of e.columns) {
    const cw = D.cells[c.model_type];
    dict.push([e.entity, c.name, nameOf(c.label, 'ar'), nameOf(c.label, 'en'), kindOf(c.model_type), c.type,
               cw ? cw.cell_type + ' ' + cw.number_format : 'text @'].map(v => ({ v: String(v), t: 's', s: 0 })));
  }
  // About: what, whose, when, from where; every sheet's rows; what was withheld; every rule that fired.
  // v17.10: About's own cell is held to the cell limit and the cut is REPORTED under cell_chars (17.9 cut silently)
  const abRows = [];
  const ab = (k, v) => {
    let s = String(v);
    if (s.length > D.cellChars) { fire('cell_chars', 'about', { item: k, length: s.length }); s = s.slice(0, D.cellChars); }
    abRows.push([{ v: w(k, L1), t: 's', s: 3 }, { v: s, t: 's', s: 0 }]);
  };
  ab('version', ans.version); ab('company', ans.company || '—');
  ab('about_person', ans.person || '—'); ab('export_scope', w(ans.scope === 'everything' ? 'scope_everything' : 'scope_person', L1));
  ab('about_where', local ? w('on_this_device', L1) : w('stack_hosted', L1));
  ab('about_snapshot', D.aboutTimeAsSubtitle ? utc(ans.snapshot_at) : ans.snapshot_at);   // AU-12, where declared
  ab('about_definition', JSON.stringify(ans.definition));
  for (const [n_, c_] of counts) ab('about_rows', n_ + ': ' + c_);
  // AU-4: export_rules.shared_entities says the shared entities are marked on their sheets AND in About
  ab('shared_mark', sharedNames.length ? sharedNames.join(' | ') : w('about_none', L1));
  const wh = ans.entities.filter(e => e.withheld.length).map(e => e.entity + ': ' + e.withheld.map(x => x.name).join(', '));
  ab('about_withheld', wh.length ? wh.join(' | ') : w('about_none', L1));
  // AU-7, where declared: the entities this person reads nothing of, by name (the tier lists them)
  if (D.entitiesNotRead) {
    const lo = (ans.left_out || []).map(x => nameOf(x.name, L1) || x.entity);
    ab('about_left_out', lo.length ? lo.join(' | ') : w('about_none', L1));
  }
  const firedAt = abRows.length;
  ab('about_blank', '—'); ab('about_times', 'UTC'); ab('about_hash', hash);
  // the fired rules, last fired included (a cut of About's own cell above is among them), placed before the tail lines
  const firedRows = [];
  const pushFired = (k, v) => { let s = String(v); if (s.length > D.cellChars) s = s.slice(0, D.cellChars);
                                firedRows.push([{ v: w(k, L1), t: 's', s: 3 }, { v: s, t: 's', s: 0 }]); };
  if (fired.length) for (const f of fired) pushFired('about_rules_fired', nameOf(f.name, L1) + ' · ' + f.where + ' · ' + JSON.stringify(f.detail));
  else pushFired('about_rules_fired', w('about_none', L1));
  abRows.splice(firedAt, 0, ...firedRows);
  const about = [[{ v: w('product', L1), t: 's', s: 1 }],
    [{ v: w('about_item', L1), t: 's', s: 3 }, { v: w('about_value', L1), t: 's', s: 3 }], ...abRows];
  const aboutName = sheetName(w('about_sheet', L1), 'about'), dictName = sheetName(w('dictionary_sheet', L1), 'dictionary');
  const model = { styles, sheets: [
    { name: aboutName, rtl, cols: [34, 90], rows: about, freeze: 2, table: null, print: { landscape: false, fitToWidth: true, titleRows: null } },
    { name: dictName, rtl, cols: [24, 26, 28, 28, 16, 22, 26], rows: dict, freeze: 1,
      table: dict.length > 1 ? { name: 'Table_' + (++tableNo), headerRow: 0, lastRow: dict.length - 1, columns: dict[0].map(x => x.v) } : null,
      print: { landscape: true, fitToWidth: true, titleRows: [1, 1] } },
    ...sheets] };
  const at = ans.snapshot_at.replace(/[-:]/g, '');
  const fileName = 'alnaseh_' + String(ans.company || 'none').replace(/[^A-Za-z0-9_]/g, '') + '_' + ans.version + '_' +
                   at.slice(0, 8) + '-' + at.slice(9, 13) + '.xlsx';
  return { model, fired, hash, fileName, counts };
}

// the .xlsx bytes (export_rules.compression = deflate_where_offered)
export async function writeFile(model, deflate = canDeflate()) {
  return zipParts(buildParts(model), { deflate });
}

// ---------------------------------------------------------------- the panel
// x: { s, P, L, tech, api, el, grid, say, local, company }
export async function openPanel(x) {
  const { P, L, el, grid, local } = x;
  const w = wordsOf(P);
  const D = declarations(P);
  const fmt = n => fmtNumber(n, L);                            // v17.10 (AU-12): one way, every number of the panel
  const q = (extra = {}) => {
    const u = new URLSearchParams();
    if (x.s.as) u.set('as', x.s.as);
    if (x.s.company) u.set('company', x.s.company);
    for (const [k, v] of Object.entries(extra)) u.set(k, v);
    return '?' + u;
  };
  const post = async (path, body) => {
    const r = await fetch(x.api + path, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
    const out = await r.json();
    if (!r.ok) { const e = new Error(out.refusal ? out.refusal.message[L] : (out.error || r.statusText)); e.status = r.status; e.refusal = out.refusal; throw e; }
    return out;
  };
  const scopes = D.scopes.filter(sc => sc === 'person' || (sc === 'everything' && local));   // everything: on the device only
  const radios = (name, opts, pick) => el('div', { class: 'choices' }, ...opts.map(o => el('label', {},
    el('input', { type: 'radio', name, value: o.value, checked: o.value === pick ? true : null }), ' ' + o.label)));
  const box = el('div', { class: 'exportpanel' });
  const counts = el('p', { class: 'muted', id: 'export_counts' });
  // export_limits.export_max_rows, stated BEFORE the person exports (the operator, 5 Dec 2026)
  const limitNote = el('p', { class: 'limitnote', id: 'export_limit_note',
                              text: w('export_limit_note', L).replace('{limit}', fmt(D.maxRows)) });
  const status = el('p', { id: 'export_status' });
  const go = el('button', { type: 'button', id: 'export_go', text: w('export_go', L) });
  const scopeSel = radios('scope', scopes.map(sc => ({ value: sc, label: w(sc === 'person' ? 'scope_person' : 'scope_everything', L) })),
                          !x.s.as && local ? 'everything' : 'person');
  const langSel = radios('language', D.languages.map(h => ({ value: h.value, label: h['display_name_' + L] })), L);
  const nameSel = radios('names', D.names.map(h => ({ value: h.value, label: h['display_name_' + L] })), x.tech ? 'both' : 'display');
  const pick = n => (box.querySelector('input[name="' + n + '"]:checked') || {}).value;
  box.append(el('h2', { text: w('export_title', L) }),
             el('p', {}, el('b', { text: w('company', L) + ': ' }), x.company || '—'),
             el('fieldset', {}, el('legend', { text: w('export_scope', L) }), scopeSel),
             el('fieldset', {}, el('legend', { text: w('export_heading_language', L) }), langSel),
             el('fieldset', {}, el('legend', { text: w('export_names', L) }), nameSel),
             limitNote, counts, el('div', { class: 'buttons' }, go), status);
  grid.replaceChildren(box);
  const refresh = async () => {
    counts.textContent = w('loading', L);
    go.disabled = true;
    try {
      const pv = await post('/' + x.s.version + '/export/basic' + q({ preview: '1' }), { scope: pick('scope') });
      counts.textContent = w('export_counts', L).replace('{entities}', fmt(pv.entities)).replace('{rows}', fmt(pv.rows));
      if (pv.over) {
        status.textContent = w('export_over_limit', L).replace('{count}', fmt(pv.rows)).replace('{limit}', fmt(pv.limit));
        status.className = 'bad';
      } else { status.textContent = ''; status.className = ''; go.disabled = false; }
    } catch (e) { counts.textContent = ''; status.textContent = e.message; status.className = 'bad'; }
  };
  box.querySelectorAll('input[name="scope"]').forEach(i => i.addEventListener('change', refresh));
  go.addEventListener('click', async () => {
    go.disabled = true;
    status.className = ''; status.textContent = w('export_working', L);
    try {
      const ch = { language: pick('language'), names: pick('names'), pageLang: L };
      const ans = await post('/' + x.s.version + '/export/basic' + q(), definition(D, pick('scope'), ch.language, ch.names));
      const wb = await buildWorkbook(ans, ch, P, local);
      const bytes = await writeFile(wb.model);
      const url = URL.createObjectURL(new Blob([bytes], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' }));
      const a = el('a', { href: url, download: wb.fileName });
      document.body.append(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 60000);
      status.textContent = w('export_done', L) + ': ' + wb.fileName + ' · ' +
        w('export_counts', L).replace('{entities}', fmt(ans.entities.length)).replace('{rows}', fmt(ans.total)) +
        (wb.fired.length ? ' · ' + w('about_rules_fired', L) + ': ' + fmt(wb.fired.length) : '');
      status.dataset.file = wb.fileName;
      window.ALNASEH_LAST_EXPORT = { file: wb.fileName, hash: wb.hash, fired: wb.fired, total: ans.total };
    } catch (e) { status.textContent = e.message; status.className = 'bad'; }
    go.disabled = false;
  });
  await refresh();
}
