// v17.9: Excel Export Basic, the tier's half (v17_excel_export_package.docx sections 7-8; decisions_17_9.md).
// One request reads the whole export in ONE transaction (REPEATABLE READ READ ONLY: one moment of the database),
// as the person through their views (scope person), or every column of the model's own tables (scope everything,
// only where the engine is PGlite: the in-browser edition). The tier answers rows; the page writes the .xlsx.
// The edition's rows are the sheet export_basic (meta.presentation); src/server.js dispatches
// /api/1/<version>/export/basic here and hands over its own helpers, so this module changes no shared code.
// v17.11: Basic 2, choose rows and columns (v17_10_to_17_13_package.docx section 4; decisions_17_11.md): the
// grammar is recursive (entities[], columns, where[], follow_owner), conditions run in SQL under the person's role
// with every value bound, and compileSource is the one place the SQL is written. ONE module serves every Basic sheet
// as shipped (the compatibility rule, 4.8): a sheet whose grammar declares no `entities` is served exactly as 17.10.
// v17.13: Basic 3 (package section 6; decisions_17_13.md): every export served is LOGGED (one row of exports, written
// after the read and before the answer by the recorder the sheet declares, through t.record, in a transaction of its
// own; a log that cannot be written refuses the export), and a file may hold EVERY company the person may enter (one
// snapshot). Both only where the sheet declares them (export_rules logged, companies): an older sheet is served as 17.12.
import { dataHash } from '../public/export/basic.js';

// The rows THIS module implements (read_by 'export_tier'); the proof compares them with the sheet both ways,
// and every key registered here must be read in this file's code.
export const IMPLEMENTS = {
  export_rules: ['edition', 'level', 'scopes', 'scope_everything_on', 'person_scope_needs', 'snapshot',
                 'company_rows_everything', 'entity_order', 'column_order', 'shared_entities',
                 'entities_not_read',           // v17.10 (AU-7): a sheet that declares it gets the entities left out
                 'logged', 'log_written_by', 'log_rows', 'companies'],   // v17.13: the log; every company
  export_limits: ['export_max_rows', 'exports_per_minute'],
  definition_grammar: ['level', 'scope', 'headings.language', 'headings.names',
                       // v17.11 (4.7)
                       'entities', 'entities[].entity', 'entities[].columns', 'entities[].where', 'entities[].where[].column',
                       'entities[].where[].condition', 'entities[].where[].values', 'entities[].follow_owner',
                       'companies'],                                                   // v17.13 (6.3)
  export_refusals: ['EXPORT_NEEDS_A_PERSON', 'EVERYTHING_ONLY_ON_THE_DEVICE', 'DEFINITION_LEVEL_TOO_HIGH',
                    'DEFINITION_KEY_UNKNOWN', 'DEFINITION_VALUE_NOT_ALLOWED', 'EXPORT_TOO_LARGE', 'EXPORTS_TOO_FREQUENT',
                    // v17.11: Basic 2's, declared by a sheet whose grammar declares entities
                    'FILTER_ON_WITHHELD_COLUMN', 'CONDITION_NOT_FOR_KIND', 'VALUE_NOT_OF_KIND', 'COLUMN_NOT_READABLE',
                    'ENTITY_NOT_IN_SCOPE',
                    'EXPORT_NOT_LOGGED'],       // v17.13: declared by a sheet that declares export_rules logged
  // v17.11 (4.1): every condition this module runs, by kind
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
  column_choice: ['offered', 'keys'],
  tree_branches: ['excel_basic'],
};

// the values this module has exactly one behaviour for: a sheet asking for another is refused (501), never ignored
const ONE_BEHAVIOUR = {
  edition: 'basic', scopes: 'person, everything', scope_everything_on: 'pglite', person_scope_needs: 'a_person',
  snapshot: 'repeatable_read_read_only', company_rows_everything: 'company_code', entity_order: 'display_order',
  shared_entities: 'included_marked',
};
// v17.11: how conditions run (filter_rules), and which columns are offered and kept (column_choice): one behaviour each
//   across_fields all              compileSource: every condition joined by AND
//   within_field any               compileSource: is one of = ANY(...)
//   owned_rows follow_owner        compileSource: (owner key) IN (SELECT owner key FROM the owner's relation WHERE ...)
//   withheld_column refused        planOf: FILTER_ON_WITHHELD_COLUMN before any row is read
//   text_match literal             compileSource: strpos on the normalised texts, never LIKE
//   arabic_match ...alef_yaa       NORM: translate(lower(x), ARABIC_FROM, ARABIC_TO)
//   values bound_parameters        compileSource: every value is a $n
//   one_of_cast column_type        compileSource: = ANY($n::<the column's own type>[])
//   state_values stored_value      checkValue: a state's value is a declared state_value
//   reference_values first_page..  (the page's: it offers the target's first page; the tier checks the value's kind)
//   instant_zone utc               compileSource: ($n::timestamp AT TIME ZONE 'UTC')
const FILTER_ONE = {
  across_fields: 'all', within_field: 'any', owned_rows: 'follow_owner', withheld_column: 'refused',
  text_match: 'literal', arabic_match: 'diacritics_tatweel_alef_yaa', values: 'bound_parameters',
  one_of_cast: 'column_type', state_values: 'stored_value', reference_values: 'first_page_of_target', instant_zone: 'utc',
};
const CHOICE_ONE = { offered: 'readable', keys: 'readable_kept_and_reported' };
// v17.13 (6.2): the log has one behaviour each, where a sheet declares it
//   logged every_export            handle: after the read, before the answer; refused (EXPORT_NOT_LOGGED) if not written
//   log_written_by system_recorder handle: t.record(<the sheet's one recorder for export:basic>), never a door
//   log_rows one_per_export        handle: one call of the recorder, in the company the export was asked in
const LOG_ONE = { logged: 'every_export', log_written_by: 'system_recorder', log_rows: 'one_per_export' };
// each condition: how many values it takes (filter_conditions.values) and its SQL, given the column x and a binder $
const CONDITIONS = {
  equals: { values: '1' }, contains: { values: '1' }, starts_with: { values: '1' }, empty: { values: '0' },
  not_empty: { values: '0' }, is_one_of: { values: 'many' }, between: { values: '2' }, at_least: { values: '1' },
  at_most: { values: '1' }, on: { values: '1' }, before: { values: '1' }, after: { values: '1' },
  is_yes: { values: '0' }, is_no: { values: '0' },
};
// arabic_match (Q-3): diacritics U+064B-U+0652 and U+0670, and tatweel U+0640, removed; أ إ آ read as ا; ى as ي
// (translate deletes the characters of FROM past the length of TO). ة is NOT read as ه
const ARABIC_FROM = 'أإآىـًٌٍَُِّْٰ';
const ARABIC_TO = 'اااي';
const NORM = x => `translate(lower(${x}), '${ARABIC_FROM}', '${ARABIC_TO}')`;
const TEXT = /^(text|character varying|character|varchar|char|name)\b/;
const GRAMMAR_TYPES = ['integer', 'enum', 'list_of_objects', 'name', 'list_of_names', 'list_of_values', 'boolean'];

// the tree leaf this edition answers (tree_branches excel_basic, source export:basic): src/server.js shows it only
// when this module says it is its own
export function leafOf(cfg) {
  const r = cfg.block('tree_branches').find(b => b.row_key === 'excel_basic');
  return r && String(r.attrs.source) === 'export:' + ONE_BEHAVIOUR.edition ? r : null;
}

// the edition's declarations, read from the configuration and checked against what this module implements
export function declarations(cfg, httpError) {
  const rules = Object.fromEntries(cfg.block('export_rules').map(r => [r.row_key, r.attrs.value]));
  if (!Object.keys(rules).length) throw httpError(404, 'this version declares no Excel export (export_basic)');
  for (const [k, v] of Object.entries(ONE_BEHAVIOUR))
    if (String(rules[k]) !== v) throw httpError(501, 'export_rules.' + k + ' ' + rules[k] + ' is not implemented');
  const level = Number(rules.level);
  if (!(level >= 1)) throw httpError(501, 'export_rules.level ' + rules.level + ' is not implemented');
  const limits = Object.fromEntries(cfg.block('export_limits').map(r => [r.row_key, r.attrs.value]));
  for (const k of IMPLEMENTS.export_limits)
    if (!/^[1-9][0-9]*$/.test(String(limits[k]))) throw httpError(501, 'export_limits.' + k + ' is not a positive whole number');
  const grammar = cfg.block('definition_grammar').map(r => ({ key: r.row_key, ...r.attrs }));
  for (const g of grammar) {
    if (!IMPLEMENTS.definition_grammar.includes(g.key)) throw httpError(501, 'definition_grammar.' + g.key + ' is not implemented');
    if (!GRAMMAR_TYPES.includes(String(g.type))) throw httpError(501, 'definition_grammar.' + g.key + ' type ' + g.type + ' is not implemented');
  }
  // v17.11 (4.8): Basic 2 is what a sheet declares: its grammar names entities. Its column order goes with it
  const basic2 = grammar.some(g => g.key === 'entities');
  const order = basic2 ? 'declared_or_chosen' : 'display_order';
  if (String(rules.column_order) !== order) throw httpError(501, 'export_rules.column_order ' + rules.column_order + ' is not implemented');
  const refusals = Object.fromEntries(cfg.block('export_refusals').map(r => [r.row_key, r.attrs]));
  const needed = basic2 ? IMPLEMENTS.export_refusals.slice(0, 12) : IMPLEMENTS.export_refusals.slice(0, 7);
  for (const k of needed) if (!refusals[k]) throw httpError(501, 'export_refusals.' + k + ' is not declared');
  // v17.10 (AU-7): declared by a later sheet only (the compatibility rule); one behaviour when it is
  if (rules.entities_not_read !== undefined && String(rules.entities_not_read) !== 'listed')
    throw httpError(501, 'export_rules.entities_not_read ' + rules.entities_not_read + ' is not implemented');
  // v17.13 (D-17.13-2): the log, only where the sheet declares it (the compatibility rule): v17_9 to v17_12 have no
  // exports table, and their exports are not logged. Where declared: one behaviour each, the refusal, ONE recorder
  let recorder = null;
  if (rules.logged !== undefined) {
    for (const [k, v] of Object.entries(LOG_ONE))
      if (String(rules[k]) !== v) throw httpError(501, 'export_rules.' + k + ' ' + rules[k] + ' is not implemented');
    if (!refusals.EXPORT_NOT_LOGGED) throw httpError(501, 'export_refusals.EXPORT_NOT_LOGGED is not declared');
    const recs = cfg.block('edition_recorders').filter(r => String(r.attrs.source) === 'export:' + ONE_BEHAVIOUR.edition);
    if (recs.length !== 1) throw httpError(501, 'edition_recorders: export:basic declares ' + recs.length + ' recorders (exactly one)');
    recorder = String(recs[0].attrs.function);
  }
  // v17.13 (6.3): a file of every company, where the sheet declares the choice
  if (rules.companies !== undefined && String(rules.companies) !== 'one, all')
    throw httpError(501, 'export_rules.companies ' + rules.companies + ' is not implemented');
  const D = { rules, level, maxRows: Number(limits.export_max_rows), perMinute: Number(limits.exports_per_minute),
              grammar, refusals, scopes: rules.scopes.split(',').map(s => s.trim()),
              leftOut: rules.entities_not_read !== undefined, basic2, conds: {}, arity: {},
              recorder, companies: rules.companies !== undefined };
  if (basic2) {
    const fr = Object.fromEntries(cfg.block('filter_rules').map(r => [r.row_key, r.attrs.value]));
    for (const [k, v] of Object.entries(FILTER_ONE))
      if (String(fr[k]) !== v) throw httpError(501, 'filter_rules.' + k + ' ' + fr[k] + ' is not implemented');
    const cc = Object.fromEntries(cfg.block('column_choice').map(r => [r.row_key, r.attrs.value]));
    for (const [k, v] of Object.entries(CHOICE_ONE))
      if (String(cc[k]) !== v) throw httpError(501, 'column_choice.' + k + ' ' + cc[k] + ' is not implemented');
    for (const r of cfg.block('filter_conditions')) {
      const cd = String(r.attrs.condition), kind = String(r.attrs.kind);
      if (!IMPLEMENTS.filter_conditions.includes(r.row_key) || r.row_key !== kind + ':' + cd || !CONDITIONS[cd] ||
          String(r.attrs.values) !== CONDITIONS[cd].values)
        throw httpError(501, 'filter_conditions.' + r.row_key + ' is not implemented');
      (D.conds[kind] ||= {})[cd] = { name: { ar: r.attrs.display_name_ar, en: r.attrs.display_name_en } };
      D.arity[cd] = CONDITIONS[cd].values;
    }
    if (!Object.keys(D.conds).length) throw httpError(501, 'filter_conditions: none declared');
  }
  return D;
}

// a declared refusal: the code, both names, both messages with their placeholders filled. v17.10 (AU-12): a number is
// written as the panel writes it (Latin digits, grouped: "50,000"), in both languages
function refusal(D, httpError, status, code, vars = {}) {
  const r = D.refusals[code];
  const shown = v => typeof v === 'number' ? v.toLocaleString('en-US') : String(v);
  const fill = s => String(s || '').replace(/\{([a-z_]+)\}/g, (m, k) => k in vars ? shown(vars[k]) : m);
  const e = httpError(status, code + ': ' + fill(r.message_en));
  e.refusal = { code, name: { ar: r.display_name_ar, en: r.display_name_en },
                message: { ar: fill(r.message_ar), en: fill(r.message_en) }, ...vars };
  return e;
}

// the definition, checked against the declared grammar BEFORE anything is read. v17.10 (AU-5): each value by its
// declared TYPE: an integer is a JSON integer, an enum a JSON string. partial: the preview's body, whose top-level
// keys need not all be present (AU-14). v17.11 (4.7): a WALK over the grammar: 'a.b' is a key of the object a,
// 'a[].b' a key of each element of the list a; every key at every depth must be declared, then every value is checked
// by its type, in the grammar's order, at every place it occurs
const isObj = v => !!v && typeof v === 'object' && !Array.isArray(v);
// an element's value by its declared grammar key ('entities[].columns' is the key columns of an element of entities)
const field = (o, key) => (isObj(o) ? o[key.split(/\[\]\.|\./).pop()] : undefined);
export function validate(def, D, httpError, partial = false) {
  const shown = v => typeof v === 'string' ? v : JSON.stringify(v);
  const bad = (key, v) => refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key, value: v === undefined ? 'nothing' : shown(v) });
  if (!isObj(def)) throw refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key: 'definition', value: Array.isArray(def) ? 'list' : typeof def });
  if (typeof def.level === 'number' && Number.isInteger(def.level) && def.level > D.level)
    throw refusal(D, httpError, 400, 'DEFINITION_LEVEL_TOO_HIGH', { level: def.level, max: D.level });
  const known = Object.fromEntries(D.grammar.map(g => [g.key, g]));
  // 1: every key, at every depth, is declared
  const keys = (o, prefix) => {
    for (const [k, v] of Object.entries(o)) {
      const path = prefix + k;
      const g = known[path];
      if (g) {
        if (g.type === 'list_of_objects' && Array.isArray(v)) for (const x of v) if (isObj(x)) keys(x, path + '[].');
        continue;
      }
      if (isObj(v) && D.grammar.some(x => x.key.startsWith(path + '.'))) { keys(v, path + '.'); continue; }
      throw refusal(D, httpError, 400, 'DEFINITION_KEY_UNKNOWN', { key: path });
    }
  };
  keys(def, '');
  // every place a key occurs: [holder, value]; a list's elements are the holders of its [] keys
  const places = key => {
    const parts = key.split('[].');
    let holders = [def];
    for (let i = 0; i < parts.length - 1; i++) {
      const next = [];
      for (const h of holders) { const v = at(h, parts[i]); if (Array.isArray(v)) next.push(...v.filter(isObj)); }
      holders = next;
    }
    return holders.map(h => [h, at(h, parts[parts.length - 1])]);
  };
  const at = (o, dotted) => dotted.split('.').reduce((x, k) => (isObj(x) ? x[k] : undefined), o);
  // 2: every value by its type
  for (const g of D.grammar) {
    const top = !g.key.includes('[]');
    for (const [h, v] of places(g.key)) {
      if (v === undefined || v === null) {
        const req = g.required === 'by_condition' ? D.arity[at(h, 'condition')] && D.arity[at(h, 'condition')] !== '0' : g.required === 'yes';
        if (req && !(partial && top)) throw bad(g.key, undefined);
        continue;
      }
      if (Number(g.level) > D.level) throw refusal(D, httpError, 400, 'DEFINITION_LEVEL_TOO_HIGH', { level: g.level, max: D.level });
      const allowed = String(g.allowed).split('|');
      let ok;
      switch (g.type) {
        case 'integer': ok = typeof v === 'number' && Number.isInteger(v) && allowed.includes(String(v)); break;
        case 'enum': ok = typeof v === 'string' && (g.allowed === 'from_filter_conditions' ? v.length > 0 : allowed.includes(v)); break;
        case 'name': ok = typeof v === 'string' && /^[a-z_][a-z0-9_]{0,62}$/.test(v); break;
        case 'boolean': ok = typeof v === 'boolean'; break;
        // entities: [] is refused (an export of nothing is a mistake); a where of no condition is allowed
        case 'list_of_objects': ok = Array.isArray(v) && v.every(isObj) && (g.key !== 'entities' || v.length > 0); break;
        case 'list_of_names': ok = Array.isArray(v) && v.length > 0 && v.every(x => typeof x === 'string' && /^[a-z_][a-z0-9_]{0,62}$/.test(x)) &&
                                   new Set(v).size === v.length; break;
        case 'list_of_values': {
          const n = D.arity[at(h, 'condition')];
          ok = Array.isArray(v) && v.every(x => ['string', 'number', 'boolean'].includes(typeof x)) &&
               (n === undefined || (n === 'many' ? v.length >= 1 : v.length === Number(n)));
          break;
        }
        default: ok = false;
      }
      if (!ok) throw bad(g.key, v);
    }
  }
  // the values, each read by its declared key
  return { level: at(def, 'level'), scope: at(def, 'scope'), language: at(def, 'headings.language'),
           names: at(def, 'headings.names'), entities: at(def, 'entities') || null,
           companies: at(def, 'companies') || 'one' };       // v17.13: absent, one (17.9's)
}

// every column of a relation, and whether the session may read it (the person's grants, past this tier)
async function columnsOf(c, rel) {
  return (await c.query(`
    SELECT a.attname AS name, format_type(a.atttypid, a.atttypmod) AS type,
           has_column_privilege(a.attrelid, a.attnum, 'SELECT') AS readable
      FROM pg_attribute a WHERE a.attrelid = $1::regclass AND a.attnum > 0 AND NOT a.attisdropped
     ORDER BY a.attnum`, [rel])).rows;
}

// the kinds a column is filtered as (4.1): its model_type; a reference also as `reference`; a text state column also
// as `state` (a boolean state column, is_closed, is a bookean)
function kindsOf(meta, entity, col, type) {
  const a = (meta.attr[entity] || {})[col];
  if (!a) return [];
  const ks = [a.model_type];
  if (a.references_entity) ks.push('reference');
  if (TEXT.test(type) && meta.states.some(s => s.entity_name === entity && s.state_column === col)) ks.push('state');
  return ks;
}
// a value of a kind (VALUE_NOT_OF_KIND otherwise); a state's value is one of its declared stored values
const DAY = /^(\d{4})-(\d\d)-(\d\d)$/;
const isDay = s => { const m = DAY.exec(s); if (!m) return false; const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
                     return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3]; };
function valueOf(kind, v, states) {
  switch (kind) {
    case 'small_text': case 'large_text': return typeof v === 'string';
    case 'small_number': return (typeof v === 'number' && Number.isInteger(v)) || (typeof v === 'string' && /^[-+]?\d{1,18}$/.test(v));
    case 'money_amount': case 'exchange_rate':
      return (typeof v === 'number' && isFinite(v)) || (typeof v === 'string' && /^[-+]?(\d{1,30}(\.\d{0,20})?|\.\d{1,20})$/.test(v));
    case 'date_only': return typeof v === 'string' && isDay(v);
    case 'date_and_time': {
      const m = typeof v === 'string' && /^(\d{4}-\d\d-\d\d)([T ](\d\d):(\d\d)(:(\d\d)(\.\d{1,6})?)?)?Z?$/.exec(v);
      return !!m && isDay(m[1]) && (!m[2] || (+m[3] < 24 && +m[4] < 60 && (!m[5] || +m[6] < 60)));
    }
    case 'state': return typeof v === 'string' && states.includes(v);
    default: return false;
  }
}

// The SQL of one entity's export, written in ONE place (4.9: exported, so Advanced can wrap it). sel: { rel, columns
// [{name}], order [names], typeOf, base null | {column, value} (the company in scope everything), conditions [{column, type, kind,
// condition, values}], owner null | { rel, key [names], base, conditions } }. Every value is a bound parameter
// (filter_rules.values); no value is ever part of the text
export function compileSource(sel, qi) {
  const params = [];
  const $ = v => { params.push(v); return '$' + params.length; };
  const where = (conds, base, alias) => {
    const parts = [];
    const col = n => (alias ? alias + '.' : '') + qi(n);
    if (base) parts.push(`${col(base.column)} = ${$(base.value)}`);
    for (const w of conds) {
      const x = col(w.column), v = w.values || [];
      const T = `${x}::text`;
      switch (w.condition) {
        case 'empty': parts.push(`${x} IS NULL`); break;
        case 'not_empty': parts.push(`${x} IS NOT NULL`); break;
        case 'is_yes': parts.push(`${x} IS TRUE`); break;
        case 'is_no': parts.push(`${x} IS FALSE`); break;
        // filter_rules.text_match literal: strpos on the normalised texts (a % or _ matches only itself)
        case 'contains': parts.push(`strpos(${NORM(T)}, ${NORM($(String(v[0])) + '::text')}) > 0`); break;
        case 'starts_with': parts.push(`strpos(${NORM(T)}, ${NORM($(String(v[0])) + '::text')}) = 1`); break;
        case 'equals':
          if (w.kind === 'small_text') parts.push(`${NORM(T)} = ${NORM($(String(v[0])) + '::text')}`);
          else parts.push(`${x} = ${$(String(v[0]))}::numeric`);
          break;
        case 'at_least': parts.push(`${x} >= ${$(String(v[0]))}::numeric`); break;
        case 'at_most': parts.push(`${x} <= ${$(String(v[0]))}::numeric`); break;
        case 'on': parts.push(`${x} = ${$(v[0])}::date`); break;
        case 'before': parts.push(`${x} < ${$(v[0])}::date`); break;
        case 'after': parts.push(`${x} > ${$(v[0])}::date`); break;
        case 'between':
          if (w.kind === 'date_only') parts.push(`${x} BETWEEN ${$(v[0])}::date AND ${$(v[1])}::date`);
          // filter_rules.instant_zone utc
          else if (w.kind === 'date_and_time') parts.push(`${x} BETWEEN (${$(v[0])}::timestamp AT TIME ZONE 'UTC') AND (${$(v[1])}::timestamp AT TIME ZONE 'UTC')`);
          else parts.push(`${x} BETWEEN ${$(String(v[0]))}::numeric AND ${$(String(v[1]))}::numeric`);
          break;
        // filter_rules.one_of_cast column_type; within_field any
        case 'is_one_of': parts.push(`${x} = ANY(${$(v.map(String))}::${w.type}[])`); break;
        default: throw new Error('compileSource: condition ' + w.condition + ' has no SQL');
      }
    }
    return parts;
  };
  const parts = where(sel.conditions, sel.base, null);
  // filter_rules.owned_rows follow_owner: the owner's key, which the owned key begins with (4.4)
  if (sel.owner) {
    const ok = sel.owner.key.map(k => qi(k)).join(', ');
    const inner = where(sel.owner.conditions, sel.owner.base, 'o');
    parts.push(`(${ok}) IN (SELECT ${sel.owner.key.map(k => 'o.' + qi(k)).join(', ')} FROM ${sel.owner.rel} o` +
               (inner.length ? ' WHERE ' + inner.join(' AND ') : '') + ')');
  }
  // filter_rules.across_fields all
  const W = parts.length ? ' WHERE ' + parts.join(' AND ') : '';
  const order = sel.order.map(n => qi(n) + (TEXT.test(sel.typeOf(n)) ? ' COLLATE "C"' : '')).join(', ');
  return {
    count: { text: `SELECT count(*)::bigint AS n FROM ${sel.rel}${W}`, params },
    rows: { text: sel.columns.length ? `SELECT ${sel.columns.map(v => qi(v.name)).join(', ')} FROM ${sel.rel}${W} ORDER BY ${order}` : null, params },
  };
}

// The plan: which entities, which columns in which order, which conditions; everything a definition says is checked
// here against the model and the person's grants (catalog reads only), BEFORE any of the export's rows is read
async function planOf(t, c, meta, D, def) {
  const { httpError, qi, nm } = t;
  const R = (code, vars) => refusal(D, httpError, 400, code, vars);
  const ents = [...meta.entities].sort((a, b) => a.display_order - b.display_order);   // export_rules.entity_order
  const scope = [], leftOut = [];
  let companyCode = null;
  if (def.scope === 'person') {
    const where = await t.whereOf(c, meta);
    companyCode = c.alnasehCtx ? c.alnasehCtx.company : null;
    for (const e of ents) {
      const w = where[e.entity_name];
      if (!w) { leftOut.push({ entity: e.entity_name, name: nm(e) }); continue; }
      scope.push({ e, rel: qi(w.schema) + '.' + qi(w.relation), relation: w.schema + '.' + w.relation, base: null });
    }
  } else {
    // scope everything: the model's own tables; export_rules.company_rows_everything = company_code
    const cos = (await c.query('SELECT company_code FROM public.companies ORDER BY default_order, company_code')).rows.map(r => r.company_code);
    companyCode = t.company != null ? t.company : cos[0] || null;
    if (t.company != null && !cos.includes(t.company)) throw httpError(404, 'no such company: ' + t.company);
    for (const e of ents) {
      const hasCo = !!(meta.attr[e.entity_name] || {}).company_code;
      // v17.13 (6.3): on the device, every company of scope everything is every row of every table
      scope.push({ e, rel: 'public.' + qi(e.entity_name), relation: 'public.' + e.entity_name,
                   base: hasCo && companyCode && def.companies !== 'all' ? { column: 'company_code', value: companyCode } : null });
    }
  }
  // the definition's entities (absent: every entity in scope, as 17.9); ENTITY_NOT_IN_SCOPE before any read
  const asked = def.entities;
  const byName = Object.fromEntries(scope.map(p => [p.e.entity_name, p]));
  if (asked) {
    const seen = new Set();
    for (const a of asked) {
      const n = field(a, 'entities[].entity');
      if (!byName[n]) throw R('ENTITY_NOT_IN_SCOPE', { entity: n });
      if (seen.has(n)) throw R('DEFINITION_VALUE_NOT_ALLOWED', { key: 'entities[].entity', value: n });
      seen.add(n);
    }
  }
  const chosen = asked ? scope.filter(p => asked.some(a => field(a, 'entities[].entity') === p.e.entity_name)) : scope;
  for (const p of chosen) {
    const ask = asked ? asked.find(a => field(a, 'entities[].entity') === p.e.entity_name) : {};
    const askCols = field(ask, 'entities[].columns'), askWhere = field(ask, 'entities[].where');
    const A = meta.attr[p.e.entity_name] || {};
    p.cols = await columnsOf(c, p.rel);
    const visible = p.cols.filter(x => x.readable);
    // export_rules.column_order = display_order (the model's attribute order, not storage)
    visible.sort((a, b) => (A[a.name]?.display_order ?? 1e9) - (A[b.name]?.display_order ?? 1e9));
    p.key = (p.e.key_attributes || []).filter(k => visible.some(v => v.name === k));
    p.typeOf = n => p.cols.find(v => v.name === n).type;
    const readable = n => visible.some(v => v.name === n);
    if (askCols) {
      // column_choice.keys = readable_kept_and_reported: the readable keys, first, then the columns as chosen
      for (const n of askCols) if (!readable(n)) throw R('COLUMN_NOT_READABLE', { entity: p.e.entity_name, column: n });
      p.visible = [...p.key, ...askCols.filter(n => !p.key.includes(n))].map(n => visible.find(v => v.name === n));
      p.keysKept = p.key.slice();
    } else p.visible = visible;
    p.conditions = [];
    for (const cw of askWhere || []) {
      const w = { column: field(cw, 'entities[].where[].column'), condition: field(cw, 'entities[].where[].condition'),
                  values: field(cw, 'entities[].where[].values') };
      const col = p.cols.find(x => x.name === w.column);
      if (!col || !A[w.column]) throw R('COLUMN_NOT_READABLE', { entity: p.e.entity_name, column: w.column });
      // filter_rules.withheld_column = refused: which rows came back would reveal what the column holds
      if (!col.readable) throw R('FILTER_ON_WITHHELD_COLUMN', { entity: p.e.entity_name, column: w.column });
      const kinds = kindsOf(meta, p.e.entity_name, w.column, col.type);
      const kind = kinds.find(k => D.conds[k] && D.conds[k][w.condition]);
      if (!kind) throw R('CONDITION_NOT_FOR_KIND', { condition: w.condition, column: w.column, kind: kinds[0] || '—' });
      // the values: a reference's are of the column's own kind; a state's are its declared stored values
      const states = meta.states.filter(s => s.entity_name === p.e.entity_name && s.state_column === w.column).map(s => s.state_value);
      const vkind = kind === 'reference' ? A[w.column].model_type : kind;
      for (const v of w.values || [])
        if (!valueOf(vkind, v, states)) throw R('VALUE_NOT_OF_KIND', { value: typeof v === 'string' ? v : JSON.stringify(v), column: w.column, kind: vkind });
      p.conditions.push({ column: w.column, type: col.type, kind: vkind, condition: w.condition, values: w.values || [] });
    }
    p.follow = field(ask, 'entities[].follow_owner') === true;
  }
  // follow_owner: only on an owned entity whose owner is in the export (4.4)
  for (const p of chosen) {
    p.owner = null;
    if (!p.follow) continue;
    const ow = p.e.owner_entity && chosen.find(q => q.e.entity_name === p.e.owner_entity);
    if (!ow) throw R('DEFINITION_VALUE_NOT_ALLOWED', { key: 'entities[].follow_owner', value: p.e.entity_name });
    const ok = ow.e.key_attributes || [];
    if (!ok.length || ok.some((k, i) => (p.e.key_attributes || [])[i] !== k))
      throw httpError(501, 'follow_owner: the key of ' + p.e.entity_name + ' does not begin with its owner\'s');
    p.owner = { rel: ow.rel, key: ok, base: ow.base, conditions: ow.conditions };
  }
  for (const p of chosen) {
    const order = p.key.length ? p.key : p.visible.map(v => v.name);
    p.src = { rel: p.rel, columns: p.visible, order, typeOf: p.typeOf, base: p.base, conditions: p.conditions, owner: p.owner };
    p.sql = compileSource(p.src, qi);
  }
  return { plan: chosen, scope, leftOut, companyCode };
}

function checkScope(t, D, scope) {
  const { person, engine, httpError } = t;
  if (!D.scopes.includes(scope)) throw refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key: 'scope', value: scope });
  // export_rules.scope_everything_on = pglite: the in-browser edition only (the declared difference)
  if (scope === 'everything' && engine !== D.rules.scope_everything_on) throw refusal(D, httpError, 403, 'EVERYTHING_ONLY_ON_THE_DEVICE');
  // export_rules.person_scope_needs = a_person: never an export as the tier's own login
  if (scope === 'person' && !person) throw refusal(D, httpError, 400, 'EXPORT_NEEDS_A_PERSON');
}

// v17.13 (6.3): what an export reads, as groups: one per entity, each read once or once per company. companies one
// (17.9's): one group per entity of the plan, read once. companies all, scope person: in the ONE snapshot the context is
// set to each company the person may enter (the context's own list, by default_order), its prefix from
// companies.company_schema_no read as the person, and whereOf answers that company's relations; an entity read through
// the same relation in every company (shared, or not kept per company) is read once, the others once per company with
// company_code first. Their columns must be the same in every company (a person's roles have no company): refused,
// never assumed. companies all, scope everything (the device): every row of every table, read once
async function groupsOf(t, c, meta, D, def) {
  const { httpError, qi } = t;
  const ctx = c.alnasehCtx;
  if (def.companies !== 'all' || def.scope !== 'person' || !ctx || !ctx.companies.length) {
    const P = await planOf(t, c, meta, D, def);
    let companies = [P.companyCode];
    if (def.companies === 'all' && def.scope === 'everything') companies = (await c.query(`SELECT company_code FROM public.companies
        ORDER BY default_order, company_code`)).rows.map(r => r.company_code);
    return { ...P, groups: P.plan.map(p => ({ reads: [p], perCompany: false })), companies };
  }
  // v17.13 (D-17.13-11): each company's prefix from the context's own list (contextOf read every company of the person,
  // with its schema number, from their own rows before the role was taken). Read as the person, companies holds only
  // the company in context (a company view), so the numbers cannot come from there (found by G3, 8 Dec)
  const col = ctx.column;
  const parts = [];
  try {
    for (const code of ctx.companies) {
      const n = (ctx.schema_nos || {})[code];
      if (n === undefined || n === null) throw httpError(500, 'companies all: no schema number for ' + code + ' in the context');
      c.alnasehCtx = { ...ctx, company: code, prefix: 'co_' + n + '_' };
      parts.push({ company: code, ...(await planOf(t, c, meta, D, def)) });
    }
  } finally { c.alnasehCtx = ctx; }
  const home = parts.find(x => x.company === ctx.company) || parts[0];
  const groups = [];
  for (const p0 of parts[0].plan) {
    const reads = parts.map(x => {
      const p = x.plan.find(q => q.e.entity_name === p0.e.entity_name);
      if (!p) throw httpError(501, 'companies all: ' + p0.e.entity_name + ' is not in scope in every company');
      p.company = x.company;
      return p;
    });
    if (reads.every(p => p.relation === p0.relation)) { groups.push({ reads: [p0], perCompany: false }); continue; }
    const names = p => p.visible.map(v => v.name).join(',');
    if (reads.some(p => names(p) !== names(p0)))
      throw httpError(501, 'companies all: the columns of ' + p0.e.entity_name + ' differ between companies');
    for (const p of reads) {
      if (!p.visible.some(v => v.name === col))
        throw httpError(501, 'companies all: ' + p0.e.entity_name + ' cannot say whose company a row is (' + col + ' withheld)');
      p.visible = [...p.visible.filter(v => v.name === col), ...p.visible.filter(v => v.name !== col)];
      p.sql = compileSource({ ...p.src, columns: p.visible }, qi);
    }
    groups.push({ reads, perCompany: true });
  }
  return { plan: parts[0].plan, scope: home.scope, leftOut: home.leftOut, companyCode: ctx.company, groups,
           companies: ctx.companies };
}

// The handler. t: the tier's own helpers, handed over by src/server.js (so this module imports nothing of it).
export async function handle(t) {
  const { version, ui, person, company, body, req, engine, httpError } = t;
  const meta = await t.metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const cfg = t.configOf(meta, ui);
  const D = declarations(cfg, httpError);
  const def = validate(body, D, httpError);
  if (t.overLimit(req, D.perMinute, 'exports')) throw refusal(D, httpError, 429, 'EXPORTS_TOO_FREQUENT', { limit: D.perMinute });
  checkScope(t, D, def.scope);
  const asWho = def.scope === 'person' ? person : null;
  const ans = await t.asUser(version, asWho, async c => {
    // export_rules.snapshot: asUser began this transaction REPEATABLE READ READ ONLY; now() is its moment
    const iso = (await c.query(`SELECT current_setting('transaction_isolation') AS iso,
        to_char(now() AT TIME ZONE 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS.MS"Z"') AS at`)).rows[0];
    if (iso.iso !== 'repeatable read') throw httpError(500, 'export_rules.snapshot: the transaction is ' + iso.iso);
    const { groups, leftOut, companyCode, companies } = await groupsOf(t, c, meta, D, def);
    // the count first: export_limits.export_max_rows, refused before any row is read (after the conditions); v17.13:
    // the limit applies to the total of every company
    let total = 0;
    for (const g of groups) for (const p of g.reads) {
      p.count = Number((await c.query(p.sql.count.text, p.sql.count.params)).rows[0].n);
      total += p.count;
    }
    if (total > D.maxRows) throw refusal(D, httpError, 413, 'EXPORT_TOO_LARGE', { count: total, limit: D.maxRows });
    const out = [];
    for (const g of groups) {
      const p = g.reads[0];
      const A = meta.attr[p.e.entity_name] || {};
      const rows = [];
      for (const q of g.reads) if (q.sql.rows.text) rows.push(...(await c.query(q.sql.rows.text, q.sql.rows.params)).rows);
      out.push({
        entity: p.e.entity_name, relation: p.relation, name: t.nm(p.e), key: p.key,
        // export_rules.shared_entities = included_marked: no company_code column, shared by every company
        shared: !A.company_code,
        columns: p.visible.map(v => ({ name: v.name, type: v.type, label: A[v.name] ? t.nm(A[v.name]) : null,
                                       model_type: A[v.name]?.model_type || null })),
        withheld: p.cols.filter(x => !x.readable).map(x => ({ name: x.name, label: A[x.name] ? t.nm(A[x.name]) : null })),
        ...(p.keysKept ? { keys_kept: p.keysKept } : {}),          // v17.11: only where the person chose columns
        // v17.13: About's rows per company, for an entity read once per company
        ...(g.perCompany ? { per_company: g.reads.map(q => ({ company: q.company, rows: q.count })) } : {}),
        rows,
      });
    }
    return { edition: D.rules.edition, level: D.level, scope: def.scope, definition: body, engine, version,
             person: asWho, company: companyCode, snapshot_at: iso.at, limit: D.maxRows, total, entities: out,
             ...(D.leftOut ? { left_out: leftOut } : {}),     // only where the version declares entities_not_read
             ...(def.companies === 'all' ? { companies } : {}) };          // v17.13: only an export of every company
  }, def.scope === 'person' ? company : null, { snapshot: true });
  if (!D.recorder) return ans;
  // v17.13 (6.2): export_rules logged = every_export. After the read (its transaction is over: the row is never inside
  // the export it records, G6), before the answer, in a transaction of its own (t.record), by the sheet's one recorder
  // (log_written_by = system_recorder), one row (log_rows = one_per_export) in the company the export was asked in. The
  // data hash is About's: the page module's own function, on the answer as the page receives it (JSON)
  const sha = async text => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text))))
    .map(b => b.toString(16).padStart(2, '0')).join('');
  let row;
  try {
    row = await t.record(D.recorder, {
      company_code: ans.company, edition: D.rules.edition, level: def.level, scope: def.scope,
      companies_in_export: ans.companies ? ans.companies.length : 1,
      definition_sha256: await sha(JSON.stringify(body)), data_sha256: await dataHash(JSON.parse(JSON.stringify(ans.entities))),
      snapshot_at: ans.snapshot_at, entities_exported: ans.entities.length, rows_exported: ans.total,
      stack: engine === 'pglite' ? 'device' : 'hosted' });
  } catch (e) {
    // the reason is the operator's (the log); the person is told the declared refusal, and nothing is sent
    console.log('EXPORT_NOT_LOGGED', version, e.message);
    throw refusal(D, httpError, 503, 'EXPORT_NOT_LOGGED');
  }
  return { ...ans, logged: { export_id: row.export_id, logged_at: row.logged_at } };
}

// what the panel shows BEFORE the person exports: the counts, and the limit (the operator, 5 Dec: the 50,000 limit
// is communicated to the user). The same plan as the export, without the rows: v17.11 (4.9) the WHOLE definition, so
// the counts and the limit are the filtered ones. offer (Basic 2 only): what the panel may offer, per entity in scope:
// its columns (readable or not), the kinds each is filtered as (4.1), a state column's declared states
export async function preview(t) {
  const { version, ui, person, body, httpError } = t;
  const meta = await t.metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const D = declarations(t.configOf(meta, ui), httpError);
  // v17.10 (AU-14): the preview's body is checked by the same grammar as the export (its keys optional)
  const pv = validate(body, D, httpError, true);
  const scope = pv.scope || 'person';
  checkScope(t, D, scope);
  return t.asUser(version, scope === 'person' ? person : null, async c => {
    const { plan, scope: inScope, groups, companies } = await groupsOf(t, c, meta, D, { ...pv, scope });
    let total = 0;
    for (const g of groups) for (const p of g.reads) {
      p.count = Number((await c.query(p.sql.count.text, p.sql.count.params)).rows[0].n);
      total += p.count;
    }
    const out = { scope, entities: plan.length, rows: total, limit: D.maxRows, over: total > D.maxRows,
                  ...(pv.companies === 'all' ? { companies } : {}) };           // v17.13
    if (!D.basic2) return out;
    out.counts = groups.map(g => ({ entity: g.reads[0].e.entity_name, rows: g.reads.reduce((n, p) => n + p.count, 0) }));
    if (t.offer) {
      out.offered = [];
      for (const p of inScope) {
        const A = meta.attr[p.e.entity_name] || {};
        const cols = p.cols || await columnsOf(c, p.rel);
        const shown = cols.filter(x => A[x.name]).sort((a, b) => A[a.name].display_order - A[b.name].display_order);
        out.offered.push({ entity: p.e.entity_name, name: t.nm(p.e), owner: p.e.owner_entity || null,
          key: p.e.key_attributes || [],
          columns: shown.map(x => {
            const kinds = kindsOf(meta, p.e.entity_name, x.name, x.type);
            const st = kinds.includes('state') ? meta.states.filter(s => s.entity_name === p.e.entity_name && s.state_column === x.name)
              .map(s => ({ value: s.state_value, name: t.nm(s) })) : null;
            return { name: x.name, label: t.nm(A[x.name]), model_type: A[x.name].model_type, readable: x.readable,
                     key: (p.e.key_attributes || []).includes(x.name), references: A[x.name].references_entity || null,
                     kinds, ...(st ? { states: st } : {}) };       // the conditions of each kind: the page's own rows
          }) });
      }
    }
    return out;
  }, scope === 'person' ? t.company : null, { snapshot: true });
}
