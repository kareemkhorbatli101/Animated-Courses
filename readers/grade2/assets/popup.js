/* The pop-up reading: the story, one picture at a time, acted out.
 *
 * What this file does NOT do is animate anything.  The motion is in
 * popup.css, where speed is one custom property, pause is one property, and
 * replay is one class taken off and put back.  This file decides WHEN - it
 * picks the spread, speaks the line, lights the line it is speaking, and
 * moves on - and leaves HOW to the stylesheet.
 *
 * The pictures are not duplicated.  Every spread is already inline SVG on
 * the page, so the player clones the one it wants; there is no second copy
 * of the book to fall out of step with the first.
 *
 * Written in ES5, like the book's own app.js: these pages are opened on old
 * school machines from a folder with no server and no internet.
 */
(function () {
  'use strict';

  var root = document.getElementById('player');
  var open = document.getElementById('playbtn');
  if (!root || !open) { return; }

  var stage = root.querySelector('.stage');
  var enBox = root.querySelector('.lines .en');
  var arBox = root.querySelector('.lines .ar');
  var count = root.querySelector('.count');
  var bPlay = root.querySelector('[data-act="play"]');
  var bPrev = root.querySelector('[data-act="prev"]');
  var bNext = root.querySelector('[data-act="next"]');
  var bAgain = root.querySelector('[data-act="again"]');
  var bShut = root.querySelector('[data-act="close"]');
  var speed = root.querySelector('.speed input');
  var speedOut = root.querySelector('.speed output');

  var SPREADS = [].slice.call(document.querySelectorAll('article.spread'));
  if (!SPREADS.length) { return; }

  var canSay = 'speechSynthesis' in window;
  var i = 0;              /* which spread */
  var line = 0;           /* which line of it */
  var paused = false;
  var rate = 1;
  var timer = null;
  var waitFrom = 0;       /* when the running wait started */
  var waitLeft = 0;       /* how much of it is left, for pause */
  var opener = null;      /* what to give the focus back to */

  /* ---------------------------------------------------------------- time */
  function hold(ms, then) {
    stop();
    waitLeft = ms;
    waitFrom = Date.now();
    timer = window.setTimeout(function () { timer = null; then(); }, ms);
  }

  function stop() {
    if (timer) { window.clearTimeout(timer); timer = null; }
  }

  function hush() {
    if (canSay) {
      try { window.speechSynthesis.cancel(); } catch (e) { /* no voice */ }
    }
  }

  /* ---------------------------------------------------------- the spread */
  function texts(art, sel, attr) {
    var out = [];
    var ps = art.querySelectorAll(sel);
    for (var k = 0; k < ps.length; k++) {
      out.push({ shown: ps[k].textContent,
                 said: attr ? (ps[k].getAttribute(attr) || ps[k].textContent)
                            : ps[k].textContent });
    }
    return out;
  }

  function show(n) {
    i = Math.max(0, Math.min(SPREADS.length - 1, n));
    var art = SPREADS[i];

    /* the picture: a clone, so the page's own copy is never touched */
    var svg = art.querySelector('.pic svg');
    stage.innerHTML = '';
    if (svg) { stage.appendChild(svg.cloneNode(true)); }

    /* the beats this spread was authored with, plus the entrance */
    stage.className = 'stage enter ' + (art.getAttribute('data-beats') || '');
    if (paused) { stage.className += ' paused'; }

    var en = texts(art, '.en p', 'data-line-say');
    var ar = texts(art, '.ar-line p', null);
    enBox.innerHTML = '';
    for (var k = 0; k < en.length; k++) {
      var p = document.createElement('p');
      p.textContent = en[k].shown;
      enBox.appendChild(p);
    }
    arBox.innerHTML = '';
    for (var m = 0; m < ar.length; m++) {
      var q = document.createElement('p');
      q.textContent = ar[m].shown;
      arBox.appendChild(q);
    }

    count.textContent = (i + 1) + ' / ' + SPREADS.length;
    bPrev.disabled = (i === 0);
    bNext.disabled = (i === SPREADS.length - 1);

    line = 0;
    if (!paused) { sayLine(); }
  }

  /* --------------------------------------------------------- the reading */
  function lightLine(n) {
    var ps = enBox.querySelectorAll('p');
    for (var k = 0; k < ps.length; k++) {
      if (k === n) { ps[k].classList.add('on'); }
      else { ps[k].classList.remove('on'); }
    }
  }

  /* How long a line is held when there is no voice to time it by: enough to
   * read it at a second-year pace, never less than a breath. */
  function readingTime(words) {
    return Math.max(1500, 460 * words) / rate;
  }

  function sayLine() {
    var art = SPREADS[i];
    var en = texts(art, '.en p', 'data-line-say');
    if (line >= en.length) { return afterSpread(); }
    lightLine(line);

    var words = en[line].shown.split(/\s+/).length;
    var spoken = false;

    if (canSay) {
      try {
        window.speechSynthesis.cancel();
        var u = new window.SpeechSynthesisUtterance(en[line].said);
        u.lang = 'en-GB';
        u.rate = 0.85 * rate;
        u.onend = function () {
          if (paused) { return; }
          line++;
          hold(420 / rate, sayLine);
        };
        /* a voice that never starts must not strand the story */
        u.onerror = function () {
          if (paused) { return; }
          line++;
          hold(readingTime(words), sayLine);
        };
        window.speechSynthesis.speak(u);
        spoken = true;
      } catch (e) { spoken = false; }
    }

    if (!spoken) {
      hold(readingTime(words), function () { line++; sayLine(); });
    }
  }

  /* Is the picture still acting?  The words and the beat are two clocks: a
   * long line can finish before a long beat, and a short one can finish
   * after it.  Grandma laughs and goes quiet for six beats while her two
   * lines take four, so without this the stage was swapped out from under
   * an animation that was still running.  Infinite ones - breathing, the
   * clouds, the sun - are not waited for or the story would never move on.
   */
  function beatsBusy() {
    if (!stage.getAnimations) { return false; }   /* an older browser */
    var all = stage.getAnimations({ subtree: true });
    for (var k = 0; k < all.length; k++) {
      var a = all[k];
      var t = (a.effect && a.effect.getTiming) ? a.effect.getTiming() : null;
      if (!t || t.iterations === Infinity) { continue; }
      if (a.playState === 'running') { return true; }
    }
    return false;
  }

  function afterSpread() {
    if (i >= SPREADS.length - 1) {
      lightLine(-1);
      bPlay.textContent = '\u21BA  Read it again';
      bPlay.setAttribute('data-act', 'restart');
      return;
    }
    if (beatsBusy() && !paused) {
      hold(200, afterSpread);
      return;
    }
    hold(900 / rate, function () { show(i + 1); });
  }

  /* ----------------------------------------------------------- the knobs */
  function setPaused(on) {
    paused = !!on;
    stage.classList.toggle('paused', paused);
    bPlay.textContent = paused ? '\u25B6  Play' : '\u23F8  Pause';
    bPlay.setAttribute('aria-pressed', paused ? 'true' : 'false');
    if (paused) {
      hush();
      if (timer) {
        waitLeft = Math.max(0, waitLeft - (Date.now() - waitFrom));
        stop();
      }
    } else {
      /* a paused line is picked up from its start: half a spoken sentence
       * cannot be resumed, and a child who pressed pause wants to hear the
       * line again, not the end of it */
      sayLine();
    }
  }

  function again() {
    stop();
    hush();
    line = 0;
    var cls = stage.className.replace(/\s*paused\s*/, ' ');
    stage.className = 'stage';
    /* read a layout property so the browser starts the animations over
     * instead of folding the two class changes into one */
    void stage.offsetWidth;
    stage.className = cls;
    if (paused) { stage.classList.add('paused'); }
    else { sayLine(); }
  }

  function setRate(v) {
    rate = v;
    speedOut.textContent = v.toFixed(1) + '\u00D7';
    /* one beat of story time, in seconds, is what every duration in
     * popup.css is written as a multiple of */
    root.style.setProperty('--beat', (1 / v).toFixed(3) + 's');
  }

  /* ------------------------------------------------------------ open/shut */
  function start() {
    opener = document.activeElement;
    root.hidden = false;
    document.body.classList.add('playing');
    bPlay.textContent = '\u23F8  Pause';
    bPlay.setAttribute('data-act', 'play');
    paused = false;
    setRate(parseFloat(speed.value));
    show(0);
    root.focus();
  }

  function shut() {
    stop();
    hush();
    root.hidden = true;
    document.body.classList.remove('playing');
    stage.innerHTML = '';
    if (opener && opener.focus) { opener.focus(); }
  }

  /* ------------------------------------------------------------- wiring */
  open.addEventListener('click', start);
  bShut.addEventListener('click', shut);
  bPrev.addEventListener('click', function () { stop(); hush(); show(i - 1); });
  bNext.addEventListener('click', function () { stop(); hush(); show(i + 1); });
  bAgain.addEventListener('click', again);

  bPlay.addEventListener('click', function () {
    if (bPlay.getAttribute('data-act') === 'restart') {
      bPlay.setAttribute('data-act', 'play');
      bPlay.textContent = '\u23F8  Pause';
      paused = false;
      show(0);
      return;
    }
    setPaused(!paused);
  });

  speed.addEventListener('input', function () {
    setRate(parseFloat(speed.value));
  });

  root.addEventListener('keydown', function (e) {
    var k = e.key;
    if (k === 'Escape') { shut(); }
    else if (k === 'ArrowRight') { stop(); hush(); show(i + 1); }
    else if (k === 'ArrowLeft') { stop(); hush(); show(i - 1); }
    else if (k === ' ' || k === 'Spacebar') { e.preventDefault(); setPaused(!paused); }
    else { return; }
    e.stopPropagation();
  });

  /* a tab away, or a phone locked mid-story, should not leave a voice
   * talking to an empty room */
  document.addEventListener('visibilitychange', function () {
    if (document.hidden && !root.hidden && !paused) { setPaused(true); }
  });
}());
