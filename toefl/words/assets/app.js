/* 450 Academic Words for TOEFL - this course's own engine.
 *
 * Its own storage key, never a donor's: gates/site_progress_keys fails the
 * build when two books write one key, and every lifted engine on this site has
 * inherited its donor's at least once.
 *
 * Nothing is fetched.  The pages open from a folder with no server, so speech
 * is the device's own voice and every answer is marked here, in the page.
 */
(function () {
  'use strict';

  var KEY = 'la.toeflwords.v1';

  /* ---------------- store ---------------- */
  var Store = {
    all: function () {
      try { return JSON.parse(window.localStorage.getItem(KEY) || '{}'); }
      catch (e) { return {}; }
    },
    get: function (k, dflt) {
      var v = Store.all()[k];
      return v === undefined ? dflt : v;
    },
    set: function (k, v) {
      try {
        var a = Store.all();
        a[k] = v;
        window.localStorage.setItem(KEY, JSON.stringify(a));
      } catch (e) { /* private mode: the page still works, it just forgets */ }
    }
  };

  /* ---------------- Arabic on / off, remembered ---------------- */
  function arabic() {
    var on = Store.get('arabic', true);
    document.body.classList.toggle('ar-on', !!on);
    var b = document.getElementById('arbtn');
    if (!b) { return; }
    function paint() {
      b.textContent = on ? 'Arabic: on' : 'Arabic: off';
      b.classList.toggle('on', !!on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    }
    paint();
    b.addEventListener('click', function () {
      on = !on;
      document.body.classList.toggle('ar-on', on);
      Store.set('arabic', on);
      paint();
    });
  }

  /* ---------------- hide the words ----------------
     The three exercises are built from the same ten sentences the word list
     prints, so with the list open the answers are all above the question.
     This folds the list away and makes the exercises a real test; the choice
     is remembered, because a learner who wants it wants it on every unit. */
  function foldWords() {
    var b = document.getElementById('foldbtn'),
        sec = document.getElementById('wordlist');
    if (!b || !sec) { return; }
    var hid = Store.get('fold', false);
    function paint() {
      sec.hidden = !!hid;
      b.textContent = hid ? 'Show the words' : 'Hide the words';
      b.classList.toggle('on', !!hid);
      b.setAttribute('aria-expanded', hid ? 'false' : 'true');
    }
    paint();
    b.addEventListener('click', function () {
      hid = !hid;
      Store.set('fold', hid);
      paint();
    });
  }

  /* ---------------- speech: the device's own voice ----------------
     A URL is not a sound and a listed voice is not a spoken one, so the
     button reports what actually happened rather than assuming. */
  var synth = window.speechSynthesis;
  function say(text, lang) {
    if (!synth) { return false; }
    try {
      synth.cancel();
      var u = new window.SpeechSynthesisUtterance(text);
      u.lang = lang || 'en-US';
      u.rate = lang && lang.indexOf('ar') === 0 ? 0.85 : 0.92;
      synth.speak(u);
      return true;
    } catch (e) { return false; }
  }
  function speech() {
    var btns = document.querySelectorAll('[data-say]');
    if (!synth) {
      Array.prototype.forEach.call(btns, function (b) {
        b.disabled = true;
        b.title = 'This browser has no speech voice';
      });
      return;
    }
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener('click', function () {
        say(b.getAttribute('data-say'), b.getAttribute('data-lang'));
      });
    });
  }

  /* ---------------- gap fill ----------------
     Marked here, with the learner's own typing.  The version this replaces
     had no input at all: "Show answers" revealed a printed sentence, so a
     learner could never be wrong. */
  function norm(s) {
    return String(s).toLowerCase().replace(/[\u2018\u2019']/g, "'")
      .replace(/[^a-z']/g, '');
  }

  function gaps(root) {
    var items = root.querySelectorAll('li[data-a]');
    if (!items.length) { return null; }
    var pid = root.getAttribute('data-ex');

    function state() {
      var v = [];
      Array.prototype.forEach.call(items, function (li) {
        v.push(li.querySelector('.inp').value);
      });
      return v;
    }
    function restore() {
      var v = Store.get(pid + '.typed', null);
      if (!v) { return; }
      Array.prototype.forEach.call(items, function (li, i) {
        if (v[i]) { li.querySelector('.inp').value = v[i]; }
      });
    }
    restore();

    Array.prototype.forEach.call(items, function (li) {
      li.querySelector('.inp').addEventListener('input', function () {
        li.classList.remove('is-ok', 'is-no');
        Store.set(pid + '.typed', state());
      });
    });

    return {
      check: function () {
        var right = 0;
        Array.prototype.forEach.call(items, function (li) {
          var want = li.getAttribute('data-a'),
              got = li.querySelector('.inp').value;
          var ok = norm(got) === norm(want) && norm(got) !== '';
          li.classList.toggle('is-ok', ok);
          li.classList.toggle('is-no', !ok);
          if (ok) { right++; }
        });
        return {right: right, of: items.length};
      },
      reveal: function () {
        Array.prototype.forEach.call(items, function (li) {
          li.classList.add('show');
        });
      },
      reset: function () {
        Array.prototype.forEach.call(items, function (li) {
          li.classList.remove('is-ok', 'is-no', 'show');
          li.querySelector('.inp').value = '';
        });
        Store.set(pid + '.typed', null);
      }
    };
  }

  /* ---------------- match ---------------- */
  function match(root) {
    var left = root.querySelectorAll('.col.a .tile'),
        right = root.querySelectorAll('.col.b .tile');
    if (!left.length) { return null; }
    var sel = null, done = 0, wrong = 0;

    function clear(t) { t.classList.remove('wrong'); }

    function pick(t) {
      if (t.classList.contains('done')) { return; }
      Array.prototype.forEach.call(root.querySelectorAll('.tile'), clear);
      if (!sel) { sel = t; t.classList.add('sel'); return; }
      if (sel === t) { sel.classList.remove('sel'); sel = null; return; }
      var sameCol = sel.parentNode === t.parentNode;
      if (sameCol) { sel.classList.remove('sel'); sel = t; t.classList.add('sel'); return; }
      if (sel.getAttribute('data-p') === t.getAttribute('data-p')) {
        sel.classList.remove('sel');
        sel.classList.add('done');
        t.classList.add('done');
        sel = null;
        done++;
      } else {
        sel.classList.add('wrong');
        t.classList.add('wrong');
        sel.classList.remove('sel');
        sel = null;
        wrong++;
      }
      paint();
    }
    var out = root.querySelector('.score');
    function paint() {
      if (!out) { return; }
      out.textContent = done + ' of ' + left.length +
        (wrong ? '  \u00b7  ' + wrong + ' wrong ' + (wrong === 1 ? 'try' : 'tries') : '');
      out.className = 'score' + (done === left.length ? ' good' : '');
    }
    Array.prototype.forEach.call(root.querySelectorAll('.tile'), function (t) {
      t.addEventListener('click', function () { pick(t); });
    });
    paint();
    return {
      reset: function () {
        Array.prototype.forEach.call(root.querySelectorAll('.tile'), function (t) {
          t.classList.remove('done', 'sel', 'wrong');
        });
        sel = null; done = 0; wrong = 0; paint();
      }
    };
  }

  /* ---------------- wire every exercise ---------------- */
  function exercises() {
    Array.prototype.forEach.call(document.querySelectorAll('[data-ex]'), function (root) {
      var g = gaps(root), m = match(root);
      var ck = root.querySelector('[data-act="check"]'),
          sh = root.querySelector('[data-act="show"]'),
          rs = root.querySelector('[data-act="reset"]'),
          out = root.querySelector('.score');

      if (ck && g) {
        ck.addEventListener('click', function () {
          var r = g.check();
          if (out) {
            out.textContent = r.right + ' of ' + r.of + ' right';
            out.className = 'score ' + (r.right === r.of ? 'good' : 'bad');
          }
          if (sh) { sh.disabled = false; }
          Store.set(root.getAttribute('data-ex') + '.best',
            Math.max(r.right, Store.get(root.getAttribute('data-ex') + '.best', 0)));
          mark();
        });
      }
      if (sh && g) {
        sh.addEventListener('click', function () { g.reveal(); sh.disabled = true; });
        sh.disabled = true;
      }
      if (rs) {
        rs.addEventListener('click', function () {
          if (g) { g.reset(); }
          if (m) { m.reset(); }
          if (out) { out.textContent = ''; out.className = 'score'; }
          if (sh) { sh.disabled = true; }
        });
      }
    });
  }

  /* ---------------- progress ---------------- */
  function mark() {
    var u = document.body.getAttribute('data-unit');
    if (u) { Store.set('u' + u + '.seen', true); }
  }
  function indexTicks() {
    Array.prototype.forEach.call(document.querySelectorAll('.unit[data-u]'), function (a) {
      if (Store.get('u' + a.getAttribute('data-u') + '.seen', false)) {
        a.classList.add('seen');
      }
    });
    var n = 0, t = document.querySelectorAll('.unit[data-u]').length;
    Array.prototype.forEach.call(document.querySelectorAll('.unit[data-u]'), function (a) {
      if (a.classList.contains('seen')) { n++; }
    });
    var s = document.getElementById('seen');
    if (s && t) { s.textContent = n + ' of ' + t + ' units opened'; }
  }

  /* ---------------- search, over all 450 ---------------- */
  function find() {
    var q = document.getElementById('q'), box = document.getElementById('hits');
    if (!q || !box || !window.WORDS) { return; }
    function esc(s) {
      return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')
        .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }
    q.addEventListener('input', function () {
      var t = q.value.trim().toLowerCase();
      if (t.length < 2) { box.innerHTML = ''; return; }
      var hits = window.WORDS.filter(function (w) {
        return w[0].indexOf(t) === 0 || w[2].indexOf(t) >= 0 || w[3].indexOf(t) >= 0;
      }).slice(0, 40);
      if (!hits.length) { box.innerHTML = '<p>No word matches that.</p>'; return; }
      box.innerHTML = hits.map(function (w) {
        var u = String(w[1]);
        return '<div class="hit"><span class="u">Unit ' + u + '</span>' +
          '<b>' + esc(w[0]) + '</b> <i>' + esc(w[4]) + '</i><br>' +
          '<span class="g">' + esc(w[2]) + '</span> &middot; ' + esc(w[3]) +
          ' <a href="unit-' + (u.length < 2 ? '0' + u : u) + '.html">open the unit &rarr;</a></div>';
      }).join('');
    });
  }

  function ready(fn) {
    if (document.readyState !== 'loading') { fn(); }
    else { document.addEventListener('DOMContentLoaded', fn); }
  }
  ready(function () {
    arabic();
    foldWords();
    speech();
    exercises();
    indexTicks();
    find();
    if (document.body.getAttribute('data-unit')) { mark(); indexTicks(); }
  });
}());
