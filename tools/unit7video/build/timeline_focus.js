#!/usr/bin/env node
/* Timeline for the people-focused edition: body lines only — no title card,
   no preview, no vocabulary, no comprehension questions, no discussion.
   Reuses the voice.json of the standard build, so the speech is identical.

   Usage: node timeline_focus.js <content.json> <voicedir> <outdir>          */
const fs = require('fs');
const path = require('path');

const FPS = 25, W = 1280, H = 720;
const P = { open: 2.2, lead: 0.16, gapLine: 0.5, gapTurn: 0.62, close: 3.2 };

function main() {
  const [, , contentPath, voicedir, outdir] = process.argv;
  const c = JSON.parse(fs.readFileSync(contentPath, 'utf8'));
  if (!c.focus) throw new Error(c.id + ': content has no "focus" block');
  const voice = JSON.parse(fs.readFileSync(path.join(voicedir, 'voice.json'), 'utf8'));
  const U = {};
  voice.utterances.forEach(u => { U[u.id] = u; });

  const round = n => Math.round(n * 1000) / 1000;
  const byRef = {};
  c.focus.lines.forEach(l => { byRef[l.ref] = l; });

  const segs = [], audio = [];
  let t = 0;

  function seg(type, dur, data, utt) {
    const s = { type, t0: round(t), dur: round(dur), data: data || {} };
    if (utt && U[utt]) {
      const at = round(t + P.lead);
      s.utt = utt; s.audioAt = at; s.words = U[utt].words; s.audioDur = U[utt].dur;
      audio.push({ file: U[utt].file, at, dur: U[utt].dur });
    }
    segs.push(s);
    t = round(t + dur);
    return s;
  }

  /* a silent beat so the characters are on screen before anyone speaks */
  seg('open', P.open, { title: c.title, titleAr: c.titleAr, number: c.number });

  const body = [];
  if (c.kind === 'reading') {
    c.paragraphs.forEach((para, pi) => para.lines.forEach((ln, li) => {
      body.push({ ref: `p${pi}l${li}`, en: ln.en, ar: ln.ar, sp: null,
                  scene: para.scene, chapter: para.chapter });
    }));
  } else {
    c.dialogue.forEach((ln, i) => {
      body.push({ ref: `d${i}`, en: ln.en, ar: ln.ar, sp: ln.sp,
                  mood: ln.mood || 'neutral',
                  scene: (c.speakers[ln.sp] || {}).backdrop || null });
    });
  }

  body.forEach((b, i) => {
    const f = byRef[b.ref];
    if (!f) throw new Error(`${c.id}: no focus entry for ${b.ref}`);
    const dur = P.lead + U[b.ref].dur + (b.sp ? P.gapTurn : P.gapLine);
    seg(b.sp ? 'turn' : 'line', dur, {
      ref: b.ref, sp: b.sp, mood: b.mood || null,
      key: { en: f.en, ar: f.ar },
      images: f.images || [],
      scene: b.scene, chapter: b.chapter || null,
      index: i, total: body.length
    }, b.ref);
  });

  seg('close', P.close, {
    en: c.focus.closer.en, ar: c.focus.closer.ar, icon: c.focus.closer.icon,
    title: c.title, number: c.number
  });

  const duration = round(t);
  const out = {
    id: c.id + '_focus', srcId: c.id, kind: c.kind, edition: 'focus',
    fps: FPS, w: W, h: H, page: 'focus.html',
    duration, frames: Math.ceil(duration * FPS),
    accent: c.accent || 'amber',
    meta: {
      unit: c.unit, number: c.number, title: c.title, titleAr: c.titleAr,
      level: c.level, speakers: c.speakers || null,
      mode: c.mode || 'inPerson',
      narratorLook: (c.narrator && c.narrator.look) || 'narrator_m'
    },
    segments: segs, audio
  };
  const p = path.join(outdir, 'timeline.json');
  fs.writeFileSync(p, JSON.stringify(out, null, 1));
  const imgs = segs.reduce((n, s) => n + ((s.data.images || []).length), 0);
  const mm = Math.floor(duration / 60), ss = (duration % 60).toFixed(1).padStart(4, '0');
  console.log(`[timeline:focus] ${out.id}: ${segs.length} segments, ${imgs} images, ` +
              `${mm}:${ss}, ${out.frames} frames @ ${FPS}fps -> ${p}`);
}

main();
