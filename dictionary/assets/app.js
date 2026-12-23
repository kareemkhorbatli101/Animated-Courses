/* The picture dictionary's own engine.
 *
 * It belongs to this course and to no other.  The owner's standing decision
 * is that every course on the site carries its own app.js and its own
 * app.css, so that a change made for one book cannot reach into another.
 *
 * It also has its own progress key.  A key shared between two courses means
 * that finishing a unit in one book ticks a unit in the other, and the gate
 * `site_progress_keys` fails the build when two courses write the same one.
 */
(function () {
  'use strict';

  var KEY = 'la.picdict.v1';

  /* ------------------------------------------------------------- storage */
  var Store = {
    read: function () {
      try {
        var raw = window.localStorage.getItem(KEY);
        return raw ? JSON.parse(raw) : {};
      } catch (e) { return {}; }
    },
    write: function (obj) {
      try { window.localStorage.setItem(KEY, JSON.stringify(obj)); }
      catch (e) { /* a private window, or storage turned off: carry on */ }
    },
    get: function (k, dflt) {
      var v = Store.read()[k];
      return v === undefined ? dflt : v;
    },
    set: function (k, v) {
      var o = Store.read();
      o[k] = v;
      Store.write(o);
    }
  };

  /* -------------------------------------------------------------- Arabic */
  function arabic() {
    var btn = document.getElementById('arbtn');
    function apply(on) {
      document.body.classList.toggle('ar-on', !!on);
      if (btn) {
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
        btn.textContent = on ? 'Arabic on' : 'Arabic off';
      }
    }
    apply(Store.get('ar', true));
    if (btn) {
      btn.addEventListener('click', function () {
        var on = !document.body.classList.contains('ar-on');
        Store.set('ar', on);
        apply(on);
      });
    }
  }

  /* -------------------------------------------------------------- speech */
  function speech() {
    var can = 'speechSynthesis' in window;
    var btns = document.querySelectorAll('[data-say]');
    for (var i = 0; i < btns.length; i++) {
      (function (b) {
        if (!can) { b.disabled = true; b.title = 'This browser has no voice'; return; }
        b.addEventListener('click', function () {
          try {
            window.speechSynthesis.cancel();
            var u = new window.SpeechSynthesisUtterance(b.getAttribute('data-say'));
            u.lang = 'en-GB';
            u.rate = 0.92;
            window.speechSynthesis.speak(u);
          } catch (e) { /* a voice that will not start is not an error here */ }
        });
      }(btns[i]));
    }
  }

  /* --------------------------------------------------------------- marks */
  function norm(s) {
    return String(s || '')
      .toLowerCase()
      .replace(/[\u2018\u2019']/g, '')
      .replace(/[^a-z0-9 ]+/g, ' ')
      .replace(/\b(a|an|the)\b/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  /* -------------------------------------------------- name the picture   */
  function naming(root) {
    var items = root.querySelectorAll('li[data-answer]');
    var saveKey = 'q:' + root.getAttribute('data-ex');
    var saved = Store.get(saveKey, {});

    for (var i = 0; i < items.length; i++) {
      (function (li, idx) {
        var input = li.querySelector('input[type="text"]');
        if (!input) { return; }
        if (saved[idx]) { input.value = saved[idx]; }
        input.addEventListener('input', function () {
          var o = Store.get(saveKey, {});
          o[idx] = input.value;
          Store.set(saveKey, o);
          li.classList.remove('is-yes', 'is-no');
          var m = li.querySelector('.mark');
          if (m) { m.textContent = ''; }
        });
        input.addEventListener('keydown', function (ev) {
          if (ev.key === 'Enter') { ev.preventDefault(); mark(); }
        });
      }(items[i], i));
    }

    function mark() {
      var right = 0;
      for (var i = 0; i < items.length; i++) {
        var li = items[i];
        var input = li.querySelector('input[type="text"]');
        var m = li.querySelector('.mark');
        var want = norm(li.getAttribute('data-answer'));
        var alt = norm(li.getAttribute('data-also') || '');
        var got = norm(input ? input.value : '');
        var ok = got.length > 0 && (got === want || (alt && got === alt));
        li.classList.toggle('is-yes', ok);
        li.classList.toggle('is-no', !ok);
        if (m) { m.textContent = ok ? 'correct' : 'not yet'; }
        if (ok) { right++; }
      }
      show(right);
      if (right === items.length) { done(root); }
    }

    function reveal() {
      for (var i = 0; i < items.length; i++) { items[i].classList.add('show'); }
    }

    function reset() {
      Store.set(saveKey, {});
      for (var i = 0; i < items.length; i++) {
        var li = items[i];
        li.classList.remove('is-yes', 'is-no', 'show');
        var input = li.querySelector('input[type="text"]');
        if (input) { input.value = ''; }
        var m = li.querySelector('.mark');
        if (m) { m.textContent = ''; }
      }
      show(null);
    }

    function show(right) {
      var s = root.querySelector('.score');
      if (!s) { return; }
      s.textContent = right === null ? ''
        : right + ' of ' + items.length + ' right';
    }

    wire(root, mark, reveal, reset);
  }

  /* --------------------------------------------- match picture to word   */
  function match(root) {
    var left = root.querySelectorAll('.col.pics button');
    var right = root.querySelectorAll('.col.words button');
    var picked = null;
    var hit = 0;
    var total = left.length;

    function clearPicked() {
      if (picked) { picked.setAttribute('aria-pressed', 'false'); }
      picked = null;
    }

    function tap(btn, side) {
      if (btn.classList.contains('done')) { return; }
      if (!picked) {
        picked = btn;
        btn.setAttribute('aria-pressed', 'true');
        return;
      }
      if (picked === btn) { clearPicked(); return; }
      if (picked.getAttribute('data-side') === side) {
        clearPicked();
        picked = btn;
        btn.setAttribute('aria-pressed', 'true');
        return;
      }
      if (picked.getAttribute('data-pair') === btn.getAttribute('data-pair')) {
        picked.classList.add('done');
        btn.classList.add('done');
        picked.setAttribute('aria-pressed', 'false');
        hit++;
        picked = null;
        score();
        if (hit === total) { done(root); }
      } else {
        var a = picked, b = btn;
        a.classList.add('wrong');
        b.classList.add('wrong');
        window.setTimeout(function () {
          a.classList.remove('wrong');
          b.classList.remove('wrong');
        }, 500);
        clearPicked();
      }
    }

    function score() {
      var s = root.querySelector('.score');
      if (s) { s.textContent = hit + ' of ' + total + ' paired'; }
    }

    function bind(list, side) {
      for (var i = 0; i < list.length; i++) {
        (function (b) {
          b.setAttribute('data-side', side);
          b.addEventListener('click', function () { tap(b, side); });
        }(list[i]));
      }
    }
    bind(left, 'pic');
    bind(right, 'word');

    var reset = root.querySelector('[data-act="reset"]');
    if (reset) {
      reset.addEventListener('click', function () {
        hit = 0;
        clearPicked();
        var all = root.querySelectorAll('.pairs button');
        for (var i = 0; i < all.length; i++) {
          all[i].classList.remove('done', 'wrong');
          all[i].setAttribute('aria-pressed', 'false');
        }
        score();
      });
    }
  }

  function wire(root, mark, reveal, reset) {
    var b;
    b = root.querySelector('[data-act="check"]');
    if (b) { b.addEventListener('click', mark); }
    b = root.querySelector('[data-act="reveal"]');
    if (b) { b.addEventListener('click', reveal); }
    b = root.querySelector('[data-act="reset"]');
    if (b) { b.addEventListener('click', reset); }
  }

  /* ------------------------------------------------------------ progress */
  function done(root) {
    var cat = document.body.getAttribute('data-cat');
    if (!cat) { return; }
    var kind = root.getAttribute('data-kind') || 'ex';
    var o = Store.get('done', {});
    o[cat + ':' + kind] = 1;
    Store.set('done', o);
    paintCrumb();
  }

  function paintCrumb() {
    var el = document.getElementById('catdone');
    if (!el) { return; }
    var cat = document.body.getAttribute('data-cat');
    var o = Store.get('done', {});
    var n = (o[cat + ':name'] ? 1 : 0) + (o[cat + ':match'] ? 1 : 0);
    el.textContent = n === 2 ? 'both exercises done'
      : n === 1 ? 'one exercise done' : '';
  }

  /* the index marks which categories have been finished */
  function indexTicks() {
    var o = Store.get('done', {});
    var cats = document.querySelectorAll('a.cat[data-cat]');
    for (var i = 0; i < cats.length; i++) {
      var c = cats[i].getAttribute('data-cat');
      var n = (o[c + ':name'] ? 1 : 0) + (o[c + ':match'] ? 1 : 0);
      var t = cats[i].querySelector('.tick');
      if (t) { t.textContent = n === 2 ? '\u2713 done' : n === 1 ? '\u00b7 started' : ''; }
    }
  }

  /* -------------------------------------------------------------- search */
  function find() {
    var box = document.getElementById('find');
    var out = document.getElementById('results');
    if (!box || !out || !window.WORDS) { return; }
    box.addEventListener('input', function () {
      var q = box.value.trim().toLowerCase();
      out.innerHTML = '';
      if (q.length < 2) { return; }
      var n = 0;
      for (var i = 0; i < window.WORDS.length && n < 24; i++) {
        var w = window.WORDS[i];
        if (w[0].toLowerCase().indexOf(q) < 0 && w[1].indexOf(q) < 0) { continue; }
        var a = document.createElement('a');
        a.href = w[2];
        a.innerHTML = '<span class="k"></span> <span class="v"></span>';
        a.firstChild.textContent = w[0];
        a.lastChild.textContent = w[1] + ' \u00b7 ' + w[3];
        out.appendChild(a);
        n++;
      }
      if (!n) {
        var p = document.createElement('p');
        p.className = 'v';
        p.textContent = 'Nothing here by that name.';
        out.appendChild(p);
      }
    });
  }

  /* ---------------------------------------------------------------- boot */
  function boot() {
    arabic();
    speech();
    var roots = document.querySelectorAll('[data-ex]');
    for (var i = 0; i < roots.length; i++) {
      var r = roots[i];
      if (r.getAttribute('data-kind') === 'match') { match(r); }
      else { naming(r); }
    }
    paintCrumb();
    indexTicks();
    find();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
}());
