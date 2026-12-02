// The ERP's main page on learnactively.com. It knows the tier's contract
// (/api/1), never the ERP: the version, the facts and every entity listed come
// from the tier. No storage keys, no course runtime.
const API = window.ALNASEH_API + '/api/1';
const $ = id => document.getElementById(id);
const el = (tag, attrs = {}, ...kids) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) k === 'text' ? (e.textContent = v) : e.setAttribute(k, v);
  e.append(...kids);
  return e;
};
async function get(path) {
  const r = await fetch(API + path);
  const body = await r.json();
  if (!r.ok) throw new Error(body.error || r.statusText);
  return body;
}
const fact = (k, v, cls = '') => [el('dt', { text: k }), el('dd', { text: v, class: cls })];

try {
  const meta = await get('');
  const ready = meta.versions.filter(v => v.exists);
  const v = ready[ready.length - 1];
  const i = meta.instance;
  $('facts').replaceChildren(
    ...fact('status', v ? 'running' : 'no version database yet', v ? 'ok' : 'bad'),
    ...fact('version', v ? `${v.version} — ${v.source}` : '—'),
    ...fact('database', `PostgreSQL ${i.server_version}`),
    ...fact('connections', `${i.connections_in_use} of ${i.max_connections} on the shared server, ${i.connections_ours} ours`),
    ...(v?.applied || []).map(a => fact('loaded ' + a.file, a.outcome + (a.detail ? ': ' + a.detail : ''),
                                        a.outcome === 'applied' ? '' : 'bad')).flat());
  if (!v) throw new Error('no version database exists yet');
  $('vname').textContent = v.version;
  $('currencies').href = `entity.html#/${v.version}/public.currencies`;
  const ents = await get(`/${v.version}/entities`);
  const groups = new Map();
  for (const e of ents) (groups.get(e.schema) || groups.set(e.schema, []).get(e.schema)).push(e);
  $('schemas').replaceChildren(...[...groups].map(([schema, list]) =>
    el('section', {}, el('h3', { text: schema }), el('ul', {}, ...list.map(e =>
      el('li', {}, el('a', { href: `entity.html#/${v.version}/${e.name}`, text: e.relation })))))));
} catch (e) {
  $('facts').replaceChildren(...fact('status', 'the ERP did not answer: ' + e.message, 'bad'));
}
