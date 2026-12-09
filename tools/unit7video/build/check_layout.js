/* Geometric proof that the badge collides with nothing, at every second of
   every pilot video, and that no subtitle escapes its box. */
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const ROOT = '/home/user/Animated-Courses/tools/unit7video';
const LIB = path.join(ROOT, 'lib');

(async () => {
  const browser = await chromium.launch();
  let problems = 0, checked = 0;
  for (const id of process.argv.slice(2)) {
    const out = path.join(ROOT, 'out', id);
    const tl = JSON.parse(fs.readFileSync(path.join(out, 'timeline.json'), 'utf8'));
    const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    await page.goto('file://' + path.join(LIB, tl.page || 'scene.html'));
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(t => window.__init(t), tl);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);

    const dur = tl.duration;
    const times = [];
    for (let t = 0.2; t < dur; t += 0.5) times.push(+t.toFixed(2));
    times.push(dur - 0.05);

    for (const t of times) {
      const r = await page.evaluate(time => {
        window.__seek(time);
        const badge = document.getElementById('badge');
        const bs = getComputedStyle(badge);
        if (bs.display === 'none') return { skip: true };
        const B = badge.getBoundingClientRect();
        const inView = B.left >= 0 && B.top >= 0 && B.right <= 1920 && B.bottom <= 1080;
        const bad = [];
        const isAncestor = e => e.contains(badge);
        const painted = e => {
          const s = getComputedStyle(e);
          if (s.display === 'none' || s.visibility === 'hidden') return false;
          if (parseFloat(s.opacity) < 0.02) return false;
          const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
          if (own) return true;
          if (e.tagName === 'IMG' || e.tagName === 'svg' || e.tagName === 'path') return true;
          const bg = s.backgroundColor, bi = s.backgroundImage;
          if (bg && bg !== 'rgba(0, 0, 0, 0)' && !/, 0\)$/.test(bg)) return true;
          if (bi && bi !== 'none') return true;
          if (parseFloat(s.borderTopWidth) > 0 || parseFloat(s.borderLeftWidth) > 0) return true;
          return false;
        };
        const BGS = ['bg','bgGrid','bgGlow','setbg','setveil','skyline','vignette','prog'];
        const inBg = e => BGS.some(id => { const n = document.getElementById(id);
                                           return n && (n === e || n.contains(e)); });
        for (const e of document.querySelectorAll('#stage *')) {
          if (badge.contains(e) || isAncestor(e) || inBg(e)) continue;
          if (!painted(e)) continue;
          const R = e.getBoundingClientRect();
          if (R.width < 1 || R.height < 1) continue;
          if (R.width * R.height > 1920 * 1080 * 0.62) continue;   // full-bleed layer
          const ox = Math.min(B.right, R.right) - Math.max(B.left, R.left);
          const oy = Math.min(B.bottom, R.bottom) - Math.max(B.top, R.top);
          if (ox > 0.5 && oy > 0.5)
            bad.push({ panel: ([...document.querySelectorAll('.panel')]
                        .filter(p => !p.classList.contains('hidden'))[0]||{}).id,
                       sel: e.id ? '#' + e.id : e.tagName + '.' + e.className,
                       ox: +ox.toFixed(1), oy: +oy.toFixed(1),
                       txt: (e.textContent || '').trim().slice(0, 40) });
        }
        // nothing painted may leave the 1920x1080 frame
        const out = [];
        for (const e of document.querySelectorAll('#stage *')) {
          if (inBg(e) || !painted(e)) continue;
          const R = e.getBoundingClientRect();
          if (R.width < 1 || R.height < 1) continue;
          if (R.width * R.height > 1920 * 1080 * 0.985) continue;
          if (R.bottom > 1081 || R.top < -1)
            out.push({ sel: e.id ? '#' + e.id : e.tagName,
                       top: R.top | 0, bottom: R.bottom | 0 });
        }
        // subtitles must stay inside their own box
        const subs = document.getElementById('subs');
        const esc = [];
        if (subs && !subs.classList.contains('hidden')) {
          const S = subs.getBoundingClientRect();
          for (const e of subs.querySelectorAll('*')) {
            const R = e.getBoundingClientRect();
            if (R.width < 1) continue;
            if (R.right > S.right + 1 || R.left < S.left - 1 ||
                R.bottom > S.bottom + 1 || R.top < S.top - 1)
              esc.push({ sel: e.id || e.className,
                         over: +(R.bottom - S.bottom).toFixed(1),
                         right: +(R.right - S.right).toFixed(1) });
          }
        }
        return { inView, bad, esc, out, B: { l: B.left, t: B.top, w: B.width, h: B.height } };
      }, t);
      if (r.skip) { console.log(`${id}: badge not displayed — FAIL`); problems++; break; }
      checked++;
      if (!r.inView) { console.log(`${id} @${t}s: badge outside the frame`); problems++; }
      for (const b of r.bad) {
        console.log(`${id} @${t}s [${b.panel}]: badge overlaps ${b.sel} by ${b.ox}x${b.oy}px`);
        problems++;
      }
      for (const o of r.out || []) {
        console.log(`${id} @${t}s: ${o.sel} leaves the frame (top ${o.top}, bottom ${o.bottom})`);
        problems++;
      }
      for (const e of r.esc) {
        console.log(`${id} @${t}s: subtitle ${e.sel} escapes its box (bottom +${e.over}, right +${e.right})`);
        problems++;
      }
    }
    await page.close();
  }
  await browser.close();
  console.log(`\n${checked} frames checked, ${problems} problem(s)`);
  process.exit(problems ? 1 : 0);
})();
