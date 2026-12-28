/* ============================================================
   Unit 8 health icon set.
   One flat SVG per Unit 8 word.
   Every icon is a 0 0 64 64 inner-SVG string: no <svg> wrapper,
   so the same shape can be dropped into a scene, an answer
   option, a keyword card or a drag chip at any size.

   Two families, drawn to one rule each:

   BODY PARTS use the same little figure every time, with one
   part lit in red. A learner doing "Point to your ___" compares
   ten pictures of the SAME person, so the only thing that
   changes between them is the answer. A set of ten unrelated
   close-ups would make the difference between the pictures
   the style, not the body part.

   AILMENTS are a person plus visible evidence - a hand on the
   ear, a thermometer, a tissue. "has a headache" has to be
   readable at 26px on a drag chip, so the evidence is big and
   the face is small.
   ============================================================ */
window.ICONS = (function () {
  var P = {
    red: '#d9584a', redD: '#aa3a2e', redP: '#f4c6bf',
    org: '#e8903a', orgD: '#c6701f',
    yel: '#e9b94f', yelD: '#c89429',
    grn: '#5aa06f', grnD: '#3d7a4f', grnP: '#c3e2cb',
    blu: '#5b9bc4', bluD: '#3b7596', bluP: '#d2e6f3',
    pur: '#8d69a7', purD: '#6b4d83',
    skn: '#e0ab7d', sknD: '#c08356',
    crm: '#f6ecd8', wht: '#fdfcf7',
    gry: '#d2dad7', gryD: '#93a19c',
    ink: '#36454f',
    /* the two colours the whole body set turns on */
    off: '#bcd3e2', on: '#e0564a'
  };

  var I = {};

  /* ---------- the shared body figure ----------
     hi names the one part drawn in red. Everything else stays the
     calm blue, so ten icons differ in exactly one place. */
  function halo(x, y, r) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + P.on + '" opacity=".22"/>';
  }
  function fig(hi) {
    function c(k) { return hi === k ? P.on : P.off; }
    var s = '';
    /* a soft red glow behind the named part, so the answer is visible
       even when the icon is shrunk to a 22px bin heading */
    var G = {
      head: [32, 12, 13], eye: [32, 11, 11], ear: [32, 12, 13], nose: [32, 13, 10],
      arm: [14, 36, 12], hand: [13, 46, 9], stomach: [32, 40, 12],
      leg: [26, 52, 11], foot: [24, 58, 8], back: [32, 35, 14], mouth: [32, 16, 9]
    };
    if (G[hi]) s += halo(G[hi][0], G[hi][1], G[hi][2]);
    /* legs, then arms, then torso, then head: later shapes sit on top */
    s += '<path d="M27 45v12M37 45v12" stroke="' + c('leg') + '" stroke-width="8" stroke-linecap="round"/>';
    s += '<ellipse cx="25" cy="58" rx="6.5" ry="3.4" fill="' + c('foot') + '"/>' +
      '<ellipse cx="39" cy="58" rx="6.5" ry="3.4" fill="' + c('foot') + '"/>';
    s += '<path d="M22 28l-8 15M42 28l8 15" stroke="' + c('arm') + '" stroke-width="7" stroke-linecap="round"/>';
    s += '<circle cx="13" cy="46" r="4.6" fill="' + c('hand') + '"/>' +
      '<circle cx="51" cy="46" r="4.6" fill="' + c('hand') + '"/>';
    /* The torso stays calm whatever is named. Filling the WHOLE torso red
       for "stomach" and again for "back" made the two icons the same
       picture, and the white spine drawn over that red read as a first-aid
       cross - the wrong symbol entirely in a health unit. Each of the two
       now gets its own mark on a blue torso instead. */
    s += '<path d="M25 24h14a5 5 0 0 1 5 5v13a5 5 0 0 1-5 5H25a5 5 0 0 1-5-5V29a5 5 0 0 1 5-5z" fill="' + P.off + '"/>';
    s += '<rect x="29" y="19" width="6" height="6" fill="' + P.off + '"/>';
    s += '<circle cx="32" cy="12" r="9.5" fill="' + c('head') + '"/>';
    /* the small marks that say WHICH part, drawn where that part is */
    if (hi === 'eye') s += '<circle cx="28.6" cy="11" r="2.4" fill="' + P.wht + '"/>' +
      '<circle cx="28.6" cy="11" r="1.3" fill="' + P.ink + '"/>' +
      '<circle cx="35.4" cy="11" r="2.4" fill="' + P.wht + '"/>' +
      '<circle cx="35.4" cy="11" r="1.3" fill="' + P.ink + '"/>';
    /* the ear has to sit OUTSIDE the head circle or it vanishes at 26px */
    if (hi === 'ear') s += '<path d="M41 7a7 7 0 0 1 0 12z" fill="' + P.redD + '"/>' +
      '<path d="M43 11a2.6 2.6 0 0 1 0 4" fill="none" stroke="' + P.wht + '" stroke-width="1.8"/>' +
      '<path d="M23 7a7 7 0 0 0 0 12z" fill="' + P.redD + '"/>';
    if (hi === 'nose') s += '<path d="M32 8v6l3.4 1.8" fill="none" stroke="' + P.redD +
      '" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>';
    if (hi === 'mouth') s += '<ellipse cx="32" cy="16" rx="5.4" ry="3" fill="' + P.redD + '"/>';
    /* back: a spine down a blue torso - a shape nothing else in the set has */
    if (hi === 'back') s += '<path d="M32 27v15" stroke="' + P.on + '" stroke-width="3.6" stroke-linecap="round"/>' +
      '<path d="M27 30h10M27 35h10M27 40h10" stroke="' + P.on + '" stroke-width="2.6" stroke-linecap="round"/>';
    /* stomach: a filled belly low on the torso, not the whole torso */
    if (hi === 'stomach') s += '<ellipse cx="32" cy="38" rx="9" ry="6.6" fill="' + P.on + '"/>' +
      '<path d="M26 36q6 4 12 0" fill="none" stroke="' + P.wht + '" stroke-width="2" stroke-linecap="round"/>';
    return s;
  }

  /* ---------- Lesson 1: parts of the body ---------- */
  I.head = fig('head');
  I.eye = fig('eye');
  I.ear = fig('ear');
  I.nose = fig('nose');
  I.mouth = fig('mouth');
  I.arm = fig('arm');
  I.hand = fig('hand');
  I.stomach = fig('stomach');
  I.leg = fig('leg');
  I.foot = fig('foot');
  I.back = fig('back');
  I.body = fig('');

  I.tooth =
    '<path d="M18 16c0-6 6-9 14-9s14 3 14 9c0 10-3 16-5 25-1 5-5 6-6 1l-3-13-3 13c-1 5-5 4-6-1-2-9-5-15-5-25z" ' +
    'fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.4"/>' +
    '<path d="M24 14c3-2 8-2 11 0" fill="none" stroke="' + P.gry + '" stroke-width="3" stroke-linecap="round"/>';

  /* ---------- Lesson 2: health problems ---------- */
  /* a plain head used as the base of several ailments */
  function head(cx, cy, r, skin) {
    return '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + (skin || P.skn) + '"/>';
  }
  function eyesShut(cx, cy) {
    return '<path d="M' + (cx - 6) + ' ' + cy + 'q3 -3 6 0M' + (cx + 1) + ' ' + cy + 'q3 -3 6 0" ' +
      'fill="none" stroke="' + P.ink + '" stroke-width="2.2" stroke-linecap="round"/>';
  }
  function frown(cx, cy) {
    return '<path d="M' + (cx - 5) + ' ' + cy + 'q5 -4 10 0" fill="none" stroke="' + P.redD +
      '" stroke-width="2.4" stroke-linecap="round"/>';
  }

  I.headache =
    halo(32, 20, 17) +
    head(32, 22, 15) +
    '<path d="M20 14q6 -6 12 0t12 0" fill="none" stroke="#5b4535" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(32, 22) + frown(32, 31) +
    /* two hands pressed to the temples */
    '<path d="M13 22l6 2M51 22l-6 2" stroke="' + P.skn + '" stroke-width="7" stroke-linecap="round"/>' +
    /* the pain, drawn: zigzags above the head */
    '<path d="M22 6l4 5-4 4M42 6l-4 5 4 4" fill="none" stroke="' + P.on + '" stroke-width="3" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M32 2v5" stroke="' + P.on + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M16 44h32" stroke="' + P.blu + '" stroke-width="0"/>';

  I.earache =
    halo(45, 26, 13) +
    head(30, 26, 15) +
    '<path d="M18 18q6 -6 12 0t12 0" fill="none" stroke="#3a2d24" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(29, 26) + frown(29, 35) +
    '<path d="M43 21a6 6 0 0 1 0 11" fill="none" stroke="' + P.on + '" stroke-width="3.4" stroke-linecap="round"/>' +
    /* a hand cupping the ear, then the sound waves that hurt */
    '<path d="M50 32l-5-3" stroke="' + P.skn + '" stroke-width="8" stroke-linecap="round"/>' +
    '<path d="M52 18a12 12 0 0 1 0 18M57 13a19 19 0 0 1 0 28" fill="none" stroke="' + P.on +
    '" stroke-width="2.6" stroke-linecap="round"/>';

  I.toothache =
    halo(40, 30, 13) +
    head(30, 28, 15) +
    '<path d="M18 20q6 -6 12 0t12 0" fill="none" stroke="#4a3328" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(29, 27) +
    '<ellipse cx="31" cy="37" rx="7" ry="4.6" fill="' + P.redD + '"/>' +
    '<path d="M26 36h10" stroke="' + P.wht + '" stroke-width="2.4"/>' +
    '<path d="M46 26l4 5-4 4M53 24l3 7-3 6" fill="none" stroke="' + P.on + '" stroke-width="3" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  I.sorethroat =
    /* shoulders first, so the neck can sit in front of them */
    '<path d="M14 50h36a10 10 0 0 1 10 10v4H4v-4a10 10 0 0 1 10-10z" fill="' + P.blu + '"/>' +
    halo(32, 40, 15) +
    /* the throat: a wide neck, fully lit, which is the whole icon */
    '<path d="M24 26h16v18a8 8 0 0 1-16 0z" fill="' + P.on + '"/>' +
    '<path d="M27 33q5 4 10 0M27 40q5 4 10 0" fill="none" stroke="' + P.wht + '" stroke-width="2.2" stroke-linecap="round"/>' +
    head(32, 17, 13) +
    '<path d="M20 11q6 -7 12 0t12 0" fill="none" stroke="#3a2d24" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(32, 16) + frown(32, 24) +
    /* a hand up at the throat, the gesture everyone makes */
    '<path d="M52 44l-9 -2" stroke="' + P.skn + '" stroke-width="8" stroke-linecap="round"/>';

  I.stomachache =
    head(32, 14, 11) +
    eyesShut(32, 13) + frown(32, 21) +
    '<path d="M22 28h20a6 6 0 0 1 6 6v18a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V34a6 6 0 0 1 6-6z" fill="' + P.grn + '"/>' +
    halo(32, 43, 14) +
    '<circle cx="32" cy="43" r="9" fill="' + P.on + '" opacity=".55"/>' +
    '<path d="M27 40q5 5 10 0M27 47q5 -5 10 0" fill="none" stroke="' + P.wht + '" stroke-width="2.4" stroke-linecap="round"/>' +
    /* both hands folded over the belly */
    '<path d="M14 40l10 6M50 40l-10 6" stroke="' + P.skn + '" stroke-width="7" stroke-linecap="round"/>';

  I.backache =
    /* standing but bent, hands pressed to the lower back: the posture
       is what names this one, so the figure is upright and legible
       rather than folded into a shape you have to decode */
    '<path d="M30 46v14M42 46v14" stroke="' + P.blu + '" stroke-width="8" stroke-linecap="round"/>' +
    '<path d="M22 24q4 -6 12 -6t14 8l-2 24H24z" fill="' + P.blu + '"/>' +
    halo(44, 38, 14) +
    /* the spine, lit, down the back of the bent figure */
    '<path d="M44 20v22" stroke="' + P.on + '" stroke-width="3.6" stroke-linecap="round"/>' +
    '<path d="M39 26h8M39 32h8M39 38h8" stroke="' + P.on + '" stroke-width="2.6" stroke-linecap="round"/>' +
    /* the hand reaching round to hold it */
    '<path d="M24 34l14 6" stroke="' + P.skn + '" stroke-width="7" stroke-linecap="round"/>' +
    head(22, 16, 12) +
    '<path d="M11 10q6 -7 11 0t11 0" fill="none" stroke="#3a2d24" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(21, 16) + frown(21, 24) +
    /* the pain marks, where the pain is */
    '<path d="M54 26l4 6-4 6" fill="none" stroke="' + P.on + '" stroke-width="3" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  I.cough =
    head(26, 24, 14) +
    '<path d="M14 16q6 -6 12 0t12 0" fill="none" stroke="#2d2420" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(25, 23) +
    '<ellipse cx="28" cy="33" rx="6" ry="4.6" fill="' + P.redD + '"/>' +
    /* fist at the mouth, then the puff of air */
    '<circle cx="39" cy="36" r="5" fill="' + P.skn + '"/>' +
    '<g fill="' + P.bluP + '" stroke="' + P.blu + '" stroke-width="1.6">' +
    '<circle cx="48" cy="31" r="5"/><circle cx="56" cy="26" r="3.6"/><circle cx="55" cy="38" r="3"/></g>';

  I.cold =
    head(30, 24, 15) +
    '<path d="M18 16q6 -6 12 0t12 0" fill="none" stroke="#4a3328" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(29, 23) +
    /* the red nose is the whole point */
    halo(30, 30, 9) +
    '<circle cx="30" cy="30" r="5.4" fill="' + P.on + '"/>' +
    frown(30, 38) +
    /* a tissue held up */
    '<path d="M44 34l14-5 3 13-14 4z" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<path d="M47 36l10-3M48 41l10-3" stroke="' + P.gry + '" stroke-width="1.8"/>';

  I.fever =
    head(24, 24, 14) +
    '<path d="M12 16q6 -6 12 0t12 0" fill="none" stroke="#2d2420" stroke-width="5" stroke-linecap="round"/>' +
    eyesShut(23, 23) +
    '<circle cx="15" cy="29" r="4.4" fill="' + P.on + '" opacity=".5"/>' +
    '<circle cx="32" cy="29" r="4.4" fill="' + P.on + '" opacity=".5"/>' +
    /* a cold cloth on the forehead, and a thermometer */
    '<path d="M11 13h26v7H11z" rx="3" fill="' + P.bluP + '" stroke="' + P.blu + '" stroke-width="2"/>' +
    '<g transform="translate(44,10) rotate(16)">' +
    '<rect x="0" y="0" width="7" height="34" rx="3.5" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<rect x="2.4" y="12" width="2.2" height="20" fill="' + P.on + '"/>' +
    '<circle cx="3.5" cy="36" r="6" fill="' + P.on + '"/></g>';

  I.flu =
    /* the flu is the one that puts you in bed: draw the bed */
    '<rect x="6" y="34" width="52" height="18" rx="4" fill="' + P.crm + '" stroke="' + P.sknD + '" stroke-width="2.4"/>' +
    '<rect x="6" y="26" width="16" height="16" rx="4" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<path d="M22 40h32a4 4 0 0 1 4 4v8H22z" fill="' + P.blu + '"/>' +
    '<path d="M4 50h56v8H4z" fill="' + P.sknD + '"/>' +
    head(19, 32, 7) +
    eyesShut(19, 31) +
    '<path d="M11 27q4 -5 8 0t8 0" fill="none" stroke="#3a2d24" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M28 16l4 5-4 4M38 14l4 6-4 5" fill="none" stroke="' + P.on + '" stroke-width="3" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M48 18v8" stroke="' + P.on + '" stroke-width="3" stroke-linecap="round"/>';

  I.sick = I.fever;

  I.well =
    '<circle cx="32" cy="32" r="22" fill="' + P.grnP + '"/>' +
    '<circle cx="25" cy="27" r="2.8" fill="' + P.grnD + '"/>' +
    '<circle cx="39" cy="27" r="2.8" fill="' + P.grnD + '"/>' +
    '<path d="M22 37q10 10 20 0" fill="none" stroke="' + P.grnD + '" stroke-width="3.4" stroke-linecap="round"/>' +
    '<circle cx="32" cy="32" r="22" fill="none" stroke="' + P.grn + '" stroke-width="2.6"/>';

  /* ---------- Lesson 4 and 5: the clinic and the medicine ---------- */
  I.doctor =
    '<path d="M18 38h28a10 10 0 0 1 10 10v10H8V48a10 10 0 0 1 10-10z" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<path d="M26 38h12l-6 10z" fill="' + P.bluP + '"/>' +
    head(32, 22, 13) +
    '<path d="M20 16q6 -7 12 0t12 0" fill="none" stroke="#2d2420" stroke-width="5" stroke-linecap="round"/>' +
    '<circle cx="28" cy="22" r="1.9" fill="' + P.ink + '"/><circle cx="36" cy="22" r="1.9" fill="' + P.ink + '"/>' +
    '<path d="M29 29q3 2.4 6 0" fill="none" stroke="' + P.sknD + '" stroke-width="2"/>' +
    /* the stethoscope: what makes this a doctor and not a person */
    '<path d="M26 39v8a8 8 0 0 0 14 5" fill="none" stroke="' + P.ink + '" stroke-width="2.6" stroke-linecap="round"/>' +
    '<circle cx="42" cy="53" r="4.6" fill="' + P.gry + '" stroke="' + P.ink + '" stroke-width="2.2"/>';

  I.nurse =
    '<path d="M18 38h28a10 10 0 0 1 10 10v10H8V48a10 10 0 0 1 10-10z" fill="' + P.bluP + '" stroke="' + P.blu + '" stroke-width="2"/>' +
    head(32, 22, 13) +
    '<path d="M18 17q7 -8 14 0t14 0" fill="none" stroke="#4a3328" stroke-width="5" stroke-linecap="round"/>' +
    '<rect x="24" y="5" width="16" height="11" rx="2.6" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<path d="M32 7.5v6M29 10.5h6" stroke="' + P.red + '" stroke-width="2.8" stroke-linecap="round"/>' +
    '<circle cx="28" cy="23" r="1.9" fill="' + P.ink + '"/><circle cx="36" cy="23" r="1.9" fill="' + P.ink + '"/>' +
    '<path d="M29 30q3 2.4 6 0" fill="none" stroke="' + P.sknD + '" stroke-width="2"/>';

  I.clinic =
    '<path d="M6 28L32 8l26 20v28H6z" fill="' + P.crm + '" stroke="' + P.sknD + '" stroke-width="2.6"/>' +
    '<rect x="24" y="38" width="16" height="18" fill="' + P.bluD + '"/>' +
    '<rect x="12" y="32" width="10" height="9" rx="2" fill="' + P.bluP + '"/>' +
    '<rect x="42" y="32" width="10" height="9" rx="2" fill="' + P.bluP + '"/>' +
    '<path d="M32 16v12M26 22h12" stroke="' + P.red + '" stroke-width="5" stroke-linecap="round"/>';

  I.appointment =
    '<rect x="8" y="12" width="48" height="44" rx="5" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.6"/>' +
    '<rect x="8" y="12" width="48" height="11" rx="5" fill="' + P.red + '"/>' +
    '<path d="M19 8v10M45 8v10" stroke="' + P.redD + '" stroke-width="4.4" stroke-linecap="round"/>' +
    '<g fill="' + P.gry + '"><rect x="15" y="29" width="8" height="7" rx="2"/>' +
    '<rect x="28" y="29" width="8" height="7" rx="2"/><rect x="41" y="29" width="8" height="7" rx="2"/>' +
    '<rect x="15" y="41" width="8" height="7" rx="2"/><rect x="41" y="41" width="8" height="7" rx="2"/></g>' +
    '<rect x="27" y="40" width="10" height="9" rx="2" fill="' + P.grnP + '"/>' +
    '<path d="M29 45l2.4 2.6 5-5.4" fill="none" stroke="' + P.grnD + '" stroke-width="2.8" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';
  I.calendar = I.appointment;

  I.clock =
    '<circle cx="32" cy="33" r="23" fill="' + P.wht + '" stroke="' + P.ink + '" stroke-width="3"/>' +
    '<circle cx="32" cy="33" r="18" fill="none" stroke="' + P.gry + '" stroke-width="1.6"/>' +
    '<path d="M32 33V19M32 33h10" stroke="' + P.ink + '" stroke-width="3.4" stroke-linecap="round"/>' +
    '<circle cx="32" cy="33" r="2.6" fill="' + P.red + '"/>' +
    '<path d="M32 10v-4M14 18l-3-3M50 18l3-3" stroke="' + P.ink + '" stroke-width="3" stroke-linecap="round"/>';
  I.hours = I.clock;

  I.phone =
    '<rect x="18" y="4" width="28" height="56" rx="6" fill="' + P.ink + '"/>' +
    '<rect x="21" y="11" width="22" height="40" rx="2" fill="' + P.bluP + '"/>' +
    '<circle cx="32" cy="56" r="2.6" fill="' + P.gry + '"/>' +
    '<rect x="28" y="7" width="8" height="2" rx="1" fill="' + P.gry + '"/>' +
    '<path d="M25 20h14M25 27h14M25 34h9" stroke="' + P.bluD + '" stroke-width="2.6" stroke-linecap="round"/>' +
    '<circle cx="36" cy="42" r="5" fill="' + P.grn + '"/>' +
    '<path d="M34 40l4 2-4 2z" fill="' + P.wht + '"/>';

  I.thermometer =
    '<g transform="translate(24,6) rotate(10)">' +
    '<rect x="0" y="0" width="10" height="42" rx="5" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.4"/>' +
    '<rect x="3.4" y="12" width="3.2" height="28" fill="' + P.red + '"/>' +
    '<circle cx="5" cy="46" r="8" fill="' + P.red + '"/>' +
    '<path d="M11 10h5M11 16h4M11 22h5M11 28h4" stroke="' + P.gryD + '" stroke-width="1.8" stroke-linecap="round"/>' +
    '</g>';

  I.medicine =
    '<rect x="16" y="22" width="32" height="34" rx="5" fill="' + P.grn + '" stroke="' + P.grnD + '" stroke-width="2.4"/>' +
    '<rect x="22" y="10" width="20" height="12" rx="3" fill="' + P.gryD + '"/>' +
    '<rect x="20" y="31" width="24" height="17" rx="3" fill="' + P.wht + '"/>' +
    '<path d="M24 36h16M24 41h16M24 46h10" stroke="' + P.gryD + '" stroke-width="2" stroke-linecap="round"/>' +
    '<path d="M32 24v0" stroke="' + P.wht + '" stroke-width="0"/>';

  I.bottle =
    '<rect x="20" y="20" width="24" height="36" rx="5" fill="' + P.org + '" stroke="' + P.orgD + '" stroke-width="2.4"/>' +
    '<rect x="25" y="9" width="14" height="11" rx="2.6" fill="' + P.gryD + '"/>' +
    '<rect x="24" y="29" width="16" height="19" rx="2.6" fill="' + P.wht + '"/>' +
    '<path d="M27 35h10M27 40h10M27 45h6" stroke="' + P.orgD + '" stroke-width="2" stroke-linecap="round"/>';

  I.label =
    '<path d="M12 10h30l10 10v34H12z" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.6"/>' +
    '<path d="M42 10v10h10" fill="none" stroke="' + P.gryD + '" stroke-width="2.6"/>' +
    '<path d="M18 26h20M18 33h26M18 40h26M18 47h16" stroke="' + P.bluD + '" stroke-width="2.6" stroke-linecap="round"/>';

  I.tablet =
    '<circle cx="32" cy="32" r="19" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.8"/>' +
    '<path d="M19 32h26" stroke="' + P.gryD + '" stroke-width="2.6"/>' +
    '<path d="M22 24a19 19 0 0 1 9-6" fill="none" stroke="' + P.gry + '" stroke-width="3.4" stroke-linecap="round"/>';

  I.pill =
    '<g transform="rotate(-38 32 32)">' +
    '<rect x="10" y="24" width="44" height="17" rx="8.5" fill="' + P.red + '"/>' +
    '<path d="M32 24h14a8.5 8.5 0 0 1 0 17H32z" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="1.6"/>' +
    '<rect x="10" y="24" width="44" height="17" rx="8.5" fill="none" stroke="' + P.redD + '" stroke-width="2"/></g>';

  I.teaspoon =
    '<g transform="rotate(-28 32 32)">' +
    '<ellipse cx="32" cy="22" rx="9" ry="11" fill="' + P.gry + '" stroke="' + P.gryD + '" stroke-width="2.2"/>' +
    '<ellipse cx="32" cy="22" rx="5.4" ry="7" fill="' + P.wht + '"/>' +
    '<rect x="29.4" y="32" width="5.2" height="24" rx="2.6" fill="' + P.gry + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '</g>' +
    '<text x="32" y="59" font-family="Segoe UI,Arial" font-size="13" font-weight="800" fill="' + P.ink +
    '" text-anchor="middle">tsp</text>';

  I.tablespoon =
    '<g transform="rotate(-28 32 32)">' +
    '<ellipse cx="32" cy="20" rx="13" ry="15" fill="' + P.gry + '" stroke="' + P.gryD + '" stroke-width="2.2"/>' +
    '<ellipse cx="32" cy="20" rx="8.4" ry="10" fill="' + P.wht + '"/>' +
    '<rect x="29.4" y="34" width="5.2" height="22" rx="2.6" fill="' + P.gry + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '</g>' +
    '<text x="32" y="59" font-family="Segoe UI,Arial" font-size="13" font-weight="800" fill="' + P.ink +
    '" text-anchor="middle">tbs</text>';

  I.tissue =
    '<path d="M10 28h44v26a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4z" fill="' + P.blu + '" stroke="' + P.bluD + '" stroke-width="2.4"/>' +
    '<path d="M22 28h20v4H22z" fill="' + P.bluD + '"/>' +
    '<path d="M26 28l6-20 8 6 6-4-4 18z" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<path d="M16 46h32" stroke="' + P.bluD + '" stroke-width="2.4" stroke-linecap="round"/>';

  I.bed =
    '<path d="M4 24v30M60 36v18" stroke="' + P.sknD + '" stroke-width="5" stroke-linecap="round"/>' +
    '<rect x="4" y="36" width="56" height="12" rx="4" fill="' + P.blu + '" stroke="' + P.bluD + '" stroke-width="2.2"/>' +
    '<rect x="9" y="27" width="18" height="11" rx="4" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.2"/>' +
    '<path d="M4 24h6v14H4z" fill="' + P.sknD + '"/>';

  I.email =
    '<rect x="6" y="16" width="52" height="34" rx="5" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.6"/>' +
    '<path d="M8 19l24 18 24-18" fill="none" stroke="' + P.bluD + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M8 48l17-14M56 48L39 34" fill="none" stroke="' + P.gry + '" stroke-width="2.4"/>';

  I.form =
    '<rect x="12" y="8" width="40" height="50" rx="5" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.6"/>' +
    '<rect x="23" y="4" width="18" height="9" rx="3" fill="' + P.gryD + '"/>' +
    '<path d="M19 24h26M19 32h26M19 40h16" stroke="' + P.bluD + '" stroke-width="2.6" stroke-linecap="round"/>' +
    '<path d="M19 48l3 3 6-7" fill="none" stroke="' + P.grnD + '" stroke-width="3" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  I.water =
    '<path d="M18 16h28l-4 40a4 4 0 0 1-4 4H26a4 4 0 0 1-4-4z" fill="' + P.bluP + '" stroke="' + P.bluD + '" stroke-width="2.4"/>' +
    '<path d="M20 32h24l-2.6 24a4 4 0 0 1-4 4H26.6a4 4 0 0 1-4-4z" fill="' + P.blu + '"/>';

  I.check =
    '<circle cx="32" cy="32" r="22" fill="' + P.grnP + '" stroke="' + P.grnD + '" stroke-width="2.6"/>' +
    '<path d="M22 33l7 8 14-17" fill="none" stroke="' + P.grnD + '" stroke-width="5" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  I.work =
    '<rect x="8" y="22" width="48" height="30" rx="5" fill="' + P.sknD + '" stroke="#6d4526" stroke-width="2.4"/>' +
    '<path d="M24 22v-5a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v5" fill="none" stroke="#6d4526" stroke-width="3.4"/>' +
    '<path d="M8 34h48" stroke="#6d4526" stroke-width="2.4"/>' +
    '<rect x="27" y="30" width="10" height="8" rx="2" fill="' + P.yel + '"/>';

  I.home =
    '<path d="M6 30L32 9l26 21v26H6z" fill="' + P.crm + '" stroke="' + P.sknD + '" stroke-width="2.6"/>' +
    '<rect x="26" y="38" width="12" height="18" rx="2" fill="' + P.sknD + '"/>' +
    '<rect x="13" y="34" width="9" height="9" rx="2" fill="' + P.bluP + '"/>' +
    '<rect x="42" y="34" width="9" height="9" rx="2" fill="' + P.bluP + '"/>';

  I.question =
    '<circle cx="32" cy="32" r="22" fill="' + P.gry + '"/>' +
    '<path d="M25 25a7 7 0 1 1 9 7v4" fill="none" stroke="' + P.ink + '" stroke-width="4.4" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<circle cx="34" cy="44" r="2.8" fill="' + P.ink + '"/>';

  /* ---------- singular / plural and spoken-form aliases ----------
     The keyword card looks words up exactly as the speaker said them,
     so both forms must resolve to a drawing. */
  var ALIAS = {
    eyes: 'eye', ears: 'ear', arms: 'arm', hands: 'hand', legs: 'leg',
    feet: 'foot', teeth: 'tooth', heads: 'head', noses: 'nose',
    headaches: 'headache', earaches: 'earache', toothaches: 'toothache',
    stomachaches: 'stomachache', backaches: 'backache', colds: 'cold',
    coughs: 'cough', fevers: 'fever', tablets: 'tablet', pills: 'pill',
    bottles: 'bottle', labels: 'label', teaspoons: 'teaspoon',
    tablespoons: 'tablespoon', appointments: 'appointment', doctors: 'doctor',
    nurses: 'nurse', tsp: 'teaspoon', tbs: 'tablespoon', throat: 'sorethroat',
    sore: 'sorethroat', ache: 'headache', hurt: 'headache', matter: 'question',
    days: 'calendar', day: 'calendar', times: 'clock', hour: 'clock',
    temperature: 'thermometer', rest: 'bed', healthy: 'well', better: 'well'
  };
  Object.keys(ALIAS).forEach(function (k) { if (!I[k] && I[ALIAS[k]]) I[k] = I[ALIAS[k]]; });

  /* ---------- helpers ---------- */
  function svg(name, size, cls, label) {
    var body = I[name] || I.question;
    return '<svg class="ico ' + (cls || '') + '" viewBox="0 0 64 64" width="' + (size || 40) +
      '" height="' + (size || 40) + '" role="img" aria-label="' + (label || name) + '">' + body + '</svg>';
  }
  function has(name) { return Object.prototype.hasOwnProperty.call(I, name); }

  return { raw: I, svg: svg, has: has, palette: P };
})();
