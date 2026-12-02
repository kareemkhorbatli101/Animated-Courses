/* People-focused renderer.

   The people are the subject: large, centred, lip-synced, with only a key
   phrase in English and Arabic underneath and a running board of illustration
   cards around them. No title sequence, no vocabulary panel, no questions.

   Like the lesson renderer, this is a pure function of time — __seek(t) reads
   nothing but the timeline and t — so parallel workers agree on every frame. */
(function () {
'use strict';

var TL = null, SEG = [], IMGS = [], PEOPLE = [], NSLOT = 4, SLOTS = [];
var E = {}, $ = function (s) { return document.querySelector(s); };

var ACCENT = { amber: '#f5b942', teal: '#2fb9a8', cyber: '#5ea9f0' };
var ACCENT_RGB = { amber: '245,185,66', teal: '47,185,168', cyber: '94,169,240' };

var CARD_HOLD = 34;        // a card stays up this long at most
var CARD_FADE = 0.42;

/* ------------------------------------------------------------------ utils */
function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
function eo3(p) { p = clamp(p, 0, 1); return 1 - Math.pow(1 - p, 3); }
function back(p) {
  p = clamp(p, 0, 1);
  var c = 1.8;
  return 1 + (c + 1) * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2);
}
function esc(s) {
  return String(s).replace(/[&<>"]/g, function (c) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
  });
}
function norm(w) {
  return String(w).replace(/^[^\w$£€%]+|[^\w$£€%]+$/g, '').toLowerCase();
}
function put(el, o, tx, ty, sc) {
  el.style.opacity = o.toFixed(3);
  var tr = 'translate(' + (tx || 0).toFixed(2) + 'px,' + (ty || 0).toFixed(2) + 'px)';
  if (sc !== undefined && sc !== 1) tr += ' scale(' + sc.toFixed(4) + ')';
  el.style.transform = tr;
}
function speaking(words, base, t) {
  if (!words) return 0;
  var rt = t - base;
  for (var i = 0; i < words.length; i++) {
    if (rt >= words[i].s && rt < words[i].e) return 1;
    if (words[i].s > rt) break;
  }
  return 0;
}

/* ------------------------------------------------------------ the people */
function addPerson(look, color, name, role, geom, tagSide) {
  var el = document.createElement('div');
  el.className = 'person';
  el.style.left = geom.x + 'px';
  el.style.width = geom.w + 'px';
  el.innerHTML = '<div class="glow"></div>' +
    '<svg viewBox="0 0 400 460">' + CHAR.build(look) + '</svg>';
  E.people.appendChild(el);

  var tag = null;
  if (name) {
    tag = document.createElement('div');
    tag.className = 'nameTag';
    tag.innerHTML = '<span class="sq" style="background:' + (color || 'var(--accent)') +
                    '"></span>' + esc(name);
    tag.style.top = '74px';
    if (tagSide === 'right') tag.style.right = '34px';
    else tag.style.left = '34px';
    E.stage.appendChild(tag);
  }
  var p = { el: el, tag: tag, c: CHAR.cache(el), glow: el.querySelector('.glow') };
  PEOPLE.push(p);
  return p;
}

/* ------------------------------------------------- illustration card board */
function cardHTML(im) {
  return '<span class="ci">' + window.icon(im.icon) + '</span>' +
    '<span class="tx"><span class="en">' + esc(im.en) + '</span>' +
    '<span class="arx">' + esc(im.ar) + '</span></span>';
}

/* Resolve every image's fire time from the measured word timings, then give
   each one a slot. A card lives until the next card takes its slot. */
function buildImages() {
  IMGS = [];
  SEG.forEach(function (s) {
    var list = s.data.images || [];
    if (!list.length) return;
    var words = s.words || [], base = s.audioAt || s.t0, used = {};
    list.forEach(function (im) {
      var key = norm(im.at), at = null, i;
      for (i = 0; i < words.length; i++) {
        if (used[i]) continue;
        var w = norm(words[i].w);
        if (w === key || (key.length > 3 && w.indexOf(key) === 0)) {
          at = base + words[i].s; used[i] = 1; break;
        }
      }
      if (at === null) at = base + (words.length ? words[0].s : 0);
      IMGS.push({ im: im, at: at, seg: s });
    });
  });
  IMGS.sort(function (a, b) { return a.at - b.at; });

  var closeSeg = SEG.filter(function (s) { return s.type === 'close'; })[0];
  var endAll = closeSeg ? closeSeg.t0 : TL.duration;

  /* slots first, lifetimes second: a card's expiry depends on when the next
     card takes its slot, which is not known until every slot is assigned */
  IMGS.forEach(function (x, i) { x.slot = i % NSLOT; });

  IMGS.forEach(function (x, i) {
    var next = null;
    for (var j = i + 1; j < IMGS.length; j++) {
      if (IMGS[j].slot === x.slot) { next = IMGS[j].at; break; }
    }
    x.until = Math.min(next === null ? Infinity : next - 0.14, x.at + CARD_HOLD, endAll);
    var el = document.createElement('div');
    el.className = 'card';
    el.innerHTML = cardHTML(x.im);
    var g = SLOTS[x.slot];
    el.style.left = g.x + 'px'; el.style.top = g.y + 'px';
    el.style.width = g.w + 'px'; el.style.height = g.h + 'px';
    el.style.opacity = '0';
    E.cards.appendChild(el);
    x.el = el;
  });
}

function paintCards(t) {
  for (var i = 0; i < IMGS.length; i++) {
    var x = IMGS[i], a = t - x.at;
    if (a < 0 || t > x.until) { if (x.el.style.opacity !== '0') x.el.style.opacity = '0'; continue; }
    var inP = back(a / 0.5), o = eo3(a / 0.3);
    var out = clamp((x.until - t) / CARD_FADE, 0, 1);
    var fy = Math.sin(t * 1.3 + i * 1.9) * 2.6;
    var fl = a < 0.6 ? 1 - a / 0.6 : 0;
    put(x.el, o * out, 0, (1 - inP) * 30 + fy + (1 - out) * 16,
        (0.84 + 0.16 * inP) * (0.97 + 0.03 * out));
    x.el.style.boxShadow = fl > 0
      ? '0 16px 36px rgba(0,0,0,.44), 0 0 ' + (44 * fl).toFixed(0) + 'px rgba(' +
        TL._rgb + ',' + (0.52 * fl).toFixed(2) + ')'
      : '0 16px 36px rgba(0,0,0,.44)';
  }
}

/* ------------------------------------------------------------------ init */
function init(tl) {
  TL = tl;
  SEG = tl.segments;
  TL._rgb = ACCENT_RGB[tl.accent] || ACCENT_RGB.amber;
  document.documentElement.style.setProperty('--accent', ACCENT[tl.accent] || ACCENT.amber);

  E.stage = $('#stage'); E.people = $('#people'); E.cards = $('#cards');
  E.sky = $('#skyline'); E.prog = $('#prog'); E.chip = $('#chipTx'); E.count = $('#count');
  E.kEn = $('#kEn'); E.kAr = $('#kAr'); E.band = $('#band');
  E.close = $('#closeCard'); E.closeIco = $('#closeIco');
  E.closeEn = $('#closeEn'); E.closeAr = $('#closeAr'); E.closeMeta = $('#closeMeta');

  E.chip.textContent = tl.meta.unit + ' · ' + tl.meta.number;

  var dialogue = tl.kind !== 'reading';
  if (dialogue) {
    var keys = Object.keys(tl.meta.speakers);
    var left = keys.filter(function (k) { return tl.meta.speakers[k].side !== 'right'; })[0] || keys[0];
    var right = keys.filter(function (k) { return k !== left; })[0];
    var L = tl.meta.speakers[left], R = tl.meta.speakers[right];
    addPerson(L.look, L.color, L.name, L.role, { x: 44, w: 410 }, 'left');
    addPerson(R.look, R.color, R.name, R.role, { x: 826, w: 410 }, 'right');
    PEOPLE[0].key = left; PEOPLE[1].key = right;
    NSLOT = 3;
    SLOTS = [{ x: 462, y: 70, w: 356, h: 130 },
             { x: 462, y: 206, w: 356, h: 130 },
             { x: 462, y: 342, w: 356, h: 130 }];
  } else {
    addPerson(tl.meta.narratorLook, null, null, null, { x: 435, w: 410 }, null);
    NSLOT = 4;
    SLOTS = [{ x: 30, y: 92, w: 390, h: 154 },
             { x: 860, y: 92, w: 390, h: 154 },
             { x: 30, y: 262, w: 390, h: 154 },
             { x: 860, y: 262, w: 390, h: 154 }];
  }

  buildImages();

  var cl = SEG.filter(function (s) { return s.type === 'close'; })[0];
  if (cl) {
    E.closeIco.innerHTML = window.icon(cl.data.icon);
    E.closeEn.textContent = cl.data.en;
    E.closeAr.textContent = cl.data.ar;
    E.closeAr.className = 'ar';
    E.closeMeta.textContent = tl.meta.unit + ' · ' + tl.meta.number;
  }
  seek(0);
}

/* ------------------------------------------------------------------ paint */
function activeIndex(t) {
  for (var i = SEG.length - 1; i >= 0; i--) if (t >= SEG[i].t0) return i;
  return 0;
}

function seek(t) {
  var i = activeIndex(t), s = SEG[i], lt = t - s.t0;

  E.prog.style.width = (clamp(t / TL.duration, 0, 1) * TL.w).toFixed(1) + 'px';

  /* backdrop follows whichever segment is active, so any frame stands alone */
  var want = String(s.data.scene || 'damascus').replace('office_', '');
  if (E.sky._k !== want) {
    E.sky.innerHTML = window.SKYLINES[want] || window.SKYLINES.damascus;
    E.sky._k = want;
  }

  /* ---- the words under the people ---- */
  var kEn = '', kAr = '', kIn = 1;
  if (s.type === 'open') {
    kEn = s.data.title; kAr = s.data.titleAr;
    kIn = eo3(lt / 0.7);
  } else if (s.type === 'line' || s.type === 'turn') {
    kEn = s.data.key.en; kAr = s.data.key.ar;
    kIn = eo3(lt / 0.42);
  }
  if (E.kEn._tx !== kEn) { E.kEn.textContent = kEn; E.kEn._tx = kEn; }
  if (E.kAr._tx !== kAr) { E.kAr.textContent = kAr; E.kAr._tx = kAr; }
  var bandOut = s.type === 'close' ? clamp(1 - lt / 0.4, 0, 1) : 1;
  put(E.band, bandOut, 0, (1 - kIn) * 12);
  E.kEn.style.opacity = (kIn * bandOut).toFixed(3);
  E.kAr.style.opacity = (eo3((lt - 0.14) / 0.45) * bandOut).toFixed(3);

  var n = (s.data.index === undefined) ? null : s.data.index + 1;
  var cnt = n === null ? '' : n + ' / ' + s.data.total;
  if (E.count._tx !== cnt) { E.count.textContent = cnt; E.count._tx = cnt; }

  /* ---- the people ---- */
  var talking = s.utt ? speaking(s.words, s.audioAt, t) : 0;
  var fadeAll = s.type === 'close' ? clamp(1 - lt / 0.5, 0, 1) : 1;

  PEOPLE.forEach(function (p) {
    var active = PEOPLE.length === 1 || (s.data.sp && p.key === s.data.sp);
    if (s.type === 'open' || s.type === 'close') active = PEOPLE.length === 1 || p === PEOPLE[0];
    var speak = (active && s.type !== 'open' && s.type !== 'close') ? talking : 0;
    var lean = active ? 0 : (p === PEOPLE[0] ? 3 : -3);
    CHAR.pose(p.c, { t: t, speak: speak, lean: lean });

    var want = active ? 1 : 0.52, scale = active ? 1 : 0.93;
    var rise = active ? 0 : 14;
    var intro = eo3(t / 0.8);
    put(p.el, want * fadeAll * intro, 0, rise, scale);
    p.glow.style.opacity = (active ? 0.5 + 0.5 * talking : 0).toFixed(3);
    if (p.tag) p.tag.style.opacity = ((active ? 1 : 0.4) * fadeAll * intro).toFixed(3);
  });

  paintCards(t);

  /* ---- closing card ---- */
  if (s.type === 'close') {
    var o = eo3(lt / 0.55), outro = clamp((s.dur - lt) / 0.5, 0, 1);
    E.close.style.opacity = (o * outro).toFixed(3);
    E.close.style.transform = 'scale(' + (0.97 + 0.03 * o).toFixed(4) + ')';
  } else if (E.close.style.opacity !== '0') {
    E.close.style.opacity = '0';
  }
}

window.__init = init;
window.__seek = seek;
})();
