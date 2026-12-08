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
// v17.11: Basic 2, choose rows and columns (v17_10_to_17_13_package.docx section 4; decisions_17_11.md): where the
// version's grammar declares `entities`, the panel offers entities, columns, their order, conditions and following an
// owner, and keeps the whole definition in the address (export_rules.definition_in_address); elsewhere it is 17.10's.
// v17.13: Basic 3 (package section 6; decisions_17_13.md): where the sheet declares them, a file of every company the
// person may enter (export_rules companies; the definition key companies), and the log: About gives the export's id in
// the log and the log's one limit (export_rules logged, log_rows). An older sheet is served as 17.12.
import { buildParts, zipParts, canDeflate, colName } from './xlsx.js';

// The rows THIS module implements (read_by 'export_page'); prove_v17_10.py compares them with the sheet both ways,
// and every word this module reads is listed here (the registry, two-way for words since 17.10: AU-6).
export const IMPLEMENTS = {
  export_rules: ['level', 'scopes', 'shared_entities', 'writes_file', 'formulas', 'compression', 'file_name',
                 'entities_not_read', 'definition_in_address',
                 'logged', 'log_rows', 'companies'],                         // v17.13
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
  definition_grammar: ['level', 'scope', 'headings.language', 'headings.names',
                       // v17.11 (4.7)
                       'entities', 'entities[].entity', 'entities[].columns', 'entities[].where', 'entities[].where[].column',
                       'entities[].where[].condition', 'entities[].where[].values', 'entities[].follow_owner',
                       'companies'],                                                   // v17.13 (6.3)
  // v17.11 (4.1): the conditions the panel offers, by the kinds the tier says a column is filtered as
  filter_conditions: ['small_text:equals', 'small_text:contains', 'small_text:starts_with', 'small_text:empty',
                      'small_text:not_empty', 'large_text:contains', 'large_text:empty', 'large_text:not_empty',
                      'small_number:equals', 'small_number:between', 'small_number:at_least', 'small_number:at_most',
                      'small_number:empty', 'small_number:not_empty', 'money_amount:equals', 'money_amount:between',
                      'money_amount:at_least', 'money_amount:at_most', 'money_amount:empty', 'money_amount:not_empty',
                      'exchange_rate:equals', 'exchange_rate:between', 'exchange_rate:at_least', 'exchange_rate:at_most',
                      'exchange_rate:empty', 'exchange_rate:not_empty', 'bookean:is_yes', 'bookean:is_no',
                      'bookean:empty', 'bookean:not_empty', 'date_only:on', 'date_only:between', 'date_only:before',
                      'date_only:after', 'date_only:empty', 'date_only:not_empty', 'date_and_time:between',
                      'date_and_time:empty', 'date_and_time:not_empty', 'reference:is_one_of', 'state:is_one_of'],
  filter_rules: ['across_fields', 'within_field', 'owned_rows', 'withheld_column', 'text_match', 'arabic_match',
                 'values', 'one_of_cast', 'state_values', 'reference_values', 'instant_zone'],
  column_choice: ['offered', 'keys', 'order'],
  ui_words: ['export_title', 'export_scope', 'scope_person', 'scope_everything', 'export_heading_language', 'export_names',
             'export_counts', 'export_limit_note', 'export_over_limit', 'export_go', 'export_working', 'export_done',
             'about_sheet', 'dictionary_sheet', 'shared_mark', 'about_item', 'about_value', 'about_person', 'about_where',
             'stack_hosted', 'about_snapshot', 'about_definition', 'about_rows', 'about_withheld', 'about_rules_fired',
             'about_none', 'about_hash', 'about_blank', 'about_times', 'dict_entity', 'dict_column', 'dict_name_ar',
             'dict_name_en', 'dict_kind', 'dict_pg_type', 'dict_written_as',
             // v17.10 (AU-6): read here since 17.9, declared for the page; and the entities left out (AU-7)
             'company', 'loading', 'on_this_device', 'product', 'version', 'about_left_out',
             // v17.11: Basic 2's panel, and About's kept keys
             'export_entities', 'export_all_entities', 'export_choose', 'export_columns', 'export_order', 'order_declared',
             'order_mine', 'order_form', 'export_conditions', 'add_condition', 'remove_condition', 'filter_values',
             'value_from', 'value_to', 'keys_kept', 'follow_owner', 'arabic_match_note', 'about_keys_kept',
             'move_earlier', 'move_later',
             // v17.13: every company; the log
             'export_companies', 'companies_one', 'companies_all', 'about_companies', 'about_logged', 'about_log_limit'],
};
// a word read only under a rule the version declares (AU-6: a word needed by no declared rule is not needed)
const BASIC2 = ['definition_grammar', 'entities'];
const WORD_NEEDS = { about_left_out: ['export_rules', 'entities_not_read'],
  ...Object.fromEntries(['export_entities', 'export_all_entities', 'export_choose', 'export_columns', 'export_order',
    'order_declared', 'order_mine', 'order_form', 'export_conditions', 'add_condition', 'remove_condition', 'filter_values',
    'value_from', 'value_to', 'keys_kept', 'follow_owner', 'arabic_match_note', 'about_keys_kept', 'move_earlier',
    'move_later'].map(k => [k, BASIC2])),
  // v17.13: each read only where the sheet declares its rule
  ...Object.fromEntries(['export_companies', 'companies_one', 'companies_all', 'about_companies'].map(k => [k, ['export_rules', 'companies']])),
  about_logged: ['export_rules', 'logged'], about_log_limit: ['export_rules', 'log_rows'] };
// v17.11: a value set or read by its declared grammar key ('entities[].columns' is the key columns of an element)
const last = key => key.split(/\[\]\.|\./).pop();
const put = (o, key, v) => { o[last(key)] = v; return o; };
const field = (o, key) => (o && typeof o === 'object' ? o[last(key)] : undefined);
// v17.11: how conditions run and columns are chosen (filter_rules, column_choice); the page has one behaviour each:
//   state_values stored_value          a state is sent by its stored value, shown by its name
//   reference_values first_page_of_target  is one of on a reference offers optionsFor's values (typed otherwise)
//   arabic_match ...                    stated on the panel (arabic_match_note)
//   instant_zone utc                    a date and time is given in UTC
//   offered readable, keys ...          the tier's offer says what is readable; keys are kept and not offered
//   order declared, mine, form          three orders; form where the entity has a declared form
const FILTER_ONE = {
  across_fields: 'all', within_field: 'any', owned_rows: 'follow_owner', withheld_column: 'refused',
  text_match: 'literal', arabic_match: 'diacritics_tatweel_alef_yaa', values: 'bound_parameters',
  one_of_cast: 'column_type', state_values: 'stored_value', reference_values: 'first_page_of_target', instant_zone: 'utc',
};
const CHOICE_ONE = { offered: 'readable', keys: 'readable_kept_and_reported', order: 'declared, mine, form' };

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
    // v17.11: Basic 2, where the grammar declares entities (the compatibility rule)
    basic2: !!row(...BASIC2), conds: {}, inAddress: opt('export_rules', 'definition_in_address', 'yes'),
    // v17.13: where declared, one behaviour each
    companies: opt('export_rules', 'companies', 'one, all'),
    logged: opt('export_rules', 'logged', 'every_export'), logRows: opt('export_rules', 'log_rows', 'one_per_export'),
  };
  if (D.basic2) {
    for (const [k, v] of Object.entries(FILTER_ONE)) one('filter_rules', k, v);
    for (const [k, v] of Object.entries(CHOICE_ONE)) one('column_choice', k, v);
    for (const r of B('filter_conditions')) {
      if (!IMPLEMENTS.filter_conditions.includes(r.key)) throw new Error('filter_conditions.' + r.key + ' is not implemented by this page');
      (D.conds[r.kind] ||= []).push({ condition: String(r.condition), values: String(r.values),
                                      name: { ar: r.display_name_ar, en: r.display_name_en } });
    }
  }
  // AU-6: every word this module will read is declared by the version, before anything is drawn or written
  const words = new Set(B('ui_words').map(r => r.key));
  const need = IMPLEMENTS.ui_words.filter(k => !WORD_NEEDS[k] || row(...WORD_NEEDS[k]));
  const missing = need.filter(k => !words.has(k));
  if (missing.length) throw new Error('ui_words ' + missing.join(', ') + ' not declared by this version');
  return D;
}

// the definition, built by the declared grammar's own keys (definition_grammar). v17.11: entities (a list built by
// the panel, its elements by the grammar's [] keys) only where the grammar declares it, and only when a choice is made
// v17.13: companies only where the grammar declares it, and only for every company (absent: one, 17.9's)
export function definition(D, scope, language, names, entities = null, companies = null) {
  const def = {};
  const set = (path, v) => { const ks = path.split('.'); let o = def; ks.slice(0, -1).forEach(k => { o = (o[k] ||= {}); }); o[ks[ks.length - 1]] = v; };
  const given = { 'level': D.level, 'scope': scope, 'headings.language': language, 'headings.names': names, 'entities': entities,
                  'companies': companies === 'all' ? 'all' : null };
  for (const g of D.grammar) if (given[g.key] !== undefined && given[g.key] !== null) set(g.key, given[g.key]);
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
// the data's hash (About's): sha256 of the answer's entities, canonical (entity, columns, rows in order). v17.13: the tier
// imports it to write the export log's data_sha256 (6.1), so the two are one function, never two copies
export async function dataHash(entities) {
  const canon = JSON.stringify(entities.map(e => [e.entity, e.columns.map(c => c.name), e.rows.map(r => e.columns.map(c => r[c.name] ?? null))]));
  return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(canon))))
    .map(b => b.toString(16).padStart(2, '0')).join('');
}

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
  // the data's hash: sha256 of the answer's data, canonical (entity, columns, rows in order). v17.13: one function,
  // which the tier calls too, so the log's data_sha256 is About's hash (G5)
  const hash = await dataHash(ans.entities);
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
  // v17.11 (column_choice.keys): where the person chose columns, the key columns kept, entity by entity
  const kk = ans.entities.filter(e => e.keys_kept);
  if (D.basic2 && kk.length) ab('about_keys_kept', kk.map(e => e.entity + ': ' + e.keys_kept.join(', ')).join(' | '));
  // v17.13 (6.3): an export of every company names them, and gives the rows per company of each entity read per company
  if (D.companies && ans.companies) {
    ab('export_companies', ans.companies.join(' | '));
    const pc = ans.entities.filter(e => e.per_company);
    ab('about_companies', pc.length ? pc.map(e => e.entity + ': ' + e.per_company.map(c => c.company + ' ' + c.rows).join(', ')).join(' | ')
                                    : w('about_none', L1));
  }
  // v17.13 (6.1, 6.2): the export's row in the log, and the log's one limit (log_rows = one_per_export)
  if (D.logged && ans.logged) ab('about_logged', ans.logged.export_id + (D.logRows ? ' · ' + w('about_log_limit', L1) : ''));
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
// x: { s, P, L, tech, api, el, grid, local, company } and, from 17.11's page, { optionsFor, formOrder, setState }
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
  // v17.11 (export_rules.definition_in_address): the definition the address keeps under `e`, read back on opening
  let kept = null;
  if (D.basic2 && D.inAddress && x.s.e) {
    try { const k = JSON.parse(x.s.e); kept = k && typeof k === 'object' && !Array.isArray(k) ? k : null; } catch { kept = null; }
  }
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
  const has = v => scopes.includes(v) ? v : null;
  const scopeSel = radios('scope', scopes.map(sc => ({ value: sc, label: w(sc === 'person' ? 'scope_person' : 'scope_everything', L) })),
                          (kept && has(kept.scope)) || (!x.s.as && local ? 'everything' : 'person'));
  const kh = kept && kept.headings && typeof kept.headings === 'object' ? kept.headings : {};
  const langSel = radios('language', D.languages.map(h => ({ value: h.value, label: h['display_name_' + L] })),
                         D.languages.some(h => h.value === kh.language) ? kh.language : L);
  const nameSel = radios('names', D.names.map(h => ({ value: h.value, label: h['display_name_' + L] })),
                         D.names.some(h => h.value === kh.names) ? kh.names : (x.tech ? 'both' : 'display'));
  const pick = n => (box.querySelector('input[name="' + n + '"]:checked') || {}).value;
  const chooser = el('div', { id: 'export_choice' });          // v17.11: Basic 2's choice (none on an older sheet)
  // v17.13 (6.3): which companies the file holds, where the sheet declares the choice (kept in the address with the rest)
  const coSel = D.companies ? radios('companies', [{ value: 'one', label: w('companies_one', L) }, { value: 'all', label: w('companies_all', L) }],
                                     kept && kept.companies === 'all' ? 'all' : 'one') : null;
  box.append(el('h2', { text: w('export_title', L) }),
             el('p', {}, el('b', { text: w('company', L) + ': ' }), x.company || '—'),
             el('fieldset', {}, el('legend', { text: w('export_scope', L) }), scopeSel),
             ...(coSel ? [el('fieldset', { id: 'export_companies' }, el('legend', { text: w('export_companies', L) }), coSel)] : []),
             el('fieldset', {}, el('legend', { text: w('export_heading_language', L) }), langSel),
             el('fieldset', {}, el('legend', { text: w('export_names', L) }), nameSel),
             ...(D.basic2 ? [el('fieldset', { id: 'export_entities' }, el('legend', { text: w('export_entities', L) }), chooser),
                             el('p', { class: 'muted', id: 'export_arabic_note', text: w('arabic_match_note', L) })] : []),
             limitNote, counts, el('div', { class: 'buttons' }, go), status);
  grid.replaceChildren(box);

  // ---------------- v17.11: the choice, entity by entity (Basic 2 only)
  // C.ents[entity] = { on, columns: null (all readable) | Set, order declared|mine|form, mine [names], where [], follow }
  const C = { all: true, ents: {} };
  let offered = [];
  const byEnt = n => offered.find(o => o.entity === n);
  const readableCols = o => o.columns.filter(c => c.readable);
  const label = c => (c.label && c.label[L]) || c.name;
  const condsOf = col => (col.kinds || []).flatMap(k => (D.conds[k] || []).map(cd => ({ ...cd, kind: k })));
  const entOf = n => (C.ents[n] ||= { on: true, columns: null, order: 'declared', mine: null, where: [], follow: false });
  // the chosen columns (keys aside: the tier keeps them first) in the chosen order (column_choice.order)
  const orderOf = (o, ec) => {
    const chosen = readableCols(o).filter(c => !c.key && (!ec.columns || ec.columns.has(c.name))).map(c => c.name);
    const by = list => [...list.filter(n => chosen.includes(n)), ...chosen.filter(n => !list.includes(n))];
    if (ec.order === 'mine' && ec.mine) return by(ec.mine);
    if (ec.order === 'form') { const f = x.formOrder ? x.formOrder(o.entity) : null; if (f) return by(f); }
    return chosen;
  };
  const entitiesDef = () => {
    if (!D.basic2 || C.all) return null;                       // every entity, every readable column: no entities key
    const out = [];
    for (const o of offered) {
      const ec = C.ents[o.entity];
      if (!ec || !ec.on) continue;
      const it = put({}, 'entities[].entity', o.entity);
      if (ec.columns || ec.order !== 'declared')
        put(it, 'entities[].columns', [...readableCols(o).filter(c => c.key).map(c => c.name), ...orderOf(o, ec)]);
      const wh = ec.where.filter(c => c.column && c.condition).map(c => {
        const cd = condsOf(readableCols(o).find(k => k.name === c.column) || {}).find(k => k.condition === c.condition);
        const one = put(put({}, 'entities[].where[].column', c.column), 'entities[].where[].condition', c.condition);
        return cd && cd.values === '0' ? one : put(one, 'entities[].where[].values', c.values.slice());
      });
      if (wh.length) put(it, 'entities[].where', wh);
      if (ec.follow && o.owner && C.ents[o.owner] && C.ents[o.owner].on) put(it, 'entities[].follow_owner', true);
      out.push(it);
    }
    return out;                                                // [] is the tier's to refuse (an export of nothing)
  };
  const defNow = () => definition(D, pick('scope'), pick('language'), pick('names'), entitiesDef(), pick('companies'));
  const keep = () => { if (D.basic2 && D.inAddress && x.setState) x.setState(JSON.stringify(defNow())); };
  // the definition kept in the address, put back into the choice (a reload or a link reproduces the export)
  const restore = k => {
    if (!Array.isArray(k.entities)) return;
    C.all = false;
    for (const o of offered) {
      const it = k.entities.find(e => field(e, 'entities[].entity') === o.entity);
      const ec = entOf(o.entity);
      ec.on = !!it;
      if (!it) continue;
      const cols = field(it, 'entities[].columns'), wh = field(it, 'entities[].where');
      if (Array.isArray(cols)) {
        const keys = readableCols(o).filter(c => c.key).map(c => c.name);
        ec.mine = cols.filter(n => !keys.includes(n));
        ec.columns = new Set(ec.mine);
        ec.order = 'mine';
      }
      ec.where = (Array.isArray(wh) ? wh : []).map(c => ({ column: field(c, 'entities[].where[].column'),
        condition: field(c, 'entities[].where[].condition'),
        values: Array.isArray(field(c, 'entities[].where[].values')) ? field(c, 'entities[].where[].values').map(String) : [] }));
      ec.follow = field(it, 'entities[].follow_owner') === true;
      ec.open = true;
    }
  };
  const drawCond = (o, ec, cw, i) => {
    const cols = readableCols(o);
    const col = cols.find(c => c.name === cw.column);
    const conds = col ? condsOf(col) : [];
    const cd = conds.find(c => c.condition === cw.condition);
    const colSel = el('select', { 'data-cond-column': i, onchange: e => { cw.column = e.target.value; cw.condition = ''; cw.values = []; changed(true); } },
      el('option', { value: '', text: '—' }), ...cols.map(c => el('option', { value: c.name, text: label(c), selected: c.name === cw.column ? true : null })));
    const cdSel = el('select', { 'data-cond-condition': i, onchange: e => { cw.condition = e.target.value; cw.values = []; changed(true); } },
      el('option', { value: '', text: '—' }), ...conds.map(c => el('option', { value: c.condition, text: c.name[L], selected: c.condition === cw.condition ? true : null })));
    const vals = el('span', { class: 'values' });
    if (cd && cd.values !== '0') {
      const kind = col.model_type;
      const type = kind === 'date_only' ? 'date' : kind === 'date_and_time' ? 'datetime-local' : 'text';   // instant_zone utc
      const input = (j, word) => el('label', {}, word ? w(word, L) + ' ' : '', el('input', { type, 'data-cond-value': i + ':' + j,
        value: cw.values[j] ?? '', inputmode: /number|amount|rate/.test(kind) ? 'decimal' : null,
        oninput: e => { cw.values[j] = e.target.value; changed(false); } }));
      const multi = opts => el('select', { multiple: true, 'data-cond-value': i + ':*',
        onchange: e => { cw.values = [...e.target.selectedOptions].map(op => op.value); changed(false); } },
        ...opts.map(op => el('option', { value: op.value, text: op.label, selected: cw.values.includes(String(op.value)) ? true : null })));
      if (cd.values === '1') vals.append(input(0));
      else if (cd.values === '2') vals.append(input(0, 'value_from'), ' ', input(1, 'value_to'));
      // filter_rules.state_values stored_value: a state by its name, sent by its stored value
      else if (cd.kind === 'state') vals.append(multi((col.states || []).map(st => ({ value: st.value, label: st.name[L] || st.value }))));
      else {
        // filter_rules.reference_values first_page_of_target: the forms' values (optionsFor); typed, one per line, otherwise
        const ta = el('textarea', { rows: 3, 'data-cond-value': i + ':*', placeholder: w('filter_values', L),
                                    oninput: e => { cw.values = e.target.value.split('\n').map(v => v.trim()).filter(Boolean); changed(false); } },
                      cw.values.join('\n'));
        vals.append(ta);
        if (x.optionsFor && col.references)
          x.optionsFor(col.references, col.name).then(opts => { if (opts && ta.isConnected) ta.replaceWith(multi(opts.map(op => ({
            value: String(op.value), label: String(op.value) + (op.label && op.label !== String(op.value) ? ' · ' + op.label : '') })))); });
      }
    }
    return el('div', { class: 'condition', 'data-condition': i }, colSel, ' ', cdSel, ' ', vals, ' ',
              el('button', { type: 'button', text: w('remove_condition', L), onclick: () => { ec.where.splice(i, 1); changed(true); } }));
  };
  const drawEnt = o => {
    const ec = entOf(o.entity);
    const wrap = el('div', { class: 'export_ent', 'data-ent': o.entity },
      el('label', {}, el('input', { type: 'checkbox', 'data-entity': o.entity, checked: ec.on ? true : null,
                                    onchange: e => { ec.on = e.target.checked; changed(true); } }), ' ' + (o.name[L] || o.entity)));
    if (!ec.on) return wrap;
    const det = el('details', { open: ec.open ? true : null, ontoggle: e => { ec.open = e.target.open; } },
                   el('summary', { text: w('export_choose', L) }));
    // column_choice.offered readable; keys readable_kept_and_reported (kept, said so, never offered to untick)
    const keys = readableCols(o).filter(c => c.key);
    const colsBox = el('fieldset', {}, el('legend', { text: w('export_columns', L) }),
      keys.length ? el('p', { class: 'muted', text: w('keys_kept', L) + ': ' + keys.map(label).join(', ') }) : null,
      ...readableCols(o).filter(c => !c.key).map(c => el('label', {}, el('input', { type: 'checkbox', 'data-column': c.name,
        checked: !ec.columns || ec.columns.has(c.name) ? true : null,
        onchange: e => { ec.columns ||= new Set(readableCols(o).filter(k => !k.key).map(k => k.name));
                         if (e.target.checked) ec.columns.add(c.name); else ec.columns.delete(c.name); changed(true); } }), ' ' + label(c))));
    // column_choice.order declared, mine, form (form only where the entity has a declared form)
    const orders = [['declared', 'order_declared'], ['mine', 'order_mine'], ...(x.formOrder && x.formOrder(o.entity) ? [['form', 'order_form']] : [])];
    const ordBox = el('fieldset', {}, el('legend', { text: w('export_order', L) }), el('div', { class: 'choices' },
      ...orders.map(([v, word]) => el('label', {}, el('input', { type: 'radio', name: 'order_' + o.entity, value: v,
        checked: ec.order === v ? true : null,
        onchange: () => { if (v === 'mine' && !ec.mine) ec.mine = orderOf(o, { ...ec, order: 'declared' }); ec.order = v; changed(true); } }), ' ' + w(word, L)))));
    if (ec.order === 'mine') {
      const names = orderOf(o, ec);
      const swap = (a, b) => { const m = orderOf(o, ec); [m[a], m[b]] = [m[b], m[a]]; ec.mine = m; changed(true); };
      ordBox.append(el('ol', { class: 'export_mine' }, ...names.map((n, i) => el('li', { 'data-column': n },
        label(o.columns.find(k => k.name === n)) + ' ',
        el('button', { type: 'button', text: w('move_earlier', L), disabled: i === 0 ? true : null, onclick: () => swap(i - 1, i) }), ' ',
        el('button', { type: 'button', text: w('move_later', L), disabled: i === names.length - 1 ? true : null, onclick: () => swap(i, i + 1) })))));
    }
    const condBox = el('fieldset', {}, el('legend', { text: w('export_conditions', L) }),
      ...ec.where.map((cw, i) => drawCond(o, ec, cw, i)),
      el('button', { type: 'button', class: 'add_condition', 'data-add': o.entity, text: w('add_condition', L),
                     onclick: () => { ec.where.push({ column: '', condition: '', values: [] }); changed(true); } }));
    // filter_rules.owned_rows follow_owner: offered when the owner is chosen too
    const ow = o.owner && C.ents[o.owner] && C.ents[o.owner].on ? byEnt(o.owner) : null;
    det.append(colsBox, ordBox, condBox, ow ? el('label', {}, el('input', { type: 'checkbox', 'data-follow': o.entity,
      checked: ec.follow ? true : null, onchange: e => { ec.follow = e.target.checked; changed(true); } }),
      ' ' + w('follow_owner', L) + ' (' + (ow.name[L] || ow.entity) + ')') : null);
    wrap.append(det);
    return wrap;
  };
  const drawChoice = () => {
    chooser.replaceChildren(
      el('label', {}, el('input', { type: 'checkbox', id: 'export_all', checked: C.all ? true : null,
        onchange: e => { C.all = e.target.checked; if (!C.all) offered.forEach(o => entOf(o.entity)); changed(true); } }),
         ' ' + w('export_all_entities', L)),
      el('div', { class: 'export_ents' }, ...(C.all ? [] : offered.map(drawEnt))));
  };
  const loadOffer = async () => {
    const pv = await post('/' + x.s.version + '/export/basic' + q({ preview: 'offer' }), { scope: pick('scope') });
    offered = pv.offered || [];
    for (const n of Object.keys(C.ents)) if (!byEnt(n)) delete C.ents[n];   // a choice outside the scope goes
  };

  let timer = null;
  const refresh = async () => {
    counts.textContent = w('loading', L);
    go.disabled = true;
    try {
      // v17.11: Basic 2's preview takes the whole definition (its counts are the filtered ones); 17.10's the scope
      const pv = await post('/' + x.s.version + '/export/basic' + q({ preview: '1' }), D.basic2 ? defNow() : { scope: pick('scope') });
      // v17.13: defNow carries companies, so an export of every company is counted whole (the limit is on the total)
      counts.textContent = w('export_counts', L).replace('{entities}', fmt(pv.entities)).replace('{rows}', fmt(pv.rows));
      if (pv.over) {
        status.textContent = w('export_over_limit', L).replace('{count}', fmt(pv.rows)).replace('{limit}', fmt(pv.limit));
        status.className = 'bad';
      } else { status.textContent = ''; status.className = ''; go.disabled = false; }
    } catch (e) { counts.textContent = ''; status.textContent = e.message; status.className = 'bad'; }
  };
  // the panel waits until the person stops changing the choice before asking (4.9)
  const changed = redraw => { if (redraw) drawChoice(); keep(); clearTimeout(timer); timer = setTimeout(refresh, 400); };
  box.querySelectorAll('input[name="companies"]').forEach(i => i.addEventListener('change', () => changed(false)));   // v17.13
  box.querySelectorAll('input[name="scope"]').forEach(i => i.addEventListener('change', async () => {
    if (!D.basic2) return refresh();
    try { await loadOffer(); } catch (e) { status.textContent = e.message; status.className = 'bad'; }
    changed(true);
  }));
  if (D.basic2) box.querySelectorAll('input[name="language"], input[name="names"]').forEach(i => i.addEventListener('change', keep));
  go.addEventListener('click', async () => {
    go.disabled = true;
    status.className = ''; status.textContent = w('export_working', L);
    try {
      const ch = { language: pick('language'), names: pick('names'), pageLang: L };
      const def = D.basic2 ? defNow() : definition(D, pick('scope'), ch.language, ch.names);
      const ans = await post('/' + x.s.version + '/export/basic' + q(), def);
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
      window.ALNASEH_LAST_EXPORT = { file: wb.fileName, hash: wb.hash, fired: wb.fired, total: ans.total, definition: def };
    } catch (e) { status.textContent = e.message; status.className = 'bad'; }
    go.disabled = false;
  });
  if (D.basic2) {
    try { await loadOffer(); } catch (e) { status.textContent = e.message; status.className = 'bad'; }
    if (kept) restore(kept);
    drawChoice();
    keep();
  }
  await refresh();
}
