#!/usr/bin/env node
/* Guard for the people-focused edition.

   Walks the whole timeline in the real renderer and fails on the things that
   are invisible in a spot-check: two cards alive in the same slot (they are
   translucent, so the one underneath shows through), text overflowing a card
   or the phrase band, a lesson with too few illustrations, and any page error.

   node build/check_focus.js out/u8conv1_focus [...]                         */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const LIB = path.resolve(__dirname, '..', 'lib');
const MIN_IMAGES = 15;
const STEP = 0.2;

async function one(dir) {
  const tl = JSON.parse(fs.readFileSync(path.join(dir, 'timeline.json'), 'utf8'));
  const bad = [];
  const images = tl.segments.reduce((n, s) => n + ((s.data.images || []).length), 0);
  if (images < MIN_IMAGES) bad.push(`only ${images} illustrations (want ${MIN_IMAGES}+)`);

  const browser = await chromium.launch({ args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: tl.w, height: tl.h } });
  page.on('pageerror', e => bad.push('page error: ' + e.message));
  await page.goto('file://' + path.join(LIB, tl.page || 'scene.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(t => window.__init(t), tl);
  await page.evaluate(() => document.fonts.ready);

  for (let t = 0; t < tl.duration; t += STEP) {
    const r = await page.evaluate(x => {
      window.__seek(x);
      const live = [].slice.call(document.querySelectorAll('#cards .card'))
        .filter(e => parseFloat(e.style.opacity) > 0.02);
      const tops = live.map(e => e.style.left + '|' + e.style.top);
      const band = document.querySelector('#band');
      const over = live.filter(e => e.scrollHeight > e.clientHeight + 1)
        .map(e => e.querySelector('.en').textContent);
      return {
        dup: tops.length !== new Set(tops).size,
        over,
        bandOver: band.scrollHeight > band.clientHeight + 1,
        live: live.length
      };
    }, t);
    const at = t.toFixed(1);
    if (r.dup) bad.push(`${at}s: two cards in one slot`);
    if (r.bandOver) bad.push(`${at}s: phrase band overflows`);
    r.over.forEach(x => bad.push(`${at}s: card text overflows — ${JSON.stringify(x)}`));
    if (bad.length > 12) break;
  }
  await browser.close();
  return { id: tl.id, images, bad };
}

(async () => {
  let fail = 0;
  for (const dir of process.argv.slice(2)) {
    const r = await one(dir);
    if (r.bad.length) {
      fail++;
      console.error(`FAIL ${r.id}`);
      [...new Set(r.bad)].slice(0, 12).forEach(b => console.error('  ! ' + b));
    } else {
      console.log(`ok   ${r.id}: ${r.images} illustrations, no slot clashes, no overflow`);
    }
  }
  process.exit(fail ? 1 : 0);
})();
