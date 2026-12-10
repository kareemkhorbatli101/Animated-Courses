/* Deterministic lesson renderer.
   __init(timeline) builds the DOM once; __seek(t) renders the exact frame at
   t seconds. Nothing depends on wall-clock time, so frame N always looks the
   same no matter which worker renders it.                                   */
(function () {
'use strict';

var TL = null, SEG = [], cur = -1, prevIdx = -1, SETMODE = false;
var VEIL = 0.94;   /* how far the room fades behind a card section */
var TR = 0.42;
var ACCENT_RGB = '245,185,66';                     // panel crossfade
var $ = function (s) { return document.querySelector(s); };
var E = {};

/* ------------------------------------------------------------------ utils */
function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
function eo3(p) { p = clamp(p, 0, 1); return 1 - Math.pow(1 - p, 3); }
function eo4(p) { p = clamp(p, 0, 1); return 1 - Math.pow(1 - p, 4); }
function eio(p) { p = clamp(p, 0, 1); return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; }
function back(p) {                                  // soft overshoot
  p = clamp(p, 0, 1);
  var c = 1.9;
  return 1 + (c + 1) * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2);
}
function stag(lt, delay, dur) { return clamp((lt - delay) / (dur || .55), 0, 1); }
function nz(t, s) { var x = Math.sin(t * 12.9898 + s * 78.233) * 43758.5453; return x - Math.floor(x); }
function esc(s) {
  return String(s).replace(/[&<>"]/g, function (c) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
  });
}
function norm(w) {
  return String(w).replace(/^[^\w$£€%]+|[^\w$£€%]+$/g, '').toLowerCase();
}
/* apply opacity + transform in one write */
function put(el, o, tx, ty, sc, rot) {
  el.style.opacity = o.toFixed(3);
  var tr = '';
  if (tx || ty) tr += 'translate(' + (tx || 0).toFixed(2) + 'px,' + (ty || 0).toFixed(2) + 'px)';
  if (sc !== undefined && sc !== 1) tr += ' scale(' + sc.toFixed(4) + ')';
  if (rot) tr += ' rotate(' + rot.toFixed(2) + 'deg)';
  el.style.transform = tr;
}

var SKY = window.SKYLINES;

function handset(side, look) {
  var L = CHAR.LOOKS[look] || CHAR.LOOKS.lina;
  var m = side === 'right' ? ' transform="translate(400,0) scale(-1,1)"' : '';
  return '<g' + m + '><g transform="translate(92,208) rotate(-9) scale(.84)">' +
    /* body + ear/mouth pieces */
    '<rect x="-23" y="-26" width="46" height="146" rx="21" fill="#1b2735"/>' +
    '<ellipse cx="0" cy="-14" rx="30" ry="26" fill="#27394c"/>' +
    '<ellipse cx="0" cy="106" rx="30" ry="26" fill="#27394c"/>' +
    '<ellipse cx="0" cy="-14" rx="16" ry="13" fill="#0e1822"/>' +
    '<ellipse cx="0" cy="106" rx="16" ry="13" fill="#0e1822"/>' +
    /* the hand holding it */
    '<path fill="' + L.skin + '" d="M-27 22c0-13 11-21 27-21s27 8 27 21v36c0 13-11 21-27 21' +
      's-27-8-27-21z"/>' +
    '<g stroke="' + L.skinShade + '" stroke-width="3" stroke-linecap="round" fill="none">' +
    '<path d="M-17 33h34M-17 46h34M-17 59h34"/></g>' +
    '</g></g>';
}

/* ------------------------------------------------------------ cue layout */
function layoutCues(cues, W, H, mode) {
  var g = 30, out = [], i;

  if (mode === 'stack') {                       // one column of wide rows
    var hh = Math.min(126, (H - g * (cues.length - 1)) / cues.length);
    var yy = (H - (hh * cues.length + g * (cues.length - 1))) / 2;
    for (i = 0; i < cues.length; i++) out.push({ x: 0, y: yy + i * (hh + g), w: W, h: hh });
    return out;
  }

  /* pack into rows: a wide card takes a row to itself, plain cards pair up */
  var rows = [], cur = [];
  for (i = 0; i < cues.length; i++) {
    if (isWide(cues[i])) {
      if (cur.length) { rows.push(cur); cur = []; }
      rows.push([cues[i]]);
    } else {
      cur.push(cues[i]);
      if (cur.length === 2) { rows.push(cur); cur = []; }
    }
  }
  if (cur.length) rows.push(cur);

  /* rows ask for the height their content needs, then shrink together if the
     stage cannot give them all of it */
  var n = rows.length, prefs = [], r;
  for (r = 0; r < n; r++) {
    var only = rows[r].length === 1 ? rows[r][0] : null;
    prefs.push(only && only.kind === 'doc' ? 304
             : only && only.kind === 'compare' ? 248
             : only ? 264 : 240);
  }
  /* a document card has a floor: its header, rows and total cannot be squeezed.
     Plain cards give up their space first, and only if that is not enough does
     everything shrink together. */
  var floors = [];
  for (r = 0; r < n; r++) {
    var o = rows[r].length === 1 ? rows[r][0] : null;
    floors.push(o && o.kind === 'doc' ? Math.min(prefs[r], 96 + 52 * ((o.rows || []).length + (o.total ? 1 : 0)))
              : 150);
  }
  var budget = H - g * (n - 1);
  var want = prefs.reduce(function (a, b) { return a + b; }, 0);
  if (want > budget) {
    var slack = want - budget;
    var giveable = 0;
    for (r = 0; r < n; r++) giveable += prefs[r] - floors[r];
    if (giveable >= slack && giveable > 0) {
      for (r = 0; r < n; r++) prefs[r] -= (prefs[r] - floors[r]) * (slack / giveable);
    } else {
      var k = budget / want;
      for (r = 0; r < n; r++) prefs[r] = prefs[r] * k;
    }
  }
  var used = prefs.reduce(function (a, b) { return a + b; }, 0) + g * (n - 1);
  var y0 = (H - used) / 2, idx = 0, acc = y0;
  for (r = 0; r < n; r++) {
    var row = rows[r], y = acc, h = prefs[r];
    acc += h + g;
    if (row.length === 1) {
      var w = isWide(row[0]) ? Math.min(1060, W) : Math.min(620, W * 0.52);
      out[idx++] = { x: (W - w) / 2, y: y, w: w, h: h };
    } else {
      var w2 = Math.min(540, (W - g) / 2), x0 = (W - (w2 * 2 + g)) / 2;
      out[idx++] = { x: x0, y: y, w: w2, h: h };
      out[idx++] = { x: x0 + w2 + g, y: y, w: w2, h: h };
    }
  }
  return out;
}

function isWide(c) {
  return c.kind === 'compare' || c.kind === 'doc' || c.wide === true;
}

/* resolve each cue's absolute fire time from the word timings */
function prepCues(s) {
  if (s._cues) return s._cues;
  var cues = (s.data.cues || []), words = s.words || [], base = s.audioAt || s.t0;
  var used = {};
  s._cues = cues.map(function (c) {
    var key = norm(c.at), at = null;
    for (var i = 0; i < words.length; i++) {
      if (used[i]) continue;
      var w = norm(words[i].w);
      if (w === key || (key.length > 3 && w.indexOf(key) === 0)) { at = base + words[i].s; used[i] = 1; break; }
    }
    if (at === null) at = base + (words.length ? words[0].s : 0);
    return { c: c, at: at };
  });
  return s._cues;
}

function cueHTML(c, mode) {
  var tone = c.tone ? ' ' + c.tone : '';
  var tag = c.term ? '<span class="tag">KEY TERM</span>' : '';

  if (c.kind === 'compare') {
    return '<div class="cue cmp' + tone + '">' + tag +
      '<div class="half ' + (c.a.tone || 'bad') + '">' +
        '<span class="lb">' + esc(c.a.label) + '</span>' +
        '<span class="vl">' + esc(c.a.value) + '</span></div>' +
      '<div class="vs">vs</div>' +
      '<div class="half ' + (c.b.tone || 'good') + '">' +
        '<span class="lb">' + esc(c.b.label) + '</span>' +
        '<span class="vl">' + esc(c.b.value) + '</span></div>' +
      (c.note ? '<span class="note">' + esc(c.note) + '</span>' : '') +
      '</div>';
  }

  if (c.kind === 'doc') {
    var rows = (c.rows || []).map(function (r) {
      return '<div class="drow"><span>' + esc(r[0]) + '</span><span>' + esc(r[1]) + '</span></div>';
    }).join('');
    return '<div class="cue docm' + tone + '">' + tag +
      '<div class="dhead"><span class="dtype">' + esc(c.docType || 'document') + '</span>' +
      '<span class="dno">' + esc(c.title || '') + '</span></div>' + rows +
      (c.total ? '<div class="dtot"><span>' + esc(c.totalLabel || 'Total') + '</span>' +
                 '<span class="amt">' + esc(c.total) + '</span></div>' : '') +
      '</div>';
  }

  var cls = 'cue' + tone + (c.big ? ' big' : '') + (mode === 'stack' ? ' row' : '');
  var art = c.prop
    ? '<span class="pr">' + window.prop(c.prop) + '</span>'
    : '<span class="ci">' + window.icon(c.icon) + '</span>';
  return '<div class="' + cls + '">' + tag + art +
    '<span class="cl">' + esc(c.label) + '</span></div>';
}

function renderCueStage(host, s, t, W, H, mode) {
  var list = prepCues(s);
  if (host._sig !== s.t0) {
    host.innerHTML = list.map(function (x) { return cueHTML(x.c, mode); }).join('');
    host._sig = s.t0;
    host._pos = layoutCues(list.map(function (x) { return x.c; }), W, H, mode);
    host._els = [].slice.call(host.children);
  }
  var endFade = s.t0 + s.dur;
  list.forEach(function (x, i) {
    var el = host._els[i], p = host._pos[i];
    el.style.left = p.x + 'px'; el.style.top = p.y + 'px';
    el.style.width = p.w + 'px'; el.style.height = p.h + 'px';
    var a = t - x.at;
    if (a < 0) { el.style.opacity = '0'; el.style.transform = 'translateY(46px) scale(.76)'; return; }
    var inP = back(a / .5), o = eo3(a / .35);
    var out = clamp((endFade - t) / .32, 0, 1);
    var fl = a < .55 ? (1 - a / .55) : 0;              // flash on fire
    var fy = Math.sin(t * 1.5 + i * 1.7) * 3.5;        // gentle idle float
    el.style.opacity = (o * out).toFixed(3);
    el.style.transform = 'translateY(' + ((1 - inP) * 46 + fy).toFixed(2) + 'px) scale(' +
      (0.76 + 0.24 * inP).toFixed(4) + ')';
    el.style.boxShadow = fl > 0
      ? '0 24px 60px rgba(0,0,0,.42), 0 0 ' + (54 * fl).toFixed(0) + 'px rgba(' + ACCENT_RGB + ',' + (.5 * fl).toFixed(2) + ')'
      : '0 24px 60px rgba(0,0,0,.42)';
  });
}

/* ------------------------------------------------------------- karaoke */
function buildWords(host, words) {
  host.innerHTML = words.map(function (w) {
    return '<w>' + esc(w.w) + '</w>';
  }).join(' ');
  host._w = [].slice.call(host.querySelectorAll('w'));
}
function paintWords(host, words, base, t, idle) {
  if (!host._w) return;
  var rt = t - base;
  for (var i = 0; i < host._w.length; i++) {
    var w = words[i], el = host._w[i], c = '';
    if (idle) c = 'on';
    else if (rt >= w.s && rt < w.e) c = 'on cur';
    else if (rt >= w.e) c = 'on';
    if (el.className !== c) el.className = c;
  }
}
function speaking(words, base, t) {
  var rt = t - base;
  for (var i = 0; i < words.length; i++) {
    if (rt >= words[i].s && rt < words[i].e) return 1;
    if (words[i].s > rt) break;
  }
  return 0;
}


/* the chapter rail: one segment per chapter, derived from the timeline so it
   is correct on any frame a worker happens to start at */
function buildRail(tl) {
  var chapters = tl.segments.filter(function (x) { return x.type === 'chapter'; });
  if (!chapters.length) return null;
  E.rail.innerHTML = chapters.map(function (c) {
    return '<div class="seg"><span class="nm">' + esc(c.data.en) + '</span></div>';
  }).join('');
  return { els: [].slice.call(E.rail.children), list: chapters };
}

function paintRail(s) {
  if (!E.railData) return;
  var i = s.data.para !== undefined ? s.data.para
        : (s.type === 'chapter' ? s.data.index : -1);
  E.rail.style.display = (i >= 0) ? 'flex' : 'none';
  if (i < 0) return;
  E.railData.els.forEach(function (el, n) {
    var cls = 'seg' + (n === i ? ' act' : (n < i ? ' done' : ''));
    if (el.className !== cls) el.className = cls;
  });
}

/* ================================================================= init */
/* in set mode a dialogue has no per-segment scene, so fall back to the room
   the first speaker stands in */
function firstBackdrop() {
  var sp = TL.meta.speakers, k = sp && Object.keys(sp)[0];
  return k ? sp[k].backdrop : null;
}

function init(tl) {
  TL = tl; SEG = tl.segments;
  var ACC = { teal: ['var(--teal)', '#04231f'], cyber: ['var(--cyber)', '#06203a'],
              amber: ['var(--amber)', '#2a1c05'] };
  var acc = ACC[tl.accent] || ACC.amber;
  document.documentElement.style.setProperty('--accent', acc[0]);
  document.documentElement.style.setProperty('--accentInk', acc[1]);
  ACCENT_RGB = { teal: '47,185,168', cyber: '94,169,240',
                 amber: '245,185,66' }[tl.accent] || '245,185,66';

  E = {
    stage: $('#stage'), bgGlow: $('#bgGlow'), bgGrid: $('#bgGrid'), sky: $('#skyline'),
    prog: $('#prog'), unit: $('#unitTxt'), topTitle: $('#topTitle'), level: $('#levelChip'),
    subs: $('#subs'), subEn: $('#subEn'), subAr: $('#subAr'), subSpk: $('#subSpk'),
    subPhrase: $('#subPhrase'),
    pTitle: $('#pTitle'), pHeader: $('#pHeader'), pPreview: $('#pPreview'),
    pTeaser: $('#pTeaser'), pVocab: $('#pVocab'), pChapter: $('#pChapter'),
    pLine: $('#pLine'), pTurn: $('#pTurn'), pTakeaway: $('#pTakeaway'),
    pQuestion: $('#pQuestion'), pDiscussion: $('#pDiscussion'), pOutro: $('#pOutro'),
    pQuiz: $('#pQuiz'),
    cueStage: $('#cueStage'), cueStage2: $('#cueStage2'), rail: $('#rail'),
    rdChar: $('#rdChar'), rdCap: $('#rdCap'), callLink: $('#callLink'),
    sideL: $('#sideL'), sideR: $('#sideR')
  };
  E.unit.textContent = tl.meta.unit;
  E.topTitle.textContent = tl.meta.number + ' — ' + tl.meta.title;
  E.level.textContent = tl.meta.level;

  /* creator badge. Purely additive: with no badge in the content the topbar
     keeps its original flex layout and nothing is drawn. */
  if (tl.meta.badge) {
    var bd = tl.meta.badge;
    $('#bgAv').src = bd.avatar || 'badge/avatar.png';
    $('#bgK').textContent = bd.label || 'Created By:';
    $('#bgNm').textContent = bd.name || '';
    $('#bgPh').textContent = bd.phone || '';
    $('#topbar').classList.add('hasBadge');
    $('#stage').classList.add('hasBadge');
  }
  SETMODE = tl.meta.visual === 'set';
  if (SETMODE) $('#stage').classList.add('setmode');
  E.setbg = $('#setbg');
  E.setveil = $('#setveil');
  E.sky.innerHTML = SKY.damascus;
  E.sky.style.color = '#8fb6dd';

  /* reading narrator */
  /* A quiz lesson has a narrator and no speakers, so it takes the
     reading path here; without this it falls through to the dialogue
     branch and dies on a null speakers object. */
  if (tl.kind === 'reading' || tl.kind === 'quiz') {
    E.rdChar.innerHTML = '<svg viewBox="52 66 296 372" preserveAspectRatio="xMidYMid slice">' +
      CHAR.build(tl.meta.narratorLook) + '</svg>';
    E.rdC = CHAR.cache(E.rdChar);
  } else {
    var sp = tl.meta.speakers;
    var keys = Object.keys(sp);
    var L = sp[keys[0]], R = sp[keys[1]];
    E.sides = {};
    [[E.sideL, L, keys[0], 'left'], [E.sideR, R, keys[1], 'right']].forEach(function (a) {
      var host = a[0], s = a[1], key = a[2], side = a[3];
      var bk = String(s.backdrop || s.place).toLowerCase();
      host.querySelector('.sky').innerHTML = SETMODE
        ? (window.SETS[bk] || window.SETS.counter)
        : (SKY[bk] || SKY.shanghai);
      host.querySelector('.sky').style.color = s.color;
      var phone = (tl.meta.mode || 'phone') === 'phone';
      host.querySelector('.fig').innerHTML = '<svg viewBox="0 30 400 430">' +
        CHAR.build(s.look) + (phone ? handset(side, s.look) : '') + '</svg>';
      host.querySelector('.plate .nm').textContent = s.name;
      host.querySelector('.plate .rl').textContent = s.role;
      host.querySelector('.loc').textContent = s.place;
      E.sides[key] = {
        host: host, s: s, ch: CHAR.cache(host.querySelector('.fig')),
        ring: host.querySelector('.ring'), frame: host.querySelector('.frame')
      };
    });
    E.callLink.innerHTML =
      '<svg viewBox="0 0 600 120"><path id="clArc" d="M20 90q280-120 560 0" fill="none" ' +
      'stroke="rgba(255,255,255,.18)" stroke-width="3" stroke-dasharray="10 12"/>' +
      '<g id="clDots"></g></svg>';
    var dots = '';
    for (var i = 0; i < 5; i++) dots += '<circle r="7" fill="#fff" opacity=".9"/>';
    $('#clDots').innerHTML = dots;
    E.clDots = [].slice.call($('#clDots').children);
    E.clArc = $('#clArc');
    if (tl.meta.mode === 'inPerson' || tl.meta.mode === 'meeting') {
      E.callLink.style.display = 'none';
    }
    /* meeting mode: the colleagues who are in the room but not speaking */
    var ex = tl.meta.extras || [];
    var speaks = ex.some(function (x) { return x.sp; });
    if (ex.length && (tl.meta.mode === 'meeting' || speaks)) {
      E.extras = $('#extras');
      E.extras.style.display = 'flex';
      if (speaks) E.extras.classList.add('speaking');
      E.extras.innerHTML = '<span class="cap">' +
        esc(tl.meta.extrasCap || 'also in the room') + '</span>' +
        ex.map(function (x) {
          return '<div class="ex"' + (x.sp ? ' data-sp="' + esc(x.sp) + '"' : '') +
            '><div class="av"><svg viewBox="112 104 176 176">' +
            CHAR.build(x.look) + '</svg></div><span class="nm">' + esc(x.name) +
            '</span></div>';
        }).join('');
      E.exEls = [].slice.call(E.extras.querySelectorAll('.ex[data-sp]'));
    }
  }
  E.railData = buildRail(tl);
  window.__ready = true;
}

/* Countdown ring. Pure function of the segment's elapsed time, so every
   capture worker draws the identical frame. Never animate it with CSS. */
function quizRing(frac, remain) {
  var C = 2 * Math.PI * 56;
  var bar = document.querySelector('#qzRing .bar');
  bar.setAttribute('stroke-dasharray', C.toFixed(2));
  bar.setAttribute('stroke-dashoffset', (C * Math.min(1, Math.max(0, frac))).toFixed(2));
  $('#qzNum').textContent = remain === undefined ? '' : Math.max(1, Math.ceil(remain));
}

/* ------------------------------------------------------------ panel map */
function panelOf(type) {
  return ({
    title: E.pTitle, header: E.pHeader, preview: E.pPreview, teaser: E.pTeaser,
    vocab: E.pVocab, chapter: E.pChapter, line: E.pLine, turn: E.pTurn,
    takeaway: E.pTakeaway, question: E.pQuestion, discussion: E.pDiscussion,
    teach: E.pQuiz, ask: E.pQuiz, think: E.pQuiz, reveal: E.pQuiz,
    outro: E.pOutro
  })[type];
}

/* ------------------------------------------------------- segment entry */
function enter(i) {
  var s = SEG[i], d = s.data;
  switch (s.type) {
    case 'title':
      $('#tNum').textContent = d.number;
      $('#tTitle').textContent = d.title;
      $('#tTitleAr').textContent = d.titleAr || '';
      $('#tMeta').textContent = d.course;
      $('#tSetting').textContent = d.setting || '';
      if (d.speakers) {
        $('#tCast').innerHTML = Object.keys(d.speakers).map(function (k) {
          var sp = d.speakers[k];
          return '<div class="who"><div class="av" style="background:' + sp.color + '33">' +
            '<svg viewBox="112 104 176 176">' + CHAR.build(sp.look) + '</svg></div>' +
            '<div><div class="nm">' + esc(sp.name) + '</div>' +
            '<div class="rl">' + esc(sp.role) + '</div></div></div>';
        }).join('');
      } else $('#tCast').innerHTML = '';
      break;
    case 'header':
      $('#hStep').textContent = 'Part ' + d.step;
      $('#hEn').textContent = d.en; $('#hAr').textContent = d.ar;
      break;
    case 'preview':
      if (E.pPreview._sig !== 'built') {
        var all = [];
        for (var k = 0; k < SEG.length; k++)
          if (SEG[k].type === 'preview') all.push(SEG[k].data);
        $('#pvWrap').innerHTML = all.map(function (x, n) {
          return '<div class="pvRow"><div class="bul">' + window.icon(x.icon) + '</div>' +
            '<div class="tx"><div class="en">' + esc(x.en) + '</div>' +
            '<div class="ar">' + esc(x.ar) + '</div></div></div>';
        }).join('');
        E.pvRows = [].slice.call(document.querySelectorAll('.pvRow'));
        E.pPreview._sig = 'built';
      }
      break;
    case 'teaser':
      $('#tzEn').textContent = d.en; $('#tzAr').textContent = d.ar; break;
    case 'vocab':
      $('#vcIco').innerHTML = window.icon(d.icon);
      $('#vcTerm').textContent = d.term;
      $('#vcIpa').textContent = d.ipa || '';
      $('#vcCount').textContent = (d.index + 1) + ' / ' + d.total;
      $('#vcDef').textContent = d.def;
      $('#vcAr').textContent = d.ar;
      $('#vcArDef').textContent = d.arDef || '';
      break;
    case 'chapter':
      $('#cpIdx').textContent = String(d.index + 1).padStart(2, '0');
      $('#cpEn').textContent = d.en; $('#cpAr').textContent = d.ar;
      break;
    case 'line':
      buildWords(E.subEn, s.words || []);
      E.subAr.textContent = d.ar;
      E.subSpk.style.display = 'none';
      E.subPhrase.style.display = 'none';
      break;
    case 'turn':
      buildWords(E.subEn, s.words || []);
      if (s.words2 && s.words2.length) {
        buildWords(E.subAr, s.words2);
      } else {                       // subtitle only - no Arabic recording
        E.subAr.textContent = d.ar;
        E.subAr._w = null;
      }
      E.subSpk.style.display = 'flex';
      var pill = E.subSpk.querySelector('.pill');
      pill.textContent = d.speaker.name;
      pill.style.background = d.speaker.color;
      pill.style.color = '#06161d';
      E.subSpk.querySelector('.loc').textContent = d.speaker.role + ' · ' + d.speaker.place;
      if (d.phrase) {
        E.subPhrase.style.display = 'block';
        E.subPhrase.textContent = '◆ useful phrase:  ' + d.phrase;
      } else E.subPhrase.style.display = 'none';
      break;
    case 'takeaway':
      $('#tkIco').innerHTML = window.icon(d.icon);
      $('#tkEn').textContent = d.en; $('#tkAr').textContent = d.ar; break;
    case 'question':
      if (E.pQuestion._sig !== 'built') {
        $('#qList').innerHTML = d.all.map(function (q, n) {
          return '<div class="qRow"><div class="n">' + (n + 1) + '</div><div class="qt">' +
            '<div class="en">' + esc(q.en) + '</div>' +
            '<div class="ar">' + esc(q.ar) + '</div></div></div>';
        }).join('');
        E.qRows = [].slice.call(document.querySelectorAll('.qRow'));
        E.pQuestion._sig = 'built';
      }
      break;
    case 'teach': case 'ask': case 'think': case 'reveal': {
      var tc = d.teach;
      $('#qzTeach').style.display = tc ? 'flex' : 'none';
      if (tc) {
        $('#qzTIco').innerHTML = tc.prop ? window.prop(tc.prop) : window.icon(tc.icon);
        $('#qzTEn').textContent = tc.en || '';
        $('#qzTAr').textContent = tc.ar || '';
        $('#qzTNote').textContent = tc.note || '';
        $('#qzTNoteAr').textContent = tc.noteAr || '';
      }
      var asking = s.type !== 'teach';
      $('#qzAsk').style.display = asking ? 'flex' : 'none';
      if (asking) {
        $('#qzQ').textContent = d.q; $('#qzQAr').textContent = d.qAr || '';
        var og = $('#qzOpts');
        og.className = d.options.length <= 2 ? '' : '';
        og.innerHTML = d.options.map(function (o, n) {
          return '<div class="qzOpt" data-n="' + n + '"><div class="lt">' +
            'ABCD'.charAt(n) + '</div><div class="tx">' + esc(o) + '</div></div>';
        }).join('');
        E.qzOpts = [].slice.call(og.querySelectorAll('.qzOpt'));
        $('#qzWIco').innerHTML = window.icon(d.icon || 'check');
        $('#qzWEn').textContent = d.why || '';
        $('#qzWAr').textContent = d.whyAr || '';
      }
      break;
    }
    case 'discussion':
      $('#dsLabel').textContent = d.headline;
      $('#dsLabelAr').textContent = d.headlineAr;
      $('#dsEn').textContent = d.en; $('#dsAr').textContent = d.ar; break;
    case 'outro':
      $('#ouNum').textContent = d.number;
      $('#ouTitle').textContent = d.title;
      $('#ouCourse').textContent = d.course; break;
  }
}

/* ------------------------------------------------------- per-type paint */
function paint(s, lt, t, alpha) {
  var d = s.data, p = panelOf(s.type);
  switch (s.type) {
    case 'title': {
      put($('#tNum'), eo3(stag(lt, 0, .5)), 0, (1 - eo3(stag(lt, 0, .5))) * 26);
      $('#tRule').style.width = (eo3(stag(lt, .18, .55)) * 120).toFixed(0) + 'px';
      put($('#tTitle'), eo3(stag(lt, .3, .7)), 0, (1 - eo4(stag(lt, .3, .7))) * 44);
      put($('#tTitleAr'), eo3(stag(lt, .55, .7)), 0, (1 - eo4(stag(lt, .55, .7))) * 34);
      put($('#tSetting'), eo3(stag(lt, .75, .6)), 0, (1 - eo3(stag(lt, .75, .6))) * 20);
      put($('#tCast'), eo3(stag(lt, .9, .7)), 0, (1 - eo4(stag(lt, .9, .7))) * 30);
      put($('#tMeta'), eo3(stag(lt, 1.15, .7)), 0, (1 - eo3(stag(lt, 1.15, .7))) * 18);
      break;
    }
    case 'header': {
      put($('#hStep'), eo3(stag(lt, 0, .45)), 0, (1 - eo3(stag(lt, 0, .45))) * 20);
      put($('#hEn'), eo3(stag(lt, .12, .55)), 0, (1 - eo4(stag(lt, .12, .55))) * 38);
      put($('#hAr'), eo3(stag(lt, .3, .55)), 0, (1 - eo4(stag(lt, .3, .55))) * 28);
      $('#hRule').style.width = (eo3(stag(lt, .45, .7)) * 190).toFixed(0) + 'px';
      break;
    }
    case 'preview': {
      E.pvRows.forEach(function (row, n) {
        var act = n === d.index, seen = n < d.index;
        var pr = act ? eo4(stag(lt, 0, .5)) : 1;
        row.style.opacity = (act ? pr : seen ? .46 : .1).toFixed(3);
        row.style.transform = 'translateY(' + ((act ? (1 - pr) * 34 : 0)).toFixed(1) + 'px)';
        row.style.borderColor = act ? 'rgba(' + ACCENT_RGB + ',.42)' : 'rgba(255,255,255,.12)';
        row.style.background = act ? 'rgba(' + ACCENT_RGB + ',.1)' : 'rgba(255,255,255,.055)';
      });
      break;
    }
    case 'teaser': {
      var q = eo3(stag(lt, 0, .6));
      put($('#tzMark'), q * .35, 0, (1 - q) * 20, .8 + .2 * q);
      put($('#tzEn'), eo3(stag(lt, .15, .8)), 0, (1 - eo4(stag(lt, .15, .8))) * 34);
      put($('#tzAr'), eo3(stag(lt, .45, .8)), 0, (1 - eo4(stag(lt, .45, .8))) * 26);
      break;
    }
    case 'vocab': {
      var e = eo4(stag(lt, 0, .5));
      put($('#vcCard'), eo3(stag(lt, 0, .35)), (1 - e) * 54, 0, .97 + .03 * e);
      put($('#vcDef'), eo3(stag(lt, .3, .5)), 0, (1 - eo3(stag(lt, .3, .5))) * 16);
      put($('#vcArRow'), eo3(stag(lt, .5, .55)), 0, (1 - eo3(stag(lt, .5, .55))) * 16);
      break;
    }
    case 'chapter': {
      put($('#cpIdx'), eo3(stag(lt, 0, .5)) * 1, 0, (1 - eo4(stag(lt, 0, .6))) * 30, .92 + .08 * eo3(stag(lt, 0, .6)));
      put($('#cpEn'), eo3(stag(lt, .15, .55)), 0, (1 - eo4(stag(lt, .15, .55))) * 30);
      put($('#cpAr'), eo3(stag(lt, .32, .55)), 0, (1 - eo4(stag(lt, .32, .55))) * 22);
      $('#cpBar').style.width = (eo3(stag(lt, .45, .8)) * 260).toFixed(0) + 'px';
      break;
    }
    case 'line': {
      var base = s.audioAt, sp = speaking(s.words || [], base, t);
      CHAR.pose(E.rdC, { t: t, speak: sp, lean: 0 });
      renderCueStage(E.cueStage, s, t, 1310, 530, 'grid');
      E.rdCap.textContent = d.chapter || '';
      paintWords(E.subEn, s.words || [], base, t, false);
      var ap = eo3(stag(lt, .25, .6));
      put(E.subAr, ap, 0, (1 - ap) * 10);
      break;
    }
    case 'turn': {
      var b1 = s.audioAt, b2 = s.audio2At;
      var sp1 = speaking(s.words || [], b1, t);
      var sp2 = b2 === undefined ? 0 : speaking(s.words2 || [], b2, t);
      var talking = sp1 || sp2;
      if (E.exEls) E.exEls.forEach(function (el) {
        el.classList.toggle('act', el.getAttribute('data-sp') === d.sp);
      });
      Object.keys(E.sides).forEach(function (k) {
        var S = E.sides[k], act = k === d.sp;
        CHAR.pose(S.ch, { t: t, speak: act ? talking : 0, lean: act ? (k === 'lina' ? 8 : -8) : 0 });
        var on = act ? 1 : 0;
        var e = eo3(stag(lt, 0, .45));
        var tgt = act ? 1 : .5;
        /* Off a flat gradient, fading the whole side reads as "dimmed". Over a
           room it reads as transparent - the shelves come through the frame
           and the name plate. So in set mode the side stays opaque and is
           darkened instead. */
        S.host.style.opacity = (act || SETMODE ? 1 : .68).toFixed(2);
        S.host.style.filter = SETMODE && !act ? 'saturate(.5) brightness(.6)' : 'none';
        S.frame.style.filter = act || SETMODE ? 'none' : 'saturate(.72) brightness(.88)';
        S.frame.style.transform = 'scale(' + (act ? 1 : .962) + ')';
        S.ring.style.borderColor = act ? S.s.color : 'transparent';
        S.ring.style.boxShadow = act
          ? '0 0 46px ' + S.s.color + '66, inset 0 0 40px ' + S.s.color + '22' : 'none';
      });
      /* signal dots travel from the speaker outward */
      var dir = d.speaker.side === 'left' ? 1 : -1;
      E.clDots.forEach(function (c, i) {
        var ph = ((t * .42) + i / E.clDots.length) % 1;
        var u = dir > 0 ? ph : 1 - ph;
        var x = 20 + u * 560;
        var y = 90 - Math.sin(u * Math.PI) * 58;
        c.setAttribute('cx', x.toFixed(1)); c.setAttribute('cy', y.toFixed(1));
        c.setAttribute('opacity', (Math.sin(ph * Math.PI) * .85).toFixed(2));
        c.setAttribute('fill', d.speaker.color);
      });
      renderCueStage(E.cueStage2, s, t, 600, 436, 'stack');
      if (b2 === undefined) {          // subtitle-only Arabic
        paintWords(E.subEn, s.words || [], b1, t, false);
        E.subEn.style.opacity = '1';
        put(E.subAr, eo3(stag(lt, .22, .55)), 0, 0);
      } else {
        var arMode = t >= b2 - .15;
        paintWords(E.subEn, s.words || [], b1, t, arMode);
        E.subEn.style.opacity = arMode ? '.5' : '1';
        paintWords(E.subAr, s.words2 || [], b2, t, false);
        put(E.subAr, eo3(stag(lt, .25, .6)), 0, 0);
      }
      break;
    }
    case 'takeaway': {
      var e2 = eo4(stag(lt, 0, .6));
      put($('#tkCard'), eo3(stag(lt, 0, .4)), 0, (1 - e2) * 40, .96 + .04 * e2);
      put($('#tkIco'), eo3(stag(lt, .2, .5)), 0, 0, .7 + .3 * back(stag(lt, .2, .6)));
      put($('#tkEn'), eo3(stag(lt, .35, .6)), 0, (1 - eo3(stag(lt, .35, .6))) * 18);
      put($('#tkAr'), eo3(stag(lt, .6, .6)), 0, (1 - eo3(stag(lt, .6, .6))) * 16);
      break;
    }
    case 'question': {
      E.qRows.forEach(function (row, n) {
        var act = n === d.index;
        row.className = 'qRow' + (act ? ' act' : '');
        var intro = eo4(stag(lt - n * .04, 0, .5));
        row.style.opacity = (act ? 1 : (n < d.index ? .5 : .26)).toFixed(2);
        row.style.transform = act
          ? 'translateX(' + ((1 - eo4(stag(lt, 0, .45))) * 22).toFixed(1) + 'px)' : 'none';
      });
      break;
    }
    case 'teach': {
      var et = eo4(stag(lt, 0, .55));
      put($('#qzTeach'), eo3(stag(lt, 0, .45)), 0, (1 - et) * 34, .97 + .03 * et);
      put($('#qzTIco'), eo3(stag(lt, .18, .5)), 0, 0,
          .72 + .28 * back(stag(lt, .18, .6)));
      put($('#qzTEn'), eo3(stag(lt, .22, .55)), 0, (1 - eo3(stag(lt, .22, .55))) * 16);
      put($('#qzTAr'), eo3(stag(lt, .42, .6)), 0, (1 - eo3(stag(lt, .42, .6))) * 14);
      put($('#qzTNote'), eo3(stag(lt, .58, .6)), 0, (1 - eo3(stag(lt, .58, .6))) * 12);
      put($('#qzTNoteAr'), eo3(stag(lt, .7, .6)), 0, 0);
      break;
    }
    case 'ask': {
      $('#qzTeach').style.opacity = '.42';
      put($('#qzQ'), eo3(stag(lt, 0, .45)), 0, (1 - eo4(stag(lt, 0, .45))) * 22);
      put($('#qzQAr'), eo3(stag(lt, .18, .5)), 0, (1 - eo3(stag(lt, .18, .5))) * 16);
      $('#qzRing').style.opacity = '1';
      quizRing(0, d.pause);
      E.qzOpts.forEach(function (el, n) {
        var a = eo3(stag(lt - n * .06, .3, .5));
        el.className = 'qzOpt';
        put(el, a, (1 - a) * 26, 0);
      });
      $('#qzWhy').style.opacity = '0';
      break;
    }
    case 'think': {
      $('#qzTeach').style.opacity = '.42';
      put($('#qzQ'), 1, 0, 0); put($('#qzQAr'), 1, 0, 0);
      $('#qzRing').style.opacity = '1';
      quizRing(s.dur > 0 ? Math.min(1, lt / s.dur) : 1, s.dur - lt);
      E.qzOpts.forEach(function (el) { el.className = 'qzOpt'; put(el, 1, 0, 0); });
      $('#qzWhy').style.opacity = '0';
      break;
    }
    case 'reveal': {
      $('#qzTeach').style.opacity = '.42';
      put($('#qzQ'), 1, 0, 0); put($('#qzQAr'), 1, 0, 0);
      quizRing(1);
      $('#qzRing').style.opacity = (1 - eo3(stag(lt, 0, .3))).toFixed(3);
      E.qzOpts.forEach(function (el, n) {
        var right = n === d.answer;
        el.className = 'qzOpt ' + (right ? 'right' : 'wrong');
        var pop = right ? (.98 + .02 * back(stag(lt, 0, .5))) : 1;
        put(el, 1, 0, 0, pop);
      });
      var ew = eo3(stag(lt, .22, .6));
      put($('#qzWhy'), ew, 0, (1 - eo4(stag(lt, .22, .6))) * 24);
      break;
    }
    case 'discussion': {
      put($('#dsLabel'), eo3(stag(lt, 0, .45)), 0, (1 - eo3(stag(lt, 0, .45))) * 18);
      put($('#dsLabelAr'), eo3(stag(lt, .15, .5)), 0, (1 - eo3(stag(lt, .15, .5))) * 14);
      put($('#dsEn'), eo3(stag(lt, .3, .7)), 0, (1 - eo4(stag(lt, .3, .7))) * 34);
      put($('#dsAr'), eo3(stag(lt, .6, .8)), 0, (1 - eo4(stag(lt, .6, .8))) * 26);
      break;
    }
    case 'outro': {
      put($('#ouNum'), eo3(stag(lt, 0, .5)), 0, (1 - eo3(stag(lt, 0, .5))) * 18);
      put($('#ouTitle'), eo3(stag(lt, .12, .6)), 0, (1 - eo4(stag(lt, .12, .6))) * 30);
      $('#ouRule').style.width = (eo3(stag(lt, .3, .7)) * 180).toFixed(0) + 'px';
      put($('#ouCourse'), eo3(stag(lt, .45, .7)), 0, (1 - eo3(stag(lt, .45, .7))) * 18);
      break;
    }
  }
}

/* ===================================================== the frame itself */
function seek(t) {
  t = Math.max(0, Math.min(t, TL.duration - 0.0001));

  /* locate segment */
  var i = cur >= 0 && t >= SEG[cur].t0 && t < SEG[cur].t0 + SEG[cur].dur ? cur : -1;
  if (i < 0) {
    var lo = 0, hi = SEG.length - 1;
    while (lo <= hi) {
      var m = (lo + hi) >> 1;
      if (t < SEG[m].t0) hi = m - 1;
      else if (t >= SEG[m].t0 + SEG[m].dur) lo = m + 1;
      else { i = m; break; }
    }
    if (i < 0) i = SEG.length - 1;
  }
  var s = SEG[i], lt = t - s.t0;

  /* ambient background drift */
  E.bgGrid.style.transform = 'translate(' + (Math.sin(t * .11) * 22).toFixed(1) + 'px,' +
    (Math.cos(t * .09) * 16).toFixed(1) + 'px)';
  E.bgGlow.style.background =
    'radial-gradient(760px 520px at ' + (24 + Math.sin(t * .13) * 7).toFixed(1) + '% ' +
    (22 + Math.cos(t * .11) * 8).toFixed(1) + '%, rgba(70,150,230,.20), transparent 64%),' +
    'radial-gradient(680px 480px at ' + (80 + Math.cos(t * .1) * 6).toFixed(1) + '% ' +
    (78 + Math.sin(t * .12) * 7).toFixed(1) + '%, rgba(245,185,66,.12), transparent 62%)';
  E.prog.style.width = (t / TL.duration * 1920).toFixed(1) + 'px';

  var body = s.type === 'line' || s.type === 'turn';
  E.sky.style.opacity = (body && TL.kind === 'reading') ? '.10' : '0';

  /* backdrop is derived from whichever segment is active, so any frame can be
     rendered on its own */
  var want = s.data.scene;
  if (want && E.sky._sig !== want) {
    E.sky.innerHTML = SKY[String(want).replace('office_', '')] || SKY.damascus;
    E.sky.style.color = '#8fb6dd';
    E.sky._sig = want;
  }
  if (SETMODE) {
    var room = want || (TL.meta.speakers && firstBackdrop()) || 'counter';
    if (E.setbg._sig !== room) {
      E.setbg.innerHTML = window.SETS[room] || window.SETS.counter;
      E.setbg._sig = room;
    }
  }

  if (i !== cur) { enter(i); cur = i; }
  paintRail(s);

  /* The room belongs behind the passage. Behind a card section it is clutter
     under the text, so it fades to a hint - crossfaded on the same curve as
     the panels, or the room would snap while the card was still arriving. */
  if (SETMODE) {
    var pv = i > 0 ? SEG[i - 1] : null;
    var bodyPrev = pv ? (pv.type === 'line' || pv.type === 'turn') : body;
    var from = bodyPrev ? 0 : VEIL, to = body ? 0 : VEIL;
    E.setveil.style.opacity = (from + (to - from) * eio(clamp(lt / TR, 0, 1))).toFixed(3);
  }

  /* show the active panel, crossfade the previous one out */
  var act = panelOf(s.type);
  var prevSeg = i > 0 ? SEG[i - 1] : null;
  var prevPanel = prevSeg ? panelOf(prevSeg.type) : null;
  var fade = clamp(lt / TR, 0, 1);

  [E.pTitle, E.pHeader, E.pPreview, E.pTeaser, E.pVocab, E.pChapter, E.pLine,
   E.pTurn, E.pTakeaway, E.pQuestion, E.pDiscussion, E.pOutro,
   E.pQuiz].forEach(function (p) {
    var want = p === act || (p === prevPanel && prevPanel !== act && fade < 1);
    if (p.classList.contains('hidden') === want) p.classList.toggle('hidden', !want);
  });

  var alpha = prevPanel && prevPanel !== act ? eio(fade) : 1;
  act.style.opacity = alpha.toFixed(3);
  if (prevPanel && prevPanel !== act && fade < 1) {
    prevPanel.style.opacity = (1 - eio(fade)).toFixed(3);
    /* keep the outgoing panel in its final pose */
    paint(prevSeg, prevSeg.dur, prevSeg.t0 + prevSeg.dur, 1 - eio(fade));
  }

  /* subtitle bar */
  var showSubs = body;
  E.subs.classList.toggle('hidden', !showSubs);
  if (showSubs) {
    var sameRun = prevSeg && (prevSeg.type === s.type);
    E.subs.style.opacity = sameRun ? '1' : eio(fade).toFixed(3);
    var slide = sameRun ? (1 - eo4(clamp(lt / .4, 0, 1))) * 16 : 0;
    E.subs.style.transform = 'translateY(' + slide.toFixed(1) + 'px)';
  }

  paint(s, lt, t, alpha);
}

window.__init = init;
window.__seek = seek;
})();
