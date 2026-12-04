// v17.7: the in-browser edition (decisions_17_7.md). The SAME tier (src/server.js, unchanged) starts inside
// this page on PGlite, its database kept in this browser (IndexedDB); the SAME page (public/app.js) is drawn
// over it, every /api/1 call answered here and never sent anywhere. A badge always says where the data is.
//
//   edition.json   which version this edition carries, and the words of the loading steps (written by
//                  tools/make_local_edition.py from the workbook)
//   the files      the version's manifest and every file it names, fetched once and checked by the tier's
//                  own sha256 check, then provisioned by the tier's own provisioning (_provision)
//
// v17.8 (decisions_17_8.md; in_browser_edition while_loading = named_steps): the first visit downloads about
// 10 MB and builds the database, which takes a minute or so; the page names each step, with the time so far,
// and shows any failure ON the page, naming what failed. 17.7 showed a single "…" and wrote failures to the
// console only, so a visitor saw nothing (the operator's report of 4 December 2026).
import { FILES, Buffer, request } from './shims.js';

// the words this module reads (presentation.ui_words read_by 'edition'); make_local_edition.py refuses an
// edition.json whose words differ from these
export const IMPLEMENTS = {
  ui_words: ['load_files', 'load_engine', 'load_building', 'load_opening', 'load_first_visit', 'load_failed',
             'load_step', 'load_seconds'],
};

const BASE = new URL('../../', import.meta.url);           // the tier's root: src/, versions/, migrations/
const at = p => new URL(p, BASE).toString();
const $ = id => document.getElementById(id);
const t0 = performance.now();
let words = null, step = null, detail = '';

// what the page says now: the step's words in both languages, the step count, the time so far
function show() {
  if (!words || !step) return;
  const secs = Math.round((performance.now() - t0) / 1000);
  for (const lang of ['ar', 'en']) {
    const w = k => (words[k] || {})[lang] || k;
    const el = $('boot_' + lang);
    if (el) el.textContent = w(step) + (detail ? ' — ' + w('load_step') + ' ' + detail : '') + ' (' + secs + ' ' + w('load_seconds') + ')';
  }
}
const say = (k, d = '') => { step = k; detail = d; show(); };
const ticker = setInterval(show, 500);
// a failure is shown on the page, naming what failed; the words may be missing if edition.json itself failed
function failed(err) {
  clearInterval(ticker);
  const box = $('boot');
  if (box) box.classList.add('stopped');
  for (const lang of ['ar', 'en']) {
    const el = $('boot_' + lang);
    if (el) { el.classList.add('failed'); el.textContent = words ? words.load_failed[lang] : ''; }
  }
  const pre = $('boot_error');
  const what = err && (err.message || err.name) || String(err);
  if (pre) { pre.hidden = false; pre.textContent = (step ? '[' + step + (detail ? ' ' + detail : '') + '] ' : '') + what; }
  window.ALNASEH_FAILED = what;
}

const text = async p => { const r = await fetch(at(p)); if (!r.ok) throw new Error(p + ': HTTP ' + r.status); return r.text(); };

try {
  const ed = JSON.parse(await text('public/local/edition.json'));
  words = ed.ui_words;                                     // presentation.ui_words, read_by 'edition'
  for (const lang of ['ar', 'en']) { const n = $('boot_note_' + lang); if (n) n.textContent = words.load_first_visit[lang]; }
  // the device's own commit key: this browser's data is this person's; the page's commit uses it as the
  // editor token (settings.commit_requires = editor_token, unchanged)
  let key = localStorage.getItem('alnaseh_device_key');
  if (!key) {
    key = [...crypto.getRandomValues(new Uint8Array(24))].map(b => b.toString(16).padStart(2, '0')).join('');
    localStorage.setItem('alnaseh_device_key', key);
  }
  sessionStorage.setItem('alnaseh_editor_token', key);
  globalThis.process = { env: { DB_ENGINE: 'pglite', PGLITE_DIR: 'idb://' + ed.idb_prefix, DB_PREFIX: ed.db_prefix,
                                NODE_ENV: 'production', EDITOR_TOKEN: key, ADMIN_TOKEN: '', CORS_ORIGINS: '' } };
  globalThis.Buffer = Buffer;

  say('load_files');
  FILES.set('/app/src/fingerprint.json', await text('src/fingerprint.json'));
  const manifest = await text('versions/' + ed.version + '/manifest.json');
  FILES.set('/app/versions/' + ed.version + '/manifest.json', manifest);
  const files = JSON.parse(manifest).files;
  for (const [i, f] of files.entries()) {
    const p = f.path || 'versions/' + ed.version + '/' + f.file;
    say('load_files', (i + 1) + ' / ' + files.length);
    FILES.set('/app/' + p, await text(p));
  }
  // which file the tier is applying now: the engine's adapter (pglite_durable.js) announces each script as it
  // starts; the tier applies them in the manifest's order, after replacing a placeholder further in
  const opening = files.map(f => FILES.get('/app/' + (f.path || 'versions/' + ed.version + '/' + f.file)).slice(0, 200)
                                     .split('__VERSION_DATABASE__')[0]);
  addEventListener('alnaseh-script', e => {
    const i = opening.findIndex(o => o && e.detail.startsWith(o));
    if (i >= 0) say('load_building', (i + 1) + ' / ' + files.length);
  });
  say('load_engine');
  await import('../../src/server.js');                     // the tier: it provisions the version on start

  // the page's requests to /api/1 go to the tier in this page
  const realFetch = window.fetch.bind(window);
  window.fetch = async (u, o = {}) => {
    const s = String(u);
    if (!s.startsWith('local:')) return realFetch(u, o);
    const r = await request(o.method || 'GET', s.slice('local:'.length), o.headers || {}, o.body ?? null);
    return new Response([204, 304].includes(r.status) ? null : r.body, { status: r.status, headers: r.headers });
  };
  window.ALNASEH_API = 'local:';
  window.ALNASEH_LOCAL = { request, edition: ed };

  // wait for the version to be provisioned (the first visit builds it, file by file; a later one finds it in
  // IndexedDB): the step count is the tier's own provisioning steps, one per manifest file
  for (let i = 0; ; i++) {
    const r = await request('GET', '/api/1/');
    const v = (JSON.parse(r.body).versions || []).find(x => x.version === ed.version);
    const st = v && v.provisioning && v.provisioning.state;
    if (st === 'ready') break;
    if (st === 'failed') throw new Error(v.provisioning.steps.join(' | '));
    const done = ((v && v.provisioning && v.provisioning.steps) || []).filter(s => /: (applied|earlier)/.test(s)).length;
    say(st ? 'load_building' : 'load_engine', st ? Math.min(done + 1, files.length) + ' / ' + files.length : '');
    if (i > 3000) throw new Error('provisioning did not finish');
    await new Promise(res => setTimeout(res, 200));
  }
  say('load_opening');
  if (!location.hash) location.hash = '#/' + ed.version;
  await import('../app.js');
  clearInterval(ticker);
  const box = $('boot');
  if (box) box.remove();
  window.ALNASEH_READY = true;
} catch (err) {
  failed(err);
}
