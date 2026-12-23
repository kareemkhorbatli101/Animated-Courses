/* ============================================================
   English for Doctors - art-med.js

   Written for this book (tools/efp/books/med1/assets/art-med.js) and
   copied into the course by tools/efp/lift.py --book med1. Not generated,
   not shared: the course owns it.

   The three rooms of Nawras General Hospital that Book 1's conversations
   happen in. This list is the WHOLE of the truth as of the finished
   book: every scene of units 1-10 and of the exit task was counted to
   write it. The line for `station` used to say "units 2, 6, 10", and
   unit 2's scenes had been repointed to the bay long before - a
   declaration rots the moment a scene moves, and nothing in the build
   checks it. (Book 2's art file carries the same note, for the same
   reason: it had rotted there too.)

     bay       a Ward 4 bay - a bed, its curtain, the panel, a team board
               units 1, 2, 3, 4, 5, 6, 7, 9, 10 - every unit but 8
     station   the Ward 4 nurses' station - Qirtas, the obs rack,
               and the plastic wallet that is Sister Ghada's folder
               units 6 and 10, and the exit task's handover
     phone     a call: Ward 4 at night on the left (side "in"),
               the medical admissions unit on the right (side "out")      unit 8

   Every room keeps the bands the pharmacy rooms use - floor line at
   y=592, furniture 560-680, foreground from y=690 - because web.py stands
   every actor at at[1]=0.52. Anything a room must SAY is drawn above
   y~480: below that, somebody is standing in front of it.

   No figure here carries a product name, a price or a date, and nothing
   on a board answers an exercise: the bay's board names the bay and the
   bed and nothing else.

   This file leaves the shared engine untouched: it WRAPS EFDOC1.art.set.
   ============================================================ */
(function (w) {
  'use strict';
  var NS = w.EFDOC1 = w.EFDOC1 || {};
  var A = NS.art;
  if (!A || typeof A.set !== 'function') {
    NS.artMedSetsError = 'art.js did not load, or no longer exposes set()';
    return;
  }

  /* ---------- tiny helpers, private ---------- */
  function svg(vb, body) {
    return '<svg viewBox="' + vb + '" xmlns="http://www.w3.org/2000/svg" ' +
      'preserveAspectRatio="xMidYMid slice" aria-hidden="true">' + body + '</svg>';
  }
  function r(x, y, wd, h, fill, rad) {
    return '<rect x="' + x + '" y="' + y + '" width="' + wd + '" height="' + h +
      '" fill="' + fill + '"' + (rad ? ' rx="' + rad + '"' : '') + '/>';
  }
  function c(cx, cy, rr, fill) {
    return '<circle cx="' + cx + '" cy="' + cy + '" r="' + rr + '" fill="' + fill + '"/>';
  }
  function p(d, fill, extra) {
    return '<path d="' + d + '" fill="' + (fill || 'none') + '"' + (extra || '') + '/>';
  }
  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }
  function t(x, y, s, txt, fill, anchor, weight) {
    return '<text x="' + x + '" y="' + y + '" font-size="' + s + '" fill="' + (fill || '#fff') +
      '" font-family="Segoe UI,system-ui,sans-serif" font-weight="' + (weight || 600) +
      '" text-anchor="' + (anchor || 'start') + '">' + esc(txt) + '</text>';
  }
  function stroke(w2, col) { return ' stroke="' + col + '" stroke-width="' + w2 + '"'; }
  function out(x, y, wd, h, col, w2, rad) {
    return '<rect x="' + x + '" y="' + y + '" width="' + wd + '" height="' + h +
      '" fill="none"' + (rad ? ' rx="' + rad + '"' : '') + stroke(w2, col) + '/>';
  }

  /* Nawras General's colours: a calm hospital blue-grey, white, the teal of
     the hospital's own mark, and one warm accent for the things that matter */
  var WALL = '#e9f0f4', WALL2 = '#dbe4ea', WHITE = '#fbfdfe';
  var NAVY = '#1f4e6e', TEAL = '#0b5f6b', STEEL = '#8e9aa4', SLATE = '#3b4650';
  var GLASS = '#cfe6f2', CURT = '#a9c9d6', CURT2 = '#8fb3c2', RED = '#b5404a';

  /* THE HOSPITAL'S MARK: a teal rounded square with a white wave - Nawras is
     a coastal hospital. A mark, not a cross: the series names no real body. */
  function mark(x, y, s) {
    return r(x, y, s, s, TEAL, s * 0.2) +
      p('M ' + (x + s * 0.16) + ' ' + (y + s * 0.6) + ' q ' + (s * 0.17) + ' ' + (-s * 0.24) + ' ' +
        (s * 0.34) + ' 0 t ' + (s * 0.34) + ' 0', 'none', stroke(s * 0.1, WHITE) + ' stroke-linecap="round"');
  }

  /* A WALL CLOCK at a stated time - the night call happens at 03:04 */
  function clock(cx, cy, rr, hh, mm, face, rim) {
    var a = (mm / 60) * 2 * Math.PI, b = ((hh % 12) / 12 + mm / 720) * 2 * Math.PI;
    var s = c(cx, cy, rr, face || WHITE) + '<circle cx="' + cx + '" cy="' + cy + '" r="' + rr +
      '" fill="none"' + stroke(rr * 0.14, rim || NAVY) + '/>';
    for (var i = 0; i < 12; i++) {
      var q = i / 12 * 2 * Math.PI;
      s += c(cx + Math.sin(q) * rr * 0.78, cy - Math.cos(q) * rr * 0.78, rr * 0.05, SLATE);
    }
    s += p('M ' + cx + ' ' + cy + ' L ' + (cx + Math.sin(b) * rr * 0.5) + ' ' + (cy - Math.cos(b) * rr * 0.5),
      'none', stroke(rr * 0.12, SLATE) + ' stroke-linecap="round"');
    s += p('M ' + cx + ' ' + cy + ' L ' + (cx + Math.sin(a) * rr * 0.72) + ' ' + (cy - Math.cos(a) * rr * 0.72),
      'none', stroke(rr * 0.07, SLATE) + ' stroke-linecap="round"');
    return s;
  }

  /* THE BED-HEAD PANEL: oxygen, suction, the call bell, the monitor */
  function panel(x, y, wd) {
    var s = r(x, y, wd, 180, '#f4f8fa', 6) + out(x, y, wd, 180, '#aebcc6', 6, 6);
    s += r(x, y, wd, 28, '#9fb0bc', 4);
    s += c(x + 62, y + 92, 22, WHITE) + out(x + 40, y + 70, 44, 44, '#4a86b8', 6, 22);
    s += t(x + 62, y + 99, 15, 'O2', '#2f6490', 'middle', 800);
    s += c(x + 136, y + 92, 22, WHITE) + out(x + 114, y + 70, 44, 44, '#7d8b96', 6, 22);
    s += r(x + 190, y + 66, 82, 50, '#e9b7bd', 5) + out(x + 190, y + 66, 82, 50, RED, 4, 5);
    s += t(x + 231, y + 98, 14, 'CALL', '#7c2b36', 'middle', 800);
    if (wd > 380) {
      s += r(x + 300, y + 60, 120, 64, '#16222b', 5);
      s += p('M ' + (x + 312) + ' ' + (y + 94) + ' h 22 l 9 -16 l 12 30 l 11 -22 l 9 8 h 34',
        'none', stroke(4, '#7ff2b0'));
    }
    return s;
  }

  /* A BED, side-on and LOW so the people at it stand in front of it */
  function bed(x, wd) {
    var s = r(x, 636, wd, 24, '#8e9eaa', 6);
    s += r(x + 16, 660, 40, 90, '#7b8a95', 4) + r(x + wd - 56, 660, 40, 90, '#7b8a95', 4);
    s += r(x + 8, 600, wd - 16, 42, '#f0f5f8', 8);
    s += p('M ' + (x + 30) + ' 600 q 54 -40 126 -2 l -8 44 h -118 Z', WHITE);
    s += r(x + 166, 596, wd - 186, 46, '#9cc0d6', 8);
    s += p('M ' + (x + 180) + ' 606 h ' + (wd - 214) + ' M ' + (x + 180) + ' 622 h ' + (wd - 214),
      'none', stroke(3, '#82aac3'));
    s += out(x, 592, wd, 68, '#9fb0bc', 4, 8);
    return s;
  }

  var MINE = {};

  /* ============================================================
     BAY - Ward 4, Bay 2, Nawras General.

     Most of the book happens at one bedside: an introduction, an
     identity check, a site pointed to, two numbers read to a nurse, an
     examination asked for, a fasting instruction, a bag of medicines on
     the bed, three relatives at once. So the bay is drawn from what the
     units name in it: the curtain (half open in unit 5's failure), the
     panel, the bay board, the chair a relative sits in, the locker a
     cloth bag of medicines is emptied onto, the observation chart.
     ============================================================ */
  MINE.bay = {
    back: function () {
      var s = r(0, 0, 1600, 900, WALL2);
      s += r(0, 0, 1600, 600, WALL);
      /* the ward sign, high on the left: who and where */
      s += r(40, 30, 560, 64, NAVY, 8);
      s += mark(54, 40, 44);
      s += t(112, 74, 25, 'NAWRAS GENERAL  ·  WARD 4', WHITE, 'start', 800);
      s += panel(60, 210, 460);
      /* the curtain rail, curtain gathered to the right of the bed space */
      s += r(40, 116, 1200, 16, '#9fb0bc', 6);
      for (var h = 0; h < 16; h++) { s += c(64 + h * 34, 124, 7, '#7f8e99'); }
      s += p('M 600 128 q 26 236 -6 464 h 200 q -34 -228 -6 -464 Z', CURT);
      for (var f = 0; f < 6; f++) {
        s += p('M ' + (612 + f * 32) + ' 132 q 18 226 -4 460', 'none', stroke(5, CURT2));
      }
      /* the window onto the sea, Marsan being a coastal city */
      s += r(880, 160, 320, 250, GLASS, 8) + out(880, 160, 320, 250, '#aebcc6', 8, 8);
      s += r(886, 300, 308, 104, '#7fb0c9');
      s += p('M 886 300 q 40 -10 80 0 t 80 0 t 80 0 t 70 0', 'none', stroke(4, '#a9d0e2'));
      s += p('M 1040 166 V 404', 'none', stroke(6, '#aebcc6'));
      /* THE TEAM BOARD. It names no bay and no bed: the room is drawn once
         and used for Bay 1, Bay 2 and Bay 3, and a board that said "BAY 2"
         was wrong in every unit set anywhere else (found in unit 2's still). */
      s += r(1260, 160, 290, 150, WHITE, 8) + out(1260, 160, 290, 150, '#aebcc6', 6, 8);
      s += r(1260, 160, 290, 44, NAVY, 4);
      s += t(1405, 192, 20, 'TODAY’S TEAM', WHITE, 'middle', 800);
      s += t(1284, 246, 16, 'doctor: ________', '#5a6772', 'start', 600);
      s += t(1284, 276, 16, 'nurse:  ________', '#5a6772', 'start', 600);
      s += clock(1405, 420, 44, 10, 10);
      /* hand gel at the bay entrance, and the floor line */
      s += r(1228, 402, 44, 96, '#bfe0e3', 6) + r(1236, 384, 28, 22, STEEL, 4);
      s += r(0, 592, 1600, 22, '#b9c6d0');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      var s = bed(70, 520);
      /* the bedside chair a relative sits on, beyond the bed's foot */
      s += r(640, 560, 120, 16, '#5f8aa3', 6) + r(650, 500, 100, 64, '#6f97ae', 8);
      s += r(648, 576, 10, 84, '#4f6b7c', 3) + r(742, 576, 10, 84, '#4f6b7c', 3);
      /* the locker, with a water jug and a folded cloth bag on it */
      s += r(800, 560, 150, 92, '#cdb79a', 6) + out(800, 560, 150, 92, '#a8906f', 4, 6);
      s += r(814, 582, 122, 12, '#a8906f', 3);
      s += p('M 818 560 V 522 q 0 -10 10 -10 h 32 q 10 0 10 10 v 38 Z', GLASS);
      s += p('M 884 560 q 4 -34 30 -36 q 26 2 30 36 Z', '#c98f6a');
      s += p('M 900 526 q 14 -18 28 0', 'none', stroke(4, '#a56f4f'));
      /* the observation chart on its clipboard, at the foot */
      s += r(1010, 540, 124, 112, '#b6a07e', 5);
      s += r(1020, 552, 104, 92, WHITE, 2);
      s += r(1046, 532, 52, 16, STEEL, 3);
      s += p('M 1030 586 h 22 l 10 -18 l 13 34 l 12 -24 l 9 8 h 22', 'none', stroke(3, RED));
      s += p('M 1030 616 h 84 M 1030 630 h 60', 'none', stroke(3, '#9fb0bc'));
      /* the computer on wheels the doctors type into Qirtas on */
      s += r(1300, 470, 170, 116, SLATE, 8) + r(1312, 482, 146, 88, '#16222b', 4);
      s += t(1385, 532, 16, 'QIRTAS', '#7fd3e6', 'middle', 800);
      s += r(1376, 586, 18, 60, '#7b8a95', 3) + r(1330, 646, 110, 10, '#7b8a95', 4);
      s += c(1340, 664, 12, '#5d6a74') + c(1430, 664, 12, '#5d6a74');
      return svg('0 0 1600 900', s);
    },
    fore: function () {
      var s = r(-20, 700, 1640, 200, '#c6d2da');
      s += r(-20, 688, 1640, 24, '#dae3e9', 8);
      for (var i = 0; i < 6; i++) {
        s += r(-20 + i * 276, 724, 262, 116, '#bccad3', 4);
        s += out(-20 + i * 276, 724, 262, 116, '#aab9c3', 3, 4);
      }
      s += r(-20, 862, 1640, 38, '#aab9c3');
      /* the bed's foot rail across the near edge */
      s += r(60, 714, 540, 18, '#8e9eaa', 8);
      s += r(104, 732, 40, 60, '#7b8a95', 4) + r(516, 732, 40, 60, '#7b8a95', 4);
      return svg('0 0 1600 900', s);
    }
  };

  /* ============================================================
     STATION - the Ward 4 nurses' station.

     Where Omar finds the second Khleif on Qirtas (unit 2), where Mr
     Bakri's wife asks Sister Ghada about a bread roll (unit 6), and where
     the folder lives (unit 10): a plastic wallet on the shelf, labelled
     in Ghada's hand. The board says which bay is which and nothing more.
     ============================================================ */
  MINE.station = {
    back: function () {
      var s = r(0, 0, 1600, 900, WALL2);
      s += r(0, 0, 1600, 600, '#eef3f6');
      s += r(40, 30, 620, 64, NAVY, 8);
      s += mark(54, 40, 44);
      s += t(112, 74, 25, 'WARD 4  ·  NURSES’ STATION', WHITE, 'start', 800);
      /* the bay board: three bays, the nurse for each - names left blank */
      s += r(60, 150, 520, 300, WHITE, 8) + out(60, 150, 520, 300, '#aebcc6', 7, 8);
      s += r(60, 150, 520, 44, '#2f6490', 4);
      s += t(320, 182, 19, 'WARD 4  ·  TODAY', WHITE, 'middle', 800);
      for (var b = 0; b < 3; b++) {
        var y = 226 + b * 70;
        s += t(84, y + 26, 22, 'BAY ' + (b + 1), '#17364f', 'start', 800);
        s += r(200, y, 350, 44, '#eef4f8', 4) + out(200, y, 350, 44, '#c6d2da', 2, 4);
        s += p('M 220 ' + (y + 28) + ' h 120 M 360 ' + (y + 28) + ' h 90', 'none', stroke(3, '#b6c4ce'));
      }
      /* the shelf: ring binders, and THE FOLDER - a red plastic wallet */
      s += r(700, 196, 420, 16, '#8a98a3', 4);
      var bc = ['#2f6f8f', '#3f7a52', '#6b5a9e', '#8a4a3c', '#2f6f8f', '#b2802c'];
      for (var k = 0; k < 6; k++) { s += r(712 + k * 48, 110, 40, 86, bc[k], 3); }
      s += r(1010, 120, 96, 76, '#d9545e', 4) + out(1010, 120, 96, 76, '#9c2f39', 3, 4);
      s += r(1018, 134, 80, 22, WHITE, 2);
      s += t(1058, 150, 12, 'GHADA', '#9c2f39', 'middle', 800);
      s += r(700, 330, 420, 16, '#8a98a3', 4);
      for (var q = 0; q < 8; q++) { s += r(712 + q * 50, 250, 42, 80, q % 2 ? '#e4ecf1' : '#d3dde4', 3); }
      s += t(910, 380, 15, 'OBSERVATION CHARTS', SLATE, 'middle', 700);
      /* the clock and the telephone on the wall */
      s += clock(1260, 210, 50, 9, 5);
      s += r(1380, 170, 110, 150, '#e2e9ee', 8) + out(1380, 170, 110, 150, '#aebcc6', 4, 8);
      s += r(1396, 196, 78, 30, SLATE, 4);
      s += p('M 1398 250 q -18 34 0 66 l 22 -6 q -12 -26 0 -52 Z', '#1d262d');
      s += r(0, 592, 1600, 22, '#bac7d1');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      /* the station counter, LOW: its top at y=640 so the people behind it
         show their shoulders and chests. At y=552 it cut every actor off at
         the chin (found in unit 6's still). Qirtas sits at the left end. */
      var s = r(60, 648, 1480, 26, '#cfd9df', 6);
      s += r(60, 674, 1480, 30, '#b8c6cf', 4);
      s += r(60, 640, 1480, 12, '#e3ebef', 5);
      s += r(70, 520, 200, 120, SLATE, 8) + r(82, 532, 176, 96, '#16222b', 4);
      s += t(170, 574, 18, 'QIRTAS', '#7fd3e6', 'middle', 800);
      s += p('M 102 596 h 130 M 102 610 h 96', 'none', stroke(4, '#3a5566'));
      s += r(155, 640, 30, 8, SLATE);
      /* papers and a pen pot, low on the counter, and the trolley at the end */
      s += r(640, 620, 180, 22, WHITE, 3) + out(640, 620, 180, 22, '#c3ccc7', 2, 3);
      s += r(880, 600, 30, 42, '#7d8b96', 4);
      s += p('M 886 600 l -6 -22 M 896 600 l 2 -26 M 904 600 l 8 -20', 'none', stroke(4, '#2f6fb0'));
      s += r(1380, 560, 160, 82, '#d4dde3', 6) + out(1380, 560, 160, 82, '#aebcc6', 4, 6);
      s += r(1394, 574, 132, 16, WHITE, 2) + r(1394, 598, 132, 12, '#eef3f6', 2);
      return svg('0 0 1600 900', s);
    },
    fore: function () {
      var s = r(-20, 700, 1640, 200, '#c6d2da');
      s += r(-20, 688, 1640, 24, '#dae3e9', 8);
      for (var i = 0; i < 6; i++) {
        s += r(-20 + i * 276, 724, 262, 116, '#bccad3', 4);
        s += out(-20 + i * 276, 724, 262, 116, '#aab9c3', 3, 4);
      }
      s += r(-20, 862, 1640, 38, '#aab9c3');
      return svg('0 0 1600 900', s);
    }
  };

  /* ============================================================
     PHONE - the night call (unit 8): two places, one line.

     Left ("in"): Ward 4 at 03:04, the lights down, a desk lamp, the
     clock - the caller is here. Right ("out"): the medical admissions
     unit's corridor, where the one doctor awake is when the call comes.
     Same seam at x=780 as the pharmacy's call rooms.
     ============================================================ */
  MINE.phone = {
    back: function () {
      /* ---- left: Ward 4 at night ---- */
      var s = r(0, 0, 780, 900, '#2b3a47');
      s += r(0, 0, 780, 600, '#3a4d5c');
      s += r(30, 30, 520, 60, '#1b3346', 8);
      s += mark(44, 38, 44);
      s += t(102, 72, 24, 'WARD 4  ·  NIGHT', '#d8e6ef', 'start', 800);
      s += clock(640, 200, 56, 3, 4, '#f3f0e4', '#1b3346');
      /* the window: dark, with the harbour lights */
      s += r(60, 150, 300, 230, '#14202b', 8) + out(60, 150, 300, 230, '#5a6b78', 8, 8);
      for (var l = 0; l < 7; l++) { s += c(90 + l * 40, 330 - (l % 3) * 8, 4, '#f2c96b'); }
      s += p('M 210 156 V 374', 'none', stroke(6, '#5a6b78'));
      /* the desk lamp's pool of light on the wall */
      s += p('M 470 300 q 120 -40 240 0 l 40 300 h -320 Z', '#4b6272');
      s += r(0, 592, 780, 22, '#2a3742');

      /* ---- right: the admissions unit corridor ---- */
      s += r(820, 0, 780, 900, '#33424f');
      s += r(820, 0, 780, 600, '#425564');
      s += r(860, 30, 680, 60, '#1b3346', 8);
      s += t(1200, 72, 23, 'MEDICAL ADMISSIONS UNIT', '#d8e6ef', 'middle', 800);
      /* corridor perspective: ceiling lights and doors */
      for (var d = 0; d < 4; d++) {
        s += r(880 + d * 170, 150, 120, 14, '#e8efc9', 4);
        s += r(900 + d * 170, 250, 96, 300, '#506676', 4) + out(900 + d * 170, 250, 96, 300, '#2c3a45', 3, 4);
        s += r(980 + d * 170, 400, 8, 26, '#b9c6d0', 3);
      }
      s += r(820, 592, 780, 22, '#2e3c48');

      /* ---- the seam ---- */
      s += r(780, 0, 40, 900, '#161c22');
      s += r(792, 0, 16, 900, '#222a31');
      s += p('M 800 206 V 700', 'none', stroke(5, '#8fa3b2') + ' stroke-dasharray="18 14"');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      /* left: the ward desk, its lamp and the handset's base */
      var s = r(40, 560, 700, 30, '#55687a', 6);
      s += r(40, 590, 700, 90, '#45576a', 4);
      s += p('M 620 560 l 30 -90 l 50 0', 'none', stroke(8, '#9aa6b0') + ' stroke-linecap="round"');
      s += p('M 680 470 l 60 -10 l -10 40 Z', '#e3c77a');
      s += r(120, 520, 140, 40, '#1d262d', 6);
      s += r(300, 524, 200, 30, '#e8e3d2', 3);
      s += p('M 316 534 h 150 M 316 546 h 110', 'none', stroke(3, '#9aa6b0'));
      /* right: a wall-mounted phone and a trolley of admission notes */
      s += r(1380, 470, 160, 96, '#5f7383', 6) + out(1380, 470, 160, 96, '#2c3a45', 4, 6);
      s += r(1396, 486, 128, 16, '#c9d3da', 2) + r(1396, 512, 128, 12, '#aebcc6', 2);
      s += c(1400, 584, 12, '#2c3a45') + c(1520, 584, 12, '#2c3a45');
      return svg('0 0 1600 900', s);
    },
    fore: function () {
      var s = r(-20, 700, 800, 200, '#3d4c59');
      s += r(-20, 688, 800, 24, '#4d5e6c', 8);
      s += r(820, 700, 800, 200, '#43535f');
      s += r(820, 688, 800, 24, '#536472', 8);
      s += r(780, 700, 40, 200, '#161c22');
      return svg('0 0 1600 900', s);
    }
  };

  /* ---------- the wrap: add our rooms, keep every room art.js has ---------- */
  var baseSet = A.set;
  var baseNames = (A.setNames || []).slice();
  A.set = function (name) {
    return MINE[name] || baseSet(name);
  };
  A.setNames = baseNames.concat(Object.keys(MINE));
  A.medSets = Object.keys(MINE);
  NS.artMedSetsError = null;
})(window);
