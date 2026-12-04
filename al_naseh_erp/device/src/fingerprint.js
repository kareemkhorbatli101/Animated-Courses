// v17.2: a database's fingerprint - every table's rows and every part of its schema as a count and
// an md5, by the queries in fingerprint.json (the proofs read the same file: tools/fingerprint.py).
// A database migrated on Render equals one built from nothing when their fingerprints are equal.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const Q = JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'fingerprint.json'), 'utf8'));
const IDENT = /^[a-z_][a-z0-9_]*$/;
const qi = s => '"' + String(s).replaceAll('"', '""') + '"';

export function exceptArray(names) {
  for (const n of names) if (!IDENT.test(n)) throw Object.assign(new Error('except: not a column name: ' + n), { status: 400 });
  return 'ARRAY[' + names.map(n => "'" + n + "'").join(', ') + ']::text[]';
}

export async function fingerprint(c, except) {
  const ex = exceptArray(except);
  const tables = {};
  for (const t of (await c.query(Q.tables)).rows) {
    // function replacements: a string replacement would read $' and $& in the text as patterns (found in 17.3)
    const r = (await c.query(Q.rows.replace('{EXCEPT}', () => ex)
      .replace('{TABLE}', () => qi(t.table_schema) + '.' + qi(t.table_name)))).rows[0];
    tables[t.table_schema + '.' + t.table_name] = { rows: Number(r.n), md5: r.h };
  }
  const schema = {};
  for (const [k, part] of Object.entries(Q.schema)) {
    const r = (await c.query(Q.schema_hash.replace('{PART}', () => part))).rows[0];
    schema[k] = { n: Number(r.n), md5: r.h };
  }
  return { except, tables, schema };
}
