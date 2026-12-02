// The generic page. It knows the contract (/api/1/...), never the ERP: every
// entity, column and user it shows comes from the tier, which got it from the
// database's catalogue. The address bar holds the state: #/<version>/<entity>?as=<user>
const API = (window.ALNASEH_API || '') + '/api/1';
const $ = id => document.getElementById(id);
const PAGE = 100;

async function get(path) {
  const r = await fetch(API + path);
  const body = await r.json();
  if (!r.ok) throw new Error(body.error || r.statusText);
  return body;
}
function state() {
  const [path, query] = location.hash.replace(/^#\/?/, '').split('?');
  const [version, entity] = path.split('/').map(decodeURIComponent);
  const q = new URLSearchParams(query || '');
  return { version, entity, as: q.get('as') || '', offset: Number(q.get('offset') || 0) };
}
function go(s) {
  const q = new URLSearchParams();
  if (s.as) q.set('as', s.as);
  if (s.offset) q.set('offset', s.offset);
  location.hash = '#/' + [s.version, s.entity].filter(Boolean).map(encodeURIComponent).join('/') +
                  (q.toString() ? '?' + q : '');
}
const qs = s => s.as ? '?as=' + encodeURIComponent(s.as) : '';
function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) k === 'text' ? (e.textContent = v) : e.setAttribute(k, v);
  for (const k of kids) e.append(k);
  return e;
}
const say = (msg, bad) => { $('status').textContent = msg; $('status').className = bad ? 'bad' : ''; };

let loaded = { version: null, as: null };

async function render() {
  const s = state();
  try {
    if (!s.version) {
      const meta = await get('');
      const ready = meta.versions.filter(v => v.exists);
      if (!ready.length) return say('No version database exists yet: ' + JSON.stringify(meta.versions), true);
      return go({ version: ready[ready.length - 1].version });
    }
    if (loaded.version !== s.version || loaded.as !== s.as) {
      const meta = await get('');
      const i = meta.instance;
      $('instance').textContent = `PostgreSQL ${i.server_version} · login ${i.login}`;
      $('version').replaceChildren(...meta.versions.map(v =>
        el('option', { value: v.version, text: `${v.version}${v.exists ? '' : ' (no database)'}` })));
      $('version').value = s.version;
      const users = await get('/' + s.version + '/users').catch(() => []);
      $('as').replaceChildren(el('option', { value: '', text: "the tier's own login" }),
        ...users.map(u => el('option', { value: u.user_code,
          text: u.user_code + (u.tier_may_act_as ? '' : ' (tier may not act as)') })));
      $('as').value = s.as;
      const ents = await get('/' + s.version + '/entities' + qs(s));
      const items = [];
      let schema = null;
      for (const e of ents) {
        if (e.schema !== schema) { schema = e.schema; items.push(el('li', { class: 'schema', text: schema })); }
        const a = el('a', { href: '#/' + s.version + '/' + e.name + (s.as ? '?as=' + s.as : ''),
                            class: e.readable ? '' : 'locked', text: e.relation });
        items.push(el('li', { 'data-name': e.name }, a));
      }
      $('entities').replaceChildren(...items);
      if (!ents.length) say('This user may enter no schema at all.', true);
      loaded = { version: s.version, as: s.as };
      applyFilter();
    }
    for (const li of $('entities').children) li.classList.toggle('on', li.dataset.name === s.entity);
    if (!s.entity) { $('grid').replaceChildren(); $('pager').replaceChildren();
                     return say('Choose an entity on the left.'); }
    say('Loading ' + s.entity + ' …');
    const sep = s.as ? '&' : '?';
    const d = await get(`/${s.version}/entities/${encodeURIComponent(s.entity)}${qs(s)}${sep}limit=${PAGE}&offset=${s.offset}`);
    say(`${d.entity}: ${d.total} rows${d.withheld_columns.length ? ' · withheld from this user: ' +
        d.withheld_columns.join(', ') : ''}${s.as ? ' · read as ' + s.as : ''}`);
    const head = el('tr', {}, ...d.columns.map(c => el('th', { title: c.type, text: c.name })));
    const body = d.rows.map(r => el('tr', {}, ...d.columns.map(c => {
      const v = r[c.name];
      return el('td', { dir: 'auto', class: v === null ? 'null' : '',
                        text: v === null ? '—' : typeof v === 'object' ? JSON.stringify(v) : String(v) });
    })));
    $('grid').replaceChildren(el('table', {}, el('thead', {}, head), el('tbody', {}, ...body)));
    const pages = [];
    if (s.offset > 0) pages.push(el('a', { href: '#', text: '‹ previous', 'data-o': Math.max(s.offset - PAGE, 0) }));
    pages.push(el('span', { text: ` rows ${d.total ? s.offset + 1 : 0}–${s.offset + d.rows.length} of ${d.total} ` }));
    if (s.offset + d.rows.length < d.total) pages.push(el('a', { href: '#', text: 'next ›', 'data-o': s.offset + PAGE }));
    $('pager').replaceChildren(...pages);
  } catch (e) { say(e.message, true); $('grid').replaceChildren(); }
}
function applyFilter() {
  const f = $('filter').value.toLowerCase();
  for (const li of $('entities').children) if (li.dataset.name) li.hidden = !li.dataset.name.includes(f);
}
$('pager').addEventListener('click', e => {
  if (e.target.dataset.o === undefined) return;
  e.preventDefault(); go({ ...state(), offset: Number(e.target.dataset.o) });
});
$('version').addEventListener('change', () => go({ version: $('version').value, as: '' }));
$('as').addEventListener('change', () => go({ ...state(), as: $('as').value, offset: 0 }));
$('filter').addEventListener('input', applyFilter);
addEventListener('hashchange', render);
render();
