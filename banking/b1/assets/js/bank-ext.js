/* Banking B1 — this course's own behaviour, on top of the lifted runtime.
   Loaded AFTER core.js/components.js and BEFORE the page's BNK.render() call,
   so it can wrap render without racing it.

   Source of truth: tools/bank_assets/bank-ext.js in the engine repo. It lives
   in its own file, not as a patch into core.js, because core.js is lifted from
   another course and re-lifted whenever that course is fixed: anything written
   into it has to survive a string-replace anchor, and anything written here
   simply survives.

   ONE THING: THE LOCKED SCRIPT.

   The book prints each of the forty recordings under "🔊 Audio N.N (optional)
   — or read the script below", and the page printed that script directly above
   its own comprehension questions. Every answer was visible before the learner
   had heard a word. Now that the dialogues play as CineScenes the problem is
   worse, not better: the scene paints every line in English AND Arabic as it
   speaks, and lists all of them in a transcript.

   So on the thirty-eight cards the book itself calls recordings, the script
   waits. The SCENE PLAYS - that is the listening - and the speakers move; only
   the words are held back until the task below has been attempted once.
   Attempted, not answered correctly: nobody is locked out of the text, only
   slowed past the temptation.

   The paragraphs are DETACHED, not hidden. A learner can read a hidden element
   with two taps of the browser's own tools, and a gate cannot tell "collapsed"
   from "absent". The transcript list goes the same way. The per-line subtitles
   use the player's own `hide-en` / `hide-ar` switch, because one line exists at
   a time and the player rewrites it as it speaks. */
(function (w, d) {
  'use strict';
  var BNK = w.BNK = w.BNK || {};
  if (!BNK.render) { return; }     /* nothing to extend: fail quiet, not loud */

  function el(tag, cls, text) {
    var n = d.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  }

  function lockScripts(def) {
    (def.cards || []).forEach(function (c) {
      if (!c.lockScript) return;
      var card = d.getElementById(c.id);
      if (!card) return;
      var reading = card.querySelector('.reading');
      if (!reading) return;
      var paras = Array.prototype.slice.call(
        reading.querySelectorAll('p[data-pi]'));
      if (!paras.length) return;

      var anchor = paras[0].previousSibling;
      var parent = paras[0].parentNode;
      paras.forEach(function (p) { p.remove(); });

      var lock = el('div', 'bank-locked');
      lock.appendChild(el('p', null, c.lockScript.why
        || 'The words are in the recording. Listen first — the script opens '
         + 'once you have tried the task below.'));
      var ub = el('button', 'btn btn-sm bank-unlock', 'Show the script');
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
      card.classList.add('bank-words-shut');

      /* the scene's own words go with them, through the same door */
      var cine = { list: null, at: null, parent: null, subs: null };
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
      /* the scene mounts from a setTimeout inside buildCard, so it may not
         exist yet when the lock is laid; try now and twice after */
      shutWords();
      w.setTimeout(shutWords, 0);
      w.setTimeout(shutWords, 60);

      function unlock() {
        ub.disabled = false;
        ub.title = 'Show the script of this recording';
      }
      /* the engine already dispatches this on the card that was attempted,
         and already uses it to unlock "Show me" - the same door, the same key */
      var target = c.lockScript.untilCard
        ? d.getElementById(c.lockScript.untilCard) : null;
      if (target) target.addEventListener('csb1:attempt', unlock);
      else unlock();

      ub.onclick = function () {
        if (ub.disabled) return;
        lock.remove();
        for (var i = 0; i < paras.length; i++) parent.appendChild(paras[i]);
        card.classList.remove('bank-words-shut');
        if (cine.subs) cine.subs.classList.remove('hide-en', 'hide-ar');
        if (cine.list && cine.parent) {
          cine.parent.insertBefore(cine.list, cine.at);
          cine.list = null;
        }
      };
    });
  }

  var inner = BNK.render;
  BNK.render = function (pid) {
    var r = inner.apply(this, arguments);
    try {
      var def = (BNK.pages || {})[pid];
      if (def) lockScripts(def);
    } catch (e) { /* a lock that throws must not take the page with it */ }
    return r;
  };
}(window, document));
