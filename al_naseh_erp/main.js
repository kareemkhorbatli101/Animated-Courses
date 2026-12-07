// The ERP's main page on learnactively.com. It knows the tier's contract
// (/api/1), never the ERP: the version, the facts and every entity listed come
// from the tier. No storage keys, no course runtime.
// v16.1: a version with names lists its entities by NAME, as a tree (an owner
// holding what it owns); a version without names lists its relations.
// v17.12 (R-4): the list is the MODEL's (/names: every entity, by name), never a reading as the tier's own login; which
// entities a person reads is shown on the ERP page once they choose who they read as.
const API = window.ALNASEH_API + '/api/1';
const $ = id => document.getElementById(id);
const el = (tag, attrs = {}, ...kids) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) k === 'text' ? (e.textContent = v) : e.setAttribute(k, v);
  e.append(...kids.filter(k => k !== null && k !== undefined));
  return e;
};
async function get(path) {
  const r = await fetch(API + path);
  const body = await r.json();
  if (!r.ok) { const e = new Error(body.error || r.statusText); e.status = r.status; throw e; }
  return body;
}
const fact = (k, v, cls = '') => [el('dt', { text: k }), el('dd', { text: v, class: cls })];

// v17.10 (page_facts.newest_version = highest_ready): the fact this page sets, compared with the sheet by the proof
window.ALNASEH_PAGE_FACTS = { newest_version: 'highest_ready' };
try {
  const meta = await get('');
  // the tier lists versions in numeric order (17.10); the newest is the last one READY, never one still provisioning
  const ready = meta.versions.filter(v => v.provisioning && v.provisioning.state === 'ready');
  const v = ready[ready.length - 1];
  const i = meta.instance;
  $('facts').replaceChildren(
    ...fact('status', v ? 'running' : 'no version ready yet', v ? 'ok' : 'bad'),
    ...fact('version', v ? `${v.version} — ${v.source}` : '—'),
    ...fact('database', `PostgreSQL ${i.server_version}`),
    ...fact('connections', `${i.connections_in_use} of ${i.max_connections} on the shared server, ${i.connections_ours} ours`),
    ...(v?.applied || []).map(a => fact('loaded ' + a.file, a.outcome + (a.detail ? ': ' + a.detail : ''),
                                        a.outcome === 'applied' ? '' : 'bad')).flat());
  if (!v) throw new Error('no version is ready yet');
  $('vname').textContent = v.version;
  $('open').href = `entity.html#/${v.version}?lang=ar`;
  $('open_en').href = `entity.html#/${v.version}?lang=en`;
  const P = await get(`/${v.version}/presentation`).catch(e => { if (e.status === 404) return null; throw e; });
  if (P) {
    $('config').textContent = `· ${P.name.en} (${P.configuration})`;
    const names = await get(`/${v.version}/names`);
    const ents = [...names.entities].sort((a, b) => a.display_order - b.display_order);
    const nm = e => ({ ar: e.display_name_ar, en: e.display_name_en });
    const item = e => el('li', {},
      el('a', { href: `entity.html#/${v.version}/${e.entity_name}?lang=ar`, text: nm(e).ar }),
      el('span', { class: 'en', text: ' · ' }),
      el('a', { href: `entity.html#/${v.version}/${e.entity_name}?lang=en`, class: 'en', text: nm(e).en }),
      // v16.2: an owned entity opens with + under each row of its owner
      ents.some(o => o.owner_entity === e.entity_name) ? el('ul', {}, ...ents.filter(o => o.owner_entity === e.entity_name)
        .map(o => el('li', { class: 'en' }, nm(o).ar + ' · ' + nm(o).en + '  (+)'))) : null);
    $('tree').replaceChildren(...ents.filter(e => !e.owner_entity).map(item));
  } else {
    // a version without names: nothing is read as the tier's own login (v17.12); the ERP page lists its relations to a person
    $('tree').replaceChildren(el('li', { text: 'this version carries no names: open the ERP page and choose a person' }));
  }
} catch (e) {
  $('facts').replaceChildren(...fact('status', 'the ERP did not answer: ' + e.message, 'bad'));
}
