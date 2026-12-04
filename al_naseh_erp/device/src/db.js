// v17.0: the tier's database engines behind ONE interface, so the same tier core can stand on
// PostgreSQL (the hosted three-tier stack) or on PGlite (PostgreSQL compiled to WebAssembly,
// the engine of the in-browser edition, 17.7).
//
//   engine.pool(database)     -> { query(sql, params), connect() -> client { query, release } }
//   engine.databaseExists(db), engine.createDatabase(db), engine.listDatabases(prefix)
//   engine.version(), engine.instance()
//
// A query result is { rows, rowCount }, values as node-postgres gives them: int8 and numeric as
// TEXT, date and timestamps as TEXT (a DATE is text, not an instant), json parsed. An error
// carries code, constraint, table, column, where, detail. Both engines answer alike; the parity
// harness (tools/parity_17_0.py) is what proves it.
import pg from 'pg';

// a DATE is text, not an instant: never let the driver move it through a timezone
for (const oid of [1082, 1114, 1184]) pg.types.setTypeParser(oid, v => v);

// ------------------------------------------------------------------ PostgreSQL (hosted)
export function postgresEngine({ url, poolMax, idleCloseS, statementTimeoutS, idleInTransactionS, applicationName }) {
  const base = new URL(url);
  const useSsl = /sslmode=require/.test(url) || /\.render\.com$/.test(base.hostname);
  const urlFor = database => { const u = new URL(url); u.pathname = '/' + database; u.search = ''; return u.toString(); };
  const pools = new Map();
  const pool = (database, max = poolMax) => {
    if (!pools.has(database)) {
      pools.set(database, new pg.Pool({
        connectionString: urlFor(database), max, idleTimeoutMillis: idleCloseS * 1000,
        application_name: applicationName,
        // the contract gives every timestamptz in UTC, whatever the server's TimeZone
        options: '-c TimeZone=UTC',
        statement_timeout: statementTimeoutS * 1000,
        idle_in_transaction_session_timeout: idleInTransactionS * 1000,
        ssl: useSsl ? { rejectUnauthorized: false } : undefined,
      }));
    }
    return pools.get(database);
  };
  // the instance's own database: used ONLY to list and create version databases
  const home = () => pool(base.pathname.slice(1), 1);
  return {
    name: 'postgres',
    pool,
    databaseExists: async db => (await home().query('SELECT 1 FROM pg_database WHERE datname = $1', [db])).rows.length > 0,
    createDatabase: async db => { await home().query('CREATE DATABASE ' + db); },   // name checked by the caller
    physicalName: async db => db,
    listDatabases: async prefix => (await home().query('SELECT datname FROM pg_database WHERE datname LIKE $1',
                                                       [prefix.replace(/_/g, '\\_') + '%'])).rows.map(r => r.datname),
    version: async () => (await home().query('SELECT version() AS v')).rows[0].v,
    instance: async () => (await home().query(`SELECT current_setting('server_version') AS server_version,
          current_user AS login, r.rolsuper AS superuser, r.rolcreatedb AS createdb,
          r.rolcreaterole AS createrole,
          current_setting('max_connections')::int AS max_connections,
          (SELECT count(*)::int FROM pg_stat_activity) AS connections_in_use,
          (SELECT count(*)::int FROM pg_stat_activity
            WHERE application_name = '${applicationName.replace(/'/g, "''")}') AS connections_ours
          FROM pg_roles r WHERE r.rolname = current_user`)).rows[0],
  };
}

// ------------------------------------------------------------------ PGlite (in-browser engine)
// One PGlite instance per version database (in memory, or under dataDir); ONE backend each, so
// connections are QUEUED: a transaction is never interleaved with another request's statements.
// A connection that waits longer than waitS fails loudly - a nested connection inside a held one
// would otherwise wait forever.
export async function pgliteEngine({ dataDir = null, waitS = 30 } = {}) {
  const { PGlite } = await import('@electric-sql/pglite');
  const path = await import('node:path');
  const fs = await import('node:fs');
  // node-postgres' text forms: int8 (20) and numeric (1700) as text, dates and timestamps as text
  const asText = v => v;
  const parsers = { 20: asText, 1700: asText, 1082: asText, 1114: asText, 1184: asText };
  const dbs = new Map();          // name -> { db, queue: Promise, held: boolean }
  const open = async name => {
    if (!dbs.has(name)) {
      const where = dataDir ? path.join(dataDir, name) : undefined;
      if (where) fs.mkdirSync(where, { recursive: true });
      const db = await PGlite.create(where, { parsers });
      await db.exec("SET TimeZone TO 'UTC'");
      dbs.set(name, { db, tail: Promise.resolve() });
    }
    return dbs.get(name);
  };
  const shape = r => ({ rows: r.rows || [], rowCount: r.affectedRows ?? (r.rows || []).length, fields: r.fields });
  const run = async (db, sql, params) => {
    if (params === undefined) {                       // a script (provisioning) or a statement without parameters
      const rs = await db.exec(sql);
      return shape(rs[rs.length - 1] || {});
    }
    return shape(await db.query(sql, params));
  };
  // a FIFO lock per database
  const acquire = async entry => {
    let release;
    const mine = new Promise(r => { release = r; });
    const before = entry.tail;
    entry.tail = before.then(() => mine);
    let timer;
    try {
      await Promise.race([before, new Promise((_, no) => {
        timer = setTimeout(() => no(new Error('pglite: a connection waited over ' + waitS + ' s (a connection opened inside a held one?)')), waitS * 1000);
      })]);
    } catch (err) {
      before.then(release);         // give the slot back when its turn comes: the queue must not stall
      throw err;
    } finally { clearTimeout(timer); }
    return release;
  };
  const pool = database => ({
    query: async (sql, params) => {
      const e = await open(database);
      const release = await acquire(e);
      try { return await run(e.db, sql, params); } finally { release(); }
    },
    connect: async () => {
      const e = await open(database);
      const release = await acquire(e);
      let done = false;
      return {
        query: (sql, params) => run(e.db, sql, params),
        release: () => { if (!done) { done = true; release(); } },
      };
    },
  });
  return {
    name: 'pglite',
    pool,
    databaseExists: async db => dbs.has(db) || (dataDir ? fs.existsSync(path.join(dataDir, db, 'PG_VERSION')) : false),
    createDatabase: async db => { await open(db); },
    // every PGlite instance is ONE database, whatever the tier calls it
    physicalName: async db => (await (await open(db)).db.query('SELECT current_database() AS d')).rows[0].d,
    listDatabases: async prefix => {
      const names = new Set([...dbs.keys()]);
      if (dataDir && fs.existsSync(dataDir)) for (const n of fs.readdirSync(dataDir)) names.add(n);
      return [...names].filter(n => n.startsWith(prefix));
    },
    version: async () => {
      const e = await open('__pglite_home');
      return (await e.db.query('SELECT version() AS v')).rows[0].v;
    },
    // declared differences (v17 package I.4): one backend, no connection budget, the device's own user
    instance: async () => {
      const e = await open('__pglite_home');
      const v = (await e.db.query("SELECT current_setting('server_version') AS server_version, current_user AS login"))
        .rows[0];
      return { ...v, superuser: true, createdb: true, createrole: true, max_connections: 1,
               connections_in_use: 1, connections_ours: 1, engine: 'pglite' };
    },
  };
}
