// Al Naseh ERP for Education: the generic middle tier.
//
// It knows NOTHING about accounting. Everything it serves it learns from the
// database it is pointed at, through PostgreSQL's own catalogue:
//   an ENTITY     is a table or view in schema public
//   an OPERATION  is a function named op_*  (its arguments come from pg_proc)
//   a USER        is a role named <role_prefix>u_<code>
//   a PERMISSION  is a GRANT; the tier never decides one, it SETs ROLE and asks
// So when the ERP's implementation changes (new tables, new operations, new
// grants), this file does not. The contract it offers is /api/1/...; the "1" is
// the contract's version, independent of the ERP's version (v16, v17, ...).
//
// v16.1: a version whose database carries a `meta` schema also has NAMES (every
// entity, attribute and rule in Arabic and English) and a CONFIGURATION (the
// presentation sheet, `simple_alnaseh`). The tier serves them, builds the tree
// from them, and implements exactly the configuration rows listed in IMPLEMENTS
// below; a gate compares that list with the sheet in both directions.
//
// One database per ERP version: version "v16" lives in database
// <DB_PREFIX>v16. The tier refuses every other database name by construction.
//
// Built on node:http and pg only: no framework whose API can move under us.

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { postgresEngine, pgliteEngine } from './db.js';
import { fingerprint, exceptArray } from './fingerprint.js';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(HERE);
const PORT = Number(process.env.PORT || 10000);
const DATABASE_URL = process.env.DATABASE_URL;
const DB_PREFIX = process.env.DB_PREFIX || 'alnaseh_edu_';
const ADMIN_TOKEN = process.env.ADMIN_TOKEN || '';
const VERSION_RE = /^v\d+(_\d+)?$/;
// v17.0: the database engine. postgres (the hosted stack, the default) or pglite (the in-browser
// engine, run here in Node for the parity harness); one tier core over both (src/db.js)
const DB_ENGINE = process.env.DB_ENGINE || 'postgres';
if (!['postgres', 'pglite'].includes(DB_ENGINE)) throw new Error('bad DB_ENGINE');
if (DB_ENGINE === 'postgres' && !DATABASE_URL) throw new Error('DATABASE_URL is not set');
if (!/^[a-z_][a-z0-9_]*$/.test(DB_PREFIX)) throw new Error('bad DB_PREFIX');

// ------------------------------------------------------------------ connections
// The instance is SHARED with learnactively.com: max_connections is 103 for
// everything, and an exhausted instance shows up as learners unable to log in.
// So: few connections per database, idle ones closed quickly, and timeouts set
// on OUR sessions (never ALTER ROLE learnactively: that would change the live
// site's sessions too). application_name makes our slots visible in
// pg_stat_activity.
const POOL_MAX = Math.min(Number(process.env.POOL_MAX || 3), 5);
// v16.4: the `tier` block of the newest workbook is the deployment (tools/render_env.py writes
// render.yaml from it); these defaults are the values 16.1-16.3 shipped with
const envInt = (k, d) => { const v = Number(process.env[k] || d); if (!Number.isInteger(v) || v <= 0) throw new Error('bad ' + k); return v; };
const STATEMENT_TIMEOUT_S = envInt('STATEMENT_TIMEOUT_S', 30);
const IDLE_IN_TRANSACTION_TIMEOUT_S = envInt('IDLE_IN_TRANSACTION_TIMEOUT_S', 60);
const IDLE_CLOSE_S = envInt('IDLE_CLOSE_S', 10);
const APPLICATION_NAME = process.env.APPLICATION_NAME || 'alnaseh-edu-api';
// v17.10: /healthz waits for the boot provisioning, once, at most this long (tier.health_wait_cap_s)
const HEALTH_WAIT_CAP_S = envInt('HEALTH_WAIT_CAP_S', 600);
// v17.10 (AU-1): where the visitor's address is read (tier.visitor_address). The first X-Forwarded-For entry is the
// client's own (measured live, 6 Dec), so it is never the key. cf_connecting_ip | true_client_ip |
// forwarded_from_right:<n> (the n-th entry from the right); with the chosen source absent, the socket's address.
const VISITOR_ADDRESS = process.env.VISITOR_ADDRESS || 'cf_connecting_ip';
if (!/^(cf_connecting_ip|true_client_ip|forwarded_from_right:[1-9])$/.test(VISITOR_ADDRESS)) throw new Error('bad VISITOR_ADDRESS');
// v17.10 (AU-2): an address whose times are all older than a minute is forgotten, at most once this often
const VISITOR_FORGET_S = envInt('VISITOR_FORGET_S', 60);
// the contract gives every timestamptz in UTC, whatever the server's TimeZone: Render's is UTC,
// a local one may be Asia/Damascus (F-16S-4); a DATE is text, not an instant (both: src/db.js)
const DB = DB_ENGINE === 'pglite'
  ? await pgliteEngine({ dataDir: process.env.PGLITE_DIR || null })
  : postgresEngine({ url: DATABASE_URL, poolMax: POOL_MAX, idleCloseS: IDLE_CLOSE_S,
                     statementTimeoutS: STATEMENT_TIMEOUT_S, idleInTransactionS: IDLE_IN_TRANSACTION_TIMEOUT_S,
                     applicationName: APPLICATION_NAME });
const poolFor = database => DB.pool(database);
const dbOf = version => {
  if (!VERSION_RE.test(version)) throw httpError(404, 'no such version: ' + version);
  return DB_PREFIX + version;
};

// ------------------------------------------------------------------ provisioning
// versions/<v>/manifest.json lists SQL files in order. On boot, and on demand,
// each declared version gets its database and its files, once. What happened is
// recorded IN that database (table _provision), so the tier can report it.
const VERSIONS_DIR = path.join(ROOT, 'versions');
// v17.10 (tier.version_order = numeric): by number, major then minor, a name with no minor (v16) before its minors.
// As text, v17_10 sorted before v17_9, and the pages took the last as the newest (C-5 of the 17.10 package).
const versionKey = v => { const m = /^v(\d+)(?:_(\d+))?$/.exec(v); return [Number(m[1]), m[2] === undefined ? -1 : Number(m[2])]; };
const byVersion = (a, b) => { const x = versionKey(a), y = versionKey(b); return x[0] - y[0] || x[1] - y[1]; };
const manifests = () => fs.existsSync(VERSIONS_DIR)
  ? fs.readdirSync(VERSIONS_DIR).filter(v => VERSION_RE.test(v) &&
      fs.existsSync(path.join(VERSIONS_DIR, v, 'manifest.json'))).sort(byVersion).map(v => ({   // v17.7: a version has its manifest
      version: v, ...JSON.parse(fs.readFileSync(path.join(VERSIONS_DIR, v, 'manifest.json'), 'utf8')),
    }))
  : [];
const provisionState = new Map();   // version -> {state, detail}
const BOOT = { started: Date.now(), done: false };   // v17.10: the boot loop over every declared version (/healthz)
// v17.2: a version may be provisioned BY MIGRATION - an earlier version's database file, then the
// migrations (migrations/<from>__<to>.sql, emit_migration_17.py), then its own privileges. Such a
// file names its `path` under versions/ or migrations/; every other file is the version's own.
const fileOf = (m, f) => {
  if (!f.path) return path.join(VERSIONS_DIR, m.version, f.file);
  const p = path.resolve(ROOT, f.path);
  if (!/^(versions|migrations)\//.test(f.path) || !p.startsWith(ROOT + path.sep))
    throw new Error(f.file + ': a path outside versions/ and migrations/');
  return p;
};

async function provision(m) {
  const db = dbOf(m.version);
  const st = { state: 'provisioning', steps: [] };
  provisionState.set(m.version, st);
  metaCache.delete(m.version);        // v17.10: a re-provision never leaves the old meta behind (C-2)
  try {
    if (!(await DB.databaseExists(db))) {
      await DB.createDatabase(db);                    // name checked by VERSION_RE + DB_PREFIX
      st.steps.push('created database ' + db);
    }
    const c = await poolFor(db).connect();
    try {
      await c.query(`CREATE TABLE IF NOT EXISTS _provision (
        file text PRIMARY KEY, sha256 text NOT NULL, outcome text NOT NULL,
        detail text, applied_at timestamptz NOT NULL DEFAULT now())`);
      for (const f of m.files) {
        const text = fs.readFileSync(fileOf(m, f), 'utf8');
        const sha = crypto.createHash('sha256').update(text).digest('hex');
        if (sha !== f.sha256) throw new Error(f.file + ': sha256 differs from the manifest');
        // the name the ENGINE knows the database by (PGlite: every instance is "postgres"; v17.0)
        const sql = text.replaceAll('__VERSION_DATABASE__', await DB.physicalName(db));
        const done = await c.query('SELECT outcome FROM _provision WHERE file = $1 AND sha256 = $2',
                                   [f.file, sha]);
        if (done.rows.length) { st.steps.push(f.file + ': ' + done.rows[0].outcome + ' earlier'); continue; }
        let outcome = 'applied', detail = null;
        try {
          await c.query('BEGIN');
          await c.query("SET LOCAL statement_timeout = '5min'");   // loading, not serving
          await c.query(sql);
          await c.query('COMMIT');
        } catch (e) {
          await c.query('ROLLBACK');
          outcome = 'REFUSED';
          detail = e.message;
          if (f.required) {
            await c.query('INSERT INTO _provision (file, sha256, outcome, detail) VALUES ($1,$2,$3,$4)',
                          [f.file, sha, outcome, detail]).catch(() => {});
            throw new Error(f.file + ' refused: ' + e.message);
          }
        }
        await c.query(`INSERT INTO _provision (file, sha256, outcome, detail) VALUES ($1,$2,$3,$4)
                       ON CONFLICT (file) DO UPDATE SET sha256 = EXCLUDED.sha256,
                       outcome = EXCLUDED.outcome, detail = EXCLUDED.detail, applied_at = now()`,
                      [f.file, sha, outcome, detail]);
        st.steps.push(f.file + ': ' + outcome + (detail ? ' (' + detail + ')' : ''));
      }
      // a role created by a non-superuser is not one it may SET ROLE to (PG16+):
      // grant the version's roles to the tier's own login so it can act as them
      if (m.role_prefix) {
        const roles = await c.query("SELECT rolname FROM pg_roles WHERE rolname LIKE $1",
                                    [m.role_prefix.replace(/_/g, '\\_') + '%']);
        for (const r of roles.rows) {
          try { await c.query(`GRANT "${r.rolname}" TO CURRENT_USER WITH SET TRUE, INHERIT FALSE`); }
          catch { try { await c.query(`GRANT "${r.rolname}" TO CURRENT_USER`); } catch { /* reported by /versions */ } }
        }
      }
    } finally { c.release(); }
    st.state = 'ready';
  } catch (e) {
    st.state = 'failed';
    st.steps.push('FAILED: ' + e.message);
  }
  return st;
}

// ------------------------------------------------------------------ the registry
// The rows of the presentation sheet this tier IMPLEMENTS, block by block. The
// sheet names its reader in read_by; a gate (prove_v16_1.py) compares the rows
// read_by 'tier' with this list in BOTH directions: a row declared and not here
// is a dark declaration, an entry here with no row is a hidden choice.
export const IMPLEMENTS = {
  configurations: ['simple_alnaseh'],
  settings: ['max_page_size', 'key_order', 'timestamps_in', 'row_title', 'key_joiner',
             'retired_user', 'write_mode', 'commit_requires', 'rehearsals_per_minute',
             // v16.4: the rules 16.2 and 16.3 made in code, each now a row
             'delete_order', 'view_for_many_roles', 'writes_as', 'condition_reads_through',
             'chooser_values', 'chooser_last_key_label', 'retire_instead_on',
             // v17.4: a person writes a record only through its door (record_doors)
             'writes_through',
             // v17.5: the transaction policy (II.7) and how a person signs in (II.15)
             'transaction_scope', 'person_by', 'path_by', 'rehearsal_is', 'signs_in_by',
             'max_choices', 'max_actions_per_write', 'max_body_bytes'],
  tree_branches: ['entities', 'operations', 'reports', 'financial_statements', 'other_reports',
                  'export', 'excel'],                 // v17.9: an edition's own leaf is its module's (export_<e>.js)
  // v16.5: what a produced document is (statements), read generically: the tier knows no accounting
  // v17.3: the company context (decisions_17_3.md D-17.3-7), a narrowing inside the person's companies
  company_context: ['context_column', 'default_company', 'chosen_by', 'outside_the_person'],
  report_documents: ['document_entity', 'line_entity', 'group_column', 'group_entity', 'group_order', 'filed_by',
                     'line_order', 'depth_column', 'kind_column', 'item_columns', 'amount_columns',
                     'column_entity', 'column_order', 'runs_order', 'groups_shown'],
  process_pages: ['subject_chooser', 'subject_filter'],
  entity_nesting: ['owned_under_owner', 'recursion', 'orphan_owned', 'owned_rows_under_owner_row',
                   'owned_rows_order', 'owned_key'],
  entity_leaves: ['show_all', 'add', 'update', 'delete'],
  row_shortcuts: ['update', 'delete', 'retire_instead', 'process'],
  // v17.12: the two hooks an edition uses (package 5.7), every row read generically: an action an edition places on
  // the page (a leaf under an entity, a button on its grid), and the one kind of write an edition may make
  edition_actions: ['*'],
  edition_recorders: ['*'],
};
// v17.12 (R-4, tier.reads_without_person = device_only): on the hosted stack these routes answer only a named person;
// read as the tier's own login (the database owner) they would hold every company's rows, every column. A property
// of the tier, so every version it serves; on the device (PGlite) everything is the device's own (the declared
// difference platform_mapping.in_browser_edition reads_without_person = allowed). `export` keeps its own refusal
const PERSON_ROUTES = ['tree', 'process', 'document', 'owned', 'entities', 'operations'];
const READS_WITHOUT_PERSON = 'device_only';
// v16.2: committing a write needs the editor token. Until EDITOR_TOKEN is set on the
// service, it is the tier's own ADMIN_TOKEN (generated by Render, seen only by the owner).
const EDITOR_TOKEN = process.env.EDITOR_TOKEN || ADMIN_TOKEN;
// what this tier reports about itself, compared with the sheet's `tier` block
const TIER_FACTS = () => ({
  contract: '1', pool_per_database: String(POOL_MAX), pool_instance: '1',
  statement_timeout_s: String(STATEMENT_TIMEOUT_S), idle_in_transaction_timeout_s: String(IDLE_IN_TRANSACTION_TIMEOUT_S),
  idle_close_s: String(IDLE_CLOSE_S), application_name: APPLICATION_NAME, database_prefix: DB_PREFIX,
  allowed_origins: ORIGINS.filter(o => o.startsWith('https://')).join(', '),
  // v17.10: R-5 and the visitor's address (each a `tier` row; the proof compares both ways)
  serves_version_when: 'ready', health_waits_for: 'boot_provisioning', health_wait_cap_s: String(HEALTH_WAIT_CAP_S),
  version_order: 'numeric', visitor_address: VISITOR_ADDRESS, visitor_forget_s: String(VISITOR_FORGET_S),
  reads_without_person: READS_WITHOUT_PERSON,                   // v17.12: R-4
});

// ------------------------------------------------------------------ catalogue
const qi = name => '"' + name.replace(/"/g, '""') + '"';

async function asUser(version, user, fn, company = null, opts = {}) {
  const m = manifests().find(x => x.version === version);
  // v17.0: the names are read BEFORE a connection is held: a one-backend engine (PGlite) queues
  // connections, and a second one opened inside a held one would wait on itself
  const meta = await metaOf(version).catch(() => null);
  const c = await poolFor(dbOf(version)).connect();
  try {
    // v17.9: an export reads ONE moment of the database (export_basic export_rules.snapshot)
    await c.query(opts.snapshot ? 'BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY' : 'BEGIN READ ONLY');
    if (user) {
      if (!m || !m.role_prefix) throw httpError(400, 'this version declares no role prefix');
      if (!/^[A-Za-z0-9_.]+$/.test(user)) throw httpError(400, 'bad user');
      // settings.retired_user = refuse: SET ROLE ignores NOLOGIN, so the tier
      // must look. A retired user's role is NOLOGIN (privilege_mapping).
      const who = await c.query('SELECT rolcanlogin FROM pg_roles WHERE rolname = $1',
                                [m.role_prefix + 'u_' + user]);
      if (!who.rows.length) throw httpError(404, 'no such user: ' + user);
      if (!who.rows[0].rolcanlogin) throw httpError(403, 'retired user: ' + user + ' may not sign in, so the tier does not act as them');
      c.alnasehCtx = await contextOf(c, meta, user, company);       // v17.3, before the role is taken
      try { await c.query('SET LOCAL ROLE ' + qi(m.role_prefix + 'u_' + user)); }
      catch (e) { throw httpError(403, 'cannot act as ' + user + ': ' + e.message); }
    }
    c.alnasehUser = user || null;     // v16.2: writes, and what offers them, need a person
    c.alnasehPrefix = m?.role_prefix || null;
    const out = await fn(c);
    await c.query('COMMIT');
    return out;
  } catch (e) {
    await c.query('ROLLBACK').catch(() => {});
    throw e;
  } finally { c.release(); }
}

// v17.3: the company context (presentation.company_context; decisions_17_3.md D-17.3-7). Which companies
// a person may enter is a row (user_companies) and a GRANT (the database refuses the rest, past this
// tier); the context only chooses which of THEIR companies is shown: the url's company, else the first by
// default_order; a company outside theirs is refused. Read as the tier's own login, before SET ROLE.
async function contextOf(c, meta, user, company) {
  if (!meta || !user) return null;
  const rules = Object.fromEntries(configOf(meta, null).block('company_context').map(r => [r.row_key, r.attrs.value]));
  if (!Object.keys(rules).length) return null;            // a version before 17.3: no context
  const col = rules.context_column;
  const mine = (await c.query(`SELECT uc.${col} AS code, co.company_schema_no AS n FROM user_companies uc
      JOIN companies co ON co.${col} = uc.${col} WHERE uc.user_code = $1 ORDER BY co.default_order, co.${col}`,
    [user])).rows;
  if (company != null && !/^[A-Z][A-Z0-9_]{0,29}$/.test(company)) throw httpError(400, 'bad company');
  const pick = company != null ? mine.find(x => x.code === company) : mine[0];
  if (company != null && !pick && rules.outside_the_person === 'refuse')
    throw httpError(403, 'company_context.outside_the_person: ' + user + ' may not enter company ' + company);
  return { column: col, company: pick ? pick.code : null, prefix: pick ? 'co_' + pick.n + '_' : null,
           companies: mine.map(x => x.code),
           // v17.13 (D-17.13-11): each of THEIR companies' schema number, read here (the person's own rows, before the
           // role is taken); an export of every company sets the context to each. Never answered (contextOut)
           schema_nos: Object.fromEntries(mine.map(x => [x.code, x.n])) };
}
// a company's schema of views is offered only in its context; every other schema as before
const inContext = (c, schema) => !c.alnasehCtx || !/^co_[0-9]+_/.test(schema) ||
  (c.alnasehCtx.prefix !== null && schema.startsWith(c.alnasehCtx.prefix));
const contextOut = c => c.alnasehCtx ? { column: c.alnasehCtx.column, company: c.alnasehCtx.company,
                                         companies: c.alnasehCtx.companies } : null;

// An entity is <schema>.<relation> in any schema the caller may enter. The
// model's own tables are in public; each role reads through its own schema of
// views (role_<code>), so which schemas appear IS the role's view of the ERP.
async function entities(c) {
  const { rows } = await c.query(`
    SELECT n.nspname || '.' || c.relname AS name, n.nspname AS schema, c.relname AS relation,
           CASE c.relkind WHEN 'v' THEN 'view' ELSE 'table' END AS kind,
           has_any_column_privilege(c.oid, 'SELECT') AS readable   -- v17.4: a column list reads its columns
      FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
     WHERE n.nspname NOT IN ('information_schema') AND n.nspname NOT LIKE 'pg\\_%'
       AND has_schema_privilege(n.oid, 'USAGE')
       AND c.relkind IN ('r', 'v', 'p') AND c.relname NOT LIKE '\\_%'
     ORDER BY n.nspname <> 'public', n.nspname, c.relname`);
  return rows.filter(r => inContext(c, r.schema));
}

async function rowsOf(c, name, limit, offset, meta = null, cfg = null) {
  const ent = (await entities(c)).find(e => e.name === name);
  if (!ent) throw httpError(404, 'no such entity, or not visible to this user: ' + name);
  if (!ent.readable) throw httpError(403, 'not readable as this user: ' + name);
  const rel = qi(ent.schema) + '.' + qi(ent.relation);
  const cols = (await c.query(`
    SELECT a.attname AS name, format_type(a.atttypid, a.atttypmod) AS type,
           has_column_privilege(a.attrelid, a.attnum, 'SELECT') AS readable
      FROM pg_attribute a WHERE a.attrelid = $1::regclass AND a.attnum > 0 AND NOT a.attisdropped
     ORDER BY a.attnum`, [rel])).rows;
  const visible = cols.filter(x => x.readable);
  // v16.1: the declared key (meta.entities.key_attributes) when the version has
  // names; a role's VIEW has no primary key of its own, the entity does
  const me = meta && meta.entity[ent.relation];
  const key = (me ? me.key_attributes : (await c.query(`
    SELECT a.attname FROM pg_index i
      JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attnum = ANY(i.indkey)
     WHERE i.indrelid = $1::regclass AND i.indisprimary ORDER BY array_position(i.indkey, a.attnum)`,
    [rel])).rows.map(r => r.attname)).filter(k => visible.some(v => v.name === k));
  // a view has no key of its own: order by every visible column, which is
  // deterministic, so paging never repeats or skips a row
  // ...and in byte order (COLLATE "C") for text, so a page holds the same rows on
  // every server whatever its collation: en_US skips "_" at the first level and
  // puts LEASEHOLD_IMPROVEMENTS before LEASE_INTEREST, a Windows collation does
  // not (F-16S-4)
  const TEXT = /^(text|character varying|character|varchar|char|name)\b/;
  const typeOf = n => visible.find(v => v.name === n).type;
  const order = (key.length ? key : visible.map(v => v.name))
    .map(n => qi(n) + (TEXT.test(typeOf(n)) ? ' COLLATE "C"' : '')).join(', ');
  const sel = visible.map(v => qi(v.name)).join(', ');
  const total = (await c.query(`SELECT count(*)::bigint AS n FROM ${rel}`)).rows[0].n;
  const rows = (await c.query(
    `SELECT ${sel} FROM ${rel} ${order ? 'ORDER BY ' + order : ''} LIMIT $1 OFFSET $2`,
    [limit, offset])).rows;
  const out = { entity: name, kind: ent.kind, key, total: Number(total), limit, offset,
                columns: visible.map(({ name, type }) => ({ name, type })),
                withheld_columns: cols.filter(x => !x.readable).map(x => x.name), rows };
  if (me) {
    const A = meta.attr[ent.relation] || {};
    const lab = n => A[n] ? nm(A[n]) : null;
    out.name = nm(me);
    out.columns = out.columns.map(col => ({ ...col, label: lab(col.name),
                                            model_type: A[col.name]?.model_type || null }));
    // the attribute order the model declares, not the storage order
    out.columns.sort((a, b) => (A[a.name]?.display_order ?? 1e9) - (A[b.name]?.display_order ?? 1e9));
    out.withheld = out.withheld_columns.map(n => ({ name: n, label: lab(n) }));
    // settings.row_title (name_or_key) and settings.key_joiner
    const join = cfg.settings.key_joiner;
    const keyOf = r => key.map(k => r[k] ?? '').join(join);
    out.titles = rows.map(r => cfg.settings.row_title === 'name_or_key'
      ? { ar: r.name_ar || keyOf(r), en: r.name_en || keyOf(r) } : { ar: keyOf(r), en: keyOf(r) });
    // v16.2: what this user may do, per row; and the + when the entity owns others
    const w = (await c.query(`SELECT has_any_column_privilege($1::regclass, 'INSERT') AS can_insert,
        has_any_column_privilege($1::regclass, 'UPDATE') AS can_update,
        has_table_privilege($1::regclass, 'DELETE') AS can_delete`, [rel])).rows[0];
    if (!c.alnasehUser) w.can_insert = w.can_update = w.can_delete = false;
    out.can = w;
    if (cfg.settings.write_mode && c.alnasehUser) out.form = await formOf(c, meta, ent.relation, rel);
    out.frozen = rows.map(r => frozenOf(meta, ent.relation, r));
    out.shortcuts = rows.map((r, i) => shortcutsOf(cfg, w, out.frozen[i]));
    // v16.3: a run button per process, on each row in the state the process starts from
    if (cfg.block('row_shortcuts').some(x => x.row_key === 'process') && meta.processes.length) {
      const mine = (await runnableOf(c, meta, await whereOf(c, meta))).filter(p => p.subject_entity === ent.relation);
      out.runs = rows.map(r => mine.filter(p => inState(r, subjectStateOf(meta, p)))
        .map(p => ({ process: p.process_code, name: nm(p) })));
    }
    if (cfg.nest.owned_rows_under_owner_row === 'yes' && meta.owned[ent.relation])
      out.owns = meta.owned[ent.relation].map(e => ({ entity: e, name: nm(meta.entity[e]) }));
  }
  return out;
}

// v16.2: the rows an owner's row owns, each owned entity's ordered by its key
// (entity_nesting.owned_rows_order = key) and joined on the owner's key, which every
// owned key begins with (owned_key = owner_key_prefix; the checker proves it).
async function ownedOf(c, version, ui, ownerRelation, ownerKey) {
  const meta = await metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const cfg = configOf(meta, ui);
  if (cfg.nest.owned_rows_under_owner_row !== 'yes') throw httpError(404, 'this version shows no owned rows');
  const owner = (await entities(c)).find(e => e.name === ownerRelation);
  if (!owner || !owner.readable) throw httpError(404, 'no such entity, or not visible to this user: ' + ownerRelation);
  const om = meta.entity[owner.relation];
  if (!om || !om.is_owner) throw httpError(400, owner.relation + ' owns nothing');
  const keyCols = om.key_attributes;
  if (!Array.isArray(ownerKey) || ownerKey.length !== keyCols.length) throw httpError(400, 'the owner key has ' + keyCols.length + ' parts');
  const orel = qi(owner.schema) + '.' + qi(owner.relation);
  const ownerRow = (await c.query(`SELECT * FROM ${orel} WHERE ${keyCols.map((k, i) => qi(k) + '::text = $' + (i + 1)).join(' AND ')}`,
                                  ownerKey.map(String))).rows[0];
  if (!ownerRow) throw httpError(404, 'no such owner row');
  const ownerFrozen = frozenOf(meta, owner.relation, ownerRow);
  const where = await whereOf(c, meta);
  const max = Number(cfg.settings.max_page_size);
  const out = [];
  for (const e of meta.owned[owner.relation] || []) {
    const w0 = where[e];
    if (!w0) continue;                                  // the user may not read it
    const w = c.alnasehUser ? w0 : { ...w0, can_insert: false, can_update: false, can_delete: false };
    const rel = qi(w.schema) + '.' + qi(w.relation);
    const d = await rowsOfWhere(c, meta, cfg, w, rel, keyCols, ownerKey, max);
    d.frozen = d.rows.map(r => ownerFrozen || frozenOf(meta, e, r));
    d.shortcuts = d.rows.map((r, i) => shortcutsOf(cfg, w, d.frozen[i]));
    d.can = { can_insert: w.can_insert && !ownerFrozen, can_update: w.can_update, can_delete: w.can_delete };
    if (c.alnasehUser) d.form = await formOf(c, meta, e, rel);
    d.titles = d.rows.map(r => ({ ar: r.name_ar || d.key.map(k => r[k] ?? '').join(cfg.settings.key_joiner),
                                  en: r.name_en || d.key.map(k => r[k] ?? '').join(cfg.settings.key_joiner) }));
    out.push({ entity: e, name: nm(meta.entity[e]), relation: w.schema + '.' + w.relation, ...d });
  }
  return { owner: owner.name, key: ownerKey, owner_frozen: ownerFrozen, owned: out };
}
async function rowsOfWhere(c, meta, cfg, w, rel, keyCols, keyVals, max) {
  const cols = (await c.query(`
    SELECT a.attname AS name, format_type(a.atttypid, a.atttypmod) AS type,
           has_column_privilege(a.attrelid, a.attnum, 'SELECT') AS readable
      FROM pg_attribute a WHERE a.attrelid = $1::regclass AND a.attnum > 0 AND NOT a.attisdropped
     ORDER BY a.attnum`, [rel])).rows.filter(x => x.readable);
  const A = meta.attr[w.relation] || {};
  const key = meta.entity[w.relation].key_attributes;
  const TEXT = /^(text|character varying|character|varchar|char|name)\b/;
  const typeOf = n => cols.find(v => v.name === n)?.type || '';
  const order = key.map(n => qi(n) + (TEXT.test(typeOf(n)) ? ' COLLATE "C"' : '')).join(', ');
  const rows = (await c.query(`SELECT ${cols.map(x => qi(x.name)).join(', ')} FROM ${rel}
     WHERE ${keyCols.map((k, i) => qi(k) + '::text = $' + (i + 1)).join(' AND ')} ORDER BY ${order} LIMIT ${max}`,
    keyVals.map(String))).rows;
  const columns = cols.map(({ name, type }) => ({ name, type, label: A[name] ? nm(A[name]) : null,
                                                  model_type: A[name]?.model_type || null }))
    .sort((a, b) => (A[a.name]?.display_order ?? 1e9) - (A[b.name]?.display_order ?? 1e9));
  return { key, columns, rows, total: rows.length };
}

async function operations(c) {
  const { rows } = await c.query(`
    SELECT p.proname AS name, pg_get_function_arguments(p.oid) AS arguments,
           pg_get_function_result(p.oid) AS returns,
           has_function_privilege(p.oid, 'EXECUTE') AS executable
      FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
     WHERE n.nspname = 'public' AND p.proname LIKE 'op\\_%' ORDER BY 1`);
  return rows;
}

async function users(version) {
  const m = manifests().find(x => x.version === version);
  if (!m || !m.role_prefix) return [];
  const p = m.role_prefix + 'u_';
  const { rows } = await poolFor(dbOf(version)).query(`
    SELECT substr(r.rolname, $2) AS user_code, r.rolcanlogin AS can_login,
           pg_has_role(current_user, r.oid, 'SET') AS tier_may_act_as
      FROM pg_roles r WHERE r.rolname LIKE $1 ORDER BY 1`,
    [p.replace(/_/g, '\\_') + '%', p.length + 1]);
  return rows;
}

// ------------------------------------------------------------------ meta (v16.1)
// Read as the tier's own login: meta describes the model and holds no business
// data. Cached per version: a version's database is loaded once and never changes.
const metaCache = new Map();
// v17.10 (tier.serves_version_when = ready): a version not ready has no meta to give, and nothing is cached before
// it is ready; the readiness is checked BEFORE the cache (17.9's deploy cached a half-built meta for the process's life)
const readyOf = version => (provisionState.get(version) || {}).state === 'ready';
async function metaOf(version) {
  if (!readyOf(version)) throw httpError(503, 'version ' + version + ' is not ready');
  if (metaCache.has(version)) return metaCache.get(version);
  const pool = poolFor(dbOf(version));
  const has = (await pool.query("SELECT to_regclass('meta.entities') IS NOT NULL AS has")).rows[0].has;
  let meta = null;
  if (has) {
    const q = async sql => (await pool.query(sql)).rows;
    meta = {
      about: Object.fromEntries((await q('SELECT item, value FROM meta.about')).map(r => [r.item, r.value])),
      entities: await q('SELECT * FROM meta.entities ORDER BY display_order'),
      attributes: await q('SELECT * FROM meta.attributes ORDER BY entity_name, display_order, attribute_name'),
      rules: await q('SELECT * FROM meta.rules ORDER BY constraint_name'),
      presentation: await q('SELECT * FROM meta.presentation ORDER BY block, row_no'),
    };
    // v16.2: the declared states (which value of which column is frozen)
    meta.states = (await pool.query("SELECT to_regclass('meta.states') IS NOT NULL AS has")).rows[0].has
      ? await q('SELECT * FROM meta.states ORDER BY entity_name, state_code') : [];
    meta.entity = Object.fromEntries(meta.entities.map(e => [e.entity_name, e]));
    meta.owned = {};       // owner -> the entities it owns, by KIND (owner_entity), never by name
    for (const e of meta.entities) if (e.owner_entity) (meta.owned[e.owner_entity] ||= []).push(e.entity_name);
    meta.rule = Object.fromEntries(meta.rules.map(r => [r.constraint_name, r]));
    // v16.3: the processes (declared transitions and operations), never function names
    const hasP = (await pool.query("SELECT to_regclass('meta.processes') IS NOT NULL AS has")).rows[0].has;
    meta.processes = hasP ? await q('SELECT * FROM meta.processes ORDER BY process_order') : [];
    meta.process_params = hasP ? await q('SELECT * FROM meta.process_params ORDER BY process_code, param_order') : [];
    meta.process_refusals = hasP ? await q('SELECT * FROM meta.process_refusals') : [];
    meta.attr = {};
    for (const a of meta.attributes) (meta.attr[a.entity_name] ||= {})[a.attribute_name] = a;
  }
  metaCache.set(version, meta);
  return meta;
}
const nm = x => ({ ar: x.display_name_ar, en: x.display_name_en });

// v16.4: the one behaviour the tier has for each of these, and the code that has it:
//   delete_order            writeAs, a delete: the row alone first; on 23503 the owned rows, then the row
//   view_for_many_roles     whereOf: the view that lets the user do the most
//   writes_as               writeAs: no write without a person (as=), who is app.actor
//   condition_reads_through chooserOf: a declared condition runs on the person's role schema
//   chooser_values          chooserOf: one entry per value
//   chooser_last_key_label  chooserOf: the key's last column labelled with the entity's name
//   retire_instead_on       writeAs: Retire Instead after a foreign key, or a rule of another entity
const ONE_BEHAVIOUR = {
  delete_order: 'row_then_owned', view_for_many_roles: 'most_privileges', writes_as: 'person',
  condition_reads_through: 'role_schema', chooser_values: 'distinct', chooser_last_key_label: 'entity_name',
  retire_instead_on: 'reference_or_other_entity_rule',
  writes_through: 'record_doors',          // v17.4: writeAs calls op_record_<entity>; a version before has no row
  // v17.5: the transaction policy - what asUser and writeAs do, one request at a time
  transaction_scope: 'one_request', person_by: 'set_local_role', path_by: 'set_local_search_path',
  rehearsal_is: 'rolled_back_transaction',
};
// v17.5: how a person signs in (settings.signs_in_by). site_assertion: the site (learnactively.com) issues a
// short-lived assertion for its signed-in person - base64url(JSON {sub, aud, exp}) "." base64url(HMAC-SHA256) - and
// the page hands it over in x-site-assertion; the tier checks it with SITE_ASSERTION_KEY. No cookie of the site's
// is ever shared (its session cookie is host-only, deliberately), and no domain is needed
const SIGNS_IN_BY = ['as_parameter', 'site_assertion'];
const SITE_ASSERTION_KEY = process.env.SITE_ASSERTION_KEY || '';
const SITE_ASSERTION_AUD = 'alnaseh-erp';
const b64u = buf => Buffer.from(buf).toString('base64url');
async function personOf(version, ui, req, named) {
  const meta = await metaOf(version);
  const by = meta ? (configOf(meta, ui).settings.signs_in_by || 'as_parameter') : 'as_parameter';
  if (!SIGNS_IN_BY.includes(by)) throw httpError(501, 'settings.signs_in_by ' + by + ' is not implemented');
  if (by === 'as_parameter') return named || null;
  if (SITE_ASSERTION_KEY.length < 32) throw httpError(501, 'settings.signs_in_by site_assertion: SITE_ASSERTION_KEY is not set');
  const tok = String(req.headers['x-site-assertion'] || '');
  const [body, mac] = tok.split('.');
  if (!body || !mac) throw httpError(401, 'not signed in: sign in at the site first');
  const want = b64u(crypto.createHmac('sha256', SITE_ASSERTION_KEY).update(body).digest());
  if (mac.length !== want.length || !crypto.timingSafeEqual(Buffer.from(mac), Buffer.from(want)))
    throw httpError(401, 'the sign-in was not made by the site');
  let who;
  try { who = JSON.parse(Buffer.from(body, 'base64url').toString('utf8')); }
  catch { throw httpError(401, 'the sign-in is not readable'); }
  if (who.aud !== SITE_ASSERTION_AUD) throw httpError(401, 'the sign-in is for another audience');
  if (!(Number(who.exp) > Date.now() / 1000)) throw httpError(401, 'the sign-in has expired: sign in again');
  if (!who.sub) throw httpError(401, 'the sign-in names nobody');
  if (named && named !== who.sub) throw httpError(403, 'a signed-in person acts only as themself');
  return String(who.sub);
}
// the limits, and what 16.1-16.3 shipped with (those versions carry no row)
const LIMITS = { max_choices: 500, max_actions_per_write: 50, max_body_bytes: 65536 };
const limitOf = (cfg, k) => k in cfg.settings ? Number(cfg.settings[k]) : LIMITS[k];

// one configuration, by code (?ui=) or the default; only the rows this tier or the
// page reads NOW are served as the configuration, the rest are listed as ahead
function configOf(meta, ui) {
  const P = meta.presentation;
  const cfgs = P.filter(r => r.block === 'configurations');
  const cfg = ui ? cfgs.find(r => r.row_key === ui) : cfgs.find(r => r.attrs.is_default === 'yes');
  if (!cfg) throw httpError(404, 'no such configuration: ' + ui);
  if (!IMPLEMENTS.configurations.includes(cfg.row_key))
    throw httpError(501, 'configuration ' + cfg.row_key + ' is declared but this tier does not implement it');
  // a version's database says which sub-version it is (SPEC_VERSION, '16_1'); rows
  // declared for a LATER sub-version are not served to it, so v16_1 stays as shipped
  // v17.10 (F-17.10-2): compared as (major, minor) NUMBERS. As a decimal, '17_10' read 17.1, so a v17_10 database
  // would have been served none of the rows declared from 17.3 to 17.9 (the class of C-5, found before it shipped)
  const vnum = x => { const m = /^(\d+)(?:[._](\d+))?$/.exec(String(x || '0').trim()); return m ? [Number(m[1]), Number(m[2] || 0)] : [0, 0]; };
  const level = vnum(meta.about.spec_version);
  const notLater = f => f[0] < level[0] || (f[0] === level[0] && f[1] <= level[1]);
  const rows = P.filter(r => r.config_code === cfg.row_key && notLater(vnum(r.from_version)));
  const block = b => rows.filter(r => r.block === b);
  const settings = Object.fromEntries(block('settings').map(r => [r.row_key, r.attrs.value]));
  // the choices this tier cannot vary: a sheet that asks for another value is
  // refused, never silently ignored
  if (settings.key_order !== 'byte') throw httpError(501, 'settings.key_order ' + settings.key_order + ' is not implemented');
  if (settings.timestamps_in !== 'UTC') throw httpError(501, 'settings.timestamps_in ' + settings.timestamps_in + ' is not implemented');
  if (settings.retired_user !== 'refuse') throw httpError(501, 'settings.retired_user ' + settings.retired_user + ' is not implemented');
  // v16.4: the rules this tier has exactly ONE behaviour for, each declared by a row since
  // 16.4; a version before 16.4 carries none of these rows and is served as it shipped
  for (const [k, v] of Object.entries(ONE_BEHAVIOUR))
    if (k in settings && settings[k] !== v) throw httpError(501, 'settings.' + k + ' ' + settings[k] + ' is not implemented');
  for (const [k] of Object.entries(LIMITS))
    if (k in settings && !/^[1-9][0-9]*$/.test(String(settings[k]))) throw httpError(501, 'settings.' + k + ' is not a positive whole number');
  const nest = Object.fromEntries(block('entity_nesting').map(r => [r.row_key, r.attrs.value]));
  // v16.4 (found by the gate "every registered key is read"): these rows were registered as
  // implemented since 16.1-16.3, but no code looked at their VALUE, so a sheet asking for
  // another one would have been silently ignored. The tier has one behaviour for each; it
  // now refuses any other. Every shipped version declares exactly these values.
  for (const [b, m] of Object.entries(ONE_BEHAVIOUR_ROWS))
    for (const r of block(b))
      if (r.row_key in m && r.attrs.value !== m[r.row_key])
        throw httpError(501, b + '.' + r.row_key + ' ' + r.attrs.value + ' is not implemented');
  return { code: cfg.row_key, name: nm(cfg.attrs), settings, nest, rows, block };
}
//   entity_nesting.recursion         treeOf: an owner holds what it owns, as the notation nests
//   entity_nesting.orphan_owned      treeOf: an owned entity whose owner is unreadable is refused
//   entity_nesting.owned_rows_order  ownedOf: owned rows by key
//   entity_nesting.owned_key         ownedOf, writeAs: owned rows joined on the owner's key prefix
//   process_pages.subject_chooser    chooserOf: the subject's key, column by column
//   process_pages.subject_filter     chooserOf: the from-state, or subject_state_code
const ONE_BEHAVIOUR_ROWS = {
  entity_nesting: { recursion: 'follows_notation', orphan_owned: 'refuse', owned_rows_order: 'key',
                    owned_key: 'owner_key_prefix' },
  process_pages: { subject_chooser: 'key_cascade', subject_filter: 'from_state_or_subject_state_code' },
  // v17.3: the one context this tier has (contextOf); a version before 17.3 declares no row
  company_context: { context_column: 'company_code', default_company: 'first_by_default_order',
                     chosen_by: 'url_parameter_company', outside_the_person: 'refuse' },
};

// where this user reads each entity: the first schema, in name order, holding a
// readable relation of that name (public for the tier's own login), with what the
// user may do there. INSERT and UPDATE are granted PER COLUMN (state and
// system-written columns are withheld), so they are asked of ANY column: a
// table-level has_table_privilege would say "no" to a user who may write.
async function whereOf(c, meta) {
  const rel = (await c.query(`
    SELECT n.nspname AS schema, c.relname AS relation, c.oid,
           has_any_column_privilege(c.oid, 'SELECT') AS can_select,   -- v17.4: a column list
           has_any_column_privilege(c.oid, 'INSERT') AS can_insert,
           has_any_column_privilege(c.oid, 'UPDATE') AS can_update,
           has_table_privilege(c.oid, 'DELETE') AS can_delete
      FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
     WHERE (n.nspname = 'public' OR n.nspname LIKE 'role\\_%' OR n.nspname ~ '^co_[0-9]+_')
       AND c.relkind IN ('r', 'v', 'p') AND has_schema_privilege(n.oid, 'USAGE')
     ORDER BY n.nspname = 'public' DESC, n.nspname`)).rows.filter(r => inContext(c, r.schema));
  const where = {};
  // a user holding several roles reads an entity through several views; serve the one
  // that lets them do the most (a CLERK's view may insert where an AUDITOR's may not)
  const score = r => r.can_insert + r.can_update + r.can_delete;
  for (const r of rel) if (r.can_select && meta.entity[r.relation] &&
                           (!where[r.relation] || score(r) > score(where[r.relation]))) where[r.relation] = r;
  return where;
}
// v16.2, for the forms: what each column is (from meta) and what this user may write
// (has_column_privilege after SET ROLE: the grants decide, the page only follows)
async function formOf(c, meta, entity, rel) {
  const A = meta.attr[entity] || {};
  const w = (await c.query(`SELECT a.attname AS name,
        has_column_privilege(a.attrelid, a.attnum, 'INSERT') AS ins,
        has_column_privilege(a.attrelid, a.attnum, 'UPDATE') AS upd
      FROM pg_attribute a WHERE a.attrelid = $1::regclass AND a.attnum > 0 AND NOT a.attisdropped`, [rel])).rows;
  return {
    insert: w.filter(x => x.ins).map(x => x.name), update: w.filter(x => x.upd).map(x => x.name),
    fields: Object.fromEntries(Object.values(A).map(a => [a.attribute_name, {
      required: a.is_required, default: a.default_value, references: a.references_entity, is_key: a.is_key,
      model_type: a.model_type }])),
    state_columns: [...new Set(meta.states.filter(s => s.entity_name === entity).map(s => s.state_column))],
  };
}
// is a row in a frozen state of its entity? (meta.states, the model's own declaration)
function frozenOf(meta, entity, row) {
  return meta.states.some(s => s.entity_name === entity && s.is_frozen && row[s.state_column] != null &&
    String(row[s.state_column]).toUpperCase() === String(s.state_value).toUpperCase());
}
// the shortcuts a row carries (row_shortcuts): the privilege, and no frozen row or owner
function shortcutsOf(cfg, w, frozen) {
  const out = [];
  for (const s of cfg.block('row_shortcuts')) {
    if (!IMPLEMENTS.row_shortcuts.includes(s.row_key) || ['retire_instead', 'process'].includes(s.row_key)) continue;
    const may = s.attrs.shown_if === 'UPDATE' ? w.can_update : s.attrs.shown_if === 'DELETE' ? w.can_delete : false;
    const hidden = String(s.attrs.hidden_when || '').includes('row_frozen') && frozen;
    if (may && !hidden) out.push(s.row_key);
  }
  return out;
}

// ------------------------------------------------------------------ processes (v16.3)
// A process is a declared transition (a state column moved by an update) or a declared
// operation (its function). A person may run it when they hold its role - the group role
// {prefix}r_{role} (privilege_mapping) - and the database grants them the write: UPDATE of
// the state column, or EXECUTE of the function. Both are asked of the catalogue.
async function runnableOf(c, meta, where) {
  if (!c.alnasehUser || !meta.processes.length) return [];
  const out = [];
  for (const p of meta.processes) {
    const w = where[p.subject_entity];
    if (!w) continue;
    const role = c.alnasehPrefix + 'r_' + String(p.required_role_code || '').toLowerCase();
    const r = (await c.query(`SELECT
        (SELECT pg_has_role(current_user, oid, 'MEMBER') FROM pg_roles WHERE rolname = $1) AS holds,
        CASE WHEN $2::text IS NULL THEN has_function_privilege(to_regprocedure($3), 'EXECUTE')
             ELSE has_column_privilege($4::regclass, $2::text, 'UPDATE') END AS grant_ok`,
      [role, p.state_column, p.function_name ? 'public.' + p.function_name + '(text,text,jsonb)' : null,
       qi(w.schema) + '.' + qi(w.relation)])).rows[0];
    if (r.holds && r.grant_ok) out.push(p);
  }
  return out;
}
// the state a process's subject must be in (subject_state_code / the transition's from-state)
function subjectStateOf(meta, p) {
  return meta.states.find(s => s.entity_name === p.subject_entity && s.state_code === p.subject_state_code) || null;
}
function inState(row, st) {
  return !st || (row[st.state_column] != null && String(row[st.state_column]).toUpperCase() === String(st.state_value).toUpperCase());
}
// the chooser: the subject through its key, column by column, each list narrowed by the
// columns chosen before it and by the state the process starts from; then the
// parameters, each by its declared type, agreement, state and condition
async function chooserOf(c, version, ui, code, chosen) {
  const meta = await metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const cfg = configOf(meta, ui);
  if (!cfg.rows.some(r => r.block === 'process_pages')) throw httpError(404, 'this version declares no processes');
  if (!c.alnasehUser) throw httpError(400, 'a process is always run as a user (as=)');
  const where = await whereOf(c, meta);
  const p = (await runnableOf(c, meta, where)).find(x => x.process_code === code);
  if (!p) throw httpError(403, 'no such process, or this user may not run it: ' + code);
  const w = where[p.subject_entity];
  const rel = qi(w.schema) + '.' + qi(w.relation);
  const st = subjectStateOf(meta, p);
  const key = meta.entity[p.subject_entity].key_attributes;
  const A = meta.attr[p.subject_entity] || {};
  const TEXT = /^(text|character varying|varchar|char)/;
  const typeOf = async (r, col) => (await c.query(`SELECT format_type(atttypid, atttypmod) AS t FROM pg_attribute
      WHERE attrelid = $1::regclass AND attname = $2`, [r, col])).rows[0]?.t || '';
  const conds = [], args = [];
  if (st) { args.push(st.state_value); conds.push(`upper(${qi(st.state_column)}::text) = upper($${args.length})`); }
  const segments = [];
  let complete = true;
  for (const col of key) {
    const t = await typeOf(rel, col);
    const opts = (await c.query(`SELECT v FROM (SELECT DISTINCT ${qi(col)} AS v FROM ${rel}${conds.length ? ' WHERE ' + conds.join(' AND ') : ''}) d
        ORDER BY v${TEXT.test(t) ? ' COLLATE "C"' : ''} LIMIT ${limitOf(cfg, 'max_choices')}`, args)).rows.map(r => r.v);
    const val = chosen[col] ?? null;
    // the key's last column names the row itself ("Code" in its own list): show the entity's name
    const lab = col === key[key.length - 1] ? nm(meta.entity[p.subject_entity]) : A[col] ? nm(A[col]) : null;
    segments.push({ column: col, kind: 'key', label: lab, options: opts.map(String),
                    chosen: val });
    if (val === null || !opts.map(String).includes(String(val))) { complete = false; break; }
    args.push(String(val)); conds.push(`${qi(col)}::text = $${args.length}`);
  }
  let subjectRow = null;
  if (complete) {
    subjectRow = (await c.query(`SELECT * FROM ${rel} WHERE ${conds.join(' AND ')}`, args)).rows[0] || null;
    if (!subjectRow) complete = false;
  }
  const params = [];
  for (const pp of meta.process_params.filter(x => x.process_code === code)) {
    const item = { param_code: pp.param_code, name: nm(pp), type: pp.param_type, value_type: pp.value_type,
                   required: pp.is_required, segment: pp.is_subject_segment, repeats_per: pp.repeats_per,
                   options: null, rows: null, chosen: chosen[pp.param_code] ?? null };
    const target = pp.param_type === 'entity_key' ? pp.entity_name : pp.repeats_per;
    if (target && subjectRow) {
      // a declared condition reads through the person's own views, never a base table
      // v17.3: a company schema of a role (co_<n>_<role>) holds the company's views only; the role's shared
      // views (role_<role>) are read through too, so a condition naming a shared entity resolves
      const co_ = /^co_[0-9]+_(.+)$/.exec(w.schema);
      await c.query('SET LOCAL search_path TO ' + qi(w.schema) + (co_ ? ', ' + qi('role_' + co_[1]) : '') + ', pg_temp');
      const tw = where[target];
      if (tw) {
        const trel = qi(tw.schema) + '.' + qi(tw.relation);
        const tc = [], ta = [];
        for (const col of String(pp.agrees_on || '').split(',').map(s => s.trim()).filter(Boolean)) {
          ta.push(String(subjectRow[col])); tc.push(`candidate.${qi(col)}::text = $${ta.length}`);
        }
        const tst = pp.choose_state_code && meta.states.find(s => s.entity_name === target && s.state_code === pp.choose_state_code);
        if (tst) { ta.push(tst.state_value); tc.push(`upper(candidate.${qi(tst.state_column)}::text) = upper($${ta.length})`); }
        // the declared condition, over candidate and op_subject (operation_refusals' own spelling)
        const sk = key.map(k => { ta.push(String(subjectRow[k])); return `op_subject.${qi(k)}::text = $${ta.length}`; });
        if (pp.choose_condition) tc.push('(' + pp.choose_condition + ')');
        const tkey = meta.entity[target].key_attributes;
        const valCol = tkey.includes(pp.param_code) ? pp.param_code : tkey[tkey.length - 1];
        const rows = (await c.query(`SELECT candidate.* FROM ${trel} candidate, ${rel} op_subject
            WHERE ${[...sk, ...tc].join(' AND ')} ORDER BY candidate.${qi(valCol)} LIMIT ${limitOf(cfg, 'max_choices')}`, ta)).rows;
        // one entry per VALUE: the procedure keys a parameter by its value (two charts may share an account code)
        const seen = new Set();
        const list = rows.filter(r => !seen.has(String(r[valCol])) && seen.add(String(r[valCol])))
          .map(r => ({ value: String(r[valCol]), title: { ar: r.name_ar || String(r[valCol]), en: r.name_en || String(r[valCol]) } }));
        if (pp.repeats_per) item.rows = list; else item.options = list;
      }
    }
    params.push(item);
    if (pp.is_subject_segment) {
      const ok = item.options && item.chosen !== null && item.options.some(o => o.value === String(item.chosen));
      segments.push({ column: pp.param_code, kind: 'param', label: nm(pp), options: (item.options || []).map(o => o.value),
                      titles: item.options || [], chosen: item.chosen });
      if (!ok) complete = false;
    }
  }
  return { process: p.process_code, kind: p.kind, name: nm(p), subject_entity: p.subject_entity,
           produces: p.produces_entity, produces_name: p.produces_entity ? nm(meta.entity[p.produces_entity]) : null,
           subject_name: nm(meta.entity[p.subject_entity]), state: st ? { code: st.state_code, name: nm(st) } : null,
           segments, params: params.filter(x => !x.segment), complete,
           subject: complete ? p.subject_segments.map(s => String(s in (subjectRow || {}) && key.includes(s) ? subjectRow[s] : chosen[s])) : null };
}

// ------------------------------------------------------------------ documents (v16.5)
// presentation.report_documents declares what a produced document is: a document_entity row,
// its line_entity rows (owned by it), grouped by group_column into group_entity rows (the
// reports), filed by filed_by, laid out by line_order/depth/kind/items/amounts, headed by the
// column_entity rows. Everything is read through the PERSON's own views (whereOf).
function docRules(cfg) {
  const R = Object.fromEntries(cfg.block('report_documents').map(r => [r.row_key, r.attrs.value]));
  if (!Object.keys(R).length) return null;
  for (const k of IMPLEMENTS.report_documents) if (!(k in R)) throw httpError(501, 'report_documents.' + k + ' is not declared');
  if (R.groups_shown !== 'having_lines') throw httpError(501, 'report_documents.groups_shown ' + R.groups_shown + ' is not implemented');
  const [ordCol, ordDir] = String(R.runs_order).split(/\s+/);
  if (!['asc', 'desc'].includes(ordDir)) throw httpError(501, 'report_documents.runs_order ' + R.runs_order + ' is not implemented');
  const list = v => String(v || '').split(',').map(x => x.trim()).filter(Boolean);
  return { ...R, ordCol, ordDir, items: list(R.item_columns), amounts: list(R.amount_columns) };
}
const relOf = w => qi(w.schema) + '.' + qi(w.relation);
async function documentGroupsOf(c, meta, cfg, where) {
  const R = docRules(cfg);
  if (!R) return null;
  const wd = where[R.document_entity], wl = where[R.line_entity], wg = where[R.group_entity];
  if (!wd || !wl || !wg) return { document_entity: R.document_entity, rows: [] };   // not readable: no branch
  const gk = meta.entity[R.group_entity].key_attributes[0];
  const rows = (await c.query(`SELECT g.${qi(gk)}::text AS code, g.name_ar, g.name_en, g.${qi(R.filed_by)} IS NOT NULL AS filed
      FROM ${relOf(wg)} g WHERE EXISTS (SELECT 1 FROM ${relOf(wl)} l WHERE l.${qi(R.group_column)} = g.${qi(gk)})
     ORDER BY g.${qi(R.group_order)}, g.${qi(gk)} COLLATE "C"`)).rows;
  return { document_entity: R.document_entity,
           rows: rows.map(r => ({ code: r.code, name: { ar: r.name_ar, en: r.name_en }, filed: r.filed })) };
}
async function documentOf(c, version, ui, group, runKey) {
  const meta = await metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const cfg = configOf(meta, ui);
  const R = docRules(cfg);
  if (!R) throw httpError(404, 'this version declares no documents');
  const where = await whereOf(c, meta);
  const wd = where[R.document_entity], wl = where[R.line_entity], wg = where[R.group_entity];
  if (!wd || !wl || !wg) throw httpError(403, 'this user may not read ' + R.document_entity);
  const dk = meta.entity[R.document_entity].key_attributes;
  const gk = meta.entity[R.group_entity].key_attributes[0];
  const g = (await c.query(`SELECT * FROM ${relOf(wg)} WHERE ${qi(gk)}::text = $1`, [group])).rows[0];
  if (!g) throw httpError(404, 'no such ' + R.group_entity + ': ' + group);
  const runs = (await c.query(`SELECT d.* FROM ${relOf(wd)} d WHERE EXISTS (SELECT 1 FROM ${relOf(wl)} l
      WHERE ${dk.map(k => 'l.' + qi(k) + ' = d.' + qi(k)).join(' AND ')} AND l.${qi(R.group_column)}::text = $1)
     ORDER BY d.${qi(R.ordCol)} ${R.ordDir === 'desc' ? 'DESC' : 'ASC'}`, [group])).rows;
  const joiner = cfg.settings.key_joiner;
  const out = { group, name: { ar: g.name_ar, en: g.name_en }, document_entity: R.document_entity,
                runs: runs.map(r => ({ key: dk.map(k => String(r[k])), title: dk.map(k => r[k]).join(joiner) })),
                run: null, columns: [], lines: [] };
  const wc = where[R.column_entity];
  if (wc) {
    const ck = meta.entity[R.column_entity].key_attributes[0];
    out.columns = (await c.query(`SELECT * FROM ${relOf(wc)} WHERE ${qi(ck)}::text = $1 ORDER BY ${qi(R.column_order)}`,
                                 [group])).rows.map(x => ({ no: x[R.column_order], name: { ar: x.name_ar, en: x.name_en } }));
  }
  const key = Array.isArray(runKey) && runKey.length === dk.length ? runKey.map(String) : out.runs[0]?.key;
  if (!key) return out;
  out.run = key;
  // an item code that names an attribute of the model is shown by that attribute's name
  const attrName = code => { const a = meta.attributes.find(x => x.attribute_name === code); return a ? nm(a) : null; };
  out.lines = (await c.query(`SELECT * FROM ${relOf(wl)} WHERE ${dk.map((k, i) => qi(k) + '::text = $' + (i + 1)).join(' AND ')}
      AND ${qi(R.group_column)}::text = $${dk.length + 1} ORDER BY ${qi(R.line_order)}`, [...key, group])).rows
    .map(l => ({ kind: l[R.kind_column], items: R.items.map(x => l[x]), item_label: attrName(l[R.items[0]]),
                 name: { ar: l.name_ar, en: l.name_en }, depth: l[R.depth_column],
                 amounts: R.amounts.map(x => l[x]) }));
  return out;
}

// the tree a user sees: Entities first, an owner holding what it owns
async function treeOf(c, version, ui) {
  const meta = await metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const cfg = configOf(meta, ui);
  // where this user reads each entity: the first schema, in name order, holding a
  // readable relation of that name (public for the tier's own login)
  const where = await whereOf(c, meta);
  // the tier's own login owns public; a user reads through role views only
  const leaves = cfg.block('entity_leaves').filter(r => IMPLEMENTS.entity_leaves.includes(r.row_key))
    .sort((a, b) => a.attrs.leaf_order - b.attrs.leaf_order);
  const priv = { SELECT: 'can_select', INSERT: 'can_insert', UPDATE: 'can_update', DELETE: 'can_delete' };
  // v17.12: the actions editions place (presentation.edition_actions): under an entity the person READS (a node exists
  // only for a readable entity), shown on the hosted stack to a named person and on the device to anyone, as the
  // Export branch; an action whose edition's module is absent is not shown
  const acts = await editionActionsOf(cfg, c);
  const node = e => {
    const w = where[e.entity_name];
    const n = { entity: e.entity_name, name: nm(e), tree: e.tree_structure, owner: e.owner_entity,
                relation: w.schema + '.' + w.relation,
                leaves: leaves.filter(l => w[priv[l.attrs.shown_if_privilege]] && (c.alnasehUser || l.attrs.shown_if_privilege === 'SELECT'))
                  .map(l => ({ leaf: l.row_key, name: nm(l.attrs) })),
                children: [] };
    for (const a of acts) {
      if (a.where === 'entity_leaf') n.leaves.push({ leaf: 'edition:' + a.key, source: a.source, name: a.name });
      else (n.actions ||= []).push({ action: 'edition:' + a.key, source: a.source, name: a.name });
    }
    return n;
  };
  const nodes = {};
  for (const e of meta.entities) if (where[e.entity_name]) nodes[e.entity_name] = node(e);
  const top = [];
  const rowsUnder = cfg.nest.owned_rows_under_owner_row === 'yes';
  for (const e of meta.entities) {
    const n = nodes[e.entity_name];
    if (!n) continue;
    if (n.owner) {
      if (!nodes[n.owner] && cfg.nest.orphan_owned === 'refuse')
        throw httpError(500, `entity_nesting.orphan_owned: ${e.entity_name} is readable but its owner ${n.owner} is not`);
      if (cfg.nest.owned_under_owner === 'yes') { nodes[n.owner].children.push(n); continue; }
      if (cfg.nest.owned_under_owner === 'no') {       // v16.2: only under its owner's ROWS
        if (rowsUnder) (nodes[n.owner].owns ||= []).push({ entity: n.entity, name: n.name });
        continue;
      }
    }
    top.push(n);
  }
  const branches = cfg.block('tree_branches')
    .filter(b => IMPLEMENTS.tree_branches.includes(b.row_key) && !b.attrs.parent_branch_code)
    .sort((a, b) => a.attrs.branch_order - b.attrs.branch_order)
    .map(b => ({ branch: b.row_key, name: nm(b.attrs), children: b.row_key === 'entities' ? top : [] }));
  // v16.5: the Reports branch: a sub-branch per declared source (<document_entity>:financial|other),
  // each listing the groups (reports) this person may read that have a produced document
  const rep = branches.find(b => b.branch === 'reports');
  if (rep) {
    const subs = cfg.block('tree_branches')
      .filter(b => IMPLEMENTS.tree_branches.includes(b.row_key) && b.attrs.parent_branch_code === 'reports')
      .sort((a, b) => a.attrs.branch_order - b.attrs.branch_order);
    const groups = await documentGroupsOf(c, meta, cfg, where);
    rep.children = [];
    for (const sb of subs) {
      const [docEnt, filter] = String(sb.attrs.source || '').split(':');
      if (!groups || docEnt !== groups.document_entity || !['financial', 'other'].includes(filter))
        throw httpError(501, 'tree_branches.' + sb.row_key + ' source ' + sb.attrs.source + ' is not implemented');
      const kids = groups.rows.filter(g => (filter === 'financial') === g.filed)
        .map(g => ({ report: g.code, name: g.name, entity: 'report:' + g.code, children: [], leaves: [] }));
      if (kids.length) rep.children.push({ sub: sb.row_key, name: nm(sb.attrs), entity: 'sub:' + sb.row_key,
                                           children: kids, leaves: [] });
    }
    if (!rep.children.length) branches.splice(branches.indexOf(rep), 1);
  }
  // v16.3: the Operations branch lists the processes THIS person may run (none: no branch)
  const ops = branches.find(b => b.branch === 'operations');
  if (ops) {
    ops.children = (await runnableOf(c, meta, where)).map(p => ({ process: p.process_code, kind: p.kind,
      subject_entity: p.subject_entity, name: nm(p), entity: 'process:' + p.process_code, children: [], leaves: [] }));
    if (!ops.children.length) branches.splice(branches.indexOf(ops), 1);
  }
  // v17.9: the Export branch: a sub-branch per format (excel), and under it a leaf per export edition whose module is
  // present and declares the leaf (tree_branches source export:<edition>; export_<edition>.leafOf). Shown to a person
  // who reads something, or on the device, where everything may be exported (export_rules.scope_everything_on)
  const exp = branches.find(b => b.branch === 'export');
  if (exp) {
    const tb = cfg.block('tree_branches');
    const byOrder = (a, b) => a.attrs.branch_order - b.attrs.branch_order;
    const show = DB_ENGINE === 'pglite' || (!!c.alnasehUser && top.length > 0);
    exp.children = [];
    for (const sb of tb.filter(b => IMPLEMENTS.tree_branches.includes(b.row_key) && b.attrs.parent_branch_code === 'export').sort(byOrder)) {
      const kids = [];
      for (const lf of tb.filter(b => b.attrs.parent_branch_code === sb.row_key).sort(byOrder)) {
        const src = String(lf.attrs.source || '');
        if (!src.startsWith('export:')) throw httpError(501, 'tree_branches.' + lf.row_key + ' source ' + src + ' is not implemented');
        const mod = await exportModule(src.slice('export:'.length)).catch(() => null);
        const leaf = mod && mod.leafOf(cfg);
        if (leaf && leaf.row_key === lf.row_key)
          kids.push({ export: src.slice('export:'.length), name: nm(lf.attrs), entity: src, children: [], leaves: [] });
      }
      if (show && kids.length) exp.children.push({ sub: sb.row_key, name: nm(sb.attrs), entity: 'sub:' + sb.row_key, children: kids, leaves: [] });
    }
    if (!exp.children.length) branches.splice(branches.indexOf(exp), 1);
  }
  return { version, configuration: cfg.code, branches };
}

// ------------------------------------------------------------------ writes (v16.2)
// One request, one transaction, as the PERSON: SET LOCAL ROLE to their login, and
// app.actor bound to them (op_actor reads it when the session belongs to the
// database owner, which the tier's login is). The tier validates nothing about the
// domain: the database accepts or refuses, and the refusal is named from meta.rules.
// rehearse: the writes run, every deferred rule fires (SET CONSTRAINTS ALL
// IMMEDIATE, what COMMIT would run), then ROLLBACK. commit: the editor token.
const recent = new Map();             // bucket:address -> timestamps in the last minute (v17.9: by bucket)
let lastSweep = Date.now();
const CANDIDATE_HEADERS = ['x-forwarded-for', 'cf-connecting-ip', 'true-client-ip'];
// v17.10 (AU-1): the visitor's address, from the source tier.visitor_address names; the socket's when it is absent
function visitorOf(req) {
  const h = req.headers;
  let v = null;
  if (VISITOR_ADDRESS === 'cf_connecting_ip') v = h['cf-connecting-ip'];
  else if (VISITOR_ADDRESS === 'true_client_ip') v = h['true-client-ip'];
  else {
    const n = Number(VISITOR_ADDRESS.split(':')[1]);
    const xs = String(h['x-forwarded-for'] || '').split(',').map(x => x.trim()).filter(Boolean);
    v = xs.length >= n ? xs[xs.length - n] : null;
  }
  v = String(v || '').trim();
  return v ? { address: v, from: VISITOR_ADDRESS } : { address: String((req.socket && req.socket.remoteAddress) || ''), from: 'socket' };
}
// true when this visitor has used up its minute in this bucket; otherwise counts this request
function overLimit(req, perMinute, bucket = 'writes') {
  // a local proof run makes thousands of rehearsals: exempt ONLY outside production, from this machine, and only
  // when NO candidate header is sent (v17.10: a planted header of any kind is a visitor the proof is testing)
  if (process.env.NODE_ENV !== 'production' && process.env.PROOF_NO_RATE_LIMIT === '1' &&
      !CANDIDATE_HEADERS.some(k => req.headers[k]) &&
      /^(::1|127\.0\.0\.1|::ffff:127\.0\.0\.1)$/.test((req.socket && req.socket.remoteAddress) || '')) return false;
  const now = Date.now(), k = bucket + ':' + visitorOf(req).address;
  // v17.10 (AU-2, tier.visitor_forget_s): an address with nothing in its last minute is forgotten
  if (now - lastSweep >= VISITOR_FORGET_S * 1000) {
    for (const [key, ts] of recent) if (!ts.some(x => now - x < 60000)) recent.delete(key);
    lastSweep = now;
  }
  const t = (recent.get(k) || []).filter(x => now - x < 60000);
  if (t.length >= perMinute) return true;
  t.push(now); recent.set(k, t);
  return false;
}
function rateLimit(req, perMinute) {
  if (overLimit(req, perMinute, 'writes')) throw httpError(429, 'settings.rehearsals_per_minute: ' + perMinute + ' writes a minute from one visitor');
}
// v17.12: the declared edition actions this tier shows: where = entity_leaf or grid (anything else 501), source
// export:<edition> whose module is present; none on the hosted stack without a person (R-4 refuses earlier anyway)
async function editionActionsOf(cfg, c) {
  const out = [];
  if (DB_ENGINE !== 'pglite' && !c.alnasehUser) return out;
  for (const r of cfg.block('edition_actions')) {
    const where = String(r.attrs.where), src = String(r.attrs.source || '');
    if (!['entity_leaf', 'grid'].includes(where)) throw httpError(501, 'edition_actions.' + r.row_key + ' where ' + where + ' is not implemented');
    if (!/^export:[a-z]+$/.test(src)) throw httpError(501, 'edition_actions.' + r.row_key + ' source ' + src + ' is not implemented');
    if (!(await exportModule(src.slice('export:'.length)).catch(() => null))) continue;
    out.push({ key: r.row_key, where, source: src, name: nm(r.attrs) });
  }
  return out;
}
// v17.12: t.record, the one write an edition may make (presentation.edition_recorders: source, function, entity). A
// READ WRITE transaction as the tier's own login with app.actor bound to the person (as writes bind it), calling only
// a recorder function the version declares for THIS edition. Called by the edition after its read has returned (on
// PGlite a second connection inside a held one would wait on itself)
function recorderOf(version, cfg, edition, person) {
  return async (fn, values) => {
    const row = cfg.block('edition_recorders').find(r => String(r.attrs.source) === 'export:' + edition && String(r.attrs.function) === String(fn));
    if (!row || !/^op_recorder_[a-z0-9_]+$/.test(String(fn)))
      throw httpError(403, 'edition_recorders: ' + fn + ' is not a recorder export:' + edition + ' declares');
    // v17.13 (R-7): on the device a record may name nobody (its export of everything reads as no one; the log's actor
    // is then empty, which the log's own check allows for scope everything only); on the hosted stack, a person
    if (!person && DB_ENGINE !== 'pglite') throw httpError(400, 'a record is made as a person (as=)');
    const c = await poolFor(dbOf(version)).connect();
    try {
      await c.query('BEGIN');
      await c.query("SELECT set_config('app.actor', $1, true)", [person || '']);
      const r = await c.query('SELECT ' + qi(String(fn)) + '($1::jsonb) AS out', [JSON.stringify(values || {})]);
      await c.query('COMMIT');
      return r.rows[0].out;
    } catch (e) {
      await c.query('ROLLBACK').catch(() => {});
      throw e;
    } finally { c.release(); }
  };
}
// v17.9: the export editions, each its own module (src/export_<edition>.js), loaded when first asked for; an
// edition this tier does not carry is not found (a declared leaf without its module is simply not shown)
const EXPORT_MODULES = new Map();
async function exportModule(name) {
  if (!/^[a-z]+$/.test(name)) throw httpError(404, 'no such export edition');
  if (!EXPORT_MODULES.has(name)) EXPORT_MODULES.set(name, import('./export_' + name + '.js').catch(() => null));
  const m = await EXPORT_MODULES.get(name);
  if (!m) throw httpError(404, 'no such export edition: ' + name);
  return m;
}
function tokenOk(req) {
  const t = String(req.headers['x-editor-token'] || '');
  return !!EDITOR_TOKEN && t.length === EDITOR_TOKEN.length &&
    crypto.timingSafeEqual(Buffer.from(t), Buffer.from(EDITOR_TOKEN));
}
// v17.3 (F-17.3-10): a key that references a partitioned table is cloned by PostgreSQL once per company
// partition, with a numbered name (fk_x_1, fk_x_2 ...); a refusal by a clone is named by its ROOT's rule
async function rootConstraint(c, name) {
  if (!name) return name;
  const r = await c.query(`WITH RECURSIVE up AS (
      SELECT oid, conname, conparentid FROM pg_constraint WHERE conname = $1
      UNION ALL SELECT p.oid, p.conname, p.conparentid FROM pg_constraint p JOIN up ON p.oid = up.conparentid)
    SELECT conname FROM up WHERE conparentid = 0 ORDER BY conname = $1 DESC LIMIT 1`, [name]);
  return r.rows[0] ? r.rows[0].conname : name;
}
function refusalOf(meta, e) {
  // the rule's own name: a CHECK or trigger reports it; a not-null names its column
  let name = e.constraint || null;
  if (!name && e.code === '23502' && e.table && e.column) name = e.table + '_' + e.column + '_not_null';
  const fn = (/PL\/pgSQL function (?:public\.)?(\w+)\(/.exec(e.where || '') || [])[1] || null;
  const r = name && meta.rule[name];
  // v17.4: a record door's refusal (RECORD_NOT_PERMITTED ...) is a declared refusal, not a table's rule
  const gd = !r && name && (meta.process_refusals || []).find(x => !x.process_code && x.refusal_code === name);
  const kind = e.code === '42501' ? 'privilege' : r ? 'rule' : gd ? 'door' : name ? 'unmapped' : 'other';
  if (kind === 'unmapped') console.log('UNMAPPED constraint', name, e.code);   // logged, never shown raw
  return { kind, sqlstate: e.code, constraint: name, raised_in: fn,
           rule: r ? { kind: r.kind, entity: r.entity_name, attribute: r.attribute_name,
                       name: nm(r), message: { ar: r.message_ar, en: r.message_en } } : null,
           door: gd ? { code: name, name: nm(gd), message: { ar: e.detail || null, en: e.message } } : undefined,
           database_message: kind === 'other' || kind === 'privilege' ? e.message : undefined };
}
async function readBody(req, max) {
  let n = 0; const parts = [];
  for await (const ch of req) { n += ch.length; if (n > max) throw httpError(413, 'settings.max_body_bytes: the body is larger than ' + max + ' bytes'); parts.push(ch); }
  try { return JSON.parse(Buffer.concat(parts).toString('utf8') || '{}'); }
  catch { throw httpError(400, 'the body is not JSON'); }
}
// v17.4 (settings.writes_through = record_doors): a record is written through its door, as the person; the
// door decides who and which columns, and the table's own rules decide the rest
async function door(c, entity, action, key, values, company) {
  // an entity no role may write has no door: that is a privilege refusal, as a missing grant was
  const has = (await c.query('SELECT to_regprocedure($1) IS NOT NULL AS ok',
                             ['public.' + qi('op_record_' + entity) + '(text,jsonb,jsonb)'])).rows[0].ok;
  if (!has) throw Object.assign(new Error('no role may write ' + entity + ': it has no door'), { code: '42501' });
  // the company in context, for a write through a company's schema: the door keeps to its rows (SET LOCAL)
  await c.query("SELECT set_config('app.company', $1, true)", [company || '']);
  const r = await c.query(`SELECT public.${qi('op_record_' + entity)}($1, $2::jsonb, $3::jsonb) AS out`,
                          [action, key ? JSON.stringify(key) : null, values ? JSON.stringify(values) : null]);
  return r.rows[0].out;
}
async function writeAs(version, ui, req) {
  const meta = await metaOf(version);
  if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
  const cfg = configOf(meta, ui);
  if (!cfg.settings.write_mode) throw httpError(404, 'this version declares no writes');
  const body = await readBody(req, limitOf(cfg, 'max_body_bytes'));
  const mode = body.mode || cfg.settings.write_mode;
  if (!['rehearse', 'commit'].includes(mode)) throw httpError(400, 'mode is rehearse or commit');
  if (mode === 'commit' && cfg.settings.commit_requires === 'editor_token' && !tokenOk(req))
    throw httpError(403, 'settings.commit_requires: committing needs the editor token');
  // v17.5: a signed-in person commits as themself; without the site's assertion there is no such person
  if (!['editor_token', 'signed_in_person', undefined].includes(cfg.settings.commit_requires) ||
      (cfg.settings.commit_requires === 'signed_in_person' && cfg.settings.signs_in_by !== 'site_assertion'))
    throw httpError(501, 'settings.commit_requires ' + cfg.settings.commit_requires + ' is not implemented here');
  rateLimit(req, Number(cfg.settings.rehearsals_per_minute));
  const user = await personOf(version, ui, req, body.as);       // v17.5: settings.signs_in_by
  if (!user) throw httpError(400, 'a write is always made as a user (as=)');
  const actions = Array.isArray(body.actions) ? body.actions : [];
  const maxActions = limitOf(cfg, 'max_actions_per_write');
  if (!actions.length || actions.length > maxActions) throw httpError(400, 'settings.max_actions_per_write: 1 to ' + maxActions + ' actions');
  const m = manifests().find(x => x.version === version);
  if (!/^[A-Za-z0-9_.]+$/.test(user)) throw httpError(400, 'bad user');
  const c = await poolFor(dbOf(version)).connect();
  let released = false;
  const results = [];
  let at = -1;
  try {
    await c.query('BEGIN');
    const who = await c.query('SELECT rolcanlogin FROM pg_roles WHERE rolname = $1', [m.role_prefix + 'u_' + user]);
    if (!who.rows.length) throw httpError(404, 'no such user: ' + user);
    if (!who.rows[0].rolcanlogin) throw httpError(403, 'retired user: ' + user + ' may not sign in, so the tier does not act as them');
    await c.query("SELECT set_config('app.actor', $1, true)", [user]);   // the actor is the person
    c.alnasehCtx = await contextOf(c, meta, user, body.company ?? null);   // v17.3: the company context
    await c.query('SET LOCAL ROLE ' + qi(m.role_prefix + 'u_' + user));
    const visible = await entities(c);
    const where = await whereOf(c, meta);
    const doors = cfg.settings.writes_through === 'record_doors';      // v17.4
    let opRefused = null;
    for (at = 0; at < actions.length; at++) {
      const a = actions[at];
      if (a.action === 'run') {
        // v16.3: a declared process, as the person
        const p = meta.processes.find(x => x.process_code === a.process);
        if (!p) throw httpError(404, 'no such process: ' + a.process);
        const subj = Array.isArray(a.subject) ? a.subject.map(String) : null;
        if (!subj || subj.length !== p.subject_segments.length)
          throw httpError(400, 'the subject has ' + p.subject_segments.length + ' parts: ' + p.subject_segments.join(', '));
        if (p.kind === 'transition') {
          const w = where[p.subject_entity];
          if (!w) throw httpError(404, 'no such entity, or not visible to this user: ' + p.subject_entity);
          const rel2 = qi(w.schema) + '.' + qi(w.relation);
          const k2 = meta.entity[p.subject_entity].key_attributes;
          if (doors) {
            const out = await door(c, p.subject_entity, 'update', Object.fromEntries(k2.map((k, i) => [k, subj[i]])),
                                   { [p.state_column]: p.to_value },
                                   /^co_[0-9]+_/.test(w.schema) ? c.alnasehCtx?.company : null);
            results.push({ action: 'run', process: p.process_code, rows: [out.row] });
            continue;
          }
          const r = await c.query(`UPDATE ${rel2} SET ${qi(p.state_column)} = $1
              WHERE ${k2.map((k, i) => qi(k) + '::text = $' + (i + 2)).join(' AND ')} RETURNING *`, [p.to_value, ...subj]);
          if (!r.rowCount) throw httpError(404, 'no row of ' + p.subject_entity + ' has that key');
          results.push({ action: 'run', process: p.process_code, rows: r.rows });
        } else {
          const r = await c.query(`SELECT public.${qi(p.function_name)}($1, $2, $3::jsonb) AS out`,
                                  [subj.join('/'), user, JSON.stringify(Array.isArray(a.params) ? a.params : [])]);
          const out = r.rows[0].out;
          if (out.outcome === 'refused') {
            const d = meta.process_refusals.find(x => x.process_code === p.process_code && x.refusal_code === out.refusal_code)
              || meta.process_refusals.find(x => !x.process_code && x.refusal_code === out.refusal_code);
            opRefused = { kind: d ? 'operation' : 'unmapped', code: out.refusal_code, run_id: out.run_id,
                          name: d ? nm(d) : null, message: { ar: out.error_msg_ar, en: out.error_msg_en } };
            if (!d) console.log('UNMAPPED operation refusal', out.refusal_code);
            break;
          }
          results.push({ action: 'run', process: p.process_code, run_id: out.run_id, produced: out.produced,
                         entries: out.entries || [] });
        }
        continue;
      }
      const ent = visible.find(e => e.name === a.relation);
      if (!ent) throw httpError(404, 'no such entity, or not visible to this user: ' + a.relation);
      const me = meta.entity[ent.relation];
      if (!me) throw httpError(400, ent.relation + ' is not an entity of the model');
      const rel = qi(ent.schema) + '.' + qi(ent.relation);
      const all = (await c.query(`SELECT a.attname AS name, has_column_privilege(a.attrelid, a.attnum, 'SELECT') AS readable
          FROM pg_attribute a WHERE a.attrelid = $1::regclass AND a.attnum > 0 AND NOT a.attisdropped ORDER BY a.attnum`,
        [rel])).rows;
      const names = new Set(all.map(x => x.name));
      const ret = all.filter(x => x.readable).map(x => qi(x.name)).join(', ') || '1';
      const values = a.values || {}, key = a.key || {};
      for (const k of [...Object.keys(values), ...Object.keys(key)])
        if (!names.has(k)) throw httpError(400, ent.relation + ' has no column ' + k);
      const keyCols = me.key_attributes;
      const whereKey = (from) => keyCols.map((k, i) => qi(k) + '::text = $' + (from + i)).join(' AND ');
      if (doors) {
        // what the person may read of the row written: the view's readable columns
        const readable = new Set(all.filter(x => x.readable).map(x => x.name));
        const shown = row => row ? Object.fromEntries(Object.entries(row).filter(([k]) => readable.has(k))) : row;
        const vals = { ...values };
        const coCtx = /^co_[0-9]+_/.test(ent.schema) ? c.alnasehCtx?.company || null : null;   // the schema's company
        if (a.action === 'insert' && names.has('company_code') && vals.company_code === undefined &&
            /^co_[0-9]+_/.test(ent.schema) && c.alnasehCtx?.company) vals.company_code = c.alnasehCtx.company;
        if (a.action === 'insert') {
          const out = await door(c, ent.relation, 'insert', null, vals, coCtx);
          results.push({ action: 'insert', relation: a.relation, rows: [shown(out.row)] });
          continue;
        }
        if (keyCols.some(k => key[k] === undefined || key[k] === null)) throw httpError(400, 'the key is ' + keyCols.join(', '));
        const kj = Object.fromEntries(keyCols.map(k => [k, String(key[k])]));
        if (a.action === 'update') {
          for (const k of keyCols) if (k in vals && String(vals[k]) !== String(key[k]))
            throw httpError(400, 'a key names the row and is never edited: ' + k);
          const upd = Object.fromEntries(Object.entries(vals).filter(([k]) => !keyCols.includes(k)));
          if (!Object.keys(upd).length) throw httpError(400, 'nothing to update');
          const out = await door(c, ent.relation, 'update', kj, upd, coCtx);
          results.push({ action: 'update', relation: a.relation, rows: [shown(out.row)] });
          continue;
        }
        if (a.action !== 'delete') throw httpError(400, 'an action is insert, update or delete');
        // delete_order = row_then_owned: the row alone first; on 23503 its owned rows (deepest first, each
        // through ITS door, under its own delete privilege), then the row
        await c.query('SAVEPOINT alone');
        try {
          const out = await door(c, ent.relation, 'delete', kj, null, coCtx);
          await c.query('RELEASE SAVEPOINT alone');
          results.push({ action: 'delete', relation: a.relation, rows: [shown(out.row)], owned_deleted: 0 });
          continue;
        } catch (e0) {
          if (e0.code !== '23503' || !meta.owned[ent.relation]) throw e0;
          await c.query('ROLLBACK TO SAVEPOINT alone');
        }
        let ownedDeleted = 0;
        const cascadeDoors = async entName => {
          for (const o of meta.owned[entName] || []) {
            await cascadeDoors(o);
            ownedDeleted += (await door(c, o, 'delete_owned', kj, null, coCtx)).count;
          }
        };
        await cascadeDoors(ent.relation);
        const out = await door(c, ent.relation, 'delete', kj, null, coCtx);
        results.push({ action: 'delete', relation: a.relation, rows: [shown(out.row)], owned_deleted: ownedDeleted });
        continue;
      }
      if (a.action === 'insert') {
        const cols = Object.keys(values);
        const r = await c.query(cols.length
          ? `INSERT INTO ${rel} (${cols.map(qi).join(', ')}) VALUES (${cols.map((_, i) => '$' + (i + 1)).join(', ')}) RETURNING ${ret}`
          : `INSERT INTO ${rel} DEFAULT VALUES RETURNING ${ret}`, cols.map(k => values[k]));
        results.push({ action: 'insert', relation: a.relation, rows: r.rows });
      } else if (a.action === 'update' || a.action === 'delete') {
        if (keyCols.some(k => key[k] === undefined || key[k] === null)) throw httpError(400, 'the key is ' + keyCols.join(', '));
        const kv = keyCols.map(k => String(key[k]));
        if (a.action === 'update') {
          for (const k of keyCols) if (k in values && String(values[k]) !== String(key[k]))
            throw httpError(400, 'a key names the row and is never edited: ' + k);
          const cols = Object.keys(values).filter(k => !keyCols.includes(k));
          if (!cols.length) throw httpError(400, 'nothing to update');
          const r = await c.query(`UPDATE ${rel} SET ${cols.map((k, i) => qi(k) + ' = $' + (i + 1)).join(', ')} WHERE ${whereKey(cols.length + 1)} RETURNING ${ret}`,
            [...cols.map(k => values[k]), ...kv]);
          if (!r.rowCount) throw httpError(404, 'no row of ' + ent.relation + ' has that key');
          results.push({ action: 'update', relation: a.relation, rows: r.rows });
        } else {
          // the row's OWN rules first: delete it alone; when the database refuses only because
          // rows still point at it (23503), roll that back and delete the rows it owns first,
          // deepest first, joined on this row's key (owned_key = owner_key_prefix), then the row
          let ownedDeleted = 0;
          await c.query('SAVEPOINT alone');
          try {
            const r0 = await c.query(`DELETE FROM ${rel} WHERE ${whereKey(1)} RETURNING ${ret}`, kv);
            if (!r0.rowCount) throw httpError(404, 'no row of ' + ent.relation + ' has that key');
            await c.query('RELEASE SAVEPOINT alone');
            results.push({ action: 'delete', relation: a.relation, rows: r0.rows, owned_deleted: 0 });
            continue;
          } catch (e0) {
            if (e0.code !== '23503' || !meta.owned[ent.relation]) throw e0;
            await c.query('ROLLBACK TO SAVEPOINT alone');
          }
          const cascade = async (entName, depthKeyCols) => {
            for (const o of meta.owned[entName] || []) {
              await cascade(o, depthKeyCols);
              // the owned rows through the owner's own schema when the user has it there
              const same = (await c.query(`SELECT has_table_privilege(to_regclass($1), 'DELETE') AS ok`,
                                          [qi(ent.schema) + '.' + qi(o)]).catch(() => ({ rows: [{}] }))).rows[0];
              const w = same.ok ? { schema: ent.schema, relation: o } : where[o];
              if (!w) continue;          // not visible to this user: the database will say what follows
              const orel = qi(w.schema) + '.' + qi(w.relation);
              const r = await c.query(`DELETE FROM ${orel} WHERE ${depthKeyCols.map((k, i) => qi(k) + '::text = $' + (i + 1)).join(' AND ')}`, kv);
              ownedDeleted += r.rowCount;
            }
          };
          await cascade(ent.relation, keyCols);
          const r = await c.query(`DELETE FROM ${rel} WHERE ${whereKey(1)} RETURNING ${ret}`, kv);
          if (!r.rowCount) throw httpError(404, 'no row of ' + ent.relation + ' has that key');
          results.push({ action: 'delete', relation: a.relation, rows: r.rows, owned_deleted: ownedDeleted });
        }
      } else throw httpError(400, 'an action is insert, update or delete');
    }
    const refusedAt = opRefused ? at : -1;
    at = -1;
    await c.query('SET CONSTRAINTS ALL IMMEDIATE');     // every deferred rule, now
    await c.query(mode === 'commit' ? 'COMMIT' : 'ROLLBACK');
    // an operation refuses by RETURNING: its refused run is audited, and a commit keeps that row
    if (opRefused) return { outcome: 'refused', mode, committed: mode === 'commit', at: refusedAt,
                            refusal: opRefused, results };
    return { outcome: 'accepted', mode, committed: mode === 'commit', results };
  } catch (e) {
    await c.query('ROLLBACK').catch(() => {});
    if (e.constraint) e.constraint = await rootConstraint(c, e.constraint).catch(() => e.constraint);   // v17.3
    // v17.0: give the connection back before asking anything else (see asUser)
    c.release();
    released = true;
    if (e.status) throw e;
    if (!e.code) throw e;
    const refusal = refusalOf(meta, e);
    // row_shortcuts.retire_instead: a delete refused because rows still point at it,
    // when the user may set is_active
    let retire = false;
    const a = actions[at];
    // "rows still point at it": a foreign key, or a rule of ANOTHER entity that reads this row
    const elsewhere = refusal.rule && refusal.rule.entity !== String(a?.relation || '').split('.').pop();
    if (a && a.action === 'delete' && (e.code === '23503' || elsewhere)) {
      const c2 = await poolFor(dbOf(version)).connect();
      try {
        await c2.query('BEGIN READ ONLY');
        await c2.query('SET LOCAL ROLE ' + qi(m.role_prefix + 'u_' + user));
        retire = (await c2.query(`SELECT bool_or(has_column_privilege(a.attrelid, a.attnum, 'UPDATE')) AS ok
            FROM pg_attribute a WHERE a.attrelid = $1::regclass AND a.attname = 'is_active'`,
          [a.relation.split('.').map(qi).join('.')])).rows[0].ok === true;
        await c2.query('ROLLBACK');
      } catch { retire = false; } finally { c2.release(); }
    }
    return { outcome: 'refused', mode, committed: false, at, refusal, retire_instead: retire };
  } finally { if (!released) c.release(); }
}

async function versions() {
  const exist = new Set(await DB.listDatabases(DB_PREFIX));
  const out = [];
  for (const m of manifests()) {
    const db = dbOf(m.version);
    let applied = null;
    if (exist.has(db)) {
      applied = (await poolFor(db).query(
        'SELECT file, outcome, detail, applied_at FROM _provision ORDER BY applied_at, file')
        .catch(() => ({ rows: [] }))).rows;
    }
    out.push({ version: m.version, database: db, exists: exist.has(db), source: m.source,
               role_prefix: m.role_prefix, built_at: m.built_at,
               provisioning: provisionState.get(m.version) || null, applied });
  }
  return out;
}

// ------------------------------------------------------------------ http
function httpError(status, message) { const e = new Error(message); e.status = status; return e; }
// CORS as a fixed ALLOWLIST, as learnactively-api does: an incoming Origin is
// tested against it and never reflected otherwise. The ERP pages live on
// learnactively.com/al_naseh_erp/; the tier's own page is same-origin and needs none.
const ORIGINS = (process.env.CORS_ORIGINS ||
  'https://learnactively.com,https://www.learnactively.com').split(',').map(s => s.trim());
if (process.env.NODE_ENV !== 'production') ORIGINS.push('http://localhost:8787', 'http://127.0.0.1:8787');
function send(res, status, body, type = 'application/json; charset=utf-8', extra = {}) {
  const data = type.startsWith('application/json') ? JSON.stringify(body, null, 1) : body;
  const h = { 'content-type': type, 'cache-control': 'no-store', vary: 'Origin', ...extra };
  const origin = res.alnasehOrigin;
  if (origin && ORIGINS.includes(origin)) {
    h['access-control-allow-origin'] = origin;
    h['access-control-allow-headers'] = 'authorization, content-type, x-editor-token, x-site-assertion';   // v17.5
    h['access-control-allow-methods'] = 'GET, POST, OPTIONS';
  }
  res.writeHead(status, h);
  res.end(data);
}
function admin(req) {
  const t = (req.headers.authorization || '').replace(/^Bearer /, '');
  if (!ADMIN_TOKEN || t.length !== ADMIN_TOKEN.length ||
      !crypto.timingSafeEqual(Buffer.from(t), Buffer.from(ADMIN_TOKEN))) {
    throw httpError(401, 'admin token required');
  }
}
const STATIC = { '/': 'index.html', '/index.html': 'index.html', '/app.js': 'app.js',
                 '/style.css': 'style.css' };
const MIME = { html: 'text/html; charset=utf-8', js: 'text/javascript; charset=utf-8',
               css: 'text/css; charset=utf-8', json: 'application/json; charset=utf-8', sql: 'text/plain; charset=utf-8',
               wasm: 'application/wasm', data: 'application/octet-stream', map: 'application/json; charset=utf-8' };
// v17.7: the in-browser edition (public/local/), served from an ALLOWLIST under /edition/: the page, the
// tier's modules, the edition's version files (its manifest's) and PGlite's browser build - read-only bytes
const PGLITE_DIST = 'node_modules/@electric-sql/pglite/dist/';
const EDITION_SENT = new Map();      // v17.8: rel -> { mtime, raw, gz, etag }, read and compressed once
function editionFile(rel) {
  if (!/^[A-Za-z0-9_.@/-]+$/.test(rel) || rel.includes('..')) return null;     // '@': node_modules/@electric-sql
  if (/^public\/(app\.js|style\.css|local\/[a-z_]+\.(js|html|json)|export\/[a-z_]+\.js)$/.test(rel)) return rel;   // v17.9: export/
  if (/^src\/(server\.js|db\.js|fingerprint\.js|fingerprint\.json|export_[a-z]+\.js)$/.test(rel)) return rel;      // v17.9: export_<e>
  if (rel.startsWith(PGLITE_DIST) && /^(fs\/)?[A-Za-z0-9_.-]+\.(js|wasm|data)$/.test(rel.slice(PGLITE_DIST.length))) return rel;
  let ed;
  try { ed = JSON.parse(fs.readFileSync(path.join(ROOT, 'public', 'local', 'edition.json'), 'utf8')); } catch { return null; }
  const man = 'versions/' + ed.version + '/manifest.json';
  if (rel === man) return rel;
  const m = JSON.parse(fs.readFileSync(path.join(ROOT, man), 'utf8'));
  return m.files.some(f => (f.path || 'versions/' + ed.version + '/' + f.file) === rel) ? rel : null;
}

async function route(req, res) {
  const u = new URL(req.url, 'http://x');
  const parts = u.pathname.split('/').filter(Boolean).map(decodeURIComponent);
  const asNamed = u.searchParams.get('as') || null;
  const company = u.searchParams.get('company');      // v17.3: the company context (company_context.chosen_by)
  if (req.method === 'OPTIONS') return send(res, 204, '', 'text/plain');
  // v17.9: the export editions' page modules, by pattern (public/export/<name>.js)
  if (req.method === 'GET' && /^\/export\/[a-z_]+\.js$/.test(u.pathname)) {
    const f = path.join(ROOT, 'public', u.pathname.slice(1));
    if (!fs.existsSync(f)) throw httpError(404, 'no such file');
    return send(res, 200, fs.readFileSync(f, 'utf8'), MIME.js);
  }
  if (req.method === 'GET' && STATIC[u.pathname]) {
    const f = STATIC[u.pathname];
    return send(res, 200, fs.readFileSync(path.join(ROOT, 'public', f), 'utf8'),
                MIME[f.split('.').pop()]);
  }
  if (req.method === 'GET' && u.pathname.startsWith('/edition/')) {
    const rel = editionFile(u.pathname.slice('/edition/'.length));
    const full = rel && path.join(ROOT, rel);
    if (!full || !fs.existsSync(full)) throw httpError(404, 'not a file of the in-browser edition');
    const ext = rel.split('.').pop();
    // the bytes as they are (send() would re-encode a JSON file), never executed here; v17.8: gzipped when the
    // browser accepts it, with an ETag (a later visit revalidates: 304), read and compressed once per file
    const mtime = fs.statSync(full).mtimeMs;
    let e = EDITION_SENT.get(rel);
    if (!e || e.mtime !== mtime) {
      const raw = fs.readFileSync(full);
      const { gzipSync } = await import('node:zlib');
      e = { mtime, raw, gz: gzipSync(raw, { level: 9 }),
            etag: '"' + crypto.createHash('sha256').update(raw).digest('hex').slice(0, 32) + '"' };
      EDITION_SENT.set(rel, e);
    }
    const head = { 'content-type': MIME[ext] || 'application/octet-stream', etag: e.etag, vary: 'accept-encoding',
                   'cache-control': rel.startsWith(PGLITE_DIST) ? 'public, max-age=86400' : 'public, max-age=300' };
    const asked = String(req.headers['if-none-match'] || '').split(',').map(x => x.trim().replace(/^W\//, ''));
    if (asked.includes(e.etag)) { res.writeHead(304, head); return res.end(); }
    const gz = /\bgzip\b/.test(String(req.headers['accept-encoding'] || ''));
    res.writeHead(200, gz ? { ...head, 'content-encoding': 'gzip' } : head);
    return res.end(gz ? e.gz : e.raw);
  }
  if (u.pathname === '/healthz') {
    const r = await DB.version().then(v => ({ v }), e => ({ error: e.message }));
    // v17.10 (tier.health_waits_for = boot_provisioning): until the boot loop has finished every declared version
    // (each ready or failed), or health_wait_cap_s has passed, the instance is not healthy, so Render keeps the old
    // instance serving; after that it never follows provisioning again (a later re-provision answers 503 per version)
    const waiting = !BOOT.done && Date.now() - BOOT.started < HEALTH_WAIT_CAP_S * 1000;
    return send(res, r.error || waiting ? 503 : 200, { ok: !r.error && !waiting, database: r.v || r.error,
                                                       provisioning: waiting ? 'boot' : 'done',
                                                       commit: (process.env.RENDER_GIT_COMMIT || 'local').slice(0, 7) });
  }
  if (parts[0] === 'api' && parts[1] === '1') {
    const [, , version, what, name] = parts;
    if (!version) {
      const inst = await DB.instance();
      return send(res, 200, { contract: 1, instance: inst, tier: TIER_FACTS(),
                              versions: await versions() });
    }
    dbOf(version);
    if (!what) {
      const v = (await versions()).find(x => x.version === version);
      if (!v) throw httpError(404, 'undeclared version');
      return send(res, 200, v);
    }
    // v17.10 (R-5, tier.serves_version_when = ready): ONE guard before anything reads the version's database. An
    // undeclared version is not found (its database is never named); a version not ready answers 503 from the
    // in-memory provisioning state, never from a database read
    if (!manifests().some(x => x.version === version)) throw httpError(404, 'undeclared version');
    if (!readyOf(version)) {
      const st = provisionState.get(version) || { state: 'not_started', steps: [] };
      return send(res, 503, { error: 'version ' + version + ' is not ready', version, state: st.state, steps: st.steps },
                  undefined, { 'retry-after': '10' });
    }
    const ui = u.searchParams.get('ui') || null;
    const as = ['tree', 'process', 'document', 'owned', 'entities', 'operations', 'export'].includes(what)
      ? await personOf(version, ui, req, asNamed) : asNamed;          // v17.5: settings.signs_in_by
    if (PERSON_ROUTES.includes(what) && !as && DB_ENGINE !== 'pglite')
      throw httpError(400, 'tier.reads_without_person: ' + READS_WITHOUT_PERSON + '; name a person (as=)');
    if (what === 'presentation' && req.method === 'GET') {
      const meta = await metaOf(version);
      if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
      const cfg = configOf(meta, ui);
      const blocks = {};
      for (const r of cfg.rows) (blocks[r.block] ||= []).push({ key: r.row_key, ...r.attrs,
                                                                 read_by: r.read_by });
      return send(res, 200, { version, about: meta.about, configuration: cfg.code, name: cfg.name,
                              blocks, tier_implements: IMPLEMENTS });
    }
    if (what === 'names' && req.method === 'GET') {
      const meta = await metaOf(version);
      if (!meta) throw httpError(404, 'version ' + version + ' carries no names (no meta schema)');
      return send(res, 200, { entities: meta.entities, attributes: meta.attributes, rules: meta.rules });
    }
    if (what === 'tree' && req.method === 'GET')
      return send(res, 200, await asUser(version, as, async c => ({ ...(await treeOf(c, version, ui)), context: contextOut(c) }), company));
    if (what === 'process' && req.method === 'GET' && name) {
      let chosen;
      try { chosen = JSON.parse(u.searchParams.get('chosen') || '{}'); } catch { throw httpError(400, 'chosen is a JSON object'); }
      return send(res, 200, await asUser(version, as, c => chooserOf(c, version, ui, name, chosen || {}), company));
    }
    if (what === 'document' && req.method === 'GET' && name) {
      let run;
      try { run = JSON.parse(u.searchParams.get('run') || 'null'); } catch { throw httpError(400, 'run is a JSON array'); }
      return send(res, 200, await asUser(version, as, c => documentOf(c, version, ui, name, run), company));
    }
    if (what === 'owned' && req.method === 'GET' && name) {
      let key;
      try { key = JSON.parse(u.searchParams.get('key') || 'null'); } catch { throw httpError(400, 'key is a JSON array'); }
      return send(res, 200, await asUser(version, as, c => ownedOf(c, version, ui, name, key), company));
    }
    if (what === 'write' && req.method === 'POST') return send(res, 200, await writeAs(version, ui, req));
    if (what === 'users' && req.method === 'GET') return send(res, 200, await users(version));
    if (what === 'entities' && req.method === 'GET' && !name)
      return send(res, 200, await asUser(version, as, entities, company));
    if (what === 'entities' && req.method === 'GET') {
      const meta = await metaOf(version);
      const cfg = meta ? configOf(meta, ui) : null;
      const max = cfg ? Number(cfg.settings.max_page_size) : 1000;   // settings.max_page_size
      const limit = Math.min(Math.max(Number(u.searchParams.get('limit') || 100), 1), max);
      const offset = Math.max(Number(u.searchParams.get('offset') || 0), 0);
      return send(res, 200, await asUser(version, as, c => rowsOf(c, name, limit, offset, meta, cfg), company));
    }
    if (what === 'operations' && req.method === 'GET' && !name)
      return send(res, 200, await asUser(version, as, operations, company));
    // v17.9: an export edition (src/export_<edition>.js, declared by its sheet); ?preview=1: the counts and the limit
    if (what === 'export' && req.method === 'POST' && name) {
      const mod = await exportModule(name);
      const meta = await metaOf(version);
      const body = await readBody(req, meta ? limitOf(configOf(meta, ui), 'max_body_bytes') : LIMITS.max_body_bytes);
      // v17.11: ?preview=offer also answers what the panel may offer (Basic 2's columns, kinds and conditions)
      const pv = u.searchParams.get('preview');
      const t = { version, ui, person: as, company, body, req, engine: DB_ENGINE, httpError, metaOf, configOf, whereOf,
                  asUser, qi, nm, overLimit, offer: pv === 'offer',
                  // v17.12: the edition's one write, only through a recorder its sheet declares
                  record: meta ? recorderOf(version, configOf(meta, ui), name, as) : null };
      return send(res, 200, pv === '1' || pv === 'offer' ? await mod.preview(t) : await mod.handle(t));
    }
    // v17.2: what the database IS, as hashes (src/fingerprint.js); read as the tier's own login,
    // because it describes every table - and holds nothing but counts and md5s
    if (what === 'fingerprint' && req.method === 'GET' && !name) {
      const except = (u.searchParams.get('except') || '').split(',').map(s => s.trim()).filter(Boolean);
      exceptArray(except);
      const c = await poolFor(dbOf(version)).connect();
      try { return send(res, 200, { version, ...(await fingerprint(c, except)) }); } finally { c.release(); }
    }
  }
  // v17.10 (AU-1): what the edge sent and the address the limiter uses, for the operator (behind the admin token)
  if (parts[0] === 'admin' && parts[1] === 'visitor' && !parts[2] && req.method === 'GET') {
    admin(req);
    const vis = visitorOf(req);
    return send(res, 200, { visitor_address: VISITOR_ADDRESS, key: vis.address, from: vis.from,
                            headers: Object.fromEntries(CANDIDATE_HEADERS.map(k => [k, req.headers[k] || null])),
                            socket: (req.socket && req.socket.remoteAddress) || null, visitors_remembered: recent.size });
  }
  if (parts[0] === 'admin' && parts[1] === 'versions' && parts[3] === 'provision' &&
      req.method === 'POST') {
    admin(req);
    const m = manifests().find(x => x.version === parts[2]);
    if (!m) throw httpError(404, 'undeclared version');
    return send(res, 200, await provision(m));
  }
  throw httpError(404, 'no such route');
}

http.createServer((req, res) => {
  res.alnasehOrigin = req.headers.origin || null;
  // v17.9: a declared refusal (an export edition's) goes with its code, names and messages
  route(req, res).catch(e => send(res, e.status || 500, e.refusal ? { error: e.message, refusal: e.refusal } : { error: e.message }));
}).listen(PORT, () => {
  console.log(`alnaseh-edu-api on :${PORT}, databases ${DB_PREFIX}<version>`);
  // provisioning is idempotent: a declared version gets its database and files once
  (async () => { for (const m of manifests()) {
    const st = await provision(m);
    console.log(m.version, st.state, st.steps.join(' | '));
  } BOOT.done = true; console.log('boot provisioning done'); })();
});
