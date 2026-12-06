// v17.9: Excel Export Basic, the tier's half (v17_excel_export_package.docx sections 7-8; decisions_17_9.md).
// One request reads the whole export in ONE transaction (REPEATABLE READ READ ONLY: one moment of the database),
// as the person through their views (scope person), or every column of the model's own tables (scope everything,
// only where the engine is PGlite: the in-browser edition). The tier answers rows; the page writes the .xlsx.
// The edition's rows are the sheet export_basic (meta.presentation); src/server.js dispatches
// /api/1/<version>/export/basic here and hands over its own helpers, so this module changes no shared code.

// The rows THIS module implements (read_by 'export_tier'); prove_v17_9.py compares them with the sheet both ways,
// and every key registered here must be read in this file's code.
export const IMPLEMENTS = {
  export_rules: ['edition', 'level', 'scopes', 'scope_everything_on', 'person_scope_needs', 'snapshot',
                 'company_rows_everything', 'entity_order', 'column_order', 'shared_entities',
                 'entities_not_read'],          // v17.10 (AU-7): a sheet that declares it gets the entities left out
  export_limits: ['export_max_rows', 'exports_per_minute'],
  definition_grammar: ['level', 'scope', 'headings.language', 'headings.names'],
  export_refusals: ['EXPORT_NEEDS_A_PERSON', 'EVERYTHING_ONLY_ON_THE_DEVICE', 'DEFINITION_LEVEL_TOO_HIGH',
                    'DEFINITION_KEY_UNKNOWN', 'DEFINITION_VALUE_NOT_ALLOWED', 'EXPORT_TOO_LARGE', 'EXPORTS_TOO_FREQUENT'],
  tree_branches: ['excel_basic'],
};

// the values this module has exactly one behaviour for: a sheet asking for another is refused (501), never ignored
const ONE_BEHAVIOUR = {
  edition: 'basic', scopes: 'person, everything', scope_everything_on: 'pglite', person_scope_needs: 'a_person',
  snapshot: 'repeatable_read_read_only', company_rows_everything: 'company_code', entity_order: 'display_order',
  column_order: 'display_order', shared_entities: 'included_marked',
};
const TEXT = /^(text|character varying|character|varchar|char|name)\b/;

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
  const refusals = Object.fromEntries(cfg.block('export_refusals').map(r => [r.row_key, r.attrs]));
  for (const k of IMPLEMENTS.export_refusals) if (!refusals[k]) throw httpError(501, 'export_refusals.' + k + ' is not declared');
  // v17.10 (AU-7): declared by a later sheet only (the compatibility rule); one behaviour when it is
  if (rules.entities_not_read !== undefined && String(rules.entities_not_read) !== 'listed')
    throw httpError(501, 'export_rules.entities_not_read ' + rules.entities_not_read + ' is not implemented');
  return { rules, level, maxRows: Number(limits.export_max_rows), perMinute: Number(limits.exports_per_minute),
           grammar, refusals, scopes: rules.scopes.split(',').map(s => s.trim()),
           leftOut: rules.entities_not_read !== undefined };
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
// declared TYPE: an integer is a JSON integer, an enum a JSON string (17.9 compared Number(v) and String(v), so "1",
// true, [1] and ["ar"] passed). partial: the preview's body, whose keys need not all be present (AU-14)
export function validate(def, D, httpError, partial = false) {
  const shown = v => typeof v === 'string' ? v : JSON.stringify(v);
  if (!def || typeof def !== 'object' || Array.isArray(def)) throw refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key: 'definition', value: Array.isArray(def) ? 'list' : typeof def });
  const flat = {};
  for (const [k, v] of Object.entries(def)) {
    if (v && typeof v === 'object' && !Array.isArray(v)) for (const [k2, v2] of Object.entries(v)) flat[k + '.' + k2] = v2;
    else flat[k] = v;
  }
  if (typeof flat.level === 'number' && Number.isInteger(flat.level) && flat.level > D.level)
    throw refusal(D, httpError, 400, 'DEFINITION_LEVEL_TOO_HIGH', { level: flat.level, max: D.level });
  const known = Object.fromEntries(D.grammar.map(g => [g.key, g]));
  for (const k of Object.keys(flat)) if (!known[k]) throw refusal(D, httpError, 400, 'DEFINITION_KEY_UNKNOWN', { key: k });
  for (const g of D.grammar) {
    const v = flat[g.key];
    if (v === undefined || v === null) {
      if (g.required === 'yes' && !partial) throw refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key: g.key, value: 'nothing' });
      continue;
    }
    if (Number(g.level) > D.level) throw refusal(D, httpError, 400, 'DEFINITION_LEVEL_TOO_HIGH', { level: g.level, max: D.level });
    const allowed = String(g.allowed).split('|');
    const ok = g.type === 'integer' ? typeof v === 'number' && Number.isInteger(v) && allowed.includes(String(v))
             : g.type === 'enum' ? typeof v === 'string' && allowed.includes(v) : false;
    if (!ok) throw refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key: g.key, value: shown(v) });
  }
  return { level: flat.level, scope: flat.scope, language: flat['headings.language'], names: flat['headings.names'] };
}

// every column of a relation, and whether the session may read it (the person's grants, past this tier)
async function columnsOf(c, rel) {
  return (await c.query(`
    SELECT a.attname AS name, format_type(a.atttypid, a.atttypmod) AS type,
           has_column_privilege(a.attrelid, a.attnum, 'SELECT') AS readable
      FROM pg_attribute a WHERE a.attrelid = $1::regclass AND a.attnum > 0 AND NOT a.attisdropped
     ORDER BY a.attnum`, [rel])).rows;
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
  if (!D.scopes.includes(def.scope)) throw refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key: 'scope', value: def.scope });
  // export_rules.scope_everything_on = pglite: the in-browser edition only (the declared difference)
  if (def.scope === 'everything' && engine !== D.rules.scope_everything_on)
    throw refusal(D, httpError, 403, 'EVERYTHING_ONLY_ON_THE_DEVICE');
  // export_rules.person_scope_needs = a_person: never an export as the tier's own login
  if (def.scope === 'person' && !person) throw refusal(D, httpError, 400, 'EXPORT_NEEDS_A_PERSON');
  const asWho = def.scope === 'person' ? person : null;
  return t.asUser(version, asWho, async c => {
    // export_rules.snapshot: asUser began this transaction REPEATABLE READ READ ONLY; now() is its moment
    const iso = (await c.query(`SELECT current_setting('transaction_isolation') AS iso,
        to_char(now() AT TIME ZONE 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS.MS"Z"') AS at`)).rows[0];
    if (iso.iso !== 'repeatable read') throw httpError(500, 'export_rules.snapshot: the transaction is ' + iso.iso);
    // export_rules.entity_order = display_order (meta.entities is read in that order)
    const ents = [...meta.entities].sort((a, b) => a.display_order - b.display_order);
    let plan = [], companyCode = null;
    const leftOut = [];                // v17.10 (AU-7): the entities this person has no readable relation for
    if (def.scope === 'person') {
      const where = await t.whereOf(c, meta);
      companyCode = c.alnasehCtx ? c.alnasehCtx.company : null;
      for (const e of ents) {
        const w = where[e.entity_name];
        if (!w) { leftOut.push({ entity: e.entity_name, name: t.nm(e) }); continue; }
        plan.push({ e, rel: t.qi(w.schema) + '.' + t.qi(w.relation), relation: w.schema + '.' + w.relation, where: '', params: [] });
      }
    } else {
      // scope everything: the model's own tables; export_rules.company_rows_everything = company_code
      const cos = (await c.query('SELECT company_code FROM public.companies ORDER BY default_order, company_code')).rows.map(r => r.company_code);
      companyCode = company != null ? company : cos[0] || null;
      if (company != null && !cos.includes(company)) throw httpError(404, 'no such company: ' + company);
      for (const e of ents) {
        const hasCo = !!(meta.attr[e.entity_name] || {}).company_code;
        plan.push({ e, rel: 'public.' + t.qi(e.entity_name), relation: 'public.' + e.entity_name,
                    where: hasCo && companyCode ? ' WHERE company_code = $1' : '', params: hasCo && companyCode ? [companyCode] : [] });
      }
    }
    // the count first: export_limits.export_max_rows, refused before any row is read
    let total = 0;
    for (const p of plan) {
      p.count = Number((await c.query(`SELECT count(*)::bigint AS n FROM ${p.rel}${p.where}`, p.params)).rows[0].n);
      total += p.count;
    }
    if (total > D.maxRows) throw refusal(D, httpError, 413, 'EXPORT_TOO_LARGE', { count: total, limit: D.maxRows });
    const out = [];
    for (const p of plan) {
      const A = meta.attr[p.e.entity_name] || {};
      const cols = await columnsOf(c, p.rel);
      const visible = cols.filter(x => x.readable);
      // export_rules.column_order = display_order (the model's attribute order, not storage)
      visible.sort((a, b) => (A[a.name]?.display_order ?? 1e9) - (A[b.name]?.display_order ?? 1e9));
      const key = (p.e.key_attributes || []).filter(k => visible.some(v => v.name === k));
      const typeOf = n => visible.find(v => v.name === n).type;
      // the declared key, in byte order (COLLATE "C"): the same order on every server (F-16S-4)
      const order = (key.length ? key : visible.map(v => v.name)).map(n => t.qi(n) + (TEXT.test(typeOf(n)) ? ' COLLATE "C"' : '')).join(', ');
      const rows = visible.length ? (await c.query(
        `SELECT ${visible.map(v => t.qi(v.name)).join(', ')} FROM ${p.rel}${p.where} ORDER BY ${order}`, p.params)).rows : [];
      out.push({
        entity: p.e.entity_name, relation: p.relation, name: t.nm(p.e), key,
        // export_rules.shared_entities = included_marked: no company_code column, shared by every company
        shared: !A.company_code,
        columns: visible.map(v => ({ name: v.name, type: v.type, label: A[v.name] ? t.nm(A[v.name]) : null,
                                     model_type: A[v.name]?.model_type || null })),
        withheld: cols.filter(x => !x.readable).map(x => ({ name: x.name, label: A[x.name] ? t.nm(A[x.name]) : null })),
        rows,
      });
    }
    return { edition: D.rules.edition, level: D.level, scope: def.scope, definition: body, engine, version,
             person: asWho, company: companyCode, snapshot_at: iso.at, limit: D.maxRows, total, entities: out,
             ...(D.leftOut ? { left_out: leftOut } : {}) };    // only where the version declares entities_not_read
  }, def.scope === 'person' ? company : null, { snapshot: true });
}

// what the panel shows BEFORE the person exports: the counts, and the limit (the operator, 5 Dec: the 50,000 limit
// is communicated to the user). The same reading as the export, without the rows.
export async function preview(t) {
  const { version, ui, person, company, body, engine, httpError } = t;
  const meta = await t.metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const D = declarations(t.configOf(meta, ui), httpError);
  // v17.10 (AU-14): the preview's body is checked by the same grammar as the export (its keys optional), so it never
  // reads a scope the export would refuse (17.9 took any scope but everything as person)
  const pv = validate(body, D, httpError, true);
  const scope = pv.scope || 'person';
  if (!D.scopes.includes(scope)) throw refusal(D, httpError, 400, 'DEFINITION_VALUE_NOT_ALLOWED', { key: 'scope', value: scope });
  if (scope === 'everything' && engine !== D.rules.scope_everything_on) throw refusal(D, httpError, 403, 'EVERYTHING_ONLY_ON_THE_DEVICE');
  if (scope === 'person' && !person) throw refusal(D, httpError, 400, 'EXPORT_NEEDS_A_PERSON');
  return t.asUser(version, scope === 'person' ? person : null, async c => {
    let n = 0, total = 0;
    if (scope === 'person') {
      const where = await t.whereOf(c, meta);
      for (const w of Object.values(where)) {
        n++; total += Number((await c.query(`SELECT count(*)::bigint AS n FROM ${t.qi(w.schema)}.${t.qi(w.relation)}`)).rows[0].n);
      }
    } else {
      const cos = (await c.query('SELECT company_code FROM public.companies ORDER BY default_order, company_code')).rows.map(r => r.company_code);
      const co = company != null ? company : cos[0] || null;
      for (const e of meta.entities) {
        const hasCo = !!(meta.attr[e.entity_name] || {}).company_code;
        n++; total += Number((await c.query(`SELECT count(*)::bigint AS n FROM public.${t.qi(e.entity_name)}` +
                                              (hasCo && co ? ' WHERE company_code = $1' : ''), hasCo && co ? [co] : [])).rows[0].n);
      }
    }
    return { scope, entities: n, rows: total, limit: D.maxRows, over: total > D.maxRows };
  }, scope === 'person' ? company : null, { snapshot: true });
}
