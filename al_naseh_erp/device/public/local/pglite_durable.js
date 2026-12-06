// v17.8 (decisions_17_8.md D-17.8-2; platform_mapping.in_browser_edition saves_to_device = at_every_commit).
// PGlite exactly as the tier's db.js creates it, with ONE difference: how its database is saved to IndexedDB.
// PGlite saves after EVERY statement and waits for the save; that made the first load twice as long. Here:
//   - every save goes through ONE queue: never two at once (two concurrent saves of the same file system
//     collide: Emscripten's ErrnoError), and saves requested while one is waiting are served by that one;
//   - a statement that WRITES ROWS returns only once a save that began after it has finished: a COMMIT of a
//     transaction that was not READ ONLY, or an INSERT, UPDATE, DELETE or MERGE outside a transaction (the
//     tier's record of each provisioned file, _provision, is one);
//   - after any other statement the save is requested and NOT awaited (batched, in the background). Those are
//     reads, and the tier's start-up statements, which it repeats at every start (CREATE TABLE IF NOT EXISTS
//     _provision; GRANT each role TO CURRENT_USER): awaiting them cost 15 s of a first load (measured 4 Dec).
// So what a person commits is on the device before the commit answers, as before. And the page gets a turn
// at least every 100 ms of statements, so the loading steps and their timer can be drawn (the tier's
// provisioning never yields to the browser by itself: its awaits resolve at once). The tier (src/db.js) is
// unchanged: the import map answers '@electric-sql/pglite' with this module.
import * as real from '../../node_modules/@electric-sql/pglite/dist/index.js';
export * from '../../node_modules/@electric-sql/pglite/dist/index.js';

const ROW_WRITES = /^(INSERT|UPDATE|DELETE|MERGE)\b/;
const turn = () => new Promise(res => setTimeout(res, 0));

export class PGlite extends real.PGlite {
  static async create(dataDir, options = {}) {
    const db = await real.PGlite.create(dataDir, options);
    if (!db.fs || typeof db.fs.syncToFs !== 'function') return db;        // in memory: nothing to save
    let running = null, queued = null;
    // v17.10 (F-17.10-4, found by the proof's parity of the two stacks, run 3): a save that fails is tried once more
    // (a background save runs beside the statements by design; a file the database removes while the save reads the
    // folder makes it fail, and is gone the second time), and the NEXT save waits for the running one whatever its
    // outcome. 17.8 chained the next save with .then, so one failed background save failed the commit that came
    // after it: the commit was in the database but the person got an error, and the save that would have kept it
    // never ran (lost at the next reload).
    const attempt = () => db.fs.syncToFs().catch(() => db.fs.syncToFs());
    // a save that STARTS after this call: the one already queued, or a new one after the one running
    const save = () => {
      if (queued) return queued;
      queued = (running || Promise.resolve()).catch(() => {}).then(() => {
        queued = null;
        running = attempt().finally(() => { running = null; });
        return running;
      });
      return queued;
    };
    const background = () => { save().catch(e => console.warn('pglite: a background save failed', e)); };
    db.syncToFs = async () => { background(); };   // what PGlite calls after each statement: batched, not awaited
    let readOnly = false, lastTurn = performance.now();
    const saved = f => async (sql, ...rest) => {
      const s = typeof sql === 'string' ? sql.trim().toUpperCase() : '';
      if (/^(BEGIN|START\s+TRANSACTION)\b/.test(s)) readOnly = /\bREAD\s+ONLY\b/.test(s);
      if (typeof sql === 'string' && sql.length > 10000) {
        // a provisioning file is about to run (seconds, in one call): say which, and let the page draw it first;
        // boot.js matches the opening text to the manifest's files (the tier holds its one connection for the
        // whole provisioning, so the page cannot ask the tier how far it is)
        globalThis.dispatchEvent(new CustomEvent('alnaseh-script', { detail: sql.slice(0, 200) }));
        await turn();
      }
      const r = await f.call(db, sql, ...rest);
      if (!db.isInTransaction() && (/^COMMIT\b/.test(s) ? !readOnly : ROW_WRITES.test(s))) await save();
      if (performance.now() - lastTurn > 100) { await turn(); lastTurn = performance.now(); }
      return r;
    };
    db.query = saved(db.query);
    db.exec = saved(db.exec);
    return db;
  }
}
