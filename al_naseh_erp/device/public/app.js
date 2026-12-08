// The generic page. It knows the contract (/api/1/...), never the ERP: every
// entity, column, name and user it shows comes from the tier, which got it from
// the database (the catalogue, and since v16.1 the `meta` schema of names and
// the configuration `simple_alnaseh`).
// The address bar holds the state:
//   #/<version>/<entity>?as=<user>&lang=ar|en&tech=1&offset=&do=add|update|delete
//
// v16.1: a version with names gets the TREE (Entities, a Show All leaf per entity),
// Arabic first and right to left, and no identifier on screen unless technical
// names are switched on. A version without names (the spike's v16) keeps the plain
// list of relations.
// v16.2: Add, Update and Delete leaves, Update and Delete shortcuts on each row, an
// owner's rows each open with a + onto the rows they own (by KIND: the tier says
// which entities a row owns, the page never names one), forms built from what the
// tier says each column is and what the user may write, rehearse and commit.

// The configuration rows THIS PAGE implements (read_by 'page' in the
// presentation sheet). prove_v16_N.py compares it with the sheet both ways.
export const IMPLEMENTS = {
  settings: ['default_locale', 'page_size', 'empty_value', 'nav_side', 'technical_names',
             'state_columns_on_forms', 'saved_pause_ms', 'textarea_rows',
             'form_columns', 'arrangement_kept_in'],                // v17.6: declared forms
  entity_nesting: ['owners_collapsed', 'owned_rows_under_owner_row'],
  field_widgets: ['small_text', 'large_text', 'small_number', 'money_amount', 'exchange_rate',
                  'date_and_time', 'bookean', 'date_only', 'reference'],
  ui_words: ['product', 'version', 'read_as', 'tier_login', 'filter', 'language_name',
             'technical_names', 'rows', 'of', 'previous', 'next', 'loading', 'choose',
             'withheld', 'nothing_readable', 'retired',
             'rehearse', 'commit', 'cancel', 'editor_token', 'token_needed', 'accepted_rehearsed',
             'saved', 'refused', 'not_permitted', 'unmapped', 'confirm_delete', 'owned_rows_count',
             'required', 'choose_row', 'add_owned', 'expand', 'no_owned_rows', 'frozen_row',
             'run', 'subject', 'parameters', 'produced', 'run_id', 'operation_refused',
             'operation_succeeded', 'choose_subject', 'no_eligible',
             'runs', 'total', 'print', 'no_runs',
             'company', 'no_company',                        // v17.3: the company context
             'open_record', 'arrange', 'reset_arrangement', 'move_earlier', 'move_later', 'wider', 'narrower',
             'arrangement_set_aside',                        // v17.6: forms
             'on_this_device'],                              // v17.7: the in-browser edition's badge
  process_pages: ['parameter_widget', 'result_link'],
  parameter_widgets: ['entity_key', 'value:text', 'value:code', 'value:number', 'value:boolean', 'value:date'],
  // v17.6: read generically - every section and every field of any entity the sheet declares a form for
  form_sections: ['*'],
  form_layouts: ['*'],
};

const API = (window.ALNASEH_API || '') + '/api/1';
const $ = id => document.getElementById(id);
const TOKEN_KEY = 'alnaseh_editor_token';      // session storage only: never a cookie, never the URL

// v17.3: the company the person is looking at (the hash's company=) goes with every request; the
// tier refuses a company outside theirs, and the database refuses it past the tier
function withCompany(path) {
  const co = state().company;
  if (!co || /[?&]company=/.test(path)) return path;
  return path + (path.includes('?') ? '&' : '?') + 'company=' + encodeURIComponent(co);
}
async function get(path) {
  const r = await fetch(API + withCompany(path));
  const body = await r.json();
  if (!r.ok) { const e = new Error(body.error || r.statusText); e.status = r.status; throw e; }
  return body;
}
async function post(path, body, token) {
  const h = { 'content-type': 'application/json' };
  if (token) h['x-editor-token'] = token;
  const co = state().company;
  const r = await fetch(API + path, { method: 'POST', headers: h,
                                     body: JSON.stringify(co && body.company === undefined ? { ...body, company: co } : body) });
  const out = await r.json();
  if (!r.ok) { const e = new Error(out.error || r.statusText); e.status = r.status; throw e; }
  return out;
}
function state() {
  const [path, query] = location.hash.replace(/^#\/?/, '').split('?');
  const [version, entity] = path.split('/').map(decodeURIComponent);
  const q = new URLSearchParams(query || '');
  return { version, entity, as: q.get('as') || '', lang: q.get('lang') || '', p: q.get('p') || '',
           tech: q.get('tech') || '', offset: Number(q.get('offset') || 0), do: q.get('do') || '',
           r: q.get('r') || '', company: q.get('company') || '', e: q.get('e') || '' };
}
// v17.10 (page_facts): the facts of this page the proof compares with the sheet's page_facts rows, both ways.
// newest_version: the highest version that is READY (render); edition_state_key: an export edition keeps its own
// state in the address under `e`, kept only while the address stays on an export page (hashOf)
// v17.12 (R-4): reads_without_person = device_only: on the hosted stack the page never reads as the tier's own login
window.ALNASEH_PAGE_FACTS = { newest_version: 'highest_ready', edition_state_key: 'e', reads_without_person: 'device_only' };
function hashOf(s) {
  const q = new URLSearchParams();
  for (const k of ['as', 'company', 'lang', 'tech', 'do', 'p', 'r']) if (s[k]) q.set(k, s[k]);
  if (s.e && s.entity && s.entity.startsWith('export:')) q.set('e', s.e);     // v17.10: cleared by leaving the page
  if (s.offset) q.set('offset', s.offset);
  return '#/' + [s.version, s.entity].filter(Boolean).map(encodeURIComponent).join('/') +
         (q.toString() ? '?' + q : '');
}
const go = s => { location.hash = hashOf(s); };
function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === undefined || v === null || v === false) continue;
    if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else k === 'text' ? (e.textContent = v) : e.setAttribute(k, v === true ? '' : v);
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
// v16.4: the page's own numbers, each a settings row since 16.4 (a version before 16.4 carries
// none and is drawn as it shipped, with these values)
const PAGE_DEFAULTS = { saved_pause_ms: 600, textarea_rows: 3 };
const pageNumber = k => Number((P && setting(k)) ?? PAGE_DEFAULTS[k]);
// the empty choice at the top of a list: the declared empty value (settings.empty_value)
const noChoice = () => (P ? setting('empty_value') : '—');
// v16.4: rows the page registered in 16.1-16.3 and never READ (found by the gate "every
// registered key is read"); each is read now, and a value the page cannot honour is refused
const nestRule = k => P && P.blocks.entity_nesting?.find(r => r.key === k)?.value;
const processRule = k => P && P.blocks.process_pages?.find(r => r.key === k)?.value;
function needOne(block, k, v, allowed) {
  if (v !== undefined && v !== null && !allowed.includes(v)) throw new Error(block + '.' + k + ' ' + v + ' is not implemented by this page');
  return v;
}
// v16.4: a process parameter's widget, by its kind (parameter_widgets); a kind with no row,
// or a widget this page does not draw, is refused, never guessed
const PARAM_WIDGETS = ['list_from_chooser', 'text', 'decimal', 'checkbox', 'date'];
function paramWidget(pp) {
  needOne('process_pages', 'parameter_widget', processRule('parameter_widget'), ['by_param_type']);
  const kind = pp.type === 'entity_key' ? 'entity_key' : 'value:' + pp.value_type;
  const rows = P.blocks.parameter_widgets;
  if (!rows) return pp.type === 'entity_key' ? 'list_from_chooser' : pp.rows ? 'decimal' : pp.value_type === 'date' ? 'date' : 'text';
  const r = rows.find(x => x.key === kind);
  if (!r || !PARAM_WIDGETS.includes(r.widget)) throw new Error('parameter_widgets: no widget this page draws for ' + kind);
  return r.widget;
}
function paramInput(widget, attrs, value) {
  if (widget === 'checkbox') return el('input', { ...attrs, type: 'checkbox', checked: value === 'true' });
  return el('input', { ...attrs, type: widget === 'date' ? 'date' : 'text', inputmode: widget === 'decimal' ? 'decimal' : null,
                       value: value ?? '' });
}
const paramValue = inp => inp.type === 'checkbox' ? String(inp.checked) : inp.value;
const writes = () => !!P && !!setting('write_mode');
const token = () => sessionStorage.getItem(TOKEN_KEY) || '';

function applyFrame(s) {
  const L = lang(s);
  document.documentElement.lang = L;
  document.documentElement.dir = L === 'ar' ? 'rtl' : 'ltr';
  document.body.classList.toggle('nav-end', !!P && setting('nav_side') === 'end');
  document.body.classList.toggle('tech', techOn(s));
  if (!P) return;
  for (const [id, word] of [['l_product', 'product'], ['l_version', 'version'],
                            ['l_read_as', 'read_as'], ['l_tech', 'technical_names'], ['l_company', 'company']])
    if ($(id)) $(id).textContent = W(word, s);
  $('filter').placeholder = W('filter', s);
  const other = L === 'ar' ? 'en' : 'ar';
  const ln = P.blocks.ui_words.find(x => x.key === 'language_name');
  $('lang').textContent = ln['display_name_' + other];
  $('lang').hidden = false;
  $('tech').checked = techOn(s);
  $('techbox').hidden = false;
  if ($('token')) {
    $('tokenbox').hidden = !writes();
    $('token').placeholder = W('editor_token', s);
    $('token').value = token();
  }
  document.title = W('product', s);
  // v17.7: over the in-browser edition (public/local/boot.js), a badge always says where the data is
  if ($('where') && window.ALNASEH_LOCAL) { $('where').textContent = W('on_this_device', s); $('where').hidden = false; }
}

// ---------------------------------------------------------------- the tree
// v17.12: an edition action's target: the edition's page, the entity chosen (an edition reads `e` as its own state)
// v17.13 (6.4): from a grid, "export what I see": the grid's entity and its columns in the grid's order (columns);
// from the leaf, the entity with all its readable columns (no columns)
const editionHref = (s, source, entity, columns = null) => hashOf({ ...s, entity: source, offset: 0, do: '', p: '', r: '',
                                                    e: JSON.stringify({ entities: [{ entity, ...(columns ? { columns } : {}) }] }) });
function entityNode(n, s) {
  const id = 'e:' + n.entity;
  const expanded = open.has(id);
  const label = el('span', { class: 'name', text: N(n.name, s) },
                   techOn(s) ? el('span', { class: 'ident', text: ' ' + n.relation }) : null);
  const head = el('div', { class: 'node' + (s.entity === n.entity ? ' on' : ''), 'data-toggle': id },
                  el('span', { class: 'twisty', text: expanded ? '▾' : '▸' }), label,
                  n.children.length ? el('span', { class: 'count', text: ' ' + n.children.length }) : null);
  const li = el('li', { 'data-match': (N(n.name, s) + ' ' + n.entity).toLowerCase() }, head);
  if (expanded) {
    const kids = el('ul', {});
    for (const l of n.leaves) {
      // v17.12: an edition's leaf opens the edition with this entity chosen (its state in the address, `e`)
      if (l.source) { kids.append(el('li', { class: 'leaf' }, el('a', { href: editionHref(s, l.source, n.entity), text: N(l.name, s) })));
                      continue; }
      const doIt = l.leaf === 'show_all' ? '' : l.leaf;
      const on = s.entity === n.entity && s.do === doIt;
      kids.append(el('li', { class: 'leaf' + (on ? ' on' : '') },
        el('a', { href: hashOf({ ...s, entity: n.entity, offset: 0, do: doIt }), text: N(l.name, s) })));
    }
    for (const c of n.children) kids.append(entityNode(c, s));
    li.append(kids);
  }
  return li;
}
// v16.5: a sub-branch of Reports (Financial Statements, Other Reports) and its reports
function subNode(n, s) {
  const id = 'e:' + n.entity;
  const expanded = open.has(id);
  const li = el('li', { 'data-match': N(n.name, s).toLowerCase() },
    el('div', { class: 'node', 'data-toggle': id }, el('span', { class: 'twisty', text: expanded ? '▾' : '▸' }),
       el('span', { class: 'name', text: N(n.name, s) })));
  if (expanded) li.append(el('ul', {}, ...n.children.map(r =>
    el('li', { class: 'leaf' + (s.entity === r.entity ? ' on' : ''), 'data-match': (N(r.name, s) + ' ' + r.report).toLowerCase() },
      el('a', { href: hashOf({ ...s, entity: r.entity, offset: 0, do: '', p: '', r: '', e: '' }), text: N(r.name, s) },
         techOn(s) ? el('span', { class: 'ident', text: ' ' + (r.report || r.export) }) : null)))));   // v17.9: an export leaf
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
    if (expanded) li.append(el('ul', {}, ...b.children.map(n => n.sub ? subNode(n, s) : n.process
      ? el('li', { class: 'leaf' + (s.p === n.process ? ' on' : ''), 'data-match': (N(n.name, s) + ' ' + n.process).toLowerCase() },
          el('a', { href: hashOf({ ...s, entity: n.subject_entity, offset: 0, do: 'run', p: n.process }), text: N(n.name, s) },
             techOn(s) ? el('span', { class: 'ident', text: ' ' + n.process }) : null))
      : entityNode(n, s))));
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

// ---------------------------------------------------------------- cells
const numType = t => /^(numeric|integer|smallint|bigint|real|double)/.test(t || '');
function cellText(v, s) {
  const EMPTY = P ? setting('empty_value') : '—';
  return v === null || v === undefined ? EMPTY : typeof v === 'object' ? JSON.stringify(v) : String(v);
}
function headRow(cols, s, lead) {
  const tech = techOn(s), L = lang(s);
  return el('tr', {}, ...(lead ? [el('th', { class: 'act' })] : []),
    ...cols.map(c => el('th', { title: c.name + ' · ' + c.type }, c.label ? c.label[L] : c.name,
      tech && c.label ? el('div', { class: 'ident', text: c.name }) : null)));
}

// ---------------------------------------------------------------- the grid
let current = null;           // the rows on screen: { d, relation, s }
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
  current = { d, relation, s };
  const tech = techOn(s), L = lang(s);
  const withheld = (d.withheld || d.withheld_columns.map(n => ({ name: n }))).map(w =>
    w.label ? w.label[L] + (tech ? ' (' + w.name + ')' : '') : w.name);
  const title = d.name ? d.name[L] + (tech ? ' · ' + relation : '') : d.entity;
  const choosing = s.do === 'update' || s.do === 'delete';
  say(P ? `${title}: ${d.total} ${W('rows', s)}${withheld.length ? ' · ' + W('withheld', s) + ': ' +
          withheld.join('، ') : ''}${s.as ? ' · ' + W('read_as', s) + ' ' + s.as : ''}` +
          (choosing ? ' · ' + W('choose_row', s) : '')
        : `${d.entity}: ${d.total} rows${withheld.length ? ' · withheld from this user: ' +
          withheld.join(', ') : ''}${s.as ? ' · read as ' + s.as : ''}`);
  const hasForm = !!declaredForm(modelEntity(d.entity));     // v17.6: Open Record
  const lead = !!(d.shortcuts || d.owns || d.runs || hasForm);
  const body = [];
  d.rows.forEach((r, i) => {
    const acts = [];
    if (hasForm) acts.push(el('button', { class: 'sc open', type: 'button', title: W('open_record', s), text: '⤢',
                                          onclick: () => openRecord(current.relation, d, r, s) }));
    if (d.owns && needOne('entity_nesting', 'owned_rows_under_owner_row', nestRule('owned_rows_under_owner_row'), ['yes', 'no']) !== 'no')
      acts.push(el('button', { class: 'plus', title: W('expand', s), text: '+', type: 'button',
                                         onclick: ev => toggleOwned(ev.target, d, r, s) }));
    for (const rn of (d.runs || [])[i] || [])            // a process on a row in its starting state
      acts.push(el('button', { class: 'sc run', type: 'button', text: N(rn.name, s),
                               onclick: () => openProcess(rn.process, Object.fromEntries(d.key.map(k => [k, r[k]])), s) }));
    for (const sc of (d.shortcuts || [])[i] || [])
      acts.push(el('button', { class: 'sc', type: 'button', text: shortcutName(sc, s),
                               onclick: () => sc === 'update' ? openForm('update', current.relation, d, r, s)
                                                              : confirmDelete(current.relation, d, r, s) }));
    if (d.frozen && d.frozen[i] && (d.can?.can_update || d.can?.can_delete))
      acts.push(el('span', { class: 'frozen', title: W('frozen_row', s), text: '❄' }));
    const tr = el('tr', { title: d.titles ? d.titles[i][L] : null, class: choosing ? 'pick' : null },
      ...(lead ? [el('td', { class: 'act' }, ...acts)] : []),
      ...d.columns.map(c => el('td', { dir: 'auto', class: (r[c.name] === null ? 'null ' : '') + (numType(c.type) ? 'num' : ''),
                                         text: cellText(r[c.name], s) })));
    if (choosing) tr.addEventListener('click', ev => {
      if (ev.target.closest('button')) return;
      if (d.frozen && d.frozen[i]) return say(W('frozen_row', s), true);
      s.do === 'update' ? openForm('update', current.relation, d, r, s) : confirmDelete(current.relation, d, r, s);
    });
    body.push(tr);
  });
  $('grid').replaceChildren(el('table', {}, el('thead', {}, headRow(d.columns, s, lead)), el('tbody', {}, ...body)));
  const pages = [];
  const prev = P ? W('previous', s) : '‹ previous', next = P ? W('next', s) : 'next ›';
  if (s.offset > 0) pages.push(el('a', { href: '#', text: prev, 'data-o': Math.max(s.offset - PAGE, 0) }));
  pages.push(el('span', { text: ` ${d.total ? s.offset + 1 : 0}–${s.offset + d.rows.length} ${P ? W('of', s) : 'of'} ${d.total} ` }));
  if (s.offset + d.rows.length < d.total) pages.push(el('a', { href: '#', text: next, 'data-o': s.offset + PAGE }));
  // v17.12: an edition's action on this grid (edition_actions where = grid), as the tier placed it on the entity's node
  const node = found ? found.path[found.path.length - 1] : null;
  for (const a of (node && node.actions) || [])
    pages.push(el('a', { class: 'edition_action', href: editionHref(s, a.source, node.entity, d.columns.map(c => c.name)),
                         'data-action': a.action, text: N(a.name, s) }));
  $('pager').replaceChildren(...pages);
  if (s.do === 'add') openForm('add', relation, d, null, s);
  if (s.do === 'run' && s.p) openProcess(s.p, {}, s);
}
function shortcutName(sc, s) {
  const r = P.blocks.row_shortcuts?.find(x => x.key === sc);
  return r ? r['display_name_' + lang(s)] : sc;
}

// the + : the rows an owner's row owns, beneath it, each owned entity's ordered by key
async function toggleOwned(btn, d, r, s) {
  const tr = btn.closest('tr');
  if (tr.nextSibling && tr.nextSibling.classList?.contains('owned')) {
    tr.nextSibling.remove(); btn.textContent = '+'; return;
  }
  btn.textContent = '−';
  const key = d.key.map(k => r[k]);
  const q = new URLSearchParams({ key: JSON.stringify(key) });
  if (s.as) q.set('as', s.as);
  const o = await get(`/${s.version}/owned/${encodeURIComponent(current.relation)}?${q}`);
  const span = tr.children.length;
  const parts = [];
  for (const x of o.owned) {
    const L = lang(s);
    const rows = x.rows.map((rr, i) => el('tr', { title: x.titles ? x.titles[i][L] : null },
      el('td', { class: 'act' }, ...(x.shortcuts[i] || []).map(sc => el('button', { class: 'sc', type: 'button',
        text: shortcutName(sc, s), onclick: () => sc === 'update' ? openForm('update', x.relation, x, rr, s, tr)
                                                                   : confirmDelete(x.relation, x, rr, s, tr) }))),
      ...x.columns.map(c => el('td', { dir: 'auto', class: (rr[c.name] === null ? 'null ' : '') + (numType(c.type) ? 'num' : ''),
                                       text: cellText(rr[c.name], s) }))));
    const add = x.can.can_insert ? el('button', { class: 'sc', type: 'button', text: W('add_owned', s) + ' · ' + N(x.name, s),
      onclick: () => openForm('add', x.relation, x, Object.fromEntries(d.key.map(k => [k, r[k]])), s, tr, true) }) : null;
    parts.push(el('div', { class: 'ownedblock' },
      el('div', { class: 'ownedhead' }, el('b', { text: N(x.name, s) }), ' ',
         el('span', { class: 'count', text: x.total ? `${x.total} ${W('rows', s)}` : W('no_owned_rows', s) }), ' ', add),
      x.total ? el('table', {}, el('thead', {}, headRow(x.columns, s, true)), el('tbody', {}, ...rows)) : null));
  }
  tr.after(el('tr', { class: 'owned' }, el('td', { colspan: span }, ...parts)));
}


// ---------------------------------------------------------------- declared forms (v17.6)
// presentation.form_sections / form_layouts: an entity's form, section by section, field by field, with a span
// in a grid of settings.form_columns. A person may ARRANGE it (order within a section, span); the arrangement
// is a preference kept on this device only (settings.arrangement_kept_in = local_storage), keyed by the
// declaration's hash, so a changed declaration sets a stale arrangement aside instead of misapplying it.
const modelEntity = name => String(name || '').split('.').pop();
function declaredForm(entity) {
  if (!P || !P.blocks.form_sections) return null;
  const secs = P.blocks.form_sections.filter(x => x.entity === entity)
    .sort((a, b) => Number(a.section_order) - Number(b.section_order));
  if (!secs.length) return null;
  const rows = (P.blocks.form_layouts || []).filter(x => String(x.key).startsWith(entity + '.'));
  const field = x => String(x.key).slice(entity.length + 1);
  return { entity,
           sections: secs.map(sc => ({ key: sc.key, name: { ar: sc.display_name_ar, en: sc.display_name_en },
             fields: rows.filter(x => x.section === sc.key).sort((a, b) => Number(a.field_order) - Number(b.field_order))
                         .map(x => ({ name: field(x), span: Number(x.span) })) })),
           omitted: rows.filter(x => x.section === 'omitted').map(field) };
}
const formCols = () => Number(setting('form_columns') || 4);
function hashOf32(text) {               // FNV-1a: names a declaration, nothing more
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) { h ^= text.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
  return h.toString(16).padStart(8, '0');
}
const arrKey = (s, f) => 'alnaseh_form:' + s.version + ':' + f.entity + ':' + hashOf32(JSON.stringify(f.sections));
function arranged(s, f) {
  needOne('settings', 'arrangement_kept_in', setting('arrangement_kept_in'), ['local_storage']);
  const mine = arrKey(s, f), prefix = 'alnaseh_form:' + s.version + ':' + f.entity + ':';
  let setAside = false;
  for (let i = localStorage.length - 1; i >= 0; i--) {
    const k = localStorage.key(i);
    if (k && k.startsWith(prefix) && k !== mine) {       // made for another declaration: set aside, never applied
      localStorage.setItem('alnaseh_form_set_aside:' + k.slice('alnaseh_form:'.length), localStorage.getItem(k));
      localStorage.removeItem(k);
      setAside = true;
    }
  }
  let a = null;
  try { a = JSON.parse(localStorage.getItem(mine) || 'null'); } catch { a = null; }
  if (!a) return { form: f, setAside, own: false };
  const cols = formCols();
  const sections = f.sections.map(sc => {
    const mineSec = (a.sections || []).find(x => x.key === sc.key);
    if (!mineSec) return sc;
    const byName = Object.fromEntries(sc.fields.map(x => [x.name, x]));
    const order = mineSec.fields.map(x => x.name).filter(n => byName[n]);
    for (const x of sc.fields) if (!order.includes(x.name)) order.push(x.name);
    return { ...sc, fields: order.map(n => {
      const span = Number((mineSec.fields.find(x => x.name === n) || {}).span || byName[n].span);
      return { name: n, span: Math.min(Math.max(span, 1), cols) };
    }) };
  });
  return { form: { ...f, sections }, setAside, own: true };
}
// the fields as laid out NOW (the DOM order is the order): what Arrange saves
function saveArrangement(s, f, box) {
  const out = { sections: [...box.querySelectorAll('fieldset[data-section]')].map(fs => ({
    key: fs.dataset.section,
    fields: [...fs.querySelectorAll('[data-field]')].map(x => ({ name: x.dataset.field, span: Number(x.dataset.span) })) })) };
  localStorage.setItem(arrKey(s, f), JSON.stringify(out));
}
// a field's place in the grid; with the arrangement controls when arranging
function placed(node, name, span) {
  node.dataset.field = name;
  node.dataset.span = span;
  node.style.gridColumn = 'span ' + span;
  return node;
}
function arrangeControls(s, f, box) {
  const cols = formCols();
  for (const node of box.querySelectorAll('[data-field]')) {
    if (node.querySelector('.arr')) continue;
    const btn = (word, sign, fn) => el('button', { type: 'button', class: 'arr', title: W(word, s), text: sign,
                                                   onclick: ev => { ev.preventDefault(); fn(); saveArrangement(s, f, box); } });
    node.append(el('span', { class: 'arrs' },
      btn('move_earlier', '‹', () => node.previousElementSibling && node.parentNode.insertBefore(node, node.previousElementSibling)),
      btn('move_later', '›', () => node.nextElementSibling && node.parentNode.insertBefore(node.nextElementSibling, node)),
      btn('narrower', '−', () => placed(node, node.dataset.field, Math.max(Number(node.dataset.span) - 1, 1))),
      btn('wider', '+', () => placed(node, node.dataset.field, Math.min(Number(node.dataset.span) + 1, cols)))));
  }
}
// the declared form's frame: sections as fieldsets, each a grid; `make(name)` draws one field or null
function formFrame(s, f, make) {
  const L = lang(s), cols = formCols();
  return f.sections.map(sc => {
    const cells = sc.fields.map(x => { const n = make(x.name); return n ? placed(n, x.name, x.span) : null; }).filter(Boolean);
    return cells.length ? el('fieldset', { class: 'sec', 'data-section': sc.key },
      el('legend', { text: sc.name[L] || sc.key }),
      el('div', { class: 'formgrid', style: 'grid-template-columns: repeat(' + cols + ', minmax(0, 1fr))' }, ...cells)) : null;
  }).filter(Boolean);
}
function formTools(s, f, box, redraw, setAside) {
  const arr = el('button', { type: 'button', class: 'tool', text: W('arrange', s),
                             onclick: () => { box.classList.toggle('arranging'); arrangeControls(s, f, box); } });
  const reset = el('button', { type: 'button', class: 'tool', text: W('reset_arrangement', s),
                               onclick: () => { localStorage.removeItem(arrKey(s, f)); redraw(); } });
  return el('div', { class: 'formtools' }, arr, reset,
            setAside ? el('span', { class: 'muted', text: ' ' + W('arrangement_set_aside', s) }) : null);
}

// the record pop-up (D-17.6-4): the whole record laid out as declared, read-only; its owned rows beneath
async function openRecord(relation, d, row, s) {
  const L = lang(s);
  const decl = declaredForm(modelEntity(d.entity));
  if (!decl) return;
  const cols = Object.fromEntries(d.columns.map(c => [c.name, c]));
  const box = el('div', { class: 'record' });
  const draw = () => {
    const { form, setAside } = arranged(s, decl);
    box.replaceChildren(formTools(s, decl, box, draw, setAside), ...formFrame(s, form, name => cols[name]
      ? el('div', { class: 'field ro' }, el('span', { class: 'lab', text: cols[name].label ? cols[name].label[L] : name },
          techOn(s) ? el('span', { class: 'ident', text: ' ' + name }) : null),
          el('output', { dir: 'auto', name, text: cellText(row[name], s) }))
      : null));
  };
  draw();
  const title = d.titles ? d.titles[d.rows.indexOf(row)]?.[L] : d.key.map(k => row[k]).join(' · ');
  const owned = el('div', { class: 'ownedrec' });
  const dlg = el('dialog', { class: 'form wide' },
    el('h3', { text: N(d.name, s) + (title ? ' · ' + title : '') }), box, owned,
    el('div', { class: 'buttons' }, el('button', { type: 'button', text: W('cancel', s),
                                                   onclick: () => { dlg.close(); dlg.remove(); } })));
  document.body.append(dlg);
  dlg.showModal();
  if (d.owns) {
    const q = new URLSearchParams({ key: JSON.stringify(d.key.map(k => row[k])) });
    if (s.as) q.set('as', s.as);
    try {
      const o = await get(`/${s.version}/owned/${encodeURIComponent(relation)}?${q}`);
      owned.replaceChildren(...o.owned.map(x => el('div', { class: 'ownedblock' },
        el('div', { class: 'ownedhead' }, el('b', { text: N(x.name, s) }), ' ',
           el('span', { class: 'count', text: x.total ? `${x.total} ${W('rows', s)}` : W('no_owned_rows', s) })),
        x.total ? el('table', { 'data-owned': x.entity }, el('thead', {}, headRow(x.columns, s)), el('tbody', {},
          ...x.rows.map(rr => el('tr', {}, ...x.columns.map(c => el('td', { dir: 'auto',
            class: (rr[c.name] === null ? 'null ' : '') + (numType(c.type) ? 'num' : ''), text: cellText(rr[c.name], s) })))))) : null)));
    } catch (e) { owned.textContent = e.message; }
  }
}

// ---------------------------------------------------------------- forms
function widgetOf(f) {
  if (f?.references) return 'list_from_target_view';
  const r = P.blocks.field_widgets?.find(x => x.key === f?.model_type);
  return r ? r.widget : 'text';
}
async function optionsFor(target, attr, s) {
  const f = findNode(target);
  if (!f) return null;                          // the user may not read the target: type it
  const n = f.path[f.path.length - 1];
  const q = new URLSearchParams({ limit: setting('max_page_size') || 1000 });
  if (s.as) q.set('as', s.as);
  try {
    const d = await get(`/${s.version}/entities/${encodeURIComponent(n.relation)}?${q}`);
    const col = d.columns.some(c => c.name === attr) ? attr : d.key[d.key.length - 1];
    const seen = new Set();
    return d.rows.map((r, i) => ({ value: r[col], label: (d.titles ? d.titles[i][lang(s)] : '') }))
      .filter(o => o.value !== null && !seen.has(o.value) && seen.add(o.value));
  } catch { return null; }
}
async function openForm(kind, relation, d, row, s, ownerTr, prefill) {
  const L = lang(s);
  const form = d.form;
  if (!form) return;
  const allowed = new Set(kind === 'add' ? form.insert : form.update);
  const stateOnly = setting('state_columns_on_forms') === 'process_only';
  const fields = [];
  const cols = d.columns.filter(c => allowed.has(c.name) || (kind === 'update' && form.fields[c.name]?.is_key))
    // settings.state_columns_on_forms = process_only: a declared state changes through a
    // process (16.3); a new row starts in its initial state, which the database supplies
    .filter(c => !(stateOnly && form.state_columns.includes(c.name)));
  for (const c of cols) {
    const f = form.fields[c.name] || {};
    const keyRO = kind === 'update' && f.is_key;
    const fixed = prefill && row && c.name in row;        // the owner's key, for an owned row
    const v = row && c.name in row ? row[c.name] : null;
    const wid = widgetOf(f);
    let input;
    if (wid === 'checkbox') input = el('input', { type: 'checkbox', name: c.name, checked: v === true || v === 'true' || (kind === 'add' && String(f.default).toLowerCase() === 'true') });
    else if (wid === 'textarea') input = el('textarea', { name: c.name, rows: pageNumber('textarea_rows') }, v ?? '');
    else if (wid === 'list_from_target_view' && !keyRO && !fixed) {
      input = el('select', { name: c.name }, el('option', { value: '', text: noChoice() }));
      optionsFor(f.references, c.name, s).then(opts => {
        if (!opts) { const t = el('input', { type: 'text', name: c.name, value: v ?? '' }); input.replaceWith(t); return; }
        input.append(...opts.map(o => el('option', { value: o.value, text: o.value + (o.label && o.label !== String(o.value) ? ' · ' + o.label : ''),
                                                     selected: String(o.value) === String(v) })));
      });
    } else {
      const type = { integer: 'number', decimal: 'text', date: 'date', datetime: 'datetime-local' }[wid] || 'text';
      input = el('input', { type, name: c.name, value: v ?? '', step: type === 'number' ? '1' : null,
                            inputmode: wid === 'decimal' ? 'decimal' : null });
    }
    if (keyRO || fixed) input.setAttribute('disabled', '');
    const req = f.required && !f.default;
    fields.push(el('label', { class: 'field', 'data-name': c.name },
      el('span', {}, c.label ? c.label[L] : c.name, req ? el('em', { text: ' *', title: W('required', s) }) : null,
         techOn(s) ? el('span', { class: 'ident', text: ' ' + c.name }) : null),
      input));
  }
  const result = el('div', { class: 'result' });
  // v17.6: a declared form lays the same fields out by section, in the declared (or arranged) order
  const decl = declaredForm(modelEntity(d.entity));
  const formEl = el('form', { method: 'dialog' });
  if (decl) {
    const byName = Object.fromEntries(fields.map(x => [x.dataset.name, x]));
    const draw = () => {
      const { form, setAside } = arranged(s, decl);
      const extra = fields.filter(x => !form.sections.some(sc => sc.fields.some(f2 => f2.name === x.dataset.name)) &&
                                       !decl.omitted.includes(x.dataset.name));
      formEl.replaceChildren(formTools(s, decl, formEl, draw, setAside), ...formFrame(s, form, n => byName[n] || null), ...extra);
    };
    draw();
  } else formEl.append(...fields);
  const dlg = el('dialog', { class: 'form' + (decl ? ' wide' : '') },
    el('h3', { text: (kind === 'add' ? W('add_owned', s) : shortcutName('update', s)) + ' · ' + N(d.name, s) }),
    formEl, result);
  const collect = () => {
    const values = {};
    for (const inp of dlg.querySelectorAll('input[name], select[name], textarea[name]')) {
      if (inp.disabled) continue;
      const v = inp.type === 'checkbox' ? inp.checked : inp.value === '' ? null : inp.value;
      if (kind === 'add' && v === null) continue;          // let the database supply its default
      values[inp.name] = v;
    }
    if (kind === 'add' && prefill && row) Object.assign(values, row);
    return values;
  };
  const act = mode => {
    const values = collect();
    const a = kind === 'add' ? { action: 'insert', relation, values }
                             : { action: 'update', relation, key: Object.fromEntries(d.key.map(k => [k, row[k]])), values };
    return runWrite(mode, [a], result, s, () => { dlg.close(); dlg.remove(); refresh(s, ownerTr); });
  };
  dlg.append(buttons(s, act, () => { dlg.close(); dlg.remove(); if (s.do) go({ ...s, do: '' }); }));
  document.body.append(dlg);
  dlg.showModal();
}
async function confirmDelete(relation, d, row, s, ownerTr) {
  const L = lang(s);
  const result = el('div', { class: 'result' });
  const title = d.titles ? d.titles[d.rows.indexOf(row)]?.[L] : d.key.map(k => row[k]).join(' · ');
  let owned = 0;
  if (d.owns) {
    const q = new URLSearchParams({ key: JSON.stringify(d.key.map(k => row[k])) });
    if (s.as) q.set('as', s.as);
    try { owned = (await get(`/${s.version}/owned/${encodeURIComponent(relation)}?${q}`)).owned.reduce((n, x) => n + x.total, 0); }
    catch { owned = 0; }
  }
  const dlg = el('dialog', { class: 'form' },
    el('h3', { text: W('confirm_delete', s) }),
    el('p', { text: N(d.name, s) + ': ' + title }),
    owned ? el('p', { text: `${owned} ${W('owned_rows_count', s)}` }) : null, result);
  const key = Object.fromEntries(d.key.map(k => [k, row[k]]));
  const act = mode => runWrite(mode, [{ action: 'delete', relation, key }], result, s,
                              () => { dlg.close(); dlg.remove(); refresh(s, ownerTr); },
                              { relation, key });
  dlg.append(buttons(s, act, () => { dlg.close(); dlg.remove(); if (s.do) go({ ...s, do: '' }); }));
  document.body.append(dlg);
  dlg.showModal();
}
function buttons(s, act, cancel) {
  const commit = el('button', { type: 'button', text: W('commit', s), onclick: () => act('commit') });
  if (!token()) { commit.disabled = true; commit.title = W('token_needed', s); }
  return el('div', { class: 'buttons' },
    el('button', { type: 'button', class: 'primary', text: W('rehearse', s), onclick: () => act('rehearse') }),
    commit, el('button', { type: 'button', text: W('cancel', s), onclick: cancel }));
}
async function runWrite(mode, actions, box, s, done, retire) {
  const L = lang(s);
  box.className = 'result';
  box.textContent = W('loading', s);
  try {
    const r = await post(`/${s.version}/write`, { as: s.as, mode, actions }, mode === 'commit' ? token() : '');
    if (r.outcome === 'accepted') {
      if (r.committed) { box.textContent = W('saved', s); box.className = 'result ok'; setTimeout(done, pageNumber('saved_pause_ms')); return; }
      box.className = 'result ok';
      box.replaceChildren(el('div', { text: W('accepted_rehearsed', s) }),
        ...r.results.flatMap(x => x.action === 'run' && x.run_id
          ? [el('div', { text: `${W('run_id', s)}: ${x.run_id} · ${W('produced', s)}: ${x.produced}` })]
          : (x.rows || []).slice(0, 1).map(row => el('pre', { dir: 'ltr', text: JSON.stringify(row, null, 1) }))));
      return;
    }
    const f = r.refusal;
    box.className = 'result bad';
    const lines = [el('div', { text: W(f.kind === 'operation' ? 'operation_refused' : 'refused', s) })];
    if (f.kind === 'privilege') lines.push(el('div', { text: W('not_permitted', s) }));
    else if (f.kind === 'operation') lines.push(el('div', {}, el('b', { text: f.name[L] }), ': ', f.message[L] || ''));
    else if (f.kind === 'rule') lines.push(el('div', {}, el('b', { text: f.rule.name[L] }), ': ', f.rule.message[L] || ''));
    else lines.push(el('div', { text: W('unmapped', s) + (techOn(s) ? ' · ' + (f.constraint || f.sqlstate) : '') }));
    if (techOn(s)) lines.push(el('div', { class: 'ident', text: [f.constraint, f.raised_in, f.sqlstate].filter(Boolean).join(' · ') }));
    if (r.retire_instead && retire) lines.push(el('button', { type: 'button', text: shortcutName('retire_instead', s),
      onclick: () => runWrite(mode, [{ action: 'update', relation: retire.relation, key: retire.key, values: { is_active: false } }], box, s, done) }));
    box.replaceChildren(...lines);
  } catch (e) {
    box.className = 'result bad';
    box.textContent = e.status === 403 && mode === 'commit' ? W('token_needed', s) : e.message;
  }
}
async function refresh(s, ownerTr) {
  if (ownerTr) {                                // reopen the + it was made under
    const btn = ownerTr.querySelector('button.plus');
    if (ownerTr.nextSibling?.classList?.contains('owned')) ownerTr.nextSibling.remove();
    if (btn) { const d = current.d; const i = [...ownerTr.parentNode.children].filter(x => !x.classList.contains('owned')).indexOf(ownerTr);
               await toggleOwned(btn, d, d.rows[i], s); }
    return;
  }
  if (s.do) return go({ ...s, do: '' });
  await drawGrid(s);
}

// ---------------------------------------------------------------- processes (v16.3)
// The chooser is the tier's: the subject through its key, column by column, each list
// narrowed by what is chosen before it and by the state the process starts from; then the
// parameters, by their declared type (process_pages.parameter_widget).
async function openProcess(code, chosen, s) {
  const L = lang(s);
  const dlg = el('dialog', { class: 'form' });
  const body = el('div', {});
  const result = el('div', { class: 'result' });
  let ch = null;
  const values = {};
  const load = async () => {
    const q = new URLSearchParams({ as: s.as, chosen: JSON.stringify(chosen) });
    ch = await get(`/${s.version}/process/${encodeURIComponent(code)}?${q}`);
    const parts = [el('h3', { text: N(ch.name, s) + ' · ' + N(ch.subject_name, s) }),
                   el('div', { class: 'muted', text: W('choose_subject', s) + (ch.state ? ' (' + N(ch.state.name, s) + ')' : '') })];
    let stop = false;
    for (const seg of ch.segments) {
      if (stop) break;
      const sel = el('select', { name: seg.column }, el('option', { value: '', text: noChoice() }),
        ...seg.options.map(o => el('option', { value: o, selected: String(o) === String(seg.chosen),
          text: o + ((seg.titles || []).find(t => t.value === o)?.title ? ' · ' + seg.titles.find(t => t.value === o).title[L] : '') })));
      sel.addEventListener('change', async () => {
        const at = ch.segments.findIndex(x => x.column === seg.column);
        for (const later of ch.segments.slice(at)) delete chosen[later.column];
        if (sel.value) chosen[seg.column] = sel.value;
        await load();
      });
      parts.push(el('label', { class: 'field' }, el('span', { text: seg.label ? seg.label[L] : seg.column }), sel));
      if (!seg.options.length) parts.push(el('div', { class: 'muted', text: W('no_eligible', s) }));
      if (seg.chosen === null || seg.chosen === undefined) stop = true;
    }
    if (ch.complete && ch.params.length) {
      parts.push(el('h4', { text: W('parameters', s) }));
      for (const pp of ch.params) {
        const wid = paramWidget(pp);      // parameter_widgets, by the parameter's kind
        if (pp.rows) {                    // a value per row of an entity (repeats_per): a grid
          for (const row of pp.rows) {
            const inp = paramInput(wid, { 'data-param': pp.param_code, 'data-row': row.value }, values[pp.param_code + '|' + row.value]);
            inp.addEventListener(wid === 'checkbox' ? 'change' : 'input', () => { values[pp.param_code + '|' + row.value] = paramValue(inp); });
            parts.push(el('label', { class: 'field' }, el('span', { text: N(pp.name, s) + ' · ' + row.value + ' ' + row.title[L] }), inp));
          }
        } else if (pp.options && wid === 'list_from_chooser') {
          const sel = el('select', { 'data-param': pp.param_code }, el('option', { value: '', text: noChoice() }),
            ...pp.options.map(o => el('option', { value: o.value, text: o.value + ' · ' + o.title[L] })));
          sel.addEventListener('change', () => { values[pp.param_code + '|'] = sel.value; });
          parts.push(el('label', { class: 'field' }, el('span', { text: N(pp.name, s) }), sel));
        } else {
          // a list the user may not read is typed, as a reference field is (optionsFor)
          const inp = paramInput(wid === 'list_from_chooser' ? 'text' : wid, { 'data-param': pp.param_code }, values[pp.param_code + '|']);
          inp.addEventListener(wid === 'checkbox' ? 'change' : 'input', () => { values[pp.param_code + '|'] = paramValue(inp); });
          parts.push(el('label', { class: 'field' }, el('span', { text: N(pp.name, s) + (pp.required ? ' *' : '') }), inp));
        }
      }
    }
    body.replaceChildren(...parts);
    for (const b of dlg.querySelectorAll('.buttons button.go')) b.disabled = !ch.complete || (b.dataset.mode === 'commit' && !token());
  };
  const act = mode => {
    const params = Object.entries(values).filter(([, v]) => v !== '' && v !== null && v !== undefined)
      .map(([k, v]) => { const [pc, rk] = k.split('|'); return { param_code: pc, row_key: rk || null, value: v }; });
    return runWrite(mode, [{ action: 'run', process: code, subject: ch.subject, params }], result, s, () => {
      dlg.close(); dlg.remove(); if (s.do) go({ ...s, do: '', p: '' }); else drawGrid(s);
      // process_pages.result_link = produced_entity: a run that produced rows names what it produced
      if (needOne('process_pages', 'result_link', processRule('result_link'), ['produced_entity']) && ch.produces)
        say(`${W('operation_succeeded', s)} · ${W('produced', s)}: ${N(ch.produces_name, s)}`);
    });
  };
  // disabled until the chooser has answered: a click before then has no subject to run
  const rehearse = el('button', { type: 'button', class: 'primary go', 'data-mode': 'rehearse', text: W('rehearse', s), disabled: true, onclick: () => act('rehearse') });
  const commit = el('button', { type: 'button', class: 'go', 'data-mode': 'commit', text: W('commit', s), disabled: true, onclick: () => act('commit') });
  if (!token()) commit.title = W('token_needed', s);
  dlg.append(body, result, el('div', { class: 'buttons' }, rehearse, commit,
    el('button', { type: 'button', text: W('cancel', s), onclick: () => { dlg.close(); dlg.remove(); if (s.do) go({ ...s, do: '', p: '' }); } })));
  document.body.append(dlg);
  dlg.showModal();
  try { await load(); } catch (e) { result.className = 'result bad'; result.textContent = e.message; }
}

// ---------------------------------------------------------------- documents (v16.5)
// A produced statement, as the tier serves it (presentation.report_documents): its runs, newest
// first; the chosen run's lines by depth, names in the page's language, amounts right-aligned.
const fmtAmount = (v, L) => v === null || v === undefined ? '' :
  Number(v).toLocaleString(L === 'ar' ? 'ar-SA-u-nu-latn' : 'en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
async function drawDocument(s) {
  const L = lang(s);
  const code = s.entity.slice('report:'.length);
  const q = new URLSearchParams();
  if (s.as) q.set('as', s.as);
  if (s.r) q.set('run', s.r);
  say(W('loading', s));
  const d = await get(`/${s.version}/document/${encodeURIComponent(code)}?${q}`);
  $('pager').replaceChildren();
  if (!d.runs.length) { $('grid').replaceChildren(el('h2', { text: N(d.name, s) }), el('p', { text: W('no_runs', s) })); return say(''); }
  const runSel = el('select', { class: 'runs' }, ...d.runs.map(r => el('option', {
    value: JSON.stringify(r.key), text: r.title, selected: JSON.stringify(r.key) === JSON.stringify(d.run) })));
  runSel.addEventListener('change', () => go({ ...s, r: runSel.value }));
  const ncol = Math.max(d.columns.length, ...d.lines.map(l => l.amounts.filter(a => a !== null && a !== undefined).length ? l.amounts.length : 0), 1);
  const cols = d.columns.length ? d.columns : [];
  const head = el('tr', {}, el('th', { text: '' }), ...cols.map(c => el('th', { class: 'num', text: N(c.name, s) })));
  const body = d.lines.map(l => {
    const label = l.kind === 'total' ? W('total', s)
      : l.kind === 'dimension' ? [l.item_label ? N(l.item_label, s) : '', l.name[L] || l.items[1]].filter(Boolean).join(' · ')
      : (l.name[L] || l.name.en || l.items[0] || '');
    const tech = techOn(s) && l.items[0] && l.kind !== 'dimension' ? el('span', { class: 'ident', text: ' ' + l.items[0] }) : null;
    return el('tr', { class: 'line ' + l.kind },
      el('td', { class: 'name', style: `padding-inline-start:${0.4 + 1.2 * (l.depth || 0)}em` }, label, tech),
      ...l.amounts.slice(0, cols.length || ncol).map(a => el('td', { class: 'num', text: fmtAmount(a, L) })));
  });
  $('grid').replaceChildren(
    el('div', { class: 'doc-head' }, el('h2', { text: N(d.name, s) }),
       el('label', {}, el('span', { text: W('runs', s) + ' ' }), runSel),
       el('button', { type: 'button', class: 'print', text: W('print', s), onclick: () => window.print() })),
    el('table', { class: 'statement' }, el('thead', {}, head), el('tbody', {}, ...body)));
  say('');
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

// ---------------------------------------------------------------- v17.9: an export edition
// #/<version>/export:<edition>: the edition's own module draws its panel in the main area (package 5.2); the page
// hands it its helpers and knows nothing else of it, so a later edition adds a module and changes nothing here
async function drawExport(s) {
  const name = s.entity.slice('export:'.length);
  if (!/^[a-z]+$/.test(name)) throw new Error('no such export edition: ' + name);
  const mod = await import('./export/' + name + '.js');
  $('pager').replaceChildren();
  say('');
  const L = lang(s);
  // v17.11 (Basic 2): the page's own helpers an edition may use: a reference's values as the forms offer them
  // (optionsFor), the order of an entity's form as this person arranged it (17.6), and the edition's state kept in the
  // address under `e` (page_facts.edition_state_key) without redrawing the page (replaceState fires no hashchange)
  const formOrder = ent => {
    const decl = declaredForm(ent);
    return decl ? arranged(s, decl).form.sections.flatMap(sc => sc.fields.map(x => x.name)) : null;
  };
  await mod.openPanel({ s, P, L, tech: techOn(s), api: API, el, grid: $('grid'), local: !!window.ALNASEH_LOCAL,
                        company: tree && tree.context ? tree.context.company : null,
                        optionsFor: (target, attr) => optionsFor(target, attr, s), formOrder,
                        setState: e => history.replaceState(null, '', hashOf({ ...s, e })) });
}

// ---------------------------------------------------------------- render
async function render() {
  const s = state();
  try {
    const meta = await get('');
    if (!s.version) {
      // v17.10 (page_facts.newest_version = highest_ready): the tier lists versions in numeric order; the newest is
      // the last one READY (17.9 took the last that exists, which may still be provisioning, or have failed)
      const ready = meta.versions.filter(v => v.provisioning && v.provisioning.state === 'ready');
      if (!ready.length) return say('No version is ready yet', true);
      return go({ version: ready[ready.length - 1].version });
    }
    if (loaded.version !== s.version || loaded.as !== s.as || loaded.company !== s.company || loaded.chooser) {
      P = await get('/' + s.version + '/presentation').catch(e => { if (e.status === 404) return null; throw e; });
      const i = meta.instance;
      $('instance').textContent = `PostgreSQL ${i.server_version}`;
      $('version').replaceChildren(...meta.versions.map(v =>
        el('option', { value: v.version, text: `${v.version}${v.exists ? '' : ' (—)'}` })));
      $('version').value = s.version;
      const users = await get('/' + s.version + '/users').catch(() => []);
      // v17.12 (R-4): on the hosted stack "Read as" begins with an empty choice (the word choose), never the tier's own
      // login; on the device the device's login is still offered (everything there is the device's own)
      const device = !!window.ALNASEH_LOCAL;
      $('as').replaceChildren(el('option', { value: '', text: device ? (P ? W('tier_login', s) : "the tier's own login")
                                                                     : (P ? W('choose', s) : 'Choose a person') }),
        ...users.map(u => el('option', { value: u.user_code,
          text: u.user_code + (u.can_login ? '' : ' — ' + (P ? W('retired', s) : 'retired')) })));
      $('as').value = s.as;
      tree = null;
      // v17.12 (R-4): hosted, with no person, the page draws only the chooser and asks nothing of the person routes
      if (!s.as && !device) {
        $('entities').replaceChildren(); $('grid').replaceChildren(); $('pager').replaceChildren();
        loaded = { version: s.version, as: s.as, company: s.company, chooser: true };
        applyFrame(s);
        return say(P ? W('choose', s) + ': ' + W('read_as', s) : 'Choose a person to read as', false);
      }
      if (P) {
        try { tree = await get('/' + s.version + '/tree' + (s.as ? '?as=' + encodeURIComponent(s.as) : '')); }
        catch (e) {
          $('entities').replaceChildren();
          loaded = { version: s.version, as: s.as, company: s.company };
          applyFrame(s);
          return say(/^retired user/.test(e.message) ? W('retired', s) + ': ' + s.as : e.message, true);
        }
        // v17.3: the company context - the person's companies, the one shown
        const cx = tree.context;
        if ($('company_box')) $('company_box').hidden = !cx;
        if (cx && $('company')) {
          $('company').replaceChildren(...cx.companies.map(code => el('option', { value: code, text: code })));
          $('company').value = cx.company || '';
          if (!cx.companies.length) say(W('no_company', s), true);
        }
        open.add('b:entities'); open.add('b:operations');
        // entity_nesting.owners_collapsed: yes = an owner in the tree starts collapsed; no = open
        if (needOne('entity_nesting', 'owners_collapsed', nestRule('owners_collapsed'), ['yes', 'no']) === 'no') {
          const walk = ns => { for (const n of ns) if (n.children?.length) { open.add('e:' + n.entity); walk(n.children); } };
          for (const b of tree.branches) walk(b.children.filter(n => !n.process));
        }
      }
      loaded = { version: s.version, as: s.as, company: s.company };
    }
    applyFrame(s);
    // old links named a relation (public.currencies); with names, the entity is enough
    if (P && s.entity && s.entity.includes('.')) return go({ ...s, entity: s.entity.split('.').pop() });
    if (P && s.entity && !findNode(s.entity)) {
      // an owned entity is not a node of the tree (v16.2): its rows open under its owner's
      for (const b of tree.branches) { const hit = (function find(ns) { for (const n of ns) {
        if ((n.owns || []).some(o => o.entity === s.entity)) return n; const r = find(n.children); if (r) return r; } })(b.children);
        if (hit) return go({ ...s, entity: hit.entity, do: '' }); }
    }
    if (P && s.entity) { const f = findNode(s.entity); if (f) { open.add('b:' + f.branch.branch);
      for (const n of f.path) open.add('e:' + n.entity); } }
    if (P) drawTree(s); else await drawPlainList(s);
    if (!s.entity) { $('grid').replaceChildren(); $('pager').replaceChildren();
                     return say(P ? W('choose', s) : 'Choose an entity on the left.'); }
    if (P && s.entity.startsWith('report:')) return await drawDocument(s);
    if (P && s.entity.startsWith('export:')) return await drawExport(s);       // v17.9: an export edition's panel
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
$('as').addEventListener('change', () => go({ ...state(), as: $('as').value, company: '', offset: 0, do: '', e: '' }));
if ($('company')) $('company').addEventListener('change',
  () => go({ ...state(), company: $('company').value, offset: 0, do: '', e: '' }));   // v17.10: `e` never follows
$('lang').addEventListener('click', () => go({ ...state(), lang: lang(state()) === 'ar' ? 'en' : 'ar' }));
$('tech').addEventListener('change', () => go({ ...state(), tech: $('tech').checked ? '1' : '0' }));
$('filter').addEventListener('input', applyFilter);
if ($('token')) $('token').addEventListener('change', () => {
  $('token').value ? sessionStorage.setItem(TOKEN_KEY, $('token').value) : sessionStorage.removeItem(TOKEN_KEY);
});
addEventListener('hashchange', render);
render();
