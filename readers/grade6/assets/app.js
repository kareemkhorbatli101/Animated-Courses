/* The Olive Hill readers' own engine.
 *
 * Its own: every course on this site carries its own app.js, so a change
 * made for one book cannot reach into another.  Its own progress key too -
 * a key shared between two courses ticks units the learner never did, and
 * the site gate fails a build when two courses write the same one.
 *
 * The key is written into the page by the builder, because Book One and
 * Book Two share this script and must not share a key.
 */
(function () {
  'use strict';

  var KEY = (document.body && document.body.getAttribute('data-key')) ||
            'la.readers.v1';

  var Store = {
    read: function () {
      try {
        var raw = window.localStorage.getItem(KEY);
        return raw ? JSON.parse(raw) : {};
      } catch (e) { return {}; }
    },
    write: function (o) {
      try { window.localStorage.setItem(KEY, JSON.stringify(o)); }
      catch (e) { /* private window, or storage off: carry on */ }
    },
    get: function (k, d) {
      var v = Store.read()[k];
      return v === undefined ? d : v;
    },
    set: function (k, v) { var o = Store.read(); o[k] = v; Store.write(o); }
  };

  /* ------------------------------------------------- the Arabic, and its size */
  function arabic() {
    var btn = document.getElementById('arbtn');
    function apply(on) {
      document.body.classList.toggle('ar-off', !on);
      if (btn) {
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
        btn.textContent = on ? 'Arabic on' : 'Arabic off';
      }
    }
    apply(Store.get('ar', true));
    if (btn) {
      btn.addEventListener('click', function () {
        var on = document.body.classList.contains('ar-off');
        Store.set('ar', on);
        apply(on);
      });
    }

    var big = document.getElementById('bigbtn');
    function applyBig(on) {
      document.body.classList.toggle('big-ar', !!on);
      if (big) {
        big.setAttribute('aria-pressed', on ? 'true' : 'false');
        big.textContent = on ? 'Big Arabic' : 'Big Arabic';
      }
    }
    applyBig(Store.get('bigar', false));
    if (big) {
      big.addEventListener('click', function () {
        var on = !document.body.classList.contains('big-ar');
        Store.set('bigar', on);
        applyBig(on);
      });
    }
  }

  /* ----------------------------------------------------------------- reading */
  function speech() {
    var can = 'speechSynthesis' in window;
    var btns = document.querySelectorAll('[data-say]');
    for (var i = 0; i < btns.length; i++) {
      (function (b) {
        if (!can) {
          b.disabled = true;
          b.title = 'This browser has no voice';
          return;
        }
        b.addEventListener('click', function () {
          try {
            window.speechSynthesis.cancel();
            var u = new window.SpeechSynthesisUtterance(
              b.getAttribute('data-say'));
            u.lang = b.getAttribute('data-lang') || 'en-GB';
            u.rate = 0.85;
            window.speechSynthesis.speak(u);
          } catch (e) { /* a voice that will not start is not an error */ }
        });
      }(btns[i]));
    }
  }

  /* --------------------------------------------------------------- questions */
  function quiz(root) {
    var story = root.getAttribute('data-story');
    var items = root.querySelectorAll('li[data-answer]');
    var right = 0;
    var answered = 0;

    function show() {
      var s = root.querySelector('.score');
      if (!s) { return; }
      s.textContent = answered
        ? right + ' of ' + items.length + ' right'
        : '';
      if (answered === items.length) {
        var o = Store.get('done', {});
        o[story] = right;
        Store.set('done', o);
      }
    }

    for (var i = 0; i < items.length; i++) {
      (function (li) {
        var want = parseInt(li.getAttribute('data-answer'), 10);
        var opts = li.querySelectorAll('.opts button');
        for (var j = 0; j < opts.length; j++) {
          (function (b, k) {
            b.addEventListener('click', function () {
              if (li.getAttribute('data-done')) { return; }
              li.setAttribute('data-done', '1');
              answered++;
              for (var m = 0; m < opts.length; m++) {
                opts[m].disabled = true;
                if (m === want) { opts[m].classList.add('right'); }
              }
              if (k === want) { right++; }
              else { b.classList.add('wrong'); }
              show();
            });
          }(opts[j], j));
        }
      }(items[i]));
    }
  }

  /* the shelf marks the stories whose questions are finished */
  function shelfTicks() {
    var o = Store.get('done', {});
    var cards = document.querySelectorAll('a.story[data-story]');
    for (var i = 0; i < cards.length; i++) {
      var k = cards[i].getAttribute('data-story');
      var t = cards[i].querySelector('.tick');
      if (t && o[k] !== undefined) {
        t.textContent = '\u2713 ' + o[k] + '/3';
      }
    }
  }

  function boot() {
    arabic();
    speech();
    var q = document.querySelector('.quiz[data-story]');
    if (q) { quiz(q); }
    shelfTicks();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
}());
