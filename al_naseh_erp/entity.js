// The generic page. It knows the contract (/api/1/...), never the ERP: every
// entity, column, name and user it shows comes from the tier, which got it from
// the database (the catalogue, and since v16.1 the `meta` schema of names and
// the configuration `simple_alnaseh`).
// The address bar holds the state: #/<version>/<entity>?as=<user>&lang=ar|en&tech=1&offset=
//
// v16.1: a version with names gets the TREE (Entities, an owner holding what it
// owns, a Show All leaf per entity), Arabic first and right to left, and no
// identifier on screen unless technical names are switched on. A version without
// names (the spike's v16) keeps the plain list of relations.

// The configuration rows THIS PAGE implements (read_by 'page' in the
// presentation sheet). prove_v16_1.py compares it with the sheet both ways.
export const IMPLEMENTS = {
  settings: ['default_locale', 'page_size', 'empty_value', 'nav_side', 'technical_names'],
  entity_nesting: ['owners_collapsed'],
  ui_words: ['product', 'version', 'read_as', 'tier_login', 'filter', 'language_name',
             'technical_names', 'rows', 'of', 'previous', 'next', 'loading', 'choose',
             'withheld', 'nothing_readable', 'retired'],
};

const API = (window.ALNASEH_API || '') + '/api/1';
const $ = id => document.getElementById(id);

async function get(path) {
  const r = await fetch(API + path);
  const body = await r.json();
  if (!r.ok) { const e = new Error(body.error || r.statusText); e.status = r.status; throw e; }
  return body;
}
function state() {
  const [path, query] = location.hash.replace(/^#\/?/, '').split('?');
  const [version, entity] = path.split('/').map(decodeURIComponent);
  const q = new URLSearchParams(query || '');
  return { version, entity, as: q.get('as') || '', lang: q.get('lang') || '',
           tech: q.get('tech') || '', offset: Number(q.get('offset') || 0) };
}
function hashOf(s) {
  const q = new URLSearchParams();
  for (const k of ['as', 'lang', 'tech']) if (s[k]) q.set(k, s[k]);
  if (s.offset) q.set('offset', s.offset);
  return '#/' + [s.version, s.entity].filter(Boolean).map(encodeURIComponent).join('/') +
         (q.toString() ? '?' + q : '');
}
const go = s => { location.hash = hashOf(s); };
function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === undefined || v === null || v === false) continue;
    k === 'text' ? (e.textContent = v) : e.setAttribute(k, v === true ? '' : v);
  }
  for (const k of kids) if (k !== null && k !== undefined) e.append(k);
  return e;
}
const say = (msg, bad) => { $('status').textContent = msg; $('status').className = bad ? 'bad' : ''; };

// ---------------------------------------------------------------- the configuration
let P = null;                 // /presentation of the current version, or null (no names)
let loaded = { version: null, as: null };
let tree = null;              // /tree for (version, as)
const open = new Set();       // expanded tree nodes
const setting = k => P.blocks.settings.find(r => r.key === k)?.value;
const lang = s => (s.lang === 'ar' || s.lang === 'en') ? s.lang : (P ? setting('default_locale') : 'en');
const techOn = s => s.tech ? s.tech === '1' : (P ? setting('technical_names') === 'on' : true);
const W = (word, s) => {      // a screen word in the page's language
  const r = P && P.blocks.ui_words.find(x => x.key === word);
  return r ? r['display_name_' + lang(s)] : word;
};
const N = (nm, s) => nm ? nm[lang(s)] : '';

function applyFrame(s) {
  const L = lang(s);
  document.documentElement.lang = L;
  document.documentElement.dir = L === 'ar' ? 'rtl' : 'ltr';
  document.body.classList.toggle('nav-end', !!P && setting('nav_side') === 'end');
  document.body.classList.toggle('tech', techOn(s));
  if (!P) return;
  for (const [id, word] of [['l_product', 'product'], ['l_version', 'version'],
                            ['l_read_as', 'read_as'], ['l_tech', 'technical_names']])
    if ($(id)) $(id).textContent = W(word, s);
  $('filter').placeholder = W('filter', s);
  const other = L === 'ar' ? 'en' : 'ar';
  const ln = P.blocks.ui_words.find(x => x.key === 'language_name');
  $('lang').textContent = ln['display_name_' + other];
  $('lang').hidden = false;
  $('tech').checked = techOn(s);
  $('techbox').hidden = false;
  document.title = W('product', s);
}

// ---------------------------------------------------------------- the tree
function entityNode(n, s, depth) {
  const isOwner = n.children.length > 0;
  // entity_nesting.owners_collapsed: an owner starts closed; so does every entity
  // node, except the path to the entity on screen
  const id = 'e:' + n.entity;
  const expanded = open.has(id);
  const label = el('span', { class: 'name', text: N(n.name, s) },
                   techOn(s) ? el('span', { class: 'ident', text: ' ' + n.relation }) : null);
  const head = el('div', { class: 'node' + (s.entity === n.entity ? ' on' : ''), 'data-toggle': id },
                  el('span', { class: 'twisty', text: expanded ? '▾' : '▸' }), label,
                  isOwner ? el('span', { class: 'count', text: ' ' + n.children.length }) : null);
  const li = el('li', { 'data-match': (N(n.name, s) + ' ' + n.entity).toLowerCase() }, head);
  if (expanded) {
    const kids = el('ul', {});
    for (const l of n.leaves)
      kids.append(el('li', { class: 'leaf' + (s.entity === n.entity ? ' on' : '') },
        el('a', { href: hashOf({ ...s, entity: n.entity, offset: 0 }), text: N(l.name, s) })));
    for (const c of n.children) kids.append(entityNode(c, s, depth + 1));
    li.append(kids);
  }
  return li;
}
function drawTree(s) {
  const items = [];
  for (const b of tree.branches) {
    const id = 'b:' + b.branch;
    const expanded = open.has(id);
    const li = el('li', { class: 'branch' },
      el('div', { class: 'node root', 'data-toggle': id },
         el('span', { class: 'twisty', text: expanded ? '▾' : '▸' }),
         el('span', { class: 'name', text: N(b.name, s) })));
    if (expanded) li.append(el('ul', {}, ...b.children.map(n => entityNode(n, s, 1))));
    items.push(li);
  }
  $('entities').replaceChildren(...items);
  if (!tree.branches.some(b => b.children.length)) say(W('nothing_readable', s), true);
  applyFilter();
}
function findNode(entity) {
  const walk = (ns, path) => {
    for (const n of ns) {
      if (n.entity === entity) return [...path, n];
      const r = walk(n.children, [...path, n]);
      if (r) return r;
    }
    return null;
  };
  for (const b of tree.branches) { const r = walk(b.children, []); if (r) return { branch: b, path: r }; }
  return null;
}
function applyFilter() {
  const f = $('filter').value.trim().toLowerCase();
  for (const li of $('entities').querySelectorAll('li[data-match]'))
    li.hidden = !!f && !li.dataset.match.includes(f) && !li.querySelector(`li[data-match*="${CSS.escape(f)}"]`);
}

// ---------------------------------------------------------------- the grid
async function drawGrid(s) {
  const found = P ? findNode(s.entity) : null;
  const relation = found ? found.path[found.path.length - 1].relation : s.entity;
  if (!relation) throw new Error('?');
  say(P ? W('loading', s) : 'Loading ' + s.entity + ' …');
  const PAGE = P ? Number(setting('page_size')) : 100;
  const q = new URLSearchParams();
  if (s.as) q.set('as', s.as);
  q.set('limit', PAGE); q.set('offset', s.offset);
  const d = await get(`/${s.version}/entities/${encodeURIComponent(relation)}?${q}`);
  const tech = techOn(s), L = lang(s);
  const EMPTY = P ? setting('empty_value') : '—';
  const colName = c => c.label ? c.label[L] : c.name;
  const withheld = (d.withheld || d.withheld_columns.map(n => ({ name: n }))).map(w =>
    w.label ? w.label[L] + (tech ? ' (' + w.name + ')' : '') : w.name);
  const title = d.name ? d.name[L] + (tech ? ' · ' + relation : '') : d.entity;
  say(P ? `${title}: ${d.total} ${W('rows', s)}${withheld.length ? ' · ' + W('withheld', s) + ': ' +
          withheld.join('، ') : ''}${s.as ? ' · ' + W('read_as', s) + ' ' + s.as : ''}`
        : `${d.entity}: ${d.total} rows${withheld.length ? ' · withheld from this user: ' +
          withheld.join(', ') : ''}${s.as ? ' · read as ' + s.as : ''}`);
  const head = el('tr', {}, ...d.columns.map(c => el('th', { title: c.name + ' · ' + c.type },
    colName(c), tech && c.label ? el('div', { class: 'ident', text: c.name }) : null)));
  const num = c => /^(numeric|integer|smallint|bigint|real|double)/.test(c.type);
  const body = d.rows.map((r, i) => el('tr', { title: d.titles ? d.titles[i][L] : null },
    ...d.columns.map(c => {
      const v = r[c.name];
      return el('td', { dir: 'auto', class: (v === null ? 'null ' : '') + (num(c) ? 'num' : ''),
                        text: v === null ? EMPTY : typeof v === 'object' ? JSON.stringify(v) : String(v) });
    })));
  $('grid').replaceChildren(el('table', {}, el('thead', {}, head), el('tbody', {}, ...body)));
  const pages = [];
  const prev = P ? W('previous', s) : '‹ previous', next = P ? W('next', s) : 'next ›';
  if (s.offset > 0) pages.push(el('a', { href: '#', text: prev, 'data-o': Math.max(s.offset - PAGE, 0) }));
  pages.push(el('span', { text: ` ${d.total ? s.offset + 1 : 0}–${s.offset + d.rows.length} ${P ? W('of', s) : 'of'} ${d.total} ` }));
  if (s.offset + d.rows.length < d.total) pages.push(el('a', { href: '#', text: next, 'data-o': s.offset + PAGE }));
  $('pager').replaceChildren(...pages);
}

// ---------------------------------------------------------------- a version without names
async function drawPlainList(s) {
  const ents = await get('/' + s.version + '/entities' + (s.as ? '?as=' + encodeURIComponent(s.as) : ''));
  const items = [];
  let schema = null;
  for (const e of ents) {
    if (e.schema !== schema) { schema = e.schema; items.push(el('li', { class: 'schema', text: schema })); }
    items.push(el('li', { 'data-match': e.name },
      el('a', { href: hashOf({ ...s, entity: e.name, offset: 0 }), class: e.readable ? '' : 'locked',
                text: e.relation })));
  }
  $('entities').replaceChildren(...items);
}

// ---------------------------------------------------------------- render
async function render() {
  const s = state();
  try {
    const meta = await get('');
    if (!s.version) {
      const ready = meta.versions.filter(v => v.exists);
      if (!ready.length) return say('No version database exists yet', true);
      return go({ version: ready[ready.length - 1].version });
    }
    if (loaded.version !== s.version || loaded.as !== s.as) {
      P = await get('/' + s.version + '/presentation').catch(e => { if (e.status === 404) return null; throw e; });
      const i = meta.instance;
      $('instance').textContent = `PostgreSQL ${i.server_version}`;
      $('version').replaceChildren(...meta.versions.map(v =>
        el('option', { value: v.version, text: `${v.version}${v.exists ? '' : ' (—)'}` })));
      $('version').value = s.version;
      const users = await get('/' + s.version + '/users').catch(() => []);
      $('as').replaceChildren(el('option', { value: '', text: P ? W('tier_login', s) : "the tier's own login" }),
        ...users.map(u => el('option', { value: u.user_code,
          text: u.user_code + (u.can_login ? '' : ' — ' + (P ? W('retired', s) : 'retired')) })));
      $('as').value = s.as;
      tree = null;
      if (P) {
        try { tree = await get('/' + s.version + '/tree' + (s.as ? '?as=' + encodeURIComponent(s.as) : '')); }
        catch (e) {
          $('entities').replaceChildren();
          loaded = { version: s.version, as: s.as };
          applyFrame(s);
          return say(/^retired user/.test(e.message) ? W('retired', s) + ': ' + s.as : e.message, true);
        }
        open.add('b:entities');
      }
      loaded = { version: s.version, as: s.as };
    }
    applyFrame(s);
    // old links named a relation (public.currencies); with names, the entity is enough
    if (P && s.entity && s.entity.includes('.')) return go({ ...s, entity: s.entity.split('.').pop() });
    if (P && s.entity) { const f = findNode(s.entity); if (f) { open.add('b:' + f.branch.branch);
      for (const n of f.path) open.add('e:' + n.entity); } }
    if (P) drawTree(s); else await drawPlainList(s);
    if (!s.entity) { $('grid').replaceChildren(); $('pager').replaceChildren();
                     return say(P ? W('choose', s) : 'Choose an entity on the left.'); }
    await drawGrid(s);
  } catch (e) { say(e.message, true); $('grid').replaceChildren(); }
}

$('entities').addEventListener('click', e => {
  const t = e.target.closest('[data-toggle]');
  if (!t) return;
  const id = t.dataset.toggle;
  open.has(id) ? open.delete(id) : open.add(id);
  drawTree(state());
});
$('pager').addEventListener('click', e => {
  if (e.target.dataset.o === undefined) return;
  e.preventDefault(); go({ ...state(), offset: Number(e.target.dataset.o) });
});
$('version').addEventListener('change', () => go({ version: $('version').value, lang: state().lang }));
$('as').addEventListener('change', () => go({ ...state(), as: $('as').value, offset: 0 }));
$('lang').addEventListener('click', () => go({ ...state(), lang: lang(state()) === 'ar' ? 'en' : 'ar' }));
$('tech').addEventListener('change', () => go({ ...state(), tech: $('tech').checked ? '1' : '0' }));
$('filter').addEventListener('input', applyFilter);
addEventListener('hashchange', render);
render();
