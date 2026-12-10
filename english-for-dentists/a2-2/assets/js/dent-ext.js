/* English for Dental Students · The Mouth and the Clinic · A2-2 — this course's own behaviour, on top of the lifted
   runtime. Loaded AFTER core.js/components.js and BEFORE the page's DENT.render()
   call, so it can wrap render without racing it.

   Source of truth: tools/dent/assets/dent-ext.js in the engine repo. It lives in a
   separate file, not in a patch to core.js, because core.js is lifted from another
   course and re-lifted whenever that course is fixed: anything written into it has
   to survive a string-replace anchor, and anything written here simply survives.

   Four things:
     1. "How to use this page"  — the button and its panel, built from the page's
        own computed guide, so it cannot drift from the cards it describes.
     2. The locked script       — a listening's transcript is REMOVED from the DOM
        until the task on that screen has been attempted once.
     3. The fluency clock       — the 4 / 3 / 2 the book's own task is made of.
     4. Names for the icon-only tools, and the العربية panel.
*/
(function (w, d) {
  'use strict';
  var DENT = w.DENT = w.DENT || {};
  if (!DENT.render) { return; }          /* nothing to extend: fail quiet, not loud */

  function el(tag, cls, html) {
    var n = d.createElement(tag);
    if (cls) n.className = cls;
    if (html !== undefined && html !== null) n.innerHTML = html;
    return n;
  }
  function esc(s) {
    return String(s === undefined || s === null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  /* ==============================================================
     1. HOW TO USE THIS PAGE
     ============================================================== */
  function guideNode(g) {
    var box = el('div', 'dent-guide');
    if (g.purpose) {
      box.appendChild(el('h4', null, 'What this page is for'));
      box.appendChild(el('p', null, esc(g.purpose)));
    }
    if (g.steps && g.steps.length) {
      box.appendChild(el('h4', null, 'What to do, in order'));
      var ol = el('ol');
      g.steps.forEach(function (s) {
        var li = el('li');
        li.innerHTML = (s.ref ? '<span class="ref">' + esc(s.ref) + '</span> ' : '')
          + esc(s.what);
        ol.appendChild(li);
      });
      box.appendChild(ol);
    }
    if (g.marking && g.marking.length) {
      box.appendChild(el('h4', null, 'How this page marks you'));
      var ul = el('ul');
      g.marking.forEach(function (m) { ul.appendChild(el('li', null, esc(m))); });
      box.appendChild(ul);
    }
    if (g.solo) {
      box.appendChild(el('h4', null, 'If you are on your own'));
      box.appendChild(el('p', null, esc(g.solo)));
    }
    if (g.minutes) {
      box.appendChild(el('h4', null, 'How long this takes'));
      box.appendChild(el('p', null, esc(g.minutes)));
    }
    if (g.arabic) {
      box.appendChild(el('h4', null, 'Arabic'));
      box.appendChild(el('p', null, esc(g.arabic)));
    }
    return box;
  }

  var NUDGE_KEY = 'dentists.a22.guideSeen.v1';
  function seenGuide() {
    try { return w.localStorage.getItem(NUDGE_KEY) === '1'; } catch (e) { return true; }
  }
  function markGuideSeen() {
    try { w.localStorage.setItem(NUDGE_KEY, '1'); } catch (e) { }
  }

  function mountGuide(def) {
    var g = def && def.guide;
    if (!g) return;
    /* under the page title, above the first card: where someone who is already
       lost is looking */
    var head = d.querySelector('.page-head');
    var main = d.querySelector('.page-main .wrap') || d.querySelector('.page-main');
    if (!head && !main) return;

    var row = el('div', 'dent-guide-row');
    var btn = el('button', 'dent-guide-btn');
    btn.type = 'button';
    btn.innerHTML = '<span aria-hidden="true">?</span><span>How to use this page</span>';
    btn.setAttribute('aria-label', 'How to use this page');
    btn.onclick = function () {
      markGuideSeen();
      var nd = row.querySelector('.dent-nudge');
      if (nd) nd.remove();
      DENT.panel({
        title: 'How to use this page',
        node: guideNode(g),
        key: 'guide'
      });
    };
    row.appendChild(btn);

    /* a one-time nudge, on the unit's FIRST screen only, and never again once the
       button has been pressed. Not an auto-opening panel: a learner who already
       knows what to do should not have to dismiss anything. */
    if (g.first && !seenGuide()) {
      row.appendChild(el('span', 'dent-nudge', 'New here? Start with this.'));
    }

    if (head && head.parentNode) head.parentNode.insertBefore(row, head.nextSibling);
    else main.insertBefore(row, main.firstChild);
  }

  /* ==============================================================
     2. THE LOCKED SCRIPT

     The book: "The transcripts are at the back of this book, but do not read them
     first." The teacher's book: give out the transcript on the third pass, not the
     second. On one screen, with the gap-fill directly below, the script answered
     the exercise for the learner.

     The paragraphs are DETACHED, not hidden. A learner can read a hidden element
     with two taps of the browser's own tools, and a gate cannot tell "collapsed"
     from "absent" - so this removes them and keeps them in a closure until the
     task below has been attempted once. Attempted, not answered correctly: nobody
     is ever locked out of the text, only slowed past the temptation.
     ============================================================== */
  function lockScripts(def) {
    (def.cards || []).forEach(function (c) {
      if (!c.lockScript) return;
      var card = d.getElementById(c.id);
      if (!card) return;
      var reading = card.querySelector('.reading');
      if (!reading) return;
      var paras = Array.prototype.slice.call(reading.querySelectorAll('p[data-pi]'));
      if (!paras.length) return;

      var anchor = paras[0].previousSibling;
      var parent = paras[0].parentNode;
      paras.forEach(function (p) { p.remove(); });

      var lock = el('div', 'dent-locked');
      lock.appendChild(el('p', null, esc(c.lockScript.why
        || 'The words are in the recording. Listen first — the script opens '
         + 'once you have tried the task below.')));
      var ub = el('button', 'btn btn-sm dent-unlock',
                  'Show the script');
      ub.type = 'button';
      ub.disabled = true;
      ub.title = 'Try the task below first';
      ub.setAttribute('aria-label', 'Show the script of this recording');
      lock.appendChild(ub);
      if (anchor && anchor.parentNode === parent) {
        parent.insertBefore(lock, anchor.nextSibling);
      } else {
        parent.insertBefore(lock, parent.firstChild);
      }

      function unlock() {
        ub.disabled = false;
        ub.title = 'Show the script of this recording';
        ub.textContent = 'Show the script';
      }
      /* the engine already dispatches this on the card that was attempted, and
         already uses it to unlock "Show me" - the same door, the same key */
      var target = c.lockScript.untilCard
        ? d.getElementById(c.lockScript.untilCard) : null;
      if (target) target.addEventListener('csb1:attempt', unlock);
      else unlock();

      /* A SUBTITLE IS THE SCRIPT.
         The thirty listening cards now MOUNT A CINESCENE above their own
         locked paragraphs, and the scene paints every line in English and in
         Arabic as it is spoken, with a transcript button that lists all
         thirty-five of them at once. Detaching the paragraphs and leaving
         that running would have put the whole script back on the screen a
         few centimetres higher, in two languages, and the gap-fill below it
         would have been unfailable again - the exact defect the lock was
         written to close.
         So the lock covers the scene's words too, through the SAME DOOR: a
         class on the card while it is shut, removed when "Show the script"
         is pressed. The scene still PLAYS - that is the listening - and the
         speakers still move; only the words wait. */
      card.classList.add('dent-words-shut');

      /* The TRANSCRIPT is a list of every line, built in full at mount. It
         is DETACHED, like the paragraphs and for the same reason: a learner
         can read a hidden element with two taps of the browser's own tools,
         and a gate cannot tell "collapsed" from "absent".
         The per-line SUBTITLES are different - one line exists at a time and
         the player rewrites it as it speaks - so those use the engine's own
         switch, the `hide-en` / `hide-ar` classes scene.js puts on `.subs`
         for the learner's subtitle preferences. Using the player's own door
         means nothing here has to fight it. */
      var cine = { list: null, at: null, subs: null };
      function shutWords() {
        cine.subs = card.querySelector('.subs');
        if (cine.subs) cine.subs.classList.add('hide-en', 'hide-ar');
        var lst = card.querySelector('.lines-list');
        if (lst && lst.parentNode) {
          cine.list = lst;
          cine.at = lst.nextSibling;
          cine.parent = lst.parentNode;
          lst.remove();
        }
      }
      /* the scene is mounted from a setTimeout inside buildCard, so it may
         not exist yet when the lock is laid; try now and once after */
      shutWords();
      w.setTimeout(shutWords, 0);
      w.setTimeout(shutWords, 60);

      ub.onclick = function () {
        if (ub.disabled) return;
        lock.remove();
        paras.forEach(function (p) { parent.insertBefore(p, lock.nextSibling); });
        /* put them back in the order the book printed them */
        for (var i = 0; i < paras.length; i++) parent.appendChild(paras[i]);
        card.classList.remove('dent-words-shut');
        if (cine.subs) cine.subs.classList.remove('hide-en', 'hide-ar');
        if (cine.list && cine.parent) {
          cine.parent.insertBefore(cine.list, cine.at);
          cine.list = null;
        }
      };
    });
  }

  /* ==============================================================
     2b. THE SOLO PATH  (card.solo)

     The book is a classroom book: nine of this unit's instructions send the
     learner to a partner, a group of three, or a Student B. The author's words
     stay exactly as he wrote them - this sits BESIDE them and says what the same
     task is when there is nobody else in the room.
     ============================================================== */
  function mountSolo(def) {
    (def.cards || []).forEach(function (c) {
      if (!c.solo) return;
      var card = d.getElementById(c.id);
      if (!card) return;
      var body = card.querySelector('.card-body') || card;
      var instr = body.querySelector('p.instr');
      var box = el('div', 'dent-solo',
        '<b>On your own:</b> ' + c.solo);
      if (instr && instr.parentNode) {
        instr.parentNode.insertBefore(box, instr.nextSibling);
      } else {
        body.insertBefore(box, body.firstChild);
      }
    });
  }

  /* ==============================================================
     3. THE FLUENCY CLOCK  (card.rounds = [4,3,2])
     ============================================================== */
  function mountTimers(def) {
    (def.cards || []).forEach(function (c) {
      if (!c.rounds || !c.rounds.length) return;
      var card = d.getElementById(c.id);
      if (!card) return;
      var host = card.querySelector('.card-body') || card;
      /* THE CLOCK IS THE EXERCISE, so it goes where the eye lands: after the
         instruction and the solo note, before the figure and the writing box.
         Appended to the card body it sat 713px down a 968px card - measured -
         which is below everything the learner reads first. */
      var after = host.querySelector('.dent-solo') || host.querySelector('p.instr');

      var box = el('div', 'dent-timer');
      var rounds = el('div', 'rounds');
      var chips = c.rounds.map(function (m, i) {
        var ch = el('div', 'round', 'Turn ' + (i + 1) + ' · ' + m + ' min');
        rounds.appendChild(ch);
        return ch;
      });
      box.appendChild(rounds);
      var clock = el('div', 'clock', '0:00');
      clock.setAttribute('role', 'timer');
      clock.setAttribute('aria-live', 'off');
      box.appendChild(clock);

      var row = el('div', 'btn-row');
      var start = el('button', 'btn btn-sm btn-primary', 'Start turn 1');
      start.type = 'button';
      var stop = el('button', 'btn btn-sm btn-ghost', 'Reset');
      stop.type = 'button';
      row.appendChild(start); row.appendChild(stop);
      box.appendChild(row);

      var idx = 0, left = 0, tick = null;
      function paint() {
        var m = Math.floor(left / 60), s = left % 60;
        clock.textContent = m + ':' + (s < 10 ? '0' : '') + s;
        chips.forEach(function (ch, i) {
          ch.classList.toggle('on', i === idx && tick !== null);
          ch.classList.toggle('done', i < idx);
        });
      }
      function halt() {
        if (tick) { clearInterval(tick); tick = null; }
      }
      function run() {
        halt();
        left = c.rounds[idx] * 60;
        paint();
        tick = setInterval(function () {
          left--;
          if (left <= 0) {
            halt();
            left = 0;
            paint();
            idx = Math.min(idx + 1, c.rounds.length);
            if (idx >= c.rounds.length) {
              start.textContent = 'All three turns done';
              start.disabled = true;
              if (DENT.toast) DENT.toast('Three turns done. The clock fell, the '
                + 'words did not change — that is the whole exercise.', 5000);
            } else {
              start.textContent = 'Start turn ' + (idx + 1);
              if (DENT.toast) DENT.toast('Turn over. Next partner, '
                + c.rounds[idx] + ' minutes, same words.', 4000);
            }
            paint();
            return;
          }
          paint();
        }, 1000);
        start.textContent = 'Running…';
      }
      start.onclick = function () { if (tick === null && idx < c.rounds.length) run(); };
      stop.onclick = function () {
        halt(); idx = 0; left = 0; start.disabled = false;
        start.textContent = 'Start turn 1'; paint();
      };
      paint();
      if (after && after.parentNode === host) host.insertBefore(box, after.nextSibling);
      else host.insertBefore(box, host.firstChild);
    });
  }

  /* ==============================================================
     4. NAMES FOR THE ICON-ONLY TOOLS, AND THE ARABIC PANEL

     "Unit map" and "Words" were an icon plus a <span class="hide-sm">. Below
     640px the span is hidden, so the control had no text at all - and no
     aria-label at any width, which makes it nameless to a screen reader on a
     desktop too.
     ============================================================== */
  function nameTools() {
    var tools = d.querySelectorAll('.tb-tools a, .tb-tools button');
    for (var i = 0; i < tools.length; i++) {
      var t = tools[i];
      if (t.getAttribute('aria-label')) continue;
      var sp = t.querySelector('span');
      var name = sp ? (sp.textContent || '').trim() : '';
      if (name) t.setAttribute('aria-label', name);
    }
  }

  function mountArabic(def) {
    var rows = (DENT.arabicGloss || {})['unit' + (DENT.unitNo
      ? (DENT.unitNo(def.id) || 1) : 1)];
    if (!rows || !rows.length) return;
    var tools = d.querySelector('.tb-tools');
    if (!tools) return;
    var b = el('button', 'btn btn-sm btn-ghost');
    b.type = 'button';
    b.innerHTML = '<span>العربية</span>';
    b.setAttribute('aria-label', 'The Arabic for this unit’s words');
    b.title = 'The author’s own Arabic for this unit, with his notes';
    b.onclick = function () {
      var tbl = el('table', 'dent-ar-table');
      rows.forEach(function (r) {
        var tr = el('tr');
        tr.appendChild(el('td', 'en', esc(r.en)));
        tr.appendChild(el('td', 'ar', esc(r.ar)));
        tr.appendChild(el('td', 'note', esc(r.note)));
        tbl.appendChild(tr);
      });
      var box = el('div');
      box.appendChild(el('p', 'note',
        'From the teacher’s edition of this book. Where Syrian clinical usage '
        + 'differs from the dictionary term, the Syrian usage is first.'));
      box.appendChild(tbl);
      DENT.panel({ title: 'The Arabic for this unit', node: box, key: 'arabic' });
    };
    tools.insertBefore(b, tools.firstChild);
  }

  /* ==============================================================
     wire it to render
     ============================================================== */
  var _render = DENT.render;
  DENT.render = function (pageId) {
    _render.call(DENT, pageId);
    var def = (DENT.pages || {})[pageId];
    if (!def) return;
    try { mountGuide(def); } catch (e) { }
    try { mountSolo(def); } catch (e) { }
    try { lockScripts(def); } catch (e) { }
    try { mountTimers(def); } catch (e) { }
    try { nameTools(); } catch (e) { }
    try { mountArabic(def); } catch (e) { }
  };
})(window, document);
