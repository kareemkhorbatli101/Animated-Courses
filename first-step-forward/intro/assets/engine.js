/* ============================================================
   Unit missions - engine. SHARED BY EVERY UNIT.

   Nothing in this file may name a unit, a food, an ailment or a
   character. Everything a unit needs to say about itself arrives
   through window.UNIT (see unitN/content.js):
       U.slug       localStorage namespace, e.g. 'u7'
       U.label      'Unit 7', for the browser tab title
       U.heroIcons  the drawings across the top of index.html
       U.voiceTest  the sentence the voice "Test" button says
   A missing one is a build failure in verify.js, not a silent
   fallback: a fallback is how one unit ends up wearing another
   unit's name.

   Strict mode on purpose: an undeclared variable must fail loudly.
   ============================================================ */
(function () {
  'use strict';

  var U = window.UNIT, ICONS = window.ICONS, SCENES = window.SCENES;

  /* ---------------- the storage namespace ----------------
     Every key this course writes begins with COURSE_KEY, which the PAGE
     sets, plus the unit's own slug. It used to be the literal 'sf', which
     was fine while these pages only ever ran from a folder and nothing
     else was on the origin.

     On learnactively.com they share ONE origin with 38 other courses, and
     a bare prefix there is how three courses once ended up writing the
     same progress record and ticking each other's cards.

     The page sets it rather than this file holding it, so the engine
     stays ignorant of which course it is rendering. The fallback is NOT
     silent: an unset token is reported by the gate (every page must set
     it) but still resolves here, because a course that cannot save is
     worse than one saving under an unbranded key. That is the lesson of
     the ten books that read a donor's token and 404ed in silence. */
  var NS = (window.COURSE_KEY ? window.COURSE_KEY + '.' : 'sf') + U.slug + '.';

  /* A one-time carry from the old 'sf<slug>.' prefix. The ids inside a
     unit are identical under both prefixes and no other course ever wrote
     'sf<slug>.', so every record CAN be told apart and carried - unlike
     the site migration that could only carry 21 of 201 records because
     two courses numbered their screens the same way. Runs once, carries
     only what it finds, and never overwrites a newer record. */
  (function carryOldKeys() {
    if (NS === 'sf' + U.slug + '.') return;      /* nothing to carry from */
    try {
      if (localStorage.getItem(NS + '__carried')) return;
      var old = 'sf' + U.slug + '.', moved = 0, i, k;
      for (i = localStorage.length - 1; i >= 0; i--) {
        k = localStorage.key(i);
        if (k && k.indexOf(old) === 0) {
          var tail = k.slice(old.length);
          if (localStorage.getItem(NS + tail) === null) {
            localStorage.setItem(NS + tail, localStorage.getItem(k));
            moved++;
          }
        }
      }
      localStorage.setItem(NS + '__carried', String(moved));
    } catch (e) { /* a refusing store is not a reason to fail the page */ }
  }());

  /* ---------------- small helpers ---------------- */
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function $(id) { return document.getElementById(id); }
  function qs(sel, root) { return (root || document).querySelector(sel); }
  function qsa(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function on(node, ev, fn) { if (node) node.addEventListener(ev, fn); }

  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(NS + k); return v === null ? d : v; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(NS + k, v); } catch (e) { /* file:// may refuse */ } }
  };

  /* ---------------- text normalising + word diff ----------------
     These live in src/grade.js, loaded ahead of this file, because the
     build gate has to grade with EXACTLY the same rules. Two copies of
     normalize() meant the gate could pass a line the page could never
     score. */
  var normalize = window.GRADE.normalize;
  var words = window.GRADE.words;
  var align = window.GRADE.align;

  /* ============================================================
     VOICE
     Picks a real male/female voice per character instead of
     pitch-shifting one voice, loads voices properly through
     voiceschanged, and chunks long text so Chrome does not cut
     off after ~15 seconds.
     ============================================================ */
  var VOICE = (function () {
    var all = [], loaded = false, waiting = [], assigned = {}, chosenOverride = null;
    var gen = 0, warmed = false;

    var FEM = /(zira|aria|jenny|michelle|ana\b|eva\b|hazel|libby|sonia|maisie|clara|natasha|samantha|victoria|karen|moira|tessa|fiona|serena|allison|ava\b|susan|joanna|salli|kendra|kimberly|amy\b|emma|female|woman|girl)/i;
    var MASC = /(david|mark\b|guy\b|ryan|christopher|roger|eric\b|steffan|george|james|thomas|daniel|alex\b|fred\b|oliver|arthur|liam|brian|matthew|justin|joey|russell|male|\bman\b|boy)/i;

    function supported() { return typeof window.speechSynthesis !== 'undefined' && typeof window.SpeechSynthesisUtterance !== 'undefined'; }

    function score(v) {
      var s = 0, n = (v.name || '') + ' ' + (v.voiceURI || ''), l = (v.lang || '').toLowerCase();
      if (l.indexOf('en-us') === 0) s += 40; else if (l.indexOf('en-gb') === 0) s += 32;
      else if (l.indexOf('en') === 0) s += 24; else s -= 100;
      if (/natural|neural/i.test(n)) s += 30;      // Windows 11 / Edge natural voices
      if (/google/i.test(n)) s += 18;              // Chrome bundled, good quality
      if (/online/i.test(n)) s += 10;
      if (/desktop/i.test(n)) s += 4;              // old SAPI, still intelligible
      if (/compact|eloquence|espeak/i.test(n)) s -= 25;
      if (v.localService) s += 3;                  // works offline from file://
      return s;
    }
    function genderOf(v) {
      var n = v.name || '';
      if (FEM.test(n)) return 'f';
      if (MASC.test(n)) return 'm';
      return '?';
    }

    function load() {
      if (!supported()) { loaded = true; flush(); return; }
      var v = window.speechSynthesis.getVoices() || [];
      if (!v.length) return;
      all = v.filter(function (x) { return (x.lang || '').toLowerCase().indexOf('en') === 0; });
      if (!all.length) all = v.slice();
      all.sort(function (a, b) { return score(b) - score(a); });
      loaded = true;
      flush();
    }
    function flush() { var w = waiting; waiting = []; w.forEach(function (f) { f(); }); }
    function ready(fn) {
      if (loaded) { fn(); return; }
      waiting.push(fn);
      load();
      if (!loaded) {
        var tries = 0, t = setInterval(function () {
          load(); tries++;
          if (loaded || tries > 24) { clearInterval(t); if (!loaded) { loaded = true; flush(); } }
        }, 120);
      }
    }
    if (supported()) {
      try { window.speechSynthesis.onvoiceschanged = load; } catch (e) { /* older engines */ }
      load();
    }

    /* Give every character in this scene a distinct voice where the
       machine has enough of them: matching gender first, then simply
       the next-best unused voice. */
    function cast(speakers) {
      assigned = {};
      if (!all.length) return;
      var usedIdx = {};
      function pick(g) {
        var i, v;
        for (i = 0; i < all.length; i++) { v = all[i]; if (!usedIdx[i] && genderOf(v) === g) { usedIdx[i] = 1; return v; } }
        for (i = 0; i < all.length; i++) { v = all[i]; if (!usedIdx[i] && genderOf(v) === '?') { usedIdx[i] = 1; return v; } }
        for (i = 0; i < all.length; i++) { v = all[i]; if (genderOf(v) === g) return v; }   // reuse
        return all[0];
      }
      speakers.forEach(function (name) {
        var g = (U.cast[name] && U.cast[name].g) || 'f';
        assigned[name] = pick(g);
      });
    }

    function voiceFor(name) {
      if (chosenOverride) return chosenOverride;
      return assigned[name] || all[0] || null;
    }
    /* Only fall back to a pitch nudge when the machine genuinely has
       no voice of that gender - never as the primary signal. */
    function pitchFor(name) {
      var v = voiceFor(name); if (!v) return 1;
      var want = (U.cast[name] && U.cast[name].g) || 'f';
      var got = genderOf(v);
      if (got === want) return 1;
      return want === 'm' ? 0.82 : 1.16;
    }

    function chunk(text) {
      // split after . ! ? without lookbehind - Safari below 16.4 refuses to
      // PARSE a lookbehind, which would take the whole script down.
      var src = String(text), parts = [], start = 0, k;
      for (k = 0; k < src.length; k++) {
        if ('.!?'.indexOf(src.charAt(k)) >= 0) {
          while (k + 1 < src.length && '.!?"\')'.indexOf(src.charAt(k + 1)) >= 0) k++;
          parts.push(src.slice(start, k + 1).trim());
          start = k + 1;
        }
      }
      if (start < src.length) parts.push(src.slice(start).trim());
      parts = parts.filter(function (p) { return p.length; });
      if (!parts.length) parts = [src];
      var out = [], buf = '';
      parts.forEach(function (p) {
        if ((buf + ' ' + p).trim().length > 180) { if (buf) out.push(buf.trim()); buf = p; }
        else buf = (buf + ' ' + p).trim();
      });
      if (buf) out.push(buf);
      return out.length ? out : [String(text)];
    }

    function warm() {
      if (warmed || !supported()) return;
      warmed = true;
      try { window.speechSynthesis.cancel(); } catch (e) { /* ignore */ }
    }

    function cancel() { gen++; if (supported()) { try { window.speechSynthesis.cancel(); } catch (e) { /* ignore */ } } }

    /* speak(text, opts) -> opts: {speaker, rate, onStart, onWord, onEnd, onError} */
    function speak(text, opts) {
      opts = opts || {};
      if (!supported()) { if (opts.onError) opts.onError('unsupported'); return function () { }; }
      var my = ++gen;
      ready(function () {
        if (my !== gen) return;
        try { window.speechSynthesis.cancel(); } catch (e) { /* ignore */ }
        var pieces = chunk(text), ci = 0, started = false;
        function next() {
          if (my !== gen) return;
          if (ci >= pieces.length) { if (opts.onEnd) opts.onEnd(); return; }
          var piece = pieces[ci++];
          var u = new window.SpeechSynthesisUtterance(piece);
          var v = voiceFor(opts.speaker);
          if (v) { u.voice = v; u.lang = v.lang || 'en-US'; } else { u.lang = 'en-US'; }
          u.rate = opts.rate || 0.9;
          u.pitch = opts.speaker ? pitchFor(opts.speaker) : 1;
          u.volume = 1;

          /* A machine with no installed voice can accept speak() and then
             fire nothing at all. Without this watchdog the conversation
             would wait forever on a line that is never spoken. */
          var settled = false, wd = 0;
          function settle(kind) {
            if (settled) return;
            settled = true;
            clearTimeout(wd);
            if (my !== gen) return;
            if (kind === 'error' && opts.onError) { opts.onError('speak'); return; }
            next();
          }
          function arm() {
            clearTimeout(wd);
            wd = setTimeout(function () {
              if (settled || my !== gen) return;
              // still genuinely talking on a slow machine? give it more time.
              var busy = false;
              try { busy = window.speechSynthesis.speaking || window.speechSynthesis.pending; } catch (e3) { busy = false; }
              if (busy) { arm(); return; }
              settle('end');
            }, Math.max(3500, 1000 + piece.length * 95));
          }

          u.onstart = function () {
            if (my !== gen) return;
            arm();
            if (!started) { started = true; if (opts.onStart) opts.onStart(); }
          };
          u.onboundary = function (e) {
            if (my !== gen || e.name !== 'word') return;
            arm();
            if (!opts.onWord) return;
            var rest = piece.slice(e.charIndex);
            opts.onWord((rest.split(/\s+/)[0] || ''));
          };
          u.onend = function () { settle('end'); };
          u.onerror = function () { settle('error'); };
          // Chrome drops the queue if speak() lands in the same tick as cancel()
          setTimeout(function () {
            if (my !== gen) return;
            try { window.speechSynthesis.speak(u); arm(); }
            catch (e2) { settle('error'); }
          }, 10);
        }
        next();
      });
      return function () { if (my === gen) cancel(); };
    }

    function list() { return all.slice(); }
    function override(uri) {
      chosenOverride = null;
      if (!uri) return;
      for (var i = 0; i < all.length; i++) if ((all[i].voiceURI || all[i].name) === uri) { chosenOverride = all[i]; return; }
    }

    /* What this machine can actually do, in the terms the readiness
       notice has to speak in. A bare count is not enough. An old Windows
       ships exactly ONE English voice, so cast() above has nothing to
       hand out and every character in a conversation speaks with the
       same throat - which is a listening lesson losing the one cue that
       tells two speakers apart. The gender tallies matter for the same
       reason: with no male voice at all, pitchFor() falls back to a
       pitch nudge, and the teacher should know that is what they are
       hearing rather than a real second speaker. */
    function profile() {
      var m = 0, f = 0, q = 0, i, g;
      for (i = 0; i < all.length; i++) {
        g = genderOf(all[i]);
        if (g === 'm') m++; else if (g === 'f') f++; else q++;
      }
      return {
        supported: supported(),
        count: all.length,
        male: m, female: f, unknown: q,
        first: all.length ? (all[0].name || '') : ''
      };
    }

    return { ready: ready, speak: speak, cancel: cancel, cast: cast, list: list,
             override: override, supported: supported, warm: warm, voiceFor: voiceFor,
             profile: profile };
  })();

  /* ============================================================
     PAGE STATE
     ============================================================ */
  var A = null;                 // current activity
  var lineIndex = 0, playing = false, rate = 0.9, subMode = 'en';
  var graded = {};              // questionKey -> true when answered right
  var totalQuestions = 0;

  /* ---------------- keyword flash card ---------------- */
  var kwTimer = 0;
  function flashKeyword(raw) {
    var key = String(raw || '').toLowerCase().replace(/[^a-z]/g, '');
    var item = U.keywords[key];
    var card = $('kw-card');
    if (!item || !card) return;
    clearTimeout(kwTimer);
    var iconName = ICONS.has(key) ? key : (ICONS.has(key.replace(/s$/, '')) ? key.replace(/s$/, '') : null);
    card.innerHTML = (iconName ? ICONS.svg(iconName, 34, '', item[0]) : '') +
      '<span class="kw-en">' + esc(item[0]) + '</span>' +
      '<span class="kw-ar" lang="ar" dir="rtl">' + esc(item[1]) + '</span>';
    card.classList.add('show');
    kwTimer = setTimeout(function () { card.classList.remove('show'); }, 1600);
  }

  /* ---------------- scene speaker highlight ---------------- */
  function setSpeaker(name) {
    var scene = $('scene');
    if (!scene) return;
    if (!name) { scene.classList.remove('has-speaker'); qsa('.pr', scene).forEach(function (p) { p.classList.remove('speaking'); }); return; }
    scene.classList.add('has-speaker');
    qsa('.pr', scene).forEach(function (p) {
      p.classList.toggle('speaking', p.getAttribute('data-speaker') === name);
    });
  }

  /* ---------------- reading ---------------- */
  function readingHTML(a) {
    var rows = a.reading.map(function (r) {
      var cls = 'r-row' + (r.head ? ' head' : '') + (r.note ? ' note' : '') +
        (r.warn ? ' warn' : '') + (r.neg ? ' neg' : '');
      return '<div class="' + cls + '">' +
        (r.icon ? ICONS.svg(r.icon, 30, '', r.icon) : '') +
        '<span class="r-t">' + esc(r.t) + '</span>' +
        (r.price ? '<span class="r-p">' + esc(r.price) + '</span>' : '') +
        '</div>';
    }).join('');
    return '<div class="reading">' + rows + '</div>' +
      '<div class="read-ar" lang="ar" dir="rtl">' + esc(a.readingAr) + '</div>';
  }

  /* ---------------- questions ---------------- */
  function questionHTML(q, key, label) {
    var opts = q.opts.map(function (o, i) {
      return '<label class="option" data-opt="' + i + '">' +
        '<input type="radio" name="' + key + '" value="' + i + '">' +
        (o.icon ? ICONS.svg(o.icon, 28, '', o.t) : '') +
        '<span class="opt-t">' + esc(o.t) + '</span></label>';
    }).join('');
    return '<div class="question" data-q="' + key + '">' +
      '<span class="qmeta">' + esc(label) + '</span>' +
      '<h3>' + esc(q.q) + '</h3>' +
      '<p class="q-ar" lang="ar" dir="rtl">' + esc(q.qAr || '') + '</p>' +
      '<div class="options">' + opts + '</div>' +
      '<button class="check-btn" data-check="' + key + '">Check answer</button>' +
      '<div class="feedback" id="fb-' + key + '"></div></div>';
  }

  function wireQuestions(a) {
    var sets = [{ list: a.preview, key: 'preview', label: 'BEFORE YOU LISTEN' },
                { list: a.followup, key: 'followup', label: 'AFTER YOU LISTEN' }];
    sets.forEach(function (set) {
      set.list.forEach(function (q, i) {
        var key = set.key + '-' + i;
        var btn = qs('[data-check="' + key + '"]');
        if (!btn) return;
        btn.onclick = function () {
          var picked = qs('input[name="' + key + '"]:checked');
          var fb = $('fb-' + key);
          if (!picked) {
            fb.className = 'feedback show retry';
            fb.textContent = 'Choose an answer, then check it.';
            return;
          }
          var ok = Number(picked.value) === q.correct;
          fb.className = 'feedback show ' + (ok ? 'good' : 'retry');
          fb.innerHTML = '<b>' + (ok ? 'Correct. ' : 'Not yet. ') + '</b>' + esc(q.fb) +
            '<div class="fb-ar" lang="ar" dir="rtl">' + esc(q.fbAr || '') + '</div>';
          var box = qs('[data-q="' + key + '"]');
          qsa('.option', box).forEach(function (o) {
            var i2 = Number(o.getAttribute('data-opt'));
            o.classList.toggle('is-right', ok && i2 === q.correct);
            o.classList.toggle('is-wrong', !ok && o.contains(picked));
          });
          if (ok && !graded[key]) {
            graded[key] = true;
            btn.disabled = true;
            btn.textContent = 'Answered ✓';
            updateScore();
          }
        };
      });
    });
  }

  function updateScore() {
    var n = Object.keys(graded).length;
    var chip = $('score-chip');
    if (chip) chip.textContent = n + ' / ' + totalQuestions + ' questions solved';
    if (n >= totalQuestions) {
      var b = $('complete-banner');
      if (b) b.classList.add('show');
    }
  }

  /* ============================================================
     LISTENING PLAYER
     ============================================================ */
  function populateLines() {
    var html = A.lines.map(function (l, i) {
      return '<button class="track-line' + (i === lineIndex ? ' current' : '') + '" data-line="' + i + '">' +
        '<b>' + String(i + 1).padStart(2, '0') + '</b>' +
        '<span><b>' + esc(l[0]) + ':</b> ' + esc(l[1]) + '</span></button>';
    }).join('');
    $('track-lines').innerHTML = html;
    qsa('[data-line]').forEach(function (b) {
      b.onclick = function () {
        lineIndex = Number(b.getAttribute('data-line'));
        playing = false;
        updateLine();
        speakLine(false);
      };
    });
  }

  function updateLine() {
    if (!A) return;
    var l = A.lines[lineIndex], sub = $('subtitle');
    if (!sub) return;
    sub.textContent = subMode === 'en' ? l[1] : subMode === 'ar' ? l[2] : '';
    sub.className = 'subtitle' + (subMode === 'ar' ? ' ar' : '');
    if (subMode === 'ar') { sub.setAttribute('lang', 'ar'); sub.setAttribute('dir', 'rtl'); }
    else { sub.removeAttribute('lang'); sub.removeAttribute('dir'); }
    $('player-title').textContent = 'Line ' + (lineIndex + 1) + ' of ' + A.lines.length + ' · ' + l[0];
    $('line-count').textContent = 'Line ' + (lineIndex + 1) + ' / ' + A.lines.length;
    $('line-dots').innerHTML = A.lines.map(function (_, i) {
      return '<i class="' + (i === lineIndex ? 'active' : '') + '"></i>';
    }).join('');
    qsa('[data-line]').forEach(function (b) {
      b.classList.toggle('current', Number(b.getAttribute('data-line')) === lineIndex);
    });
  }

  function setPlayBtn(label) { var b = $('play-toggle'); if (b) b.textContent = label; }

  function speakLine(auto) {
    var l = A.lines[lineIndex];
    setSpeaker(l[0]);
    $('player-status').textContent = l[0] + ' speaking…';
    VOICE.speak(l[1], {
      speaker: l[0], rate: rate,
      onStart: function () { setPlayBtn('⏸ Pause'); },
      onWord: flashKeyword,
      onEnd: function () {
        if (auto && playing && lineIndex < A.lines.length - 1) {
          lineIndex++; updateLine(); speakLine(true);
        } else {
          playing = false; setSpeaker(null); setPlayBtn('▶ Play');
          $('player-status').textContent = 'Ready';
        }
      },
      onError: function () {
        playing = false; setSpeaker(null); setPlayBtn('▶ Play');
        $('player-status').textContent = 'Audio unavailable';
        var al = $('voice-alert'); if (al) al.classList.add('show');
      }
    });
  }

  function togglePlay() {
    VOICE.warm();
    if (!VOICE.supported()) { var al = $('voice-alert'); if (al) al.classList.add('show'); return; }
    if (playing) {
      playing = false; VOICE.cancel(); setSpeaker(null);
      setPlayBtn('▶ Play'); $('player-status').textContent = 'Paused';
    } else {
      playing = true; speakLine(true);
    }
  }
  function goLine(d) {
    lineIndex = Math.max(0, Math.min(A.lines.length - 1, lineIndex + d));
    updateLine();
    if (playing) speakLine(true); else { VOICE.cancel(); setSpeaker(null); }
  }

  /* ============================================================
     CHALLENGE WIDGETS
     ============================================================ */
  function challengeHTML(c) {
    var body = '';
    if (c.type === 'sorter') {
      body = '<div class="chips" id="ch-pool"></div><div class="bins" id="ch-bins"></div>';
    } else if (c.type === 'matchgrid') {
      body = '<div style="overflow:auto"><table class="grid-tbl" id="ch-grid"></table></div>' +
        '<p class="note-line">' + esc(c.legend || '') + '</p>' +
        '<p class="chal-ar" lang="ar" dir="rtl">' + esc(c.legendAr || '') + '</p>';
    } else if (c.type === 'mathrows') {
      body = '<div id="ch-rows"></div>';
    } else if (c.type === 'truefalse') {
      body = '<div id="ch-rows"></div>';
    }
    return '<section class="panel full-row" id="challenge">' +
      '<div class="panel-heading"><h2>' + esc(c.title) + '</h2>' +
      '<span class="step-label">CHALLENGE</span></div>' +
      '<p class="chal-prompt">' + esc(c.prompt) + '</p>' +
      '<p class="chal-ar" lang="ar" dir="rtl">' + esc(c.promptAr || '') + '</p>' +
      body +
      '<button class="check-btn" id="ch-check">Check my answers</button>' +
      '<div class="feedback" id="ch-fb"></div></section>';
  }

  function wireChallenge(c) {
    var fb = $('ch-fb');
    function say(ok, msg) {
      fb.className = 'feedback show ' + (ok ? 'good' : 'retry');
      fb.textContent = msg;
      if (ok && !graded['challenge']) { graded['challenge'] = true; updateScore(); }
    }

    /* ---- sorter: tap a chip, then tap a bin (works on touch too) ---- */
    if (c.type === 'sorter') {
      var pool = $('ch-pool'), binsEl = $('ch-bins'), sel = null;
      var placed = {};
      pool.innerHTML = c.items.map(function (it, i) {
        return '<button class="chip" data-i="' + i + '">' + ICONS.svg(it.icon, 26, '', it.label) +
          '<span>' + esc(it.label) + '</span></button>';
      }).join('');
      binsEl.innerHTML = c.bins.map(function (b) {
        return '<div class="bin" data-bin="' + b.id + '"><div class="bin-h">' +
          (b.icon ? ICONS.svg(b.icon, 22, '', b.label) : '') +
          '<span>' + esc(b.label) + '</span>' +
          '<span class="bin-ar" lang="ar" dir="rtl">' + esc(b.labelAr || '') + '</span></div>' +
          '<div class="bin-items"></div></div>';
      }).join('');
      function clearSel() { qsa('.chip', document).forEach(function (x) { x.classList.remove('sel'); }); sel = null; }
      qsa('.chip', pool).forEach(function (chip) {
        chip.onclick = function () {
          if (chip.classList.contains('sel')) { clearSel(); return; }
          clearSel(); chip.classList.add('sel'); sel = chip;
        };
        chip.setAttribute('draggable', 'true');
        chip.addEventListener('dragstart', function (e) { sel = chip; try { e.dataTransfer.setData('text/plain', chip.getAttribute('data-i')); } catch (er) { } });
      });
      qsa('.bin', binsEl).forEach(function (bin) {
        function drop() {
          if (!sel) return;
          bin.querySelector('.bin-items').appendChild(sel);
          placed[sel.getAttribute('data-i')] = bin.getAttribute('data-bin');
          sel.classList.remove('sel', 'ok', 'no');
          sel = null;
          bin.classList.remove('over');
        }
        bin.onclick = drop;
        bin.addEventListener('dragover', function (e) { e.preventDefault(); bin.classList.add('over'); });
        bin.addEventListener('dragleave', function () { bin.classList.remove('over'); });
        bin.addEventListener('drop', function (e) { e.preventDefault(); drop(); });
      });
      pool.addEventListener('dragover', function (e) { e.preventDefault(); });
      pool.addEventListener('drop', function (e) {
        e.preventDefault();
        if (sel) { pool.appendChild(sel); delete placed[sel.getAttribute('data-i')]; sel.classList.remove('sel'); sel = null; }
      });
      $('ch-check').onclick = function () {
        var right = 0, done = 0;
        c.items.forEach(function (it, i) {
          var chip = qs('.chip[data-i="' + i + '"]');
          chip.classList.remove('ok', 'no');
          var where = placed[i];
          if (!where) return;
          done++;
          if (where === it.bin) { right++; chip.classList.add('ok'); } else { chip.classList.add('no'); }
        });
        if (done < c.items.length) {
          say(false, 'Place all ' + c.items.length + ' ' + (c.itemWord || 'cards') + ' first. ' + done + ' placed.');
          return;
        }
        say(right === c.items.length,
          right === c.items.length ? 'All correct — ' + right + ' / ' + c.items.length + '.'
            : right + ' / ' + c.items.length + ' correct. The red ones are in the wrong group — move them and check again.');
      };
    }

    /* ---- matchgrid: tri-state cells ---- */
    if (c.type === 'matchgrid') {
      var tbl = $('ch-grid');
      var head = '<tr><th></th>' + c.cols.map(function (col) {
        return '<th>' + (col.icon ? ICONS.svg(col.icon, 26, '', col.label) : '') + '<br>' + esc(col.label) + '</th>';
      }).join('') + '</tr>';
      var body2 = c.rows.map(function (r) {
        return '<tr><th style="text-align:left">' + esc(r.label) + '</th>' + c.cols.map(function (col) {
          return '<td><button class="cellbtn" data-k="' + r.id + ':' + col.id + '" data-v=""></button></td>';
        }).join('') + '</tr>';
      }).join('');
      tbl.innerHTML = head + body2;
      qsa('.cellbtn', tbl).forEach(function (b) {
        b.onclick = function () {
          var v = b.getAttribute('data-v');
          var nv = v === '' ? '1' : v === '1' ? '0' : '';
          b.setAttribute('data-v', nv);
          b.textContent = nv === '1' ? '✓' : nv === '0' ? '✗' : '';
          b.classList.remove('err');
        };
      });
      $('ch-check').onclick = function () {
        var right = 0, total = 0, wrong = 0;
        qsa('.cellbtn', tbl).forEach(function (b) {
          var want = c.key[b.getAttribute('data-k')];
          var got = b.getAttribute('data-v');
          var gotV = got === '' ? null : Number(got);
          if (want !== null && want !== undefined) total++;
          b.classList.remove('err');
          if (gotV === (want === undefined ? null : want)) { if (want !== null && want !== undefined) right++; }
          else { b.classList.add('err'); wrong++; }
        });
        say(wrong === 0, wrong === 0
          ? (c.okLine || 'Correct. Every box matches what the conversation says.')
          : right + ' / ' + total + ' right. Boxes with a red ring are wrong — grey ones should stay empty.');
      };
    }

    /* ---- mathrows: "<pre>unit × qty =" with the learner typing the total.
       Unit 7 counts dollars a pound; Unit 8 counts doses a day. The widget
       knows neither: pre/post and the two feedback lines come from the
       content, so a unit never has to ship its own copy of the widget. ---- */
    if (c.type === 'mathrows') {
      var pre = c.pre === undefined ? '' : c.pre;
      var post = c.post === undefined ? '' : c.post;
      $('ch-rows').innerHTML = c.rows.map(function (r, i) {
        return '<div class="pm-row">' + ICONS.svg(r.icon, 32, '', r.label) +
          '<span class="pm-lab">' + esc(r.label) + '</span>' +
          '<span class="pm-calc">' + esc(pre) + r.unit + ' × ' + r.qty + ' =</span>' +
          '<span>' + esc(pre) + '</span><input class="pm-in" id="pm-' + i + '" type="number" inputmode="numeric" min="0" step="1" aria-label="' + esc(r.label) + ' total">' +
          (post ? '<span class="pm-post">' + esc(post) + '</span>' : '') + '</div>';
      }).join('');
      $('ch-check').onclick = function () {
        var right = 0;
        c.rows.forEach(function (r, i) {
          var el = $('pm-' + i), v = Number(el.value);
          el.classList.remove('ok', 'no');
          if (el.value !== '' && v === r.answer) { right++; el.classList.add('ok'); } else { el.classList.add('no'); }
        });
        say(right === c.rows.length, right + ' / ' + c.rows.length + ' correct.' +
          (right === c.rows.length ? ' ' + (c.okLine || '') : ' ' + (c.hintLine || '')));
      };
    }

    /* ---- truefalse ---- */
    if (c.type === 'truefalse') {
      $('ch-rows').innerHTML = c.items.map(function (it, i) {
        return '<div class="tf-row" data-i="' + i + '"><span class="tf-t">' + esc(it.t) + '</span>' +
          '<button class="tf-btn" data-v="1">True</button>' +
          '<button class="tf-btn" data-v="0">False</button>' +
          '<span class="tf-fb"></span></div>';
      }).join('');
      var picks = {};
      qsa('.tf-row').forEach(function (row) {
        qsa('.tf-btn', row).forEach(function (b) {
          b.onclick = function () {
            qsa('.tf-btn', row).forEach(function (x) { x.classList.remove('pick'); });
            b.classList.add('pick');
            picks[row.getAttribute('data-i')] = b.getAttribute('data-v') === '1';
          };
        });
      });
      $('ch-check').onclick = function () {
        var right = 0, done = 0;
        c.items.forEach(function (it, i) {
          var row = qs('.tf-row[data-i="' + i + '"]');
          if (!(i in picks)) return;
          done++;
          var ok = picks[i] === it.a;
          if (ok) right++;
          row.classList.add('done');
          qs('.tf-fb', row).textContent = (ok ? '✓ ' : '✗ ') + it.fb;
          qsa('.tf-btn', row).forEach(function (b) {
            b.classList.remove('ok', 'no');
            if (b.classList.contains('pick')) b.classList.add(ok ? 'ok' : 'no');
          });
        });
        if (done < c.items.length) { say(false, 'Answer all ' + c.items.length + ' sentences first.'); return; }
        say(right === c.items.length, right + ' / ' + c.items.length + ' correct.');
      };
    }
  }

  /* ============================================================
     SPEAKING PRACTICE
     One loop, no mode switches, no timers the learner has to set.
     ============================================================ */
  /* A page opened from a folder has no real origin, so Chrome and Edge have
     nowhere to file an "Allow" and ask again on every single request. The
     microphone DOES work there - it just asks each time. This flag only
     drives advice and how many times we ask; it never decides whether
     speaking is offered. */
  var FOLDER_PAGE = (location.protocol === 'file:');

  /* A press shorter than this is a mis-tap, not a turn. */
  var HOLD_MIN_MS = 350;
  /* After the button is released the recogniser still owes us its last words. */
  var TAIL_MS = 3500;

  var RP = {
    me: null, idx: 0, running: false, mode: 'typed', why: '',
    rec: null, recObj: null, recState: 'idle',   /* idle | live | stopping */
    denied: 0,
    stream: null, actx: null, analyser: null, meterRAF: 0,
    heard: '', turnOpen: false, results: {}, guard: 0,
    strict: false, tries: 0,
    /* ---- acting mode ----
       What the learner is shown when it is THEIR turn:
         'cue'    a picture that carries the whole line and no words
         'prompt' an instruction - "ask for the price"
         'line'   the words themselves
       `secs` is how long it stays on screen before it hides; 0 keeps it.
       `revealed` is set when the learner presses "Show it again", or when
       strict mode gives the line back after two failures - it lasts for
       the current turn only and is cleared by rpStep.
       The field this replaces, `hideLine`, was declared and read and
       never once set to true: a flag for this feature, left half built.
       It is gone rather than switched on, because "- your line is hidden -"
       is the wrong thing to show somebody who has nothing else to go on. */
    act: 'line', secs: 2, cueTimer: 0, cueT0: 0, hidden: false, revealed: false,
    holding: false, holdAt: 0, holdSeq: 0, finalText: '', heardAudio: false,
    blanks: 0, typing: false, line: null
  };

  /* A page opened straight from a folder (file://) DOES get a microphone in
     Chrome and Edge once the learner answers the permission prompt, and the
     recogniser does return transcripts there. Verified on this machine:
     the prompt appears, onspeechstart fires, finals arrive. So the only
     thing worth testing is whether the browser has the API at all. */
  function detectMode() {
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) return { mode: 'typed', why: 'nosr' };
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return { mode: 'typed', why: 'nomic' };
    return { mode: 'speech', why: '' };
  }

  var MODE_COPY = {
    nosr: {
      cls: 'type', t: '⌨️ Typing mode',
      d: 'This browser cannot listen to you — Firefox has no speech recognition. ' +
         'Open this page in Chrome or Edge to hold the button and speak. ' +
         'For now, type each line and you still get word-by-word feedback.'
    },
    nomic: {
      cls: 'type', t: '⌨️ Typing mode',
      d: 'No microphone was found. Plug one in and reload to speak, or type each line here.'
    },
    denied: {
      cls: 'type', t: '⌨️ Typing mode',
      d: 'The microphone was blocked. Click the icon at the left of the address bar, ' +
         'set the microphone to Allow, and reload the page to speak. You can type each line meanwhile.'
    },
    speech: {
      cls: 'mic', t: '🎤 Hold the button and speak',
      d: 'On your turn, press and HOLD the green button while you say your line — like a voice message — ' +
         'then let go. The page shows what it heard and checks it word by word. ' +
         'You can also hold the space bar, or switch to typing on any line.'
    }
  };

  function speakingHTML(a) {
    var roles = [];
    a.lines.forEach(function (l) { if (roles.indexOf(l[0]) < 0) roles.push(l[0]); });
    var det = detectMode();
    RP.mode = det.mode; RP.why = det.why;
    var copy = MODE_COPY[det.mode === 'speech' ? 'speech' : det.why] || MODE_COPY.nosr;
    return '<section class="panel rp full-row" id="speaking">' +
      '<div class="panel-heading"><div><span class="step-label">SPEAKING PRACTICE</span>' +
      '<h2>Your turn in the conversation</h2></div>' +
      '<span class="rp-focus">' + esc(a.speaking.focus) + '</span></div>' +

      '<div class="rp-mode ' + copy.cls + '" id="rp-mode"><div><b>' + copy.t + '</b>' + esc(copy.d) + '</div></div>' +
      '<div class="rp-warn" id="rp-warn"' + (FOLDER_PAGE && det.mode === 'speech' ? '' : ' hidden') + '>' +
      '<b>⚠️ The microphone box will keep appearing</b>' +
      '<p>This page was opened straight from a folder, so your browser has nowhere to save ' +
      'your “Allow”. It asks again every time you press the button. Nothing is wrong with ' +
      'your microphone.</p>' +
      '<p><b>To be asked only once:</b> close this page and double-click ' +
      '<b>“Start with speech.cmd”</b> in this same folder (on a Mac, ' +
      '“Start with speech.command”). It opens these same missions in a way your browser ' +
      'can remember. Nothing is uploaded — it runs on this computer only.</p>' +
      '<p class="rp-warn-alt">You can also keep pressing Allow each time, or use ' +
      '<b>“Type it instead”</b> on any line.</p>' +
      '</div>' +

      '<div id="rp-setup">' +
      '<div class="rp-pick-label">PLAY AS</div>' +
      '<div class="rp-roles" id="rp-roles">' + roles.map(function (r, i) {
        return '<button class="role-chip' + (i === 0 ? ' on' : '') + '" data-role="' + esc(r) + '">' +
          '<span class="who"></span>' + esc(r) + '</button>';
      }).join('') + '</div>' +
      '<div class="rp-pick-label">PRACTICE MODE · ' +
      '<span lang="ar" dir="rtl">نمط التدريب</span></div>' +
      '<div class="rp-modes" id="rp-modes">' +
      '<button class="mode-chip' + (modeLoad() ? '' : ' on') + '" data-mode="flow" type="button">' +
      '<b>▶ Keep going</b>' +
      '<i>Feedback on every line, then straight on to the next one.</i>' +
      '<u lang="ar" dir="rtl">المتابعة — ملاحظات على كل جملة ثم الانتقال إلى التالية.</u>' +
      '</button>' +
      '<button class="mode-chip' + (modeLoad() ? ' on' : '') + '" data-mode="strict" type="button">' +
      '<b>✓ Until 100%</b>' +
      '<i>The same line again and again until every word is right.</i>' +
      '<u lang="ar" dir="rtl">حتى 100٪ — تكرار الجملة نفسها حتى تصبح كل الكلمات صحيحة.</u>' +
      '</button>' +
      '</div>' +

      /* ---- acting mode: what you see on your own turn ----
         Three ways to be given your line. The picture cue carries the
         whole line and not one word of it; the instruction says what to
         do; the line is the words. The seconds box applies to all
         three, and 0 means it stays on screen.

         OFFERED ONLY WHERE THE CONTENT EXISTS, and the test is the
         content itself, not a flag. This engine is shared by six units
         and only the ones whose lines carry cues can act them: a picker
         shown everywhere would hand a learner in another unit an empty
         box in place of their line, with no words and nothing to say -
         a mode that looks built and teaches nothing. Asking the lines
         cannot drift from the lines. */
      (actable(a) ?
      '<div class="rp-pick-label">ON YOUR TURN, SHOW ME · ' +
      '<span lang="ar" dir="rtl">ما يظهر في دوري</span></div>' +
      '<div class="rp-acts" id="rp-acts">' +
      '<button class="act-chip" data-act="cue" type="button">' +
      '<b>🖼 A picture cue</b>' +
      '<i>No words at all — the picture carries the whole line.</i>' +
      '<u lang="ar" dir="rtl">صورة فقط — تحمل الجملة كاملة بلا أي كلمة.</u>' +
      '</button>' +
      '<button class="act-chip" data-act="prompt" type="button">' +
      '<b>💬 An instruction</b>' +
      '<i>What to do — “ask for the price” — not how to say it.</i>' +
      '<u lang="ar" dir="rtl">تعليمات بما يجب فعله، لا بالصياغة.</u>' +
      '</button>' +
      '<button class="act-chip" data-act="line" type="button">' +
      '<b>📝 The line itself</b>' +
      '<i>The words, to read and say.</i>' +
      '<u lang="ar" dir="rtl">الجملة نفسها للقراءة والقول.</u>' +
      '</button>' +
      '</div>' +
      '<label class="rp-secs">Show it for ' +
      '<input id="rp-secs" type="number" min="0" max="60" step="1" value="2"> seconds ' +
      '<span class="rp-secs-hint">0 = keep it on screen</span>' +
      '<span class="rp-secs-ar" lang="ar" dir="rtl">مدة الظهور بالثواني · 0 تعني بقاءها</span>' +
      '</label>' : '') +

      '<button class="rp-go" id="rp-go">Start the conversation</button>' +
      '<p class="note-line">' + esc(a.speaking.tip) + '</p>' +
      '</div>' +

      '<div id="rp-run" hidden>' +
      '<div class="rp-stage">' +
      '<div class="rp-who" id="rp-who"><span class="dot"></span><span id="rp-who-t">—</span>' +
      '<span class="rp-modetag" id="rp-modetag"></span></div>' +
      '<div class="rp-line" id="rp-line"></div>' +
      '<div class="rp-line-ar" id="rp-line-ar" lang="ar" dir="rtl"></div>' +
      /* the cue or the instruction, with the countdown that drains
         while it is on screen */
      '<div class="rp-cue-wrap no-timer" id="rp-cue-wrap">' +
      '<div class="rp-cue kind-line" id="rp-cue"></div>' +
      '<div class="rp-cue-veil"><span>Say it now</span>' +
      '<span lang="ar" dir="rtl">قُلها الآن</span></div>' +
      '<div class="rp-cue-timer"><i id="rp-cue-bar"></i></div>' +
      '</div>' +
      '<p class="rp-cue-note" id="rp-cue-note" hidden></p>' +
      '<div class="rp-meter" id="rp-meter">' + '<i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>' + '</div>' +
      '<div class="rp-heard dim" id="rp-heard">—</div>' +
      '<textarea class="rp-type" id="rp-type" hidden placeholder="Type the line, then press Enter"></textarea>' +

      /* The press-and-hold button. type="button" so a stray Enter cannot
         submit it, and it must never be inside a form. */
      '<button class="rp-hold" id="rp-hold" type="button" hidden ' +
      'aria-label="Hold to speak your line">' +
      '<span class="rp-hold-mic">🎤</span>' +
      '<span class="rp-hold-txt"><b id="rp-hold-lbl">Hold to speak</b>' +
      '<i id="rp-hold-hint">press and keep pressing while you talk</i></span>' +
      '</button>' +

      '<div class="rp-diff" id="rp-diff"></div>' +
      '<div class="rp-verdict" id="rp-verdict"></div>' +
      '<div class="rp-actions">' +
      '<button class="control-btn" id="rp-reveal" hidden>👁 Show it again</button>' +
      '<button class="control-btn" id="rp-words" hidden>📝 Give me the words</button>' +
      '<button class="control-btn" id="rp-hear">🔊 Hear the line</button>' +
      '<button class="control-btn primary" id="rp-send" hidden>Check my line</button>' +
      '<button class="control-btn" id="rp-swap" hidden>⌨️ Type it instead</button>' +
      '<button class="control-btn" id="rp-again" hidden>↺ Try again</button>' +
      '<button class="control-btn" id="rp-skip">⏭ Skip this line</button>' +
      '<button class="control-btn" id="rp-quit">Finish</button>' +
      '</div>' +
      '<div class="rp-dots" id="rp-dots"></div>' +
      '</div></div>' +

      '<div class="panel-heading" style="margin-top:22px"><div><span class="step-label">PRONUNCIATION · ' +
      esc(U.pronunciation.title) + '</span><h2 style="font-size:15px;margin-top:6px">' + esc(U.pronunciation.note) + '</h2></div></div>' +
      '<div class="pron-groups">' + U.pronunciation.groups.map(function (g) {
        return '<div class="pron-g"><h4>' + esc(g.label) + '</h4>' +
          '<div class="hint">' + esc(g.hint) + '</div><div class="pron-words">' +
          g.words.map(function (w) { return '<button class="pron-w" data-w="' + esc(w) + '">' + esc(w) + '</button>'; }).join('') +
          '</div></div>';
      }).join('') + '</div>' +
      '</section>';
  }

  function rpDots() {
    var d = $('rp-dots');
    if (!d) return;
    var done = 0;
    d.innerHTML = A.lines.map(function (l, i) {
      var cls = [];
      if (l[0] === RP.me) cls.push('mine');
      if (RP.results[i] === true) { cls.push('done'); done++; }
      if (i === RP.idx && RP.running) cls.push('now');
      return '<i class="' + cls.join(' ') + '"></i>';
    }).join('') + '<span class="rp-score" id="rp-score"></span>';
    var mine = A.lines.filter(function (l) { return l[0] === RP.me; }).length;
    $('rp-score').textContent = done + ' / ' + mine + ' of your lines';
  }

  function rpSetWho(text, live) {
    $('rp-who-t').textContent = text;
    qs('#rp-who .dot').classList.toggle('live', !!live);
  }
  /* `meta` is the line's 4th element: { cue, p, pAr }. In cue and prompt
     mode the words are not merely hidden, they are EMPTIED: `.rp-line-ar`
     carries `display:none` with a `body.show-ar .rp-line-ar{display:block}`
     override, and a display rule set under a body class beats the hidden
     attribute outright. With Arabic help switched on, a cue mode that only
     set `hidden` would have printed the learner's own line underneath the
     picture in Arabic - the one thing cue mode exists to withhold. */
  function rpShowLine(text, ar, isMine, meta) {
    var showWords = (!isMine) || RP.revealed || RP.act === 'line';
    $('rp-line').textContent = showWords ? text : '';
    $('rp-line-ar').textContent = showWords ? (ar || '') : '';
    cueRender(meta, isMine);
  }
  function rpBtn(id, show) { var b = $(id); if (b) b.hidden = !show; }

  /* Every piece of feedback is said twice: English, then Arabic underneath.
     The Arabic never addresses the learner with a gendered verb - it uses
     verbal nouns ("إعادة المحاولة") - because the page does not know whether
     the learner is a man or a woman and must not guess. */
  function rpVerdict(cls, en, ar) {
    var v = $('rp-verdict');
    if (!v) return;
    v.className = 'rp-verdict show ' + cls;
    v.innerHTML = '<span class="v-en">' + esc(en) + '</span>' +
      '<span class="v-ar" lang="ar" dir="rtl">' + esc(ar) + '</span>';
  }

  /* Inside NS, not beside it. This was 'sf-<slug>-practice-mode', a second
     key under a second prefix, which meant the course had two identities
     and only one of them was ever checked. */
  var MODE_KEY = NS + 'practice-mode';
  function modeLoad() {
    try { return localStorage.getItem(MODE_KEY) === 'strict'; } catch (e) { return false; }
  }
  function modeSave(strict) {
    try { localStorage.setItem(MODE_KEY, strict ? 'strict' : 'flow'); } catch (e) { /* file:// may refuse */ }
  }
  function modeTag() {
    var t = $('rp-modetag');
    if (!t) return;
    t.className = 'rp-modetag ' + (RP.strict ? 'strict' : 'flow');
    t.innerHTML = (RP.strict
      ? '✓ Until 100% <span lang="ar" dir="rtl">حتى 100٪</span>'
      : '▶ Keep going <span lang="ar" dir="rtl">المتابعة</span>') +
      '<em class="rp-acttag">' + actLabel(RP.act) +
      (RP.act !== 'line' && RP.secs ? ' · ' + RP.secs + 's' : '') + '</em>';
  }

  /* ============================================================
     ACTING MODE - cue, prompt or the line itself
     ============================================================
     Both settings sit INSIDE the course namespace, next to the
     practice mode. A setting beside the namespace rather than in it
     gives the course two identities and only one of them is ever
     checked; that already happened once here. */
  var ACT_KEY = NS + 'act-mode', SECS_KEY = NS + 'cue-secs';
  var ACTS = { cue: 1, prompt: 1, line: 1 };

  function actLoad() {
    try {
      var v = localStorage.getItem(ACT_KEY);
      return ACTS[v] ? v : 'line';
    } catch (e) { return 'line'; }
  }
  function actSave(v) {
    try { localStorage.setItem(ACT_KEY, v); } catch (e) { /* file:// may refuse */ }
  }
  function secsLoad() {
    try {
      var v = parseFloat(localStorage.getItem(SECS_KEY));
      /* An unreadable or absent value is 2, the default asked for.
         A stored 0 is meaningful - "keep it on screen" - so it must
         survive, which `|| 2` would have quietly turned back into 2. */
      return (isFinite(v) && v >= 0 && v <= 60) ? v : 2;
    } catch (e) { return 2; }
  }
  function secsSave(v) {
    try { localStorage.setItem(SECS_KEY, String(v)); } catch (e) { /* ignore */ }
  }

  /* A timer that outlives the turn it was counting for fires into the
     next line. Every path that leaves a turn clears it: a new line, a
     skip, a reveal, finishing, and any change to the mode or the role. */
  function cueClear() {
    if (RP.cueTimer) { clearTimeout(RP.cueTimer); RP.cueTimer = 0; }
    var bar = $('rp-cue-bar');
    if (bar) { bar.style.transition = 'none'; bar.style.width = '100%'; }
  }

  /* `head:Sara` is drawn with SARA'S OWN FACE, lifted out of the scene
     on this page - not a generic girl. Two characters in this unit share
     a face spec (Sara and Mina are both f/skin2/hair1) and they never
     appear in the same mission, so a global face table would have had to
     choose one of them and be wrong half the time. The scene the learner
     has been watching is the only correct source, and cloning it cannot
     drift from it.
     If the speaker is not drawn in this scene the chip stays empty and
     says so out loud, because a prop that is accepted and draws nothing
     is the failure that looks like success. */
  function cueFillHeads(root) {
    var missing = [];
    qsa('.cue-head', root).forEach(function (chip) {
      var who = chip.getAttribute('data-head');
      var head = qs('#scene .pr[data-speaker="' + who + '"] .pr-head');
      if (!head) { chip.classList.add('cue-bad'); missing.push(who); return; }
      chip.innerHTML = '<svg viewBox="-34 -36 68 68" aria-hidden="true">' +
        head.innerHTML + '</svg>';
    });
    return missing;
  }

  function cueRender(meta, isMine) {
    var box = $('rp-cue'), note = $('rp-cue-note');
    if (!box) return;
    var act = (RP.revealed || !isMine) ? 'line' : RP.act;
    if (act === 'cue') {
      box.className = 'rp-cue kind-cue';
      box.innerHTML = FIG.CUE.html((meta && meta.cue) || '');
      var missing = cueFillHeads(box);
      note.textContent = missing.length
        ? 'This cue wants ' + missing.join(', ') + ', who is not in the picture.'
        : '';
      note.hidden = !missing.length;
    } else if (act === 'prompt') {
      box.className = 'rp-cue kind-prompt';
      box.innerHTML = '<span class="cue-p">' + esc((meta && meta.p) || '') + '</span>' +
        '<span class="cue-p-ar" lang="ar" dir="rtl">' + esc((meta && meta.pAr) || '') + '</span>';
      note.hidden = true;
    } else {
      box.className = 'rp-cue kind-line';
      box.innerHTML = '';
      note.hidden = true;
    }
    box.hidden = (act === 'line');
    $('rp-line').hidden = (act !== 'line');
    $('rp-line-ar').hidden = (act !== 'line');
  }

  /* Hiding is per TURN and never per page: the learner gets the cue for
     `secs`, then says the line from memory, and `Show it again` costs
     nothing. A cue that vanished with no warning read as a bug, so the
     countdown is drawn. */
  function cueStartTimer() {
    cueClear();
    RP.hidden = false;
    var wrap = $('rp-cue-wrap'), bar = $('rp-cue-bar');
    if (wrap) wrap.classList.remove('is-hidden');
    rpBtn('rp-reveal', false);
    if (!RP.secs || RP.act === 'line' || RP.revealed) {
      if (wrap) wrap.classList.add('no-timer');
      return;
    }
    if (wrap) wrap.classList.remove('no-timer');
    if (bar) {
      /* Under reduced motion the bar is left FULL rather than animated.
         The tempting `transition:none` would snap it to empty at once,
         which tells the learner the time is up while the cue is still on
         screen - a worse lie than no countdown at all. Headless Chrome
         reports reduced motion by default, so this is also the path the
         gate sees, and the hiding itself is driven by the timeout below,
         not by the bar. */
      var still = window.matchMedia &&
        window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      bar.style.transition = 'none';
      bar.style.width = '100%';
      if (!still) {
        /* a reflow between the reset and the transition, or the browser
           collapses the two writes and the bar never animates */
        void bar.offsetWidth;
        bar.style.transition = 'width ' + RP.secs + 's linear';
        bar.style.width = '0%';
      }
    }
    RP.cueTimer = setTimeout(function () {
      RP.cueTimer = 0;
      RP.hidden = true;
      if (wrap) wrap.classList.add('is-hidden');
      rpBtn('rp-reveal', true);
    }, RP.secs * 1000);
  }

  function cueReveal(full) {
    cueClear();
    RP.hidden = false;
    if (full) RP.revealed = true;
    var wrap = $('rp-cue-wrap');
    if (wrap) { wrap.classList.remove('is-hidden'); wrap.classList.add('no-timer'); }
    rpBtn('rp-reveal', false);
    if (RP.line) cueRender(RP.line[3], true);
    if (full) {
      $('rp-line').textContent = RP.line ? RP.line[1] : '';
      $('rp-line-ar').textContent = RP.line ? RP.line[2] : '';
    }
  }

  function actLabel(v) {
    return v === 'cue' ? '🖼 Picture cue'
      : v === 'prompt' ? '💬 Instruction' : '📝 The line';
  }

  /* Can this activity be acted from a cue?
     EVERY line must carry one, not most of them. The learner chooses
     which part to play, so a unit that cued only one side would strand
     whoever picked the other; and a mission that cued seven lines of
     eight would fail on the eighth with no warning, in the middle of a
     conversation. All or nothing is the only honest test. */
  function actable(a) {
    return !!(a && a.lines && a.lines.length && a.lines.every(function (l) {
      return l[3] && l[3].cue && l[3].p && l[3].pAr;
    }));
  }
  function rpMeter(level, live) {
    var m = $('rp-meter'); if (!m) return;
    m.classList.toggle('live', !!live);
    var bars = m.children;
    for (var i = 0; i < bars.length; i++) {
      var threshold = i / bars.length;
      var h = live && level > threshold ? 4 + (level - threshold) * 60 : 4;
      bars[i].style.height = Math.min(28, h) + 'px';
    }
  }

  function rpStartMeter() {
    if (!RP.analyser) return;
    var data = new Uint8Array(RP.analyser.fftSize);
    function loop() {
      /* the meter lives exactly as long as the button is held down */
      if (!RP.holding) { rpMeter(0, false); return; }
      RP.analyser.getByteTimeDomainData(data);
      var sum = 0;
      for (var i = 0; i < data.length; i++) { var v = (data[i] - 128) / 128; sum += v * v; }
      rpMeter(Math.min(1, Math.sqrt(sum / data.length) * 5), true);
      RP.meterRAF = requestAnimationFrame(loop);
    }
    loop();
  }

  function rpOpenMic() {
    return new Promise(function (resolve) {
      /* A stream we already hold is already permission granted: asking again
         would put a second box in front of the learner for nothing. */
      if (RP.stream) { resolve(true); return; }
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { resolve(false); return; }
      navigator.mediaDevices.getUserMedia({ audio: true }).then(function (stream) {
        RP.stream = stream;
        try {
          var AC = window.AudioContext || window.webkitAudioContext;
          RP.actx = new AC();
          var src = RP.actx.createMediaStreamSource(stream);
          RP.analyser = RP.actx.createAnalyser();
          RP.analyser.fftSize = 512;
          src.connect(RP.analyser);
        } catch (e) { RP.analyser = null; }   // meter is optional, never fatal
        resolve(true);
      }).catch(function () { resolve(false); });
    });
  }

  function rpSwitchToTyped(why) {
    RP.mode = 'typed';
    var copy = MODE_COPY[why] || MODE_COPY.denied;
    var box = $('rp-mode');
    box.className = 'rp-mode ' + copy.cls;
    box.innerHTML = '<div><b>' + copy.t + '</b>' + esc(copy.d) + '</div>';
  }

  function rpStep() {
    if (!RP.running) return;
    if (RP.idx >= A.lines.length) { rpFinish(); return; }
    rpDots();
    RP.tries = 0;          /* a new line starts with a clean slate */
    RP.revealed = false;   /* and so does the cue: a reveal lasts one turn */
    cueClear();
    var line = A.lines[RP.idx];
    $('rp-diff').innerHTML = '';
    $('rp-verdict').className = 'rp-verdict';
    rpBtn('rp-again', false);
    if (line[0] === RP.me) { rpMyTurn(line); return; }
    /* someone else's line */
    RP.turnOpen = false;
    rpBtn('rp-send', false); rpBtn('rp-hold', false); rpBtn('rp-swap', false);
    rpBtn('rp-reveal', false); rpBtn('rp-words', false);
    $('rp-type').hidden = true;
    $('rp-heard').className = 'rp-heard dim';
    $('rp-heard').textContent = '—';
    rpSetWho(line[0] + ' is speaking', false);
    rpShowLine(line[1], line[2], false, line[3]);
    setSpeaker(line[0]);
    var my = ++RP.guard;
    VOICE.speak(line[1], {
      speaker: line[0], rate: rate, onWord: flashKeyword,
      onEnd: function () {
        if (my !== RP.guard || !RP.running) return;
        setSpeaker(null);
        RP.idx++;
        // a short gap so the speaker stops ringing before the mic opens
        setTimeout(function () { if (my === RP.guard) rpStep(); }, 420);
      },
      onError: function () {
        if (my !== RP.guard || !RP.running) return;
        setSpeaker(null); RP.idx++;
        setTimeout(function () { if (my === RP.guard) rpStep(); }, 250);
      }
    });
  }

  function rpMyTurn(line) {
    /* The conversation can end while a control is still on screen - the gap
       after the last line is graded. Asking for a turn that does not exist
       must do nothing, not throw. */
    if (!line || !RP.running) return;
    RP.heard = '';
    RP.line = line;
    rpSetWho('Your turn — ' + RP.me, true);
    rpShowLine(line[1], line[2], true, line[3]);
    cueStartTimer();
    rpBtn('rp-words', RP.act !== 'line' && !RP.revealed);
    setSpeaker(RP.me);
    /* On a strict-mode retry the learner is about to say the SAME line again,
       so the crossed-out words must stay on screen - that marking is the
       whole point of the retry. A fresh line starts clean. */
    if (!RP.tries) $('rp-diff').innerHTML = '';
    var heard = $('rp-heard');
    heard.className = 'rp-heard dim';

    if (RP.mode === 'speech' && !RP.typing) {
      $('rp-type').hidden = true;
      rpBtn('rp-send', false);
      rpBtn('rp-hold', true);
      rpBtn('rp-swap', true);
      $('rp-swap').textContent = '⌨️ Type it instead';
      holdPaint(false);
      heard.textContent = 'Hold the green button, say the line, then let go.';
      RP.turnOpen = true;
    } else {
      rpBtn('rp-hold', false);
      rpBtn('rp-send', true);
      rpBtn('rp-swap', RP.mode === 'speech');
      $('rp-swap').textContent = '🎤 Speak it instead';
      heard.textContent = 'Type the line below, then press Enter.';
      var t = $('rp-type');
      t.hidden = false; t.value = '';
      RP.turnOpen = true;
      try { t.focus(); } catch (e) { /* ignore */ }
    }
  }

  /* ---------- press and hold ----------------------------------------
     The learner holds the button down for exactly as long as they speak,
     the way a voice message works. That means `continuous = true`: a pause
     in the middle of a sentence must NOT end the turn — only the release
     does. The previous build used the browser's own end-of-speech
     detection, which cut beginners off mid-line.
     -------------------------------------------------------------------- */

  function holdPaint(on) {
    var b = $('rp-hold');
    if (!b) return;
    b.classList.toggle('live', !!on);
    var lbl = $('rp-hold-lbl'), hint = $('rp-hold-hint');
    if (on) {
      lbl.textContent = 'Listening… keep holding';
      hint.textContent = 'let go when you finish the line';
    } else {
      lbl.textContent = 'Hold to speak';
      hint.textContent = 'press and keep pressing while you talk';
    }
    /* Without an analyser there is no real level to show. Hide the meter
       rather than animate bars that are not measuring anything. */
    var m = $('rp-meter');
    if (m) m.hidden = !RP.analyser;
    rpMeter(0, !!on);
  }

  /* ONE recogniser for the whole conversation, not one per press.
     Every new recogniser is a fresh permission request, and on a folder page
     the browser cannot remember the answer - so building one per press meant
     a permission box on every single press. */
  function recMake() {
    if (RP.recObj) return RP.recObj;
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) return null;
    var rec;
    try { rec = new SR(); } catch (e) { return null; }
    rec.lang = 'en-US';
    rec.interimResults = true;
    rec.continuous = true;      /* the release ends the turn, not a pause */
    rec.maxAlternatives = 1;
    RP.recObj = rec;
    return rec;
  }

  function holdDown() {
    if (!RP.running || !RP.turnOpen || RP.holding) return;
    if (RP.recState !== 'idle') return;      /* the last one has not let go yet */
    var line = RP.line;
    if (!line) return;
    RP.release = null;                       /* a stale release must never fire */
    VOICE.cancel();                          /* never let it transcribe our own voice */

    var rec = recMake();
    if (!rec) { rpSwitchToTyped('nosr'); rpMyTurn(line); return; }

    var my = RP.guard;
    /* The recogniser is shared across presses, so a late event from the
       PREVIOUS press would otherwise arrive on this press's handlers and
       settle it instantly. Every handler below belongs to one press only. */
    var seq = ++RP.holdSeq;
    var settled = false, wantStop = false, started = false, tailTimer = 0, endTimer = 0;
    RP.rec = rec; RP.recState = 'live';
    RP.holding = true; RP.holdAt = Date.now();
    RP.finalText = ''; RP.heardAudio = false;
    holdPaint(true);
    rpStartMeter();
    $('rp-heard').className = 'rp-heard dim';
    $('rp-heard').textContent = 'Listening… keep holding.';

    function finishTurn(reason) {
      if (settled || seq !== RP.holdSeq || my !== RP.guard) return;
      settled = true;
      clearTimeout(tailTimer); clearTimeout(endTimer);
      /* Guarantee the shared engine is released. If it is left running, the
         NEXT press throws InvalidStateError and the learner is stuck. */
      try { if (rec.abort) rec.abort(); else rec.stop(); } catch (e) { /* already ended */ }
      RP.recState = 'idle'; RP.rec = null;
      RP.holding = false;
      holdPaint(false);
      rpMeter(0, false);
      if (reason === 'denied') { rpDenied(line); return; }
      rpAfterHold(line, RP.finalText.trim(), reason);
    }

    rec.onstart = function () {
      if (seq !== RP.holdSeq) return;
      started = true;
      /* released before the engine had even started: stop it now */
      if (wantStop) { try { rec.stop(); } catch (e) { /* ignore */ } }
    };
    rec.onaudiostart = function () { if (seq === RP.holdSeq) RP.heardAudio = true; };
    rec.onresult = function (e) {
      if (seq !== RP.holdSeq || my !== RP.guard) return;
      var interim = '';
      for (var i = e.resultIndex; i < e.results.length; i++) {
        var t = e.results[i][0].transcript;
        if (e.results[i].isFinal) RP.finalText += t + ' '; else interim += t;
      }
      var shown = (RP.finalText + interim).trim();
      var h = $('rp-heard');
      h.className = 'rp-heard' + (shown ? '' : ' dim');
      h.textContent = shown || 'Listening… keep holding.';
    };
    rec.onerror = function (e) {
      if (seq !== RP.holdSeq || my !== RP.guard) return;
      var err = e && e.error;
      if (err === 'not-allowed' || err === 'service-not-allowed') { finishTurn('denied'); return; }
      if (err === 'network') { finishTurn('network'); return; }
      /* 'no-speech' and 'aborted' are ordinary: let onend settle it */
    };
    rec.onend = function () {
      if (seq !== RP.holdSeq || my !== RP.guard) return;
      /* If the learner is still holding, the engine gave up on its own
         (it does this on a long silence). Re-arm so the hold keeps meaning
         "I am still talking". */
      if (RP.holding && !wantStop && RP.recState === 'live') {
        try { rec.start(); return; } catch (e) { /* fall through and settle */ }
      }
      finishTurn('end');
    };

    try {
      rec.start();
    } catch (e) {
      /* InvalidStateError: the shared engine is still running from a previous
         press. Free it here, or every press from now on fails the same way. */
      try { if (rec.abort) rec.abort(); else rec.stop(); } catch (e2) { /* ignore */ }
      RP.recState = 'idle'; RP.rec = null; RP.holding = false;
      holdPaint(false);
      $('rp-heard').className = 'rp-heard dim';
      $('rp-heard').textContent = 'One moment — press and hold again.';
      return;
    }

    /* expose the release for the pointer/keyboard handlers */
    RP.release = function () {
      if (settled || !RP.holding) return;
      var held = Date.now() - RP.holdAt;
      RP.holding = false;
      RP.recState = 'stopping';
      holdPaint(false);

      if (held < HOLD_MIN_MS) {
        /* a tap, not a turn: throw it away without scoring anything */
        wantStop = true;
        try { rec.abort ? rec.abort() : rec.stop(); } catch (e) { /* ignore */ }
        settled = true;
        clearTimeout(tailTimer); clearTimeout(endTimer);
        RP.recState = 'idle'; RP.rec = null;
        rpMeter(0, false);
        $('rp-heard').className = 'rp-heard dim';
        $('rp-heard').textContent = 'Hold the button down while you speak — a quick tap is too short.';
        return;
      }

      wantStop = true;
      $('rp-heard').className = 'rp-heard dim';
      $('rp-heard').textContent = (RP.finalText.trim() || 'Checking what you said…');
      if (started) { try { rec.stop(); } catch (e) { /* ignore */ } }
      /* the recogniser still owes us its last words; settle anyway if it
         never answers, so a dead service can never freeze the lesson */
      endTimer = setTimeout(function () { finishTurn('timeout'); }, TAIL_MS);
    };
  }

  function holdUp() { if (RP.release) RP.release(); }

  /* Refusing one press must not end speaking for the rest of the lesson.
     On a folder page the box appears on every press, so a learner who
     dismisses it once is not saying "I want to type". */
  function rpDenied(line) {
    RP.denied++;
    var w = $('rp-warn');
    if (w) { w.hidden = false; w.className = 'rp-warn hot'; }
    var h = $('rp-heard');
    h.className = 'rp-heard dim';
    h.textContent = 'The microphone was not allowed for that press.';
    if (FOLDER_PAGE) {
      if (RP.denied >= 3) {
        rpVerdict('near',
          'It is still blocked. Use “Start with speech.cmd” in this folder to be asked only once — or press “Type it instead”.',
          'لا يزال الميكروفون محجوباً. يمكن تشغيل «Start with speech.cmd» من هذا المجلد ليُطلب الإذن مرة واحدة فقط — أو الضغط على «الكتابة بدلاً من ذلك».');
      } else {
        rpVerdict('near',
          'Press and hold again, and choose Allow. See the note above to stop being asked every time.',
          'الضغط مع الاستمرار مرة أخرى ثم اختيار «السماح». انظر الملاحظة أعلاه لإيقاف تكرار السؤال في كل مرة.');
      }
    } else {
      rpVerdict('near',
        'Allow the microphone from the icon in the address bar, then hold the button again. Or press “Type it instead”.',
        'السماح باستخدام الميكروفون من الأيقونة في شريط العنوان، ثم الضغط مع الاستمرار مرة أخرى. أو الضغط على «الكتابة بدلاً من ذلك».');
    }
    rpBtn('rp-hold', true);
    rpBtn('rp-swap', true);
    RP.turnOpen = true;
    RP.line = line;
  }

  /* A hold that produced nothing is not a wrong answer. The recogniser's
     first call in a fresh profile can come back empty with no error at all
     (measured), so say so and let them press again. */
  function rpAfterHold(line, said, reason) {
    if (said) { RP.blanks = 0; rpGrade(line, said); return; }
    RP.blanks++;
    rpMeter(0, false);
    var h = $('rp-heard');
    h.className = 'rp-heard dim';
    h.textContent = '(nothing was heard)';
    if (reason === 'network') {
      rpVerdict('near',
        'The speech service could not be reached. Check your internet, or press “Type it instead”.',
        'تعذّر الوصول إلى خدمة التعرف على الكلام. يُرجى التحقق من الإنترنت أو الضغط على «الكتابة بدلاً من ذلك».');
    } else if (RP.blanks >= 3) {
      rpVerdict('near',
        'Still nothing. Your microphone may be muted — or press “Type it instead” to carry on.',
        'لا يزال لا يوجد صوت. قد يكون الميكروفون مكتوماً — أو يمكن الضغط على «الكتابة بدلاً من ذلك» للمتابعة.');
    } else {
      rpVerdict('near',
        'I did not catch that — hold the button down, speak clearly, then let go. This does not count against you.',
        'لم يتم التقاط الصوت — الضغط مع الاستمرار على الزر، ثم الكلام بوضوح، ثم رفع الإصبع. هذه المحاولة لا تُحتسب.');
    }
    rpBtn('rp-hold', true);
    rpBtn('rp-swap', true);
    RP.turnOpen = true;
  }

  function rpStopListening() {
    RP.holding = false;
    if (RP.rec) {
      try { RP.rec.abort ? RP.rec.abort() : RP.rec.stop(); } catch (e) { /* ignore */ }
    }
    RP.rec = null;
    RP.recState = 'idle';
    RP.release = null;
    holdPaint(false);
  }

  function rpGrade(line, answer) {
    RP.turnOpen = false;
    rpMeter(0, false);
    setSpeaker(null);
    /* The turn is over. Take the hold button away for the gap before the
       next line, or a learner can press it again and start a recogniser
       for a line that has already been scored. */
    rpBtn('rp-hold', false);
    rpBtn('rp-swap', false);
    var ref = words(line[1]), hyp = words(answer);
    var h = $('rp-heard');
    h.className = 'rp-heard' + (answer ? '' : ' dim');
    h.textContent = answer || '(nothing was heard)';

    var res = align(ref, hyp);
    var diff = $('rp-diff');
    diff.innerHTML = res.ref.map(function (x) {
      return '<span class="w-' + x.s + '">' + esc(x.w) + '</span>';
    }).join('') + res.extras.slice(0, 6).map(function (w) {
      return '<span class="w-extra">' + esc(w) + '</span>';
    }).join('');

    var pct = Math.round(res.score * 100);
    var perfect = (res.score >= 1);          /* every word of the line matched */
    var missed = res.ref.filter(function (x) { return x.s === 'miss'; }).length;

    function advance(cls, en, ar, pause) {
      rpVerdict(cls, en, ar);
      RP.results[RP.idx] = true;
      RP.idx++;
      RP.tries = 0;
      setTimeout(function () { if (RP.running) rpStep(); }, pause);
    }

    /* ---------- "Until 100%" : the line is repeated until it is right ----- */
    if (RP.strict && !perfect) {
      RP.results[RP.idx] = false;
      RP.tries++;
      var enS, arS;
      if (!answer) {
        enS = 'Nothing to check yet. Hold the button and say the whole line.';
        arS = 'لا يوجد ما يمكن التحقق منه. الضغط مع الاستمرار على الزر وقول الجملة كاملة.';
      } else if (missed) {
        enS = 'Try again — ' + pct + '%. ' + missed + (missed === 1 ? ' word is' : ' words are') +
          ' missing: the crossed-out ones. This mode needs the whole line.';
        arS = 'إعادة المحاولة — ' + pct + '٪. ' + (missed === 1 ? 'كلمة واحدة ناقصة' : 'عدد الكلمات الناقصة: ' + missed) +
          ' وهي المشطوبة. هذا النمط يتطلب الجملة كاملة.';
      } else {
        enS = 'Try again — ' + pct + '%. Say only the line, nothing extra.';
        arS = 'إعادة المحاولة — ' + pct + '٪. قول الجملة وحدها دون كلمات زائدة.';
      }
      /* "Until 100%" with the words withheld can strand a learner: the
         mode will not move on and cue mode will not tell them what to
         say. After two tries the line comes back and stays for the rest
         of this turn - announced, in both languages, so it reads as a
         promise rather than the page changing its mind. RP.revealed
         survives here because a strict retry re-enters rpMyTurn
         directly; only rpStep, which starts a NEW line, clears it. */
      if (RP.tries >= 2 && RP.act !== 'line' && !RP.revealed) {
        RP.revealed = true;
        enS += ' Here is the line itself — say it as it is written.';
        arS += ' هذه هي الجملة نفسها، وتُقال كما هي مكتوبة.';
      }
      if (RP.tries >= 3) {
        enS += ' Still hard? “Skip this line” moves on without counting it.';
        arS += ' إذا استمرت الصعوبة، يمكن الضغط على «تخطي هذه الجملة» للانتقال دون احتسابها.';
      }
      rpVerdict('retry', enS, arS);
      /* play the model, then hand the same line straight back */
      setTimeout(function () {
        if (!RP.running) return;
        VOICE.speak(line[1], {
          speaker: line[0], rate: Math.max(0.7, rate - 0.1),
          onEnd: function () { if (RP.running) rpMyTurn(line); },
          onError: function () { if (RP.running) rpMyTurn(line); }
        });
      }, 450);
      rpDots();
      return;
    }

    if (perfect) {
      advance('good', 'Perfect — every word. Next line…',
        'ممتاز — كل الكلمات صحيحة. الجملة التالية…', 1100);
    } else if (res.score >= 0.85) {
      advance('good', 'Very good — ' + pct + '% of the line. Next line…',
        'جيد جدًا — ' + pct + '٪ من الجملة. الجملة التالية…', 1100);
    } else if (res.score >= 0.65) {
      advance('near',
        'Good — ' + pct + '%. The crossed-out words were missing. Moving on; try them again later.',
        'جيد — ' + pct + '٪. الكلمات المشطوبة كانت ناقصة. ننتقل إلى التالية، مع إمكانية إعادتها لاحقًا.', 1700);
    } else {
      rpVerdict('retry', 'Not yet — ' + pct + '%. Listen to the line and try again.',
        'ليس بعد — ' + pct + '٪. الاستماع إلى الجملة ثم إعادة المحاولة.');
      RP.results[RP.idx] = false;
      rpBtn('rp-again', true);
      rpBtn('rp-send', false);
      rpBtn('rp-hold', false);
      rpBtn('rp-swap', false);
      $('rp-type').hidden = true;
      // play the model so the learner has something to copy
      setTimeout(function () {
        if (!RP.running) return;
        VOICE.speak(line[1], { speaker: line[0], rate: Math.max(0.7, rate - 0.1) });
      }, 500);
    }
    rpDots();
  }

  function rpFinish() {
    RP.running = false;
    RP.turnOpen = false;
    /* Finishing mid-turn leaves a countdown running. It would fire after
       the summary was already on screen and veil it. */
    cueClear();
    RP.revealed = false;
    rpBtn('rp-reveal', false); rpBtn('rp-words', false);
    rpMeter(0, false);
    setSpeaker(null);
    VOICE.cancel();
    rpStopListening();
    var mine = A.lines.filter(function (l) { return l[0] === RP.me; }).length;
    var done = Object.keys(RP.results).filter(function (k) { return RP.results[k]; }).length;
    rpSetWho('Conversation finished', false);
    rpShowLine('You spoke ' + done + ' of ' + mine + ' lines as ' + RP.me + '.', '', false);
    $('rp-diff').innerHTML = '';
    if (done >= mine) {
      rpVerdict('good', 'Every line done. Try the other role next.',
        'تم إنجاز كل الجمل. يمكن تجربة الدور الآخر في المرة القادمة.');
    } else {
      rpVerdict('near',
        'Press Start again to practise the lines you skipped, or choose the other role.',
        'يمكن الضغط على «ابدأ» مرة أخرى لتدريب الجمل التي تم تخطيها، أو اختيار الدور الآخر.');
    }
    ['rp-send', 'rp-hold', 'rp-swap', 'rp-again'].forEach(function (id) { rpBtn(id, false); });
    $('rp-type').hidden = true;
    $('rp-run').hidden = true;
    $('rp-setup').hidden = false;
    RP.recObj = null;            /* a new conversation gets a fresh recogniser */
    RP.denied = 0;
    if (RP.stream) { RP.stream.getTracks().forEach(function (t) { t.stop(); }); RP.stream = null; }
    if (RP.actx) { try { RP.actx.close(); } catch (e) { /* ignore */ } RP.actx = null; RP.analyser = null; }
    rpDots();
  }

  function wireSpeaking(a) {
    var roles = qsa('#rp-roles .role-chip');
    RP.me = roles.length ? roles[0].getAttribute('data-role') : null;
    roles.forEach(function (chip) {
      chip.onclick = function () {
        roles.forEach(function (x) { x.classList.remove('on'); });
        chip.classList.add('on');
        RP.me = chip.getAttribute('data-role');
      };
    });

    RP.strict = modeLoad();
    var modes = qsa('#rp-modes .mode-chip');
    modes.forEach(function (chip) {
      chip.onclick = function () {
        modes.forEach(function (x) { x.classList.remove('on'); });
        chip.classList.add('on');
        RP.strict = chip.getAttribute('data-mode') === 'strict';
        modeSave(RP.strict);
        modeTag();
      };
    });

    /* ---- acting mode ----
       Where the content cannot be acted there is no picker, and the
       stored preference must NOT leak in from another unit: the setting
       lives under the course namespace, so a learner who chose cue mode
       in Unit 7 would otherwise arrive in a unit with no cues already
       set to a mode it cannot serve. */
    RP.act = actable(a) ? actLoad() : 'line';
    RP.secs = secsLoad();
    var acts = qsa('#rp-acts .act-chip');
    acts.forEach(function (chip) {
      chip.classList.toggle('on', chip.getAttribute('data-act') === RP.act);
      chip.onclick = function () {
        acts.forEach(function (x) { x.classList.remove('on'); });
        chip.classList.add('on');
        RP.act = chip.getAttribute('data-act');
        actSave(RP.act);
        modeTag();
        /* Changing the mode mid-conversation has to repaint the turn that
           is already on screen, and cancel the countdown that belonged to
           the old one - otherwise the old timer hides the new cue. */
        cueClear();
        RP.revealed = false;
        if (RP.running && RP.line && RP.line[0] === RP.me) {
          rpShowLine(RP.line[1], RP.line[2], true, RP.line[3]);
          cueStartTimer();
          rpBtn('rp-words', RP.act !== 'line');
        }
      };
    });
    var secBox = $('rp-secs');
    if (secBox) {
      secBox.value = String(RP.secs);
      secBox.onchange = secBox.oninput = function () {
        var v = parseFloat(secBox.value);
        RP.secs = (isFinite(v) && v >= 0 && v <= 60) ? v : 2;
        secsSave(RP.secs);
      };
    }
    /* Two different reveals, and they are not the same thing: one puts
       the cue back for another look and leaves the learner working from
       the picture; the other gives up on the picture and hands over the
       words. Collapsing them into one button would mean a learner who
       just wanted a second look could never get the picture back. */
    on($('rp-reveal'), 'click', function () { cueReveal(false); cueStartTimer(); });
    on($('rp-words'), 'click', function () { cueReveal(true); });

    $('rp-go').onclick = function () {
      VOICE.warm();
      VOICE.cast(a.lines.map(function (l) { return l[0]; }).filter(function (v, i, arr) { return arr.indexOf(v) === i; }));
      RP.idx = 0; RP.results = {}; RP.guard++; RP.tries = 0;
      modeTag();
      $('rp-setup').hidden = true;
      $('rp-run').hidden = false;
      RP.running = true;
      if (RP.mode === 'speech' && !FOLDER_PAGE) {
        /* One permission request up front, then the level meter runs off
           this stream for the whole conversation. */
        rpSetWho('Starting… allow the microphone', false);
        rpOpenMic().then(function (ok) {
          if (!ok) rpSwitchToTyped('denied');
          rpStep();
        });
      } else {
        /* On a folder page the browser cannot remember an "Allow", so asking
           here as well would simply double the number of boxes. Skip it: the
           recogniser asks for itself, and the meter stays hidden. */
        rpStep();
      }
    };

    on($('rp-hear'), 'click', function () {
      var line = A.lines[Math.min(RP.idx, A.lines.length - 1)];
      VOICE.speak(line[1], { speaker: line[0], rate: Math.max(0.7, rate - 0.1) });
    });
    /* ---- press and hold wiring ----
       Pointer events cover mouse, touch and pen in one path. The pointer is
       CAPTURED on press so that sliding a finger off the button still
       delivers the release to us - otherwise the recogniser would be left
       running with the learner thinking they had let go. */
    var hold = $('rp-hold');
    if (hold) {
      if (window.PointerEvent) {
        hold.addEventListener('pointerdown', function (e) {
          if (e.button !== undefined && e.button !== 0) return;   /* left button only */
          e.preventDefault();
          try { hold.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ }
          holdDown();
        });
        hold.addEventListener('pointerup', function (e) {
          e.preventDefault();
          try { hold.releasePointerCapture(e.pointerId); } catch (err) { /* ignore */ }
          holdUp();
        });
        hold.addEventListener('pointercancel', function () { holdUp(); });
      } else {
        /* older Safari / Android stock browser */
        hold.addEventListener('touchstart', function (e) { e.preventDefault(); holdDown(); }, { passive: false });
        hold.addEventListener('touchend', function (e) { e.preventDefault(); holdUp(); }, { passive: false });
        hold.addEventListener('touchcancel', function () { holdUp(); });
        hold.addEventListener('mousedown', function (e) { if (e.button === 0) { e.preventDefault(); holdDown(); } });
        hold.addEventListener('mouseup', function (e) { if (e.button === 0) { e.preventDefault(); holdUp(); } });
      }
      /* a long press on a phone otherwise opens the copy/select menu */
      hold.addEventListener('contextmenu', function (e) { e.preventDefault(); });
      /* keyboard: hold Space or Enter on the focused button. Auto-repeat
         fires keydown over and over, so ignore every repeat. */
      hold.addEventListener('keydown', function (e) {
        if (e.key !== ' ' && e.key !== 'Spacebar' && e.key !== 'Enter') return;
        if (e.repeat) return;
        e.preventDefault();
        holdDown();
      });
      hold.addEventListener('keyup', function (e) {
        if (e.key !== ' ' && e.key !== 'Spacebar' && e.key !== 'Enter') return;
        e.preventDefault();
        holdUp();
      });
      /* letting go outside the window must still end the turn */
      on(window, 'blur', function () { if (RP.holding) holdUp(); });
    }

    on($('rp-swap'), 'click', function () {
      if (!RP.running || RP.idx >= A.lines.length) return;
      rpStopListening();
      RP.typing = !RP.typing;
      $('rp-verdict').className = 'rp-verdict';
      rpMyTurn(A.lines[RP.idx]);
    });

    on($('rp-send'), 'click', function () {
      if (!RP.turnOpen) return;
      rpGrade(A.lines[RP.idx], $('rp-type').value);
    });
    on($('rp-again'), 'click', function () {
      if (!RP.running || RP.idx >= A.lines.length) return;
      rpBtn('rp-again', false);
      $('rp-verdict').className = 'rp-verdict';
      $('rp-diff').innerHTML = '';
      rpMyTurn(A.lines[RP.idx]);
    });
    on($('rp-skip'), 'click', function () {
      if (!RP.running) return;
      RP.guard++;
      rpStopListening(); VOICE.cancel();
      RP.turnOpen = false;
      RP.idx++;
      rpStep();
    });
    on($('rp-quit'), 'click', function () { RP.guard++; rpFinish(); });

    on($('rp-type'), 'keydown', function (e) {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        if (RP.turnOpen) rpGrade(A.lines[RP.idx], $('rp-type').value);
      }
    });

    qsa('.pron-w').forEach(function (b) {
      b.onclick = function () {
        b.classList.add('said');
        VOICE.speak(b.getAttribute('data-w'), { rate: 0.78 });
      };
    });
  }

  /* ============================================================
     RENDER
     ============================================================ */
  /* The last mission has no successor: it links back to the menu. Asking
     "is the number 08?" was right only while every unit had exactly eight
     missions and numbered them the same way. Ask the list instead. */
  function indexOf(a) {
    return U.activities.findIndex(function (x) { return x.id === a.id; });
  }
  function isLast(a) { return indexOf(a) === U.activities.length - 1; }
  function nextUrl(a) {
    var i = indexOf(a);
    return i < U.activities.length - 1 ? U.activities[i + 1].id + '.html' : 'index.html';
  }

  function renderActivity(a) {
    A = a;
    graded = {};
    totalQuestions = a.preview.length + a.followup.length + 1; /* +1 = the challenge */
    document.title = a.title + ' · ' + U.label;

    var previewQs = a.preview.map(function (q, i) { return questionHTML(q, 'preview-' + i, 'BEFORE YOU LISTEN · ' + (i + 1)); }).join('');
    var followQs = a.followup.map(function (q, i) { return questionHTML(q, 'followup-' + i, 'AFTER YOU LISTEN · ' + (i + 1)); }).join('');

    $('activity-root').innerHTML =
      '<div class="page-head"><div>' +
      '<span class="tag">MISSION ' + esc(a.number) + ' · ' + esc(a.tag.toUpperCase()) + '</span>' +
      '<h1>' + esc(a.title) + '</h1>' +
      '<p>' + esc(a.intro) + '</p>' +
      '<div class="obj-chip"><b>TARGET</b> ' + esc(a.objective) + ' <span style="color:#8aa;font-weight:600">· ' + esc(a.bookRef) + '</span></div>' +
      '</div><span class="score-chip" id="score-chip">0 / ' + totalQuestions + ' questions solved</span></div>' +

      '<div class="layout"><div class="left-col">' +

      '<section class="panel"><div class="panel-heading"><h2>' + esc(a.readingTitle) + '</h2>' +
      '<span class="step-label">READ THE CLUE</span></div>' + readingHTML(a) +
      '<button class="check-btn" id="read-aloud">▶ Read this aloud</button>' +
      '<div class="alert" id="voice-alert">No speech voice is available in this browser. Everything else still works.</div>' +
      '</section>' +

      '<section class="panel"><div class="panel-heading"><h2>Look at the scene</h2>' +
      '<span class="step-label">THE CLUES ARE IN THE PICTURE</span></div>' +
      /* The caption is a strip UNDER the picture, not a badge over its
         top-left corner. As a badge it covered a fixed number of pixels,
         so the narrower the screen the more of the drawing it hid - on a
         phone it sat across the first label, the board title, the chart
         heading. A picture that carries the evidence cannot have a corner
         of it painted over at exactly the widths learners use. */
      '<div class="scene" id="scene"><div class="scene-pic">' + SCENES.build(a) +
      '<div class="kw-card" id="kw-card"></div></div>' +
      '<span class="scene-cap">' + esc(a.tag) + '</span></div></section>' +

      '<section class="panel"><div class="panel-heading"><h2>Before you listen</h2>' +
      '<span class="step-label">USE THE READING</span></div>' + previewQs + '</section>' +

      '</div><div class="right-col">' +

      '<section class="panel"><div class="panel-heading"><h2>' + esc(a.listenTitle) + '</h2>' +
      '<span class="step-label">LISTENING</span></div>' +
      '<div class="player">' +
      '<div class="player-top"><span class="player-title" id="player-title">Line 1</span>' +
      '<span class="player-status" id="player-status">Ready</span></div>' +
      '<div class="transport">' +
      '<button class="control-btn" id="prev-line" title="Previous line" aria-label="Previous line">↶</button>' +
      '<button class="control-btn primary" id="play-toggle">▶ Play</button>' +
      '<button class="control-btn" id="replay-line" title="Replay this line" aria-label="Replay this line">⟲</button>' +
      '<button class="control-btn" id="next-line" title="Next line" aria-label="Next line">↷</button>' +
      '<label class="rate-wrap">Speed <select id="speed">' +
      '<option value="0.7">0.7×</option><option value="0.8">0.8×</option>' +
      '<option value="0.9" selected>0.9×</option><option value="1">1×</option>' +
      '</select></label></div>' +
      '<div class="subtitle" id="subtitle"></div>' +
      '<div class="sub-controls"><span>Subtitles</span>' +
      '<button class="active" data-sub="en">English</button>' +
      '<button data-sub="ar" lang="ar">العربية</button>' +
      '<button data-sub="off">Off</button></div>' +
      '<div class="line-nav"><span id="line-count">Line 1 / ' + a.lines.length + '</span>' +
      '<span class="line-dots" id="line-dots"></span></div>' +
      '<div class="voice-pick"><span>Voice</span><select id="voice-sel"><option value="">Automatic (one per character)</option></select>' +
      '<button class="mini-btn" id="voice-test">Test</button></div>' +
      '</div>' +
      '<p class="note-line">Tap any line in the transcript to hear just that line. ' +
      'Each character gets a different voice where this computer has one.</p>' +
      '</section>' +

      '<section class="panel"><div class="panel-heading"><h2>After you listen</h2>' +
      '<span class="step-label">USE BOTH CLUES</span></div>' + followQs +
      '<div class="complete-banner" id="complete-banner">Mission complete. You used the reading, the picture and the listening together. ✨</div>' +
      '</section>' +

      '<section class="panel"><div class="panel-heading"><h2>Transcript</h2>' +
      '<span class="step-label">TAP A LINE TO HEAR IT</span></div>' +
      '<div class="track-lines" id="track-lines"></div></section>' +

      '</div>' +
      challengeHTML(a.challenge) +
      speakingHTML(a) +
      '</div>' +

      '<div class="page-footer"><a href="./index.html">← All missions</a>' +
      '<a href="./' + nextUrl(a) + '">' + (isLast(a) ? 'Back to the menu' : 'Next mission →') + '</a></div>';

    /* wire everything */
    lineIndex = 0; playing = false; subMode = 'en';
    populateLines(); updateLine();

    qsa('[data-sub]').forEach(function (b) {
      b.onclick = function () {
        subMode = b.getAttribute('data-sub');
        qsa('[data-sub]').forEach(function (x) { x.classList.toggle('active', x === b); });
        updateLine();
      };
    });
    rate = Number(store.get('rate', '0.9')) || 0.9;
    $('speed').value = String(rate);
    $('speed').onchange = function (e) { rate = Number(e.target.value); store.set('rate', rate); };
    $('play-toggle').onclick = togglePlay;
    $('prev-line').onclick = function () { goLine(-1); };
    $('next-line').onclick = function () { goLine(1); };
    $('replay-line').onclick = function () { playing = false; speakLine(false); };
    $('read-aloud').onclick = function () {
      VOICE.warm();
      var text = a.reading.map(function (r) { return r.t; }).join('. ');
      VOICE.speak(text, { rate: rate, onWord: flashKeyword });
    };

    VOICE.cast(a.lines.map(function (l) { return l[0]; }).filter(function (v, i, arr) { return arr.indexOf(v) === i; }));
    buildVoicePicker();

    wireQuestions(a);
    wireChallenge(a.challenge);
    wireSpeaking(a);
    updateScore();
    rpDots();
  }

  function buildVoicePicker() {
    var sel = $('voice-sel');
    if (!sel) return;
    VOICE.ready(function () {
      var list = VOICE.list();
      sel.innerHTML = '<option value="">Automatic (one per character)</option>' +
        list.map(function (v) {
          return '<option value="' + esc(v.voiceURI || v.name) + '">' + esc(v.name) + ' · ' + esc(v.lang) + '</option>';
        }).join('');
      var saved = store.get('voice', '');
      if (saved) { sel.value = saved; VOICE.override(saved); }
      sel.onchange = function () { VOICE.override(sel.value); store.set('voice', sel.value); };
      var t = $('voice-test');
      if (t) t.onclick = function () { VOICE.warm(); VOICE.speak(U.voiceTest, { rate: rate }); };
      /* A learner who opens a mission straight from a link never passes the
         front-door panel, so the single-voice case has to be said here as
         well. Saying nothing was the defect worth fixing: the lines DO play,
         so nothing looks broken - the conversation has simply stopped
         telling anyone which of the two people is talking. */
      var al = $('voice-alert');
      if (al) {
        var pf = VOICE.profile();
        if (!list.length) {
          al.classList.add('show');
        } else if (pf.count === 1) {
          al.innerHTML = '<b>Only one English voice on this computer' +
            (pf.first ? ' (' + esc(pf.first) + ')' : '') + '.</b> ' +
            'Every person in the conversation will sound the same. While a line plays, the one saying it is framed in the picture - follow the frame, not the voice.' +
            '<span class="alert-ar" dir="rtl" lang="ar">لا يوجد على هذا الجهاز سوى صوت إنجليزي واحد، وسيتكلم جميع الأشخاص بالصوت نفسه. وأثناء قراءة الجملة يُحاط المتكلم بإطار في الصورة، فيُتابَع الإطار لا الصوت.</span>';
          al.classList.add('show');
        }
      }
    });
  }

  /* ============================================================
     WHAT THIS COMPUTER CAN DO
     ------------------------------------------------------------
     Said on the front door, before the lesson, instead of being
     discovered during it. An old machine does not fail here - it
     does less, and it does the less silently, which is the real
     problem. Read-aloud still plays on a machine with a single
     installed voice; it just plays every character in that one
     voice, and a teacher who was not told will hear a listening
     lesson quietly stop teaching who is speaking. Likewise a
     browser with no recogniser does not break the speaking
     mission - the page falls back to the typing box, scored
     identically - but nobody should meet that fallback for the
     first time with a class in front of them.

     Each note is written in English and Arabic. The Arabic is
     deliberately IMPERSONAL - it describes the machine, never
     addresses the reader - because nothing here knows whether
     the reader is a man or a woman, and the second person in
     Arabic would have to choose. "يُعرف المتكلم" has no gender;
     "اعرف" and "تعرفين" both guess.
     ============================================================ */
  function osGuess() {
    var ua = navigator.userAgent || '';
    var nt = /Windows NT ([0-9]+\.[0-9]+)/.exec(ua);
    var br = /(Edg|OPR|Chrome|Firefox|Version)\/([0-9]+)/.exec(ua);
    var browser = br ? (br[1] === 'Edg' ? 'Edge' : br[1] === 'Version' ? 'Safari' : br[1]) + ' ' + br[2] : '';
    if (nt) {
      /* Recent Chrome freezes this token at 10.0 for every Windows from
         10 up, so an unmapped number means "10 or later", not "unknown". */
      var old = { '5.0': 'Windows 2000', '5.1': 'Windows XP', '5.2': 'Windows XP',
                  '6.0': 'Windows Vista', '6.1': 'Windows 7',
                  '6.2': 'Windows 8', '6.3': 'Windows 8.1' };
      return { name: old[nt[1]] || 'Windows 10 or later', old: !!old[nt[1]], browser: browser };
    }
    if (/Mac OS X/.test(ua)) return { name: 'macOS', old: false, browser: browser };
    if (/Android/.test(ua)) return { name: 'Android', old: false, browser: browser };
    if (/iPhone|iPad|iPod/.test(ua)) return { name: 'iPhone or iPad', old: false, browser: browser };
    if (/Linux/.test(ua)) return { name: 'Linux', old: false, browser: browser };
    return { name: '', old: false, browser: browser };
  }

  /* -> cb([{level, what, en, ar}]) once the voice list has settled.
     level is 'ok' | 'limited' | 'missing'. */
  function capabilityNotes(cb) {
    VOICE.ready(function () {
      var p = VOICE.profile(), os = osGuess(), out = [];
      var rec = !!(window.SpeechRecognition || window.webkitSpeechRecognition);

      /* 1. What needs nothing at all. Lead with it: on a weak machine the
            list below is all caveats, and the bulk of the lesson is fine. */
      out.push({
        level: 'ok', what: 'Pictures, reading and questions',
        en: 'The scenes, the readings, every question, the puzzles and the Arabic help all work on this computer, with no internet connection and nothing to install.',
        ar: 'المشاهد والقراءات وكل الأسئلة والتمارين والمساعدة بالعربية تعمل كلها على هذا الجهاز، بدون إنترنت وبدون تثبيت أي شيء.'
      });

      /* 2. Reading aloud. */
      if (!p.supported || !p.count) {
        out.push({
          level: 'missing', what: 'Reading aloud',
          en: 'This browser has no English speech voice, so no line can be played. Everything else still works: the words of every conversation are printed on the page and can be read by eye.',
          ar: 'لا يوجد في هذا المتصفح صوت إنجليزي للقراءة، لذلك لا يمكن تشغيل أي جملة. كل شيء آخر يعمل: كلمات كل محادثة مكتوبة على الصفحة ويمكن قراءتها بالعين.'
        });
      } else if (p.count === 1) {
        out.push({
          level: 'limited', what: 'Reading aloud',
          en: 'Only one English voice is installed on this computer' + (p.first ? ' (' + p.first + ')' : '') +
              ', so every character in a conversation will sound the same. The lines still play. ' +
              'While a line plays, the person saying it is framed in the picture, so the speaker is known from the drawing rather than from the voice.' +
              (os.old ? ' An older Windows ships with a single voice like this; Windows 10 and 11 install several.' : ''),
          ar: 'لا يوجد على هذا الجهاز سوى صوت إنجليزي واحد، لذلك سيتكلم جميع الأشخاص في المحادثة بالصوت نفسه. الجمل تُقرأ كما ينبغي. وأثناء قراءة الجملة يُحاط المتكلم بإطار في الصورة، فيُعرف المتكلم من الرسم لا من الصوت.'
        });
      } else if (!p.male || !p.female) {
        out.push({
          level: 'limited', what: 'Reading aloud',
          en: 'This computer has ' + p.count + ' English voices, but they are all of one gender, so characters of the other gender are read in a raised or lowered version of a voice rather than a real one. Who is speaking is still shown by the frame in the picture.',
          ar: 'يوجد على هذا الجهاز ' + p.count + ' أصوات إنجليزية، لكنها كلها من جنس واحد، لذلك تُقرأ شخصيات الجنس الآخر بصوت معدَّل الطبقة بدلاً من صوت حقيقي. ويبقى المتكلم معروفًا من الإطار حول صورته.'
        });
      } else {
        out.push({
          level: 'ok', what: 'Reading aloud',
          en: p.count + ' English voices are installed, so each character in a conversation is given a different one, matched to whether that person is a man or a woman. This needs no internet connection.',
          ar: 'يوجد ' + p.count + ' صوتًا إنجليزيًا، لذلك يُعطى كل شخص في المحادثة صوتًا مختلفًا يناسب كونه رجلًا أو امرأة. وهذا لا يحتاج إلى إنترنت.'
        });
      }

      /* 3. Speaking into the microphone. */
      if (!rec) {
        out.push({
          level: 'missing', what: 'Speaking practice',
          en: 'This browser cannot listen to speech, so the speaking missions open the typing box instead. Typing is checked word by word in exactly the same way and earns exactly the same score - the marking is not reduced, only the speaking itself is missing. Listening to speech needs Chrome or Edge' +
              (os.old ? ', and the last versions made for this Windows are from early 2023, which may no longer be accepted by the speech service.' : '.'),
          ar: 'هذا المتصفح لا يستطيع الاستماع إلى الكلام، لذلك تُفتح خانة الكتابة في تمارين المحادثة. تُصحَّح الكتابة كلمةً كلمة بالطريقة نفسها تمامًا وتُعطى الدرجة نفسها؛ لا ينقص التصحيح، بل ينقص التكلم وحده. والاستماع إلى الكلام يحتاج إلى متصفح كروم أو إيدج.'
        });
      } else if (FOLDER_PAGE) {
        out.push({
          level: 'limited', what: 'Speaking practice',
          en: 'The microphone works, but opened from a folder like this the browser asks permission on every single press, because a folder page has nowhere to keep an "Allow". To be asked only once, close this page and double-click "Start with speech.cmd" in this folder (on a Mac, "Start with speech.command"), then work from the page it opens. Nothing is uploaded by the missions themselves; checking what was said does need an internet connection.',
          ar: 'الميكروفون يعمل، لكن عند فتح الصفحة من مجلد كهذا يطلب المتصفح الإذن عند كل ضغطة، لأن صفحة المجلد ليس لديها مكان تحفظ فيه الموافقة. ولطلب الإذن مرة واحدة فقط: تُغلق هذه الصفحة ويُفتح ملف "Start with speech.cmd" الموجود في المجلد نفسه بنقرة مزدوجة، ثم يُكمَل العمل من الصفحة التي تُفتح. ولا ترفع التمارين نفسها أي شيء، أما التحقق من الكلام المنطوق فيحتاج إلى إنترنت.'
        });
      } else {
        out.push({
          level: 'ok', what: 'Speaking practice',
          en: 'The microphone is available and the permission box appears only once. Checking what was said needs an internet connection; nothing else on these pages does.',
          ar: 'الميكروفون متاح ويظهر طلب الإذن مرة واحدة فقط. والتحقق مما قيل يحتاج إلى إنترنت، أما بقية الصفحات فلا تحتاج إليه.'
        });
      }

      cb(out, os, p);
    });
  }

  /* ============================================================
     READING PAGES

     A mission page is a conversation. This is a text: about 100 words
     of general facts, no dialogue in it at all, and so no cast, no
     player, no speaker framing and no push-to-talk. Four of these
     cover the unit's eight missions and each carries one link back to
     the conversation it belongs to.

     Two questions are scored. The three discussion questions are NOT,
     and the score chip says 2, not 5 - an open question about the
     learner's own kitchen has no right answer, and marking it would
     be a lie dressed up as feedback. What they get instead is a model
     answer to compare against, a box that keeps what they wrote, and
     dictation into that box where the browser can hear.
     ============================================================ */
  var R = null;                 // current reading page

  function passageHTML(r) {
    return '<div class="passage">' +
      r.passage.map(function (p, i) {
        return '<p class="pg" data-pg="' + i + '">' + esc(p.t) +
          '<span class="pg-ar" lang="ar" dir="rtl">' + esc(p.ar) + '</span></p>';
      }).join('') + '</div>';
  }

  function glossHTML(r) {
    if (!r.gloss || !r.gloss.length) return '';
    return '<div class="gloss"><span class="gloss-head">New words in this text ' +
      '<span class="gloss-head-ar" lang="ar" dir="rtl">كلمات جديدة في النص</span></span>' +
      '<ul class="gloss-list">' + r.gloss.map(function (g) {
        /* Only draw an icon where a real drawing exists. ICONS.svg()
           falls back to a question mark, and a "?" next to a new word
           in a word box teaches nothing while looking deliberate. */
        var ico = (g.icon && ICONS.has(g.icon)) ? ICONS.svg(g.icon, 30, '', g.w) : '';
        return '<li class="gloss-item">' + ico +
          '<span class="gloss-w">' + esc(g.w) + '</span>' +
          '<span class="gloss-ar" lang="ar" dir="rtl">' + esc(g.ar) + '</span></li>';
      }).join('') + '</ul></div>';
  }

  function discussHTML(r) {
    var canHear = !!(window.SpeechRecognition || window.webkitSpeechRecognition);
    return r.discuss.map(function (d, i) {
      var key = 'disc-' + i;
      return '<div class="discuss" data-d="' + i + '">' +
        '<span class="qmeta">TALK ABOUT IT · ' + (i + 1) + '</span>' +
        '<h3>' + esc(d.q) + '</h3>' +
        '<p class="q-ar" lang="ar" dir="rtl">' + esc(d.qAr) + '</p>' +
        '<div class="disc-tools">' +
        '<button class="mini-btn" data-say="' + i + '">&#9654; Hear the question</button>' +
        (canHear ? '<button class="mini-btn" data-mic="' + i + '">&#127908; Speak your answer</button>' : '') +
        '</div>' +
        '<textarea class="disc-box" id="' + key + '" rows="2" ' +
        'placeholder="Write or say your answer. It is not marked."></textarea>' +
        '<div class="disc-foot">' +
        '<button class="check-btn ghost" data-model="' + i + '">Show one good answer</button>' +
        '<span class="disc-state" id="st-' + i + '"></span></div>' +
        '<div class="feedback" id="fb-disc-' + i + '"></div></div>';
    }).join('');
  }

  /* One recogniser for the whole page, never one per press: a new
     recogniser is a new permission request, and a folder page cannot
     remember the answer. Same lesson as the conversation practice. */
  var discRec = null;
  function discDictate(i, btn) {
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) return;
    var box = $('disc-' + i), state = $('st-' + i);
    if (!discRec) {
      try { discRec = new SR(); } catch (e) { discRec = null; return; }
      discRec.lang = 'en-US';
      discRec.interimResults = false;
      discRec.continuous = false;
      discRec.maxAlternatives = 1;
    }
    if (discRec.busy) { try { discRec.stop(); } catch (e) { /* already stopping */ } return; }
    VOICE.cancel();                 /* never transcribe our own voice */
    discRec.busy = true;
    btn.classList.add('live');
    state.textContent = 'Listening…';
    discRec.onresult = function (ev) {
      var said = '';
      for (var k = 0; k < ev.results.length; k++) said += ev.results[k][0].transcript;
      said = said.trim();
      if (said) {
        box.value = (box.value ? box.value.replace(/\s+$/, '') + ' ' : '') + said;
        store.set('disc-' + R.id + '-' + i, box.value);
      }
    };
    discRec.onerror = function (ev) {
      state.textContent = ev && ev.error === 'not-allowed'
        ? 'The microphone was blocked. Write the answer instead.'
        : 'Nothing was heard. Try again, or write the answer.';
    };
    discRec.onend = function () {
      discRec.busy = false;
      btn.classList.remove('live');
      if (state.textContent === 'Listening…') state.textContent = '';
    };
    try { discRec.start(); }
    catch (e) {
      discRec.busy = false; btn.classList.remove('live');
      state.textContent = 'The microphone is busy. Write the answer instead.';
    }
  }

  function wireDiscuss(r) {
    r.discuss.forEach(function (d, i) {
      var box = $('disc-' + i);
      if (box) {
        box.value = store.get('disc-' + r.id + '-' + i, '');
        box.oninput = function () { store.set('disc-' + r.id + '-' + i, box.value); };
      }
      var say = qs('[data-say="' + i + '"]');
      if (say) say.onclick = function () { VOICE.warm(); VOICE.speak(d.q, { rate: rate }); };
      var mic = qs('[data-mic="' + i + '"]');
      if (mic) mic.onclick = function () { discDictate(i, mic); };
      var mod = qs('[data-model="' + i + '"]');
      if (mod) mod.onclick = function () {
        var fb = $('fb-disc-' + i);
        fb.className = 'feedback show good';
        fb.innerHTML = '<b>One good answer. </b>' + esc(d.model) +
          '<div class="fb-ar" lang="ar" dir="rtl">' + esc(d.modelAr) + '</div>' +
          '<div class="fb-note">Your own answer can be different. ' +
          'There is no wrong answer here.<span class="fb-ar" lang="ar" dir="rtl">' +
          'الإجابة الشخصية قد تكون مختلفة، ولا توجد إجابة خاطئة هنا.</span></div>';
        mod.textContent = 'Model answer shown';
        /* Hearing it matters more than reading it on a speaking task. */
        VOICE.warm();
        VOICE.speak(d.model, { rate: rate });
      };
    });
  }

  /* ============================================================
     SPEED, THE ARABIC CURTAIN, AND THE FILM

     Three things a reading page has that a mission does not.

     SPEED. Four buttons, not a drop-down: a learner at Introduction
     listens at 0.7 and 0.8 far more often than at 1.0, so the choice
     has to be visible rather than one click inside a closed menu.

     THE ARABIC CURTAIN. The translation is COLLAPSED on arrival. An
     Arabic line sitting under every English paragraph gets read first
     and the English becomes decoration - the learner leaves having
     read a hundred words of Arabic. One press opens it, the same
     press closes it again, and it is deliberately not remembered,
     because "collapsed by default" is the whole point of it.

     THE FILM. The passage played one sentence at a time: spoken, with
     that sentence as a subtitle and a drawing that animates, and with
     the new words played as cards between the paragraphs. It is the
     same text, not a second text - every English subtitle is taken
     straight out of r.passage, so the film cannot drift from the page
     it belongs to.
     ============================================================ */

  var sentencesOf = window.GRADE.sentences;   /* not `sentences`: see `words` above */
  var RATES = [0.7, 0.8, 0.9, 1];

  function rateHTML() {
    return '<div class="rate-pick" role="group" aria-label="Speaking speed">' +
      '<span class="rate-lab">SPEED</span>' +
      RATES.map(function (v) {
        return '<button type="button" class="rate-btn" data-rate="' + v + '" ' +
          'aria-pressed="false">' + v.toFixed(1) + '&times;</button>';
      }).join('') + '</div>';
  }

  /* There are two pickers on a reading page - one in the panel, one in
     the film - and they must never show different numbers. Whichever is
     pressed, both repaint from `rate`, which is the single value. */
  function syncRate() {
    qsa('.rate-btn').forEach(function (b) {
      var isOn = Math.abs(Number(b.getAttribute('data-rate')) - rate) < 0.001;
      b.classList.toggle('on', isOn);
      b.setAttribute('aria-pressed', isOn ? 'true' : 'false');
    });
  }

  function wireRate() {
    qsa('.rate-btn').forEach(function (b) {
      b.onclick = function () {
        rate = Number(b.getAttribute('data-rate'));
        store.set('rate', rate);
        syncRate();
        /* The old rate is still in the speech queue. Left alone, the
           learner presses 0.7 and then listens to a hundred words at
           1.0 anyway, which reads as a control that does nothing. */
        VOICE.cancel();
        if (F.open && F.playing) filmGo(F.i, true);
      };
    });
    syncRate();
  }

  function arReadHTML() {
    return '<button type="button" class="ar-read-btn" aria-pressed="false">' +
      '<span class="ar-read-txt"></span></button>';
  }

  /* Deliberately NOT the body's show-ar flag. That one is the global
     Arabic help and starts on; this curtain starts closed. Sharing the
     flag would mean either the help turning the curtain on by default,
     or a learner pressing "Show the Arabic" and seeing nothing happen
     because the global help was off. */
  function setReadAr(isOn) {
    document.body.classList.toggle('ar-read-open', isOn);
    qsa('.ar-read-btn').forEach(function (b) {
      b.classList.toggle('on', isOn);
      b.setAttribute('aria-pressed', isOn ? 'true' : 'false');
      var t = qs('.ar-read-txt', b);
      if (t) {
        t.innerHTML = (isOn ? '&#9652; Hide the Arabic' : '&#9662; Show the Arabic') +
          '<span class="ar-read-ar" lang="ar" dir="rtl">' +
          (isOn ? 'إخفاء الترجمة' : 'إظهار الترجمة') + '</span>';
      }
    });
  }

  function wireReadAr() {
    qsa('.ar-read-btn').forEach(function (b) {
      b.onclick = function () { setReadAr(!document.body.classList.contains('ar-read-open')); };
    });
    setReadAr(false);
  }

  /* ---------------- the film ---------------- */
  var F = { beats: [], lines: 0, i: 0, playing: false, open: false, timer: null, token: 0 };

  function buildFilm(r) {
    var beats = [], si = 0, film = r.film || [], lineNo = 0;
    function art(names) {
      /* A named drawing that does not exist renders as a question mark,
         and a question mark filling a screen looks like the film broke.
         The gate refuses the name; this refuses to draw it anyway. */
      return (names || []).filter(function (n) { return ICONS.has(n); });
    }
    beats.push({ kind: 'title', t: r.title, ar: r.titleAr || '', ico: art([r.icon]), move: 'pop' });
    r.passage.forEach(function (p, pi) {
      sentencesOf(p.t).forEach(function (s) {
        var f = film[si++] || {};
        beats.push({
          kind: 'line', no: ++lineNo, t: s, ar: f.ar || '',
          ico: art(f.ico), move: f.move || 'pop'
        });
      });
      var g = (r.gloss || [])[pi];
      if (g) {
        beats.push({
          kind: 'card', t: g.w, ar: g.ar,
          ico: art([g.icon]), move: 'grow'
        });
      }
    });
    beats.push({
      kind: 'end', t: 'Now go to the conversation.',
      ar: 'والآن إلى الحوار.', ico: art([r.icon]), move: 'pop'
    });
    F.lines = lineNo;
    return beats;
  }

  function filmHTML(r) {
    return '<div class="film" id="film" role="dialog" aria-modal="true" ' +
      'aria-label="This text as a film" hidden>' +
      '<div class="film-box">' +
      '<div class="film-top">' +
      '<span class="film-name">' + esc(r.number) + ' &middot; ' + esc(r.title) + '</span>' +
      '<button type="button" class="film-x" id="film-x" aria-label="Close">&times;</button>' +
      '</div>' +
      '<div class="film-screen">' +
      '<div class="film-stage" id="film-stage" aria-hidden="true"></div>' +
      '<span class="film-tag" id="film-tag"></span>' +
      '<div class="film-sub" id="film-sub" aria-live="polite" ' +
      'title="Press to hear this sentence again"></div>' +
      '</div>' +
      '<div class="film-bar"><i id="film-fill"></i></div>' +
      '<div class="film-ctl">' +
      '<button type="button" class="film-btn" id="film-back" aria-label="The sentence before">&#9664;&#9664;</button>' +
      '<button type="button" class="film-btn big" id="film-play">&#9654; Play</button>' +
      '<button type="button" class="film-btn" id="film-next" aria-label="The next sentence">&#9654;&#9654;</button>' +
      '<span class="film-count" id="film-count"></span>' +
      arReadHTML() + rateHTML() +
      '</div></div></div>';
  }

  function filmPaint() {
    var b = F.beats[F.i], st = $('film-stage');
    if (!b || !st) return;
    /* Rebuilt rather than re-classed: a motion class that is already on
       the node does not restart its animation, so every beat after the
       first would have arrived already in place. */
    /* The n<count> class is what shrinks a crowded frame. Five drawings at
       the single size overflowed the screen sideways, and the one that
       fell off the right edge was always the last group named. */
    st.className = 'film-stage kind-' + b.kind + ' mv-' + b.move + ' n' + b.ico.length;
    st.innerHTML = b.ico.length
      ? b.ico.map(function (n, k) {
        return '<span class="film-actor" style="animation-delay:' + (k * 200) + 'ms">' +
          ICONS.svg(n, 150, 'film-ico', '') + '</span>';
      }).join('')
      /* A word card for something that cannot be drawn - "dry", "the body" -
         shows the word itself at size rather than 286px of empty screen,
         which reads as a film that has broken. */
      : '<span class="film-actor film-word">' + esc(b.t) + '</span>';
    $('film-tag').textContent =
      b.kind === 'card' ? 'NEW WORD · كلمة جديدة' :
        b.kind === 'title' ? 'READING · قراءة' :
          b.kind === 'end' ? 'THE END · انتهى' :
            'SENTENCE ' + b.no + ' OF ' + F.lines;
    var sub = $('film-sub');
    sub.className = 'film-sub kind-' + b.kind;      /* a word card is set bigger */
    sub.innerHTML =
      '<span class="film-en">' + esc(b.t) + '</span>' +
      (b.ar ? '<span class="film-ar" lang="ar" dir="rtl">' + esc(b.ar) + '</span>' : '');
    $('film-count').textContent = (F.i + 1) + ' / ' + F.beats.length;
    $('film-fill').style.width = ((F.i + 1) / F.beats.length * 100) + '%';
  }

  function filmBtns() {
    var p = $('film-play');
    /* U+2016, not the Dingbats bar U+2759: the Dingbats one is missing
       from the fonts an old Windows ships and would draw as a box. */
    if (p) p.innerHTML = F.playing ? '&#8214; Pause' : '&#9654; Play';
    var back = $('film-back'), next = $('film-next');
    if (back) back.disabled = F.i <= 0;
    if (next) next.disabled = F.i >= F.beats.length - 1;
  }

  /* Each beat lasts as long as it takes to SAY it, so the subtitle and
     the voice cannot come apart at 0.7x. The token guards against an
     utterance that ends after the learner has already moved on: without
     it, pressing Next twice quickly queues two advances and the film
     jumps three. */
  function filmSpeak() {
    var b = F.beats[F.i];
    if (!b) return;
    VOICE.cancel();
    clearTimeout(F.timer);
    var tok = ++F.token;
    function done() {
      if (tok !== F.token || !F.playing) return;
      if (F.i >= F.beats.length - 1) { F.playing = false; filmBtns(); return; }
      F.timer = setTimeout(function () {
        if (tok === F.token && F.playing) filmGo(F.i + 1, true);
      }, b.kind === 'line' ? 420 : 800);
    }
    if (!VOICE.list().length) {
      /* No voice on this computer - the readiness panel already says so.
         The film still plays: the subtitle and the drawing are most of
         it, and a silent film that advances beats a dead button. */
      F.timer = setTimeout(done, Math.max(1500, b.t.split(/\s+/).length * 430 / rate));
      return;
    }
    VOICE.speak(b.t, { rate: rate, onEnd: done, onError: done });
  }

  function filmGo(i, speakIt) {
    F.i = Math.max(0, Math.min(i, F.beats.length - 1));
    filmPaint();
    if (speakIt) filmSpeak();
    else { F.token++; VOICE.cancel(); clearTimeout(F.timer); }
    filmBtns();
  }

  function filmPlay() { F.playing = true; filmGo(F.i, true); }

  function filmPause() {
    F.playing = false;
    F.token++;                      /* orphan whatever is still speaking */
    VOICE.cancel();
    clearTimeout(F.timer);
    filmBtns();
  }

  function filmStep(d) {
    var n = F.i + d;
    if (n < 0 || n >= F.beats.length) return;
    filmGo(n, F.playing);
  }

  function filmOpen() {
    var f = $('film');
    if (!f || !R) return;
    F.beats = buildFilm(R);
    F.i = 0;
    F.open = true;
    f.hidden = false;
    document.body.classList.add('film-on');
    VOICE.warm();
    syncRate();
    setReadAr(document.body.classList.contains('ar-read-open'));
    filmPlay();
  }

  function filmClose() {
    filmPause();
    F.open = false;
    var f = $('film');
    if (f) f.hidden = true;
    document.body.classList.remove('film-on');
    var b = $('play-film');
    if (b) b.focus();
  }

  function filmKeys(ev) {
    if (!F.open) return;
    var k = ev.key;
    if (k === 'Escape') { filmClose(); ev.preventDefault(); }
    else if (k === ' ' || k === 'Spacebar') {
      if (F.playing) filmPause(); else filmPlay();
      ev.preventDefault();
    } else if (k === 'ArrowRight') { filmStep(1); ev.preventDefault(); }
    else if (k === 'ArrowLeft') { filmStep(-1); ev.preventDefault(); }
  }

  function wireFilm() {
    on($('play-film'), 'click', filmOpen);
    on($('film-x'), 'click', filmClose);
    on($('film-play'), 'click', function () { if (F.playing) filmPause(); else filmPlay(); });
    on($('film-back'), 'click', function () { filmStep(-1); });
    on($('film-next'), 'click', function () { filmStep(1); });
    /* Hearing one sentence again is the commonest thing a learner wants,
       and it must not cost them their place in the film. */
    on($('film-sub'), 'click', function () { filmSpeak(); });
    on($('film'), 'click', function (ev) { if (ev.target === $('film')) filmClose(); });
    document.addEventListener('keydown', filmKeys);
  }

  function missionTitle(id) {
    var a = U.activities.filter(function (x) { return x.id === id; })[0];
    return a ? a.title : id;
  }

  function renderReading(r) {
    R = r; A = null;
    graded = {};
    totalQuestions = r.preview.length + r.followup.length;   /* the discussion is not scored */
    document.title = r.title + ' · ' + U.label;

    var previewQs = r.preview.map(function (q, i) {
      return questionHTML(q, 'preview-' + i, 'BEFORE YOU READ · ' + (i + 1));
    }).join('');
    var followQs = r.followup.map(function (q, i) {
      return questionHTML(q, 'followup-' + i, 'AFTER YOU READ · ' + (i + 1));
    }).join('');

    /* NOT named `words`: that is GRADE.words at module scope, and a local
       of the same name here would shadow the grader inside this function. */
    var wordCount = r.passage.reduce(function (n, p) {
      return n + p.t.split(/\s+/).filter(function (w) { return w.length; }).length;
    }, 0);

    $('activity-root').innerHTML =
      '<div class="page-head"><div>' +
      '<span class="tag reading-tag">READING ' + esc(r.number) + ' · ' + esc(r.tag.toUpperCase()) + '</span>' +
      '<h1>' + esc(r.title) + '</h1>' +
      '<p>' + esc(r.intro) + '</p>' +
      '<div class="obj-chip"><b>GOES WITH</b> ' + esc(r.objective) +
      ' <span style="color:#8aa;font-weight:600">· ' + esc(r.bookRef) + '</span></div>' +
      '</div><span class="score-chip" id="score-chip">0 / ' + totalQuestions + ' questions solved</span></div>' +

      '<div class="layout"><div class="left-col">' +

      /* The preview question comes ABOVE the passage, not below it. Built
         the other way round first, the page ran: passage, then a panel
         headed "Before you read" - asking the learner to predict something
         they had just finished reading. */
      '<section class="panel"><div class="panel-heading"><h2>Before you read</h2>' +
      '<span class="step-label">WHAT DO YOU THINK?</span></div>' + previewQs + '</section>' +

      '<section class="panel"><div class="panel-heading"><h2>' + esc(r.title) + '</h2>' +
      '<span class="step-label">READ THE TEXT · ' + wordCount + ' WORDS</span></div>' +
      /* No unit's topic is named here. engine.js is the SAME bytes in all
         six packages, so "a short text about food" would have greeted a
         learner reading about clothes, homes and jobs as well. */
      '<div class="read-note">This is not a conversation. It is a short text of facts. ' +
      'Read the English first; the Arabic is behind the button. ' +
      '<span class="read-note-ar" lang="ar" dir="rtl">هذا ليس حوارًا، بل نص قصير من المعلومات. ' +
      'اقرأ الإنجليزية أولًا، والترجمة خلف الزر.</span></div>' +
      '<div class="read-curtain">' + arReadHTML() + '</div>' +
      passageHTML(r) +
      /* The same flash card the missions use. flashKeyword() looks for
         this id and quietly does nothing without it, so leaving it out
         would have cost the vocabulary layer on every reading page and
         nothing would have looked wrong. */
      '<div class="kw-card kw-inline" id="kw-card"></div>' +
      '<div class="read-tools">' +
      '<button class="check-btn" id="read-aloud">&#9654; Read this aloud</button>' +
      /* The film sits NEXT TO reading aloud, not instead of it: one is the
         whole text at once for a learner who can already follow it, the
         other is a sentence at a time for one who cannot yet. */
      /* A plain triangle, not a clapperboard. U+1F3AC is outside the Basic
         Multilingual Plane and an old Windows draws it as an empty box -
         and these packages are built to run on Windows 7. The two buttons
         are told apart by their words and their colour. */
      '<button class="check-btn film-go" id="play-film">&#9654; Play the video</button>' +
      rateHTML() +
      '</div>' +
      '<p class="read-tip">The video plays this same text one sentence at a time, ' +
      'with a picture for each sentence.' +
      '<span class="read-tip-ar" lang="ar" dir="rtl">يعرض الفيديو النص نفسه جملةً جملة، ' +
      'مع صورة لكل جملة.</span></p>' +
      '<div class="alert" id="voice-alert">No speech voice is available in this browser. Everything else still works.</div>' +
      glossHTML(r) +
      '</section>' +

      '</div><div class="right-col">' +

      '<section class="panel"><div class="panel-heading"><h2>After you read</h2>' +
      '<span class="step-label">THE ANSWER IS IN THE TEXT</span></div>' + followQs +
      /* Not "Both questions solved": the number of questions after the
         text is a unit's choice, and "both" greeted a learner who had
         just answered three. */
      '<div class="complete-banner" id="complete-banner">Every question solved. Now talk about it below. &#10024;</div>' +
      '</section>' +

      '<section class="panel"><div class="panel-heading"><h2>Talk about it</h2>' +
      '<span class="step-label">YOUR OWN ANSWER · NOT MARKED</span></div>' +
      '<p class="note-line">These three questions are about you, so there is no right answer and ' +
      'nothing is scored. Say it or write it, then compare with one good answer.</p>' +
      discussHTML(r) + '</section>' +

      '</div></div>' +

      '<div class="page-footer"><a href="./index.html">&larr; All pages</a>' +
      '<a class="go-mission" href="./' + esc(r.primary) + '.html">' +
      'Now the conversation: ' + esc(missionTitle(r.primary)) + ' &rarr;</a></div>' +

      filmHTML(r);

    rate = Number(store.get('rate', '0.9')) || 0.9;
    /* A stored rate from an older build can be a value the four buttons
       do not offer. Snapped to the nearest one, so the picker always has
       exactly one button lit rather than none. */
    rate = RATES.reduce(function (best, v) {
      return Math.abs(v - rate) < Math.abs(best - rate) ? v : best;
    }, RATES[0]);
    $('read-aloud').onclick = function () {
      VOICE.warm();
      VOICE.speak(r.passage.map(function (p) { return p.t; }).join(' '), {
        rate: rate, onWord: flashKeyword
      });
    };
    /* NOT buildVoicePicker(): it returns early when there is no voice
       picker on the page, which would leave the no-voice alert silent
       here, and its one-voice wording is about "every person in the
       conversation" - a reading page has one narrator and no
       conversation, so that warning would describe nothing. */
    VOICE.ready(function () {
      var al = $('voice-alert');
      if (al && !VOICE.list().length) al.classList.add('show');
    });
    wireQuestions(r);             /* same question shape as a mission */
    wireDiscuss(r);
    /* Each of these wires BOTH copies of its control - the one in the
       panel and the one in the film - so the film's markup has to be in
       the document before they run. It is: filmHTML(r) is part of the
       innerHTML above, not appended afterwards. */
    wireReadAr();
    wireRate();
    wireFilm();
  }

  function renderIndex() {
    var art = $('hero-art');
    if (art) {
      art.innerHTML = U.heroIcons.map(function (n, i) {
        return '<span style="display:inline-block;transform:translateY(' + (i % 2 ? 10 : 0) + 'px)">' +
          ICONS.svg(n, 56, '', '') + '</span>';
      }).join('');
    }
    var grid = $('activity-grid');
    if (!grid) return;

    /* Say it before they start, not after the boxes have begun appearing.
       The panel is inserted empty and filled when the voice list settles,
       so its position never jumps once the cards are on screen. */
    var sys = document.createElement('div');
    sys.className = 'sys-check';
    sys.id = 'sys-check';
    grid.parentNode.insertBefore(sys, grid);
    capabilityNotes(function (notes, os, p) {
      /* Count the problems rather than reporting only the worst one: a
         machine can be limited AND missing at once (one voice installed
         and no recogniser is exactly the old-Windows case), and a heading
         that named only the worst called that "one part missing". */
      var worst = 'ok', bad = 0;
      notes.forEach(function (n) {
        if (n.level === 'missing') { worst = 'missing'; bad++; }
        else if (n.level === 'limited') { bad++; if (worst !== 'missing') worst = 'limited'; }
      });
      var head = bad === 0
        ? 'This computer can run every part of these missions'
        : bad === 1
          ? 'This computer runs the missions, with one thing to know first'
          : 'This computer runs the missions, with ' + bad + ' things to know first';
      var headAr = bad === 0
        ? 'هذا الجهاز يستطيع تشغيل كل أجزاء التمارين'
        : bad === 1
          ? 'هذا الجهاز يشغّل التمارين، مع ملاحظة واحدة قبل البدء'
          : 'هذا الجهاز يشغّل التمارين، مع ' + bad + ' ملاحظات قبل البدء';
      sys.className = 'sys-check lvl-' + worst;
      sys.innerHTML =
        '<div class="sys-head"><b>' + esc(head) + '</b>' +
        '<span class="sys-head-ar" dir="rtl" lang="ar">' + esc(headAr) + '</span></div>' +
        '<ul class="sys-rows">' +
        notes.map(function (n) {
          return '<li class="sys-row sys-' + n.level + '">' +
            '<span class="sys-dot" aria-hidden="true"></span>' +
            /* the space before the pill is real: without it a screen
               reader says "Reading aloudworks, with a limit" */
            '<span class="sys-body"><b class="sys-what">' + esc(n.what) + ' ' +
            '<span class="sys-verdict">' +
            (n.level === 'ok' ? 'ready' : n.level === 'limited' ? 'works, with a limit' : 'not on this computer') +
            '</span></b>' +
            '<span class="sys-en">' + esc(n.en) + '</span>' +
            '<span class="sys-ar" dir="rtl" lang="ar">' + esc(n.ar) + '</span></span></li>';
        }).join('') +
        '</ul>' +
        '<p class="sys-seen">Seen on this computer: ' +
        esc([os.name, os.browser, p.count + ' English voice' + (p.count === 1 ? '' : 's')]
          .filter(function (x) { return x && String(x).length; }).join(' · ')) + '</p>';
    });
    grid.innerHTML = U.activities.map(function (a) {
      return '<a class="activity-card" href="./' + a.id + '.html">' +
        '<span class="card-num">MISSION ' + esc(a.number) + '</span>' +
        '<span class="card-ico">' + ICONS.svg(a.icon, 42, '', a.tag) + '</span>' +
        '<h2>' + esc(a.title) + '</h2>' +
        '<p>' + esc(a.intro) + '</p>' +
        '<span class="card-obj">' + esc(a.objective) + '</span>' +
        '<span class="card-arrow">↗</span></a>';
    }).join('');

    renderReadingGrid(grid);
  }

  /* The reading pages get their own grid UNDER the missions, built here
     rather than in the page shell, so a unit that has no readings yet
     emits nothing at all instead of an empty labelled box. */
  function renderReadingGrid(grid) {
    if (!U.readings || !U.readings.length) return;
    var wrap = document.createElement('section');
    wrap.className = 'reading-block';
    /* COUNTED, never written down. This said "Four short texts ... Each
       one goes with two of the missions above", which was true of Unit 7
       and of nothing else: Unit 8 has six, and four of those go with a
       single mission. A sentence the learner reads was simply wrong, and
       nothing on the page looked broken. "Together they cover all eight"
       is true of every unit, because the gate enforces exactly that. */
    var nRead = U.readings.length;
    var EN_N = { 4: 'Four', 5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight' };
    /* 3-10 in Arabic take the plural with the opposite gender marker, and
       نصوص is masculine, so every one of these ends in ة. */
    var AR_N = { 4: 'أربعة', 5: 'خمسة', 6: 'ستة', 7: 'سبعة', 8: 'ثمانية' };
    wrap.innerHTML =
      '<div class="reading-head"><h2>Reading pages' +
      '<span class="reading-head-ar" lang="ar" dir="rtl">صفحات القراءة</span></h2>' +
      '<p>' + (EN_N[nRead] || nRead) + ' short texts about the topic of this unit. ' +
      'They are facts, not conversations. ' +
      'Together they cover all eight missions above.' +
      '<span class="reading-head-ar" lang="ar" dir="rtl">' + (AR_N[nRead] || nRead) +
      ' نصوص قصيرة عن موضوع هذه الوحدة. ' +
      'هي معلومات لا حوارات، وهي معًا تغطّي التمارين الثمانية أعلاه.</span></p></div>' +
      '<nav class="reading-grid" aria-label="Reading pages">' +
      U.readings.map(function (r) {
        var first = (r.passage[0] && r.passage[0].t) || '';
        return '<a class="reading-card" href="./' + r.id + '.html">' +
          '<span class="card-num">READING ' + esc(r.number) + '</span>' +
          '<span class="card-ico">' + ICONS.svg(r.icon, 42, '', r.title) + '</span>' +
          '<h3>' + esc(r.title) + '</h3>' +
          '<p>' + esc(first) + '</p>' +
          '<span class="card-goes">Goes with ' +
          esc(r.covers.map(function (id) { return missionNumber(id); }).join(' and ')) +
          '</span>' +
          '<span class="card-arrow">↗</span></a>';
      }).join('') + '</nav>';
    if (grid.nextSibling) grid.parentNode.insertBefore(wrap, grid.nextSibling);
    else grid.parentNode.appendChild(wrap);
  }

  function missionNumber(id) {
    var a = U.activities.filter(function (x) { return x.id === id; })[0];
    return a ? 'mission ' + a.number : id;
  }

  /* ---------------- Arabic help toggle ---------------- */
  function wireArabicToggle() {
    var b = $('ar-toggle');
    if (!b) return;
    function apply(on2) {
      document.body.classList.toggle('show-ar', on2);
      b.classList.toggle('on', on2);
      b.setAttribute('aria-pressed', on2 ? 'true' : 'false');
      store.set('ar', on2 ? '1' : '0');
    }
    apply(store.get('ar', '1') === '1');
    b.onclick = function () { apply(!document.body.classList.contains('show-ar')); };
  }

  /* ---------------- boot ---------------- */
  function boot() {
    wireArabicToggle();
    var page = document.body.getAttribute('data-page');
    if (page === 'index') { renderIndex(); return; }
    /* Readings are checked BEFORE missions bounce to the menu: an
       unrecognised data-page silently redirects, so a reading page that
       the dispatcher did not know about would have looked like a broken
       link rather than a missing branch. */
    var r = (U.readings || []).filter(function (x) { return x.id === page; })[0];
    if (r) {
      renderReading(r);
      /* Cancelling the voice is not enough once there is a film: its next
         beat is a setTimeout, so a film left playing on a hidden tab goes
         on advancing silently and the learner comes back to the last
         sentence with no idea how it got there. filmPause() kills both. */
      window.addEventListener('pagehide', function () { filmPause(); });
      document.addEventListener('visibilitychange', function () { if (document.hidden) { filmPause(); } });
      return;
    }
    var a = U.activities.filter(function (x) { return x.id === page; })[0];
    if (!a) { location.href = 'index.html'; return; }
    renderActivity(a);
    // stop audio when the page is hidden or left
    window.addEventListener('pagehide', function () { VOICE.cancel(); rpStopListening(); });
    document.addEventListener('visibilitychange', function () { if (document.hidden) { VOICE.cancel(); } });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
