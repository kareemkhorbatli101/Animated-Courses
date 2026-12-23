/* ============================================================
   English for Doctors - art-med2.js

   Written for this book (tools/efp/books/med2/assets/art-med2.js) and
   copied into the course by tools/efp/lift.py --book med2. Not generated,
   not shared: the course owns it.

   The eight rooms of Nawras General that Book 2's conversations happen
   in. Three are Book 1's, redrawn here because each course owns its own
   art; five are new, because Book 2 is the book that crosses a
   department boundary.

   This list is the WHOLE of the truth as of the finished book: every
   scene of units 1-10 and of the exit task was counted to write it. An
   earlier version of this comment said unit 3 used `phone` and unit 7
   used `station`, and both had stopped being true - a declaration rots
   the moment a scene is repointed, and nothing in the build checks it.

     bay        a Ward 4 bay - bed, curtain, panel, team board    units 3, 5, 9
     station    the Ward 4 nurses' station                        unit 9, exit task B
     shortstay  the short-stay unit: a chair, a trolley nobody
                used, the referral tray                           units 1, 2, 6
     xray       X-ray room 2: the table, the tube, the lead-glass
                window, the warning light (off)                   unit 4
     wardcall   Ward 4 bay 6 (left) calls the team room (right),
                in daylight, clock at 11:20                       unit 7
     labphone   the laboratory (left) calls Ward 4 (right), by day unit 8
     door       the hospital front door: two directions of travel  unit 10
     phone      a call at NIGHT: Ward 4 left, admissions right     - NOT USED -

   `phone` is drawn at 03:04 and its header reads NIGHT. Unit 7's
   escalation happens at 11:26 and unit 8's call at 08:40, so both
   needed a daylight call room and `wardcall` was drawn for the first of
   them. The night room is kept, drawn and lifted, because a night call
   is a Book 3 event and redrawing it would cost more than keeping it -
   but no scene in this book points at it, and this line says so.

   Every room keeps the bands the pharmacy rooms use - floor line at
   y=592, furniture 560-680, foreground from y=690 - because web.py stands
   every actor at at[1]=0.52. Anything a room must SAY is drawn above
   y~480: below that, somebody is standing in front of it.

   No figure here carries a product name, a price or a date, and nothing
   on a board answers an exercise: the bay's board names the bay and the
   bed and nothing else.

   This file leaves the shared engine untouched: it WRAPS EFDOC2.art.set.
   ============================================================ */
(function (w) {
  'use strict';
  var NS = w.EFDOC2 = w.EFDOC2 || {};
  var A = NS.art;
  if (!A || typeof A.set !== 'function') {
    NS.artMed2SetsError = 'art.js did not load, or no longer exposes set()';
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


  /* ============================================================
     SHORTSTAY - the short-stay unit's assessment space.

     Book 2 opens away from the bed: a woman sitting in a chair with her
     handbag, a trolley she has not been put on, a desk with a referral
     on it. Units 1, 2 and 6 happen here - the history that slides, the
     pain with no word for it, the normal result.

     The referral tray is drawn EMPTY of writing: unit 1's trap is that
     two documents disagree about a date, and a date drawn on the wall
     would answer the exercise.
     ============================================================ */
  MINE.shortstay = {
    back: function () {
      var s = r(0, 0, 1600, 900, WALL2);
      s += r(0, 0, 1600, 600, '#eef4f7');
      s += r(40, 30, 640, 64, TEAL, 8);
      s += mark(54, 40, 44);
      s += t(112, 74, 24, 'SHORT-STAY UNIT  ·  NAWRAS', WHITE, 'start', 800);
      /* a long window with the morning in it, the blind half down */
      s += r(120, 160, 420, 260, GLASS, 8) + out(120, 160, 420, 260, '#aebcc6', 8, 8);
      s += r(126, 166, 408, 84, '#dfeaf1');
      for (var v = 0; v < 9; v++) { s += p('M 126 ' + (176 + v * 9) + ' h 408', 'none', stroke(3, '#c6d8e4')); }
      s += r(126, 330, 408, 86, '#8fc0d6');
      s += p('M 330 166 V 414', 'none', stroke(6, '#aebcc6'));
      /* the curtain track round the trolley space, curtain pushed back */
      s += r(700, 120, 620, 14, '#9fb0bc', 6);
      for (var h = 0; h < 9; h++) { s += c(718 + h * 32, 127, 6, '#7f8e99'); }
      s += p('M 1200 130 q 22 230 -4 452 h 150 q -28 -222 -4 -452 Z', CURT);
      for (var f = 0; f < 4; f++) {
        s += p('M ' + (1212 + f * 34) + ' 134 q 16 224 -4 448', 'none', stroke(5, CURT2));
      }
      /* the whiteboard: the unit's four spaces, NO names and NO times */
      /* 210 high, not 180: at 180 the fourth line sat on the bottom edge and
         the board read as broken (found by looking at the still). */
      s += r(700, 180, 440, 210, WHITE, 8) + out(700, 180, 440, 210, '#aebcc6', 6, 8);
      s += r(700, 180, 440, 42, TEAL, 4);
      s += t(920, 211, 19, 'SHORT STAY  ·  FOUR SPACES', WHITE, 'middle', 800);
      for (var b = 0; b < 4; b++) {
        s += t(724, 262 + b * 32, 16, (b + 1) + '.  ____________________', '#5a6772', 'start', 600);
      }
      s += clock(1420, 230, 46, 9, 20);
      s += r(0, 592, 1600, 22, '#b9c6d0');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      /* the patient's chair, high-backed, with arms - she sits, she is not in bed */
      var s = r(120, 560, 150, 18, '#5f8aa3', 6) + r(128, 470, 134, 96, '#6f97ae', 10);
      s += r(112, 528, 26, 14, '#4f6b7c', 4) + r(252, 528, 26, 14, '#4f6b7c', 4);
      s += r(132, 578, 12, 82, '#4f6b7c', 3) + r(246, 578, 12, 82, '#4f6b7c', 3);
      /* her handbag beside the chair - unit 1's diary comes out of it */
      s += r(300, 604, 92, 62, '#8a5f4a', 6) + out(300, 604, 92, 62, '#6a4634', 3, 6);
      s += p('M 322 604 q 24 -34 48 0', 'none', stroke(5, '#6a4634'));
      /* the empty trolley she was not put on, LOW */
      s += r(700, 600, 420, 22, '#8e9eaa', 6);
      s += r(712, 574, 396, 30, '#e8eff3', 6);
      s += r(716, 622, 26, 44, '#7b8a95', 3) + r(1078, 622, 26, 44, '#7b8a95', 3);
      s += c(726, 674, 16, '#5d6a74') + c(1092, 674, 16, '#5d6a74');
      /* the desk at the right with the referral tray and Qirtas */
      s += r(1240, 616, 320, 26, '#cfd9df', 6) + r(1240, 642, 320, 34, '#b8c6cf', 4);
      s += r(1270, 500, 180, 110, SLATE, 8) + r(1282, 512, 156, 86, '#16222b', 4);
      s += t(1360, 562, 17, 'QIRTAS', '#7fd3e6', 'middle', 800);
      s += r(1468, 580, 86, 36, '#d9dee2', 4) + out(1468, 580, 86, 36, '#aab4bb', 2, 4);
      s += r(1476, 570, 70, 14, WHITE, 2);
      return svg('0 0 1600 900', s);
    },
    fore: function () {
      var s = r(-20, 700, 1640, 200, '#c9d5dc');
      s += r(-20, 688, 1640, 24, '#dce5ea', 8);
      for (var i = 0; i < 7; i++) {
        s += r(-20 + i * 238, 724, 224, 116, '#bfcdd6', 4);
        s += out(-20 + i * 238, 724, 224, 116, '#adbcc6', 3, 4);
      }
      s += r(-20, 862, 1640, 38, '#adbcc6');
      return svg('0 0 1600 900', s);
    }
  };

  /* ============================================================
     XRAY - the X-ray room (unit 4).

     The first room in either book that is not on Ward 4. A boy who
     expects it to hurt is told what will happen, in order. So the room
     is drawn as the sequence he is about to live through: the table,
     the tube over it, the lead-glass window the radiographer stands
     behind, and the light above the door that comes on.

     The warning light is drawn OFF: it comes on during the exposure,
     and a light already on would answer 4.2's ordering question.
     ============================================================ */
  MINE.xray = {
    back: function () {
      var s = r(0, 0, 1600, 900, '#dfe7ec');
      s += r(0, 0, 1600, 600, '#e8eef2');
      /* the lead-lined wall, drawn as broad panels with their seams */
      for (var k = 0; k < 8; k++) {
        s += r(k * 200, 100, 196, 500, k % 2 ? '#e3eaef' : '#dde6eb');
        s += p('M ' + (k * 200 + 198) + ' 100 V 600', 'none', stroke(2, '#cbd6dd'));
      }
      s += r(40, 24, 560, 60, '#2f4a5c', 8);
      s += mark(54, 33, 42);
      s += t(110, 66, 23, 'X-RAY  ·  ROOM 2', WHITE, 'start', 800);
      /* the control window: lead glass, the radiographer's side beyond it */
      s += r(1120, 150, 420, 250, '#9fb6c4', 10) + out(1120, 150, 420, 250, '#6d8494', 10, 10);
      s += r(1136, 166, 388, 218, '#bcd4e0');
      s += p('M 1136 300 h 388', 'none', stroke(3, '#9fb6c4'));
      s += p('M 1330 166 V 384', 'none', stroke(5, '#9fb6c4'));
      s += r(1150, 330, 120, 54, '#16222b', 4);
      s += t(1210, 362, 14, 'CONSOLE', '#7fd3e6', 'middle', 800);
      /* The warning light, OFF. It sits between the tube column and the control
         window, NOT above the table: at x=620 the tube's column ran straight
         through it and the lamp overlapped its own text (found by looking). */
      s += r(860, 120, 220, 70, '#4a5a66', 10) + out(860, 120, 220, 70, '#36434d', 4, 10);
      s += c(916, 155, 22, '#6e7d88') + out(916, 133, 44, 44, '#55636d', 3, 22);
      s += t(1060, 162, 17, 'X-RAYS ON', '#9fb0bc', 'end', 800);
      /* the lead apron on its hook, and the safety notice with no words */
      s += r(180, 170, 110, 160, '#5c6f80', 10) + out(180, 170, 110, 160, '#41505d', 4, 10);
      s += p('M 206 170 q 29 -26 58 0', 'none', stroke(6, '#41505d'));
      s += r(330, 190, 120, 150, WHITE, 6) + out(330, 190, 120, 150, '#aebcc6', 4, 6);
      s += p('M 352 226 h 76 M 352 252 h 76 M 352 278 h 54', 'none', stroke(4, '#c3ccd3'));
      s += r(0, 592, 1600, 22, '#b4c2cc');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      /* the table, LOW and long, with its cassette tray under it */
      var s = r(300, 600, 700, 26, '#eef3f6', 6) + out(300, 600, 700, 26, '#c3ccd3', 3, 6);
      s += r(300, 626, 700, 22, '#aab8c2', 4);
      s += r(380, 648, 30, 90, '#8e9eaa', 4) + r(890, 648, 30, 90, '#8e9eaa', 4);
      s += r(470, 638, 320, 14, '#8696a2', 3);
      /* the tube on its column, swung over the table - the thing he is afraid of */
      s += r(620, 150, 34, 300, '#aab8c2', 6);
      s += r(540, 440, 200, 30, '#9aa9b4', 8);
      s += r(576, 470, 128, 72, '#7e8f9c', 8) + out(576, 470, 128, 72, '#5d6d79', 4, 8);
      s += r(606, 542, 68, 22, '#5d6d79', 4);
      s += p('M 640 564 l -56 40 h 112 Z', '#cfe0ea');
      /* the small step the patient uses, and a chair for his father */
      s += r(1040, 636, 130, 22, '#b8c6cf', 4) + r(1052, 658, 106, 20, '#9fb0bc', 3);
      s += r(1250, 566, 120, 16, '#5f8aa3', 6) + r(1258, 506, 104, 64, '#6f97ae', 8);
      s += r(1256, 582, 10, 80, '#4f6b7c', 3) + r(1352, 582, 10, 80, '#4f6b7c', 3);
      return svg('0 0 1600 900', s);
    },
    fore: function () {
      var s = r(-20, 700, 1640, 200, '#c2cfd8');
      s += r(-20, 688, 1640, 24, '#d6e0e6', 8);
      for (var i = 0; i < 5; i++) {
        s += r(-20 + i * 332, 724, 318, 116, '#b7c5cf', 4);
        s += out(-20 + i * 332, 724, 318, 116, '#a5b5c0', 3, 4);
      }
      s += r(-20, 862, 1640, 38, '#a5b5c0');
      return svg('0 0 1600 900', s);
    }
  };

  /* ============================================================
     WARDCALL - the ward calls a doctor, in daylight (unit 7).

     PHONE is drawn at 03:04 and SAYS SO: its left header reads
     "WARD 4 · NIGHT" and its window is dark. Unit 7's call is made at
     11:26 on a Tuesday morning, so PHONE would have put a true lesson in
     a room that contradicts it - the kind of thing no gate can see and a
     learner notices immediately. This room is the same call at the same
     seam, by day.

     Left ("in"): the bay at 11:20 - the bed, the head panel, the
     observation folder on its hook, and the wall telephone. Three people
     stand here: the doctor on the telephone, the nurse with the chart,
     and the patient the call is about, who is awake. Right ("out"): the
     medical team room, where whoever is carrying the escalation bleep
     answers it.

     NOTHING ON THE OBSERVATION FOLDER IS LEGIBLE. The whole of part 5 is
     a learner working out that the rows are in the order they were
     written; a readable chart on the wall would answer it from the
     scene. It is drawn as a closed folder on a hook.
     ============================================================ */
  MINE.wardcall = {
    back: function () {
      /* ---- left: Ward 4, bay 6, late morning ---- */
      var s = r(0, 0, 780, 900, WALL2);
      s += r(0, 0, 780, 600, WALL);
      s += r(30, 26, 560, 58, NAVY, 8);
      s += mark(44, 34, 42);
      s += t(100, 66, 22, 'WARD 4  ·  BAY 6', WHITE, 'start', 800);
      /* the window, with daylight in it - the opposite of PHONE's */
      s += r(60, 150, 300, 230, GLASS, 8) + out(60, 150, 300, 230, '#aebcc6', 8, 8);
      s += p('M 210 156 V 374 M 66 266 H 354', 'none', stroke(6, '#aebcc6'));
      s += p('M 72 330 q 70 -46 140 -10 t 140 -26 l 0 60 h -280 Z', '#bcd6c8');
      /* 11:20, and it has to be READABLE: this unit is about two clock times,
         so a clock the bed-head panel covers is worse than no clock. It sits
         in the gap between the window and the panel, and the panel starts at
         460 to leave it (found by looking at the still). */
      s += clock(400, 192, 38, 11, 20);
      s += panel(460, 180, 280);
      s += r(0, 592, 780, 22, '#b9c6d0');

      /* ---- right: the medical team room ---- */
      s += r(820, 0, 780, 900, '#dfe7e4');
      s += r(820, 0, 780, 600, '#ebf2ef');
      s += r(860, 26, 620, 58, TEAL, 8);
      s += t(1170, 66, 22, 'MEDICAL TEAM ROOM', WHITE, 'middle', 800);
      /* the take list on the wall: ruled, and with no words on it */
      s += r(900, 150, 340, 300, WHITE, 8) + out(900, 150, 340, 300, '#aebcc6', 6, 8);
      s += r(900, 150, 340, 42, '#5b8f92', 4);
      for (var k = 0; k < 7; k++) {
        s += p('M 928 ' + (224 + k * 32) + ' h 284', 'none', stroke(3, '#cdd8da'));
        s += r(928, (212 + k * 32), 60, 14, '#dbe6e8', 3);
      }
      /* a second window, and the wall telephone the bleep is answered beside */
      s += r(1300, 150, 230, 210, GLASS, 8) + out(1300, 150, 230, 210, '#aebcc6', 7, 8);
      s += p('M 1415 156 V 354', 'none', stroke(5, '#aebcc6'));
      s += r(1330, 430, 120, 150, '#e2e9ee', 8) + out(1330, 430, 120, 150, '#aebcc6', 5, 8);
      s += r(1348, 458, 84, 30, SLATE, 4);
      s += p('M 1350 514 q -18 34 0 66 l 24 -8 q -12 -26 0 -50 Z', '#1d262d');
      s += r(820, 592, 780, 22, '#b3c2c6');

      /* ---- the seam, at PHONE's x=780 so a side lands in the same place ---- */
      s += r(780, 0, 40, 900, '#2f3b43');
      s += r(792, 0, 16, 900, '#44535d');
      s += p('M 800 206 V 700', 'none', stroke(5, '#9fb6c4') + ' stroke-dasharray="18 14"');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      /* left: the bed, and the observation folder on its hook - CLOSED */
      var s = r(60, 560, 560, 36, '#cfdbe2', 6) + out(60, 560, 560, 36, '#aebcc6', 4, 6);
      s += r(60, 596, 560, 84, '#b8c6cf', 4);
      s += r(96, 520, 190, 46, WHITE, 8) + out(96, 520, 190, 46, '#c3ccd3', 3, 8);
      s += r(640, 470, 92, 120, '#e8ddc6', 4) + out(640, 470, 92, 120, '#b9a97f', 4, 4);
      s += r(652, 482, 68, 12, '#cbbd97', 2);
      s += p('M 686 452 q 0 -26 0 -34', 'none', stroke(6, STEEL) + ' stroke-linecap="round"');
      s += r(300, 536, 180, 28, '#dbe4ea', 3);
      /* right: the desk, a screen with its back to us, a mug */
      s += r(900, 560, 420, 30, '#dfe7e4', 6) + out(900, 560, 420, 30, '#b6c4c0', 4, 6);
      s += r(900, 590, 420, 90, '#cbd7d3', 4);
      s += r(980, 460, 190, 100, '#9fb0bc', 6) + out(980, 460, 190, 100, '#6f8089', 4, 6);
      s += r(1050, 560, 50, 18, '#8e9aa4', 2);
      s += c(1250, 540, 20, WHITE) + out(1230, 520, 40, 40, '#b6c4c0', 4, 20);
      return svg('0 0 1600 900', s);
    },
    fore: function () {
      var s = r(-20, 700, 800, 200, '#c6d2da');
      s += r(-20, 688, 800, 24, '#dae3e9', 8);
      s += r(820, 700, 800, 200, '#c8d4d0');
      s += r(820, 688, 800, 24, '#dce5e2', 8);
      s += r(780, 700, 40, 200, '#9aa8b0');
      return svg('0 0 1600 900', s);
    }
  };

  /* ============================================================
     LABPHONE - the laboratory calls the ward (unit 8).

     Left ("in"): the laboratory bench in daylight - analysers, a rack
     of samples, the printed report nobody on the ward can see. Right
     ("out"): the Ward 4 corridor at twenty to nine, the wall telephone,
     a bay open behind it.

     This is the book's second split room and it keeps PHONE's seam at
     x=780, so an actor placed on a side lands in the same place in both.
     The report on the bench is drawn FACE DOWN: unit 8's withheld fact
     is a comment on it, and a readable report would give it away.
     ============================================================ */
  MINE.labphone = {
    back: function () {
      /* ---- left: the laboratory ----
         Cooler and greener than the ward, on purpose. At the ward's own
         blue-grey the two halves read as one room with a line down it, and
         the whole point of this set is that the two speakers are in different
         places (found by looking at the still). */
      var s = r(0, 0, 780, 900, '#dceae7');
      s += r(0, 0, 780, 600, '#e8f3f0');
      s += r(30, 26, 560, 58, '#275c5f', 8);
      s += mark(44, 34, 42);
      s += t(100, 66, 22, 'LABORATORY  ·  BIOCHEMISTRY', WHITE, 'start', 800);
      /* two analysers against the wall, with their small status lights */
      s += r(60, 150, 290, 280, '#dbe5e8', 8) + out(60, 150, 290, 280, '#a8b8bc', 6, 8);
      s += r(60, 150, 290, 40, '#5b8f92', 4);
      s += r(84, 212, 160, 96, '#16222b', 4);
      s += p('M 100 272 h 30 l 12 -24 l 14 40 l 13 -30 l 10 14 h 50', 'none', stroke(3, '#7ff2b0'));
      s += c(300, 240, 11, '#6fd39a') + c(300, 276, 11, '#e0b85c');
      s += r(400, 150, 250, 280, '#dbe5e8', 8) + out(400, 150, 250, 280, '#a8b8bc', 6, 8);
      s += r(400, 150, 250, 40, '#5b8f92', 4);
      for (var g = 0; g < 4; g++) {
        s += r(424, 214 + g * 48, 200, 32, '#eef4f5', 3) + out(424, 214 + g * 48, 200, 32, '#c2cfd2', 2, 3);
      }
      s += clock(710, 180, 44, 8, 40);
      s += r(0, 592, 780, 22, '#b3c2c6');

      /* ---- right: the Ward 4 corridor, twenty to nine ---- */
      s += r(820, 0, 780, 900, WALL2);
      s += r(820, 0, 780, 600, WALL);
      s += r(860, 26, 600, 58, NAVY, 8);
      s += t(1160, 66, 22, 'WARD 4  ·  CORRIDOR', WHITE, 'middle', 800);
      /* the wall telephone, and an open bay beyond it */
      s += r(880, 180, 130, 180, '#e2e9ee', 8) + out(880, 180, 130, 180, '#aebcc6', 5, 8);
      s += r(900, 212, 90, 34, SLATE, 4);
      s += p('M 902 272 q -20 38 0 74 l 26 -8 q -14 -30 0 -58 Z', '#1d262d');
      s += r(1090, 150, 330, 300, '#d7e3ea', 8) + out(1090, 150, 330, 300, '#aebcc6', 6, 8);
      s += p('M 1120 190 q 24 212 -4 254', 'none', stroke(26, CURT));
      s += r(1180, 210, 210, 150, WHITE, 6) + out(1180, 210, 210, 150, '#c3ccd3', 4, 6);
      s += t(1285, 250, 17, 'BAY 1', '#8e9aa4', 'middle', 800);
      s += r(820, 592, 780, 22, '#b9c6d0');

      /* ---- the seam. Dark, like PHONE's: a pale seam between two pale
         rooms disappeared altogether (found by looking at the still). ---- */
      s += r(780, 0, 40, 900, '#2f3b43');
      s += r(792, 0, 16, 900, '#44535d');
      s += p('M 800 206 V 700', 'none', stroke(5, '#9fb6c4') + ' stroke-dasharray="18 14"');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      /* left: the bench, LOW, with a sample rack and the report FACE DOWN */
      var s = r(40, 620, 700, 26, '#e6edef', 6) + out(40, 620, 700, 26, '#bccbcf', 3, 6);
      s += r(40, 646, 700, 32, '#c7d4d8', 4);
      s += r(120, 560, 190, 60, '#cfdbdf', 5) + out(120, 560, 190, 60, '#a8b8bc', 3, 5);
      for (var k = 0; k < 6; k++) {
        s += r(134 + k * 29, 530, 18, 58, k % 3 === 0 ? '#c0526a' : '#d8b24e', 3);
        s += r(134 + k * 29, 524, 18, 12, '#5f6c72', 2);
      }
      /* The printed report, turned over: a manila back, a staple, nothing
         readable. White on a white bench, it vanished entirely; it has to be
         SEEN and not read, because unit 9.1 asks a learner to name the thing
         nobody turned over (found by looking). */
      s += r(420, 574, 170, 48, '#e8ddc6', 2) + out(420, 574, 170, 48, '#b9a97f', 3, 2);
      s += r(432, 582, 16, 5, '#7e8f9c', 1);
      s += p('M 590 574 l -22 0 l 22 22 Z', '#d2c4a6');
      s += r(640, 566, 80, 54, '#16222b', 5);
      s += t(680, 598, 13, 'LIS', '#7fd3e6', 'middle', 800);

      /* right: the notes trolley under the telephone */
      s += r(860, 560, 180, 90, '#d4dde3', 6) + out(860, 560, 180, 90, '#aebcc6', 4, 6);
      s += r(876, 576, 148, 18, WHITE, 2) + r(876, 602, 148, 14, '#eef3f6', 2);
      s += c(880, 666, 13, '#8e9aa4') + c(1020, 666, 13, '#8e9aa4');
      s += r(1300, 600, 240, 24, '#cfd9df', 6) + r(1300, 624, 240, 30, '#b8c6cf', 4);
      return svg('0 0 1600 900', s);
    },
    fore: function () {
      var s = r(-20, 700, 800, 200, '#c4d1d4');
      s += r(-20, 688, 800, 24, '#d8e2e4', 8);
      s += r(820, 700, 800, 200, '#c6d2da');
      s += r(820, 688, 800, 24, '#dae3e9', 8);
      s += r(780, 700, 40, 200, '#9aa8b0');
      return svg('0 0 1600 900', s);
    }
  };

  /* ============================================================
     DOOR - the hospital's front door (unit 10).

     The last room in the book, and the only one with two directions of
     travel in it: a woman going home with a sheet in her bag, and a man
     arriving for the fourth time. The doors, the reception desk, the
     chairs people wait in, and the daylight outside.

     The sheet itself is NOT drawn on any surface here: unit 10's whole
     task is to write it, and a legible sheet on the desk would be its
     answer. The wheelchair is drawn EMPTY.
     ============================================================ */
  MINE.door = {
    back: function () {
      var s = r(0, 0, 1600, 900, WALL2);
      s += r(0, 0, 1600, 600, '#edf2f6');
      /* the sliding doors, with the outside bright behind them */
      s += r(540, 120, 540, 480, '#cfe6f2', 10) + out(540, 120, 540, 480, '#8fa6b4', 10, 10);
      s += r(556, 136, 244, 448, '#dff0f8');
      s += r(820, 136, 244, 448, '#dff0f8');
      /* the two leaves, their rubber edges, and the track they run on: without
         these it read as a window with a sea in it, not a door (found by looking) */
      s += r(786, 136, 24, 448, '#b4c7d2');
      s += r(810, 136, 24, 448, '#b4c7d2');
      s += p('M 798 136 V 584 M 822 136 V 584', 'none', stroke(3, '#8fa6b4'));
      s += r(548, 574, 524, 12, '#8fa6b4', 3);
      s += r(566, 300, 10, 120, '#9fb6c4', 5) + r(1044, 300, 10, 120, '#9fb6c4', 5);
      /* what is outside: a strip of sea, the harbour wall, the morning */
      s += r(556, 400, 508, 100, '#9fcbe0');
      s += r(556, 492, 508, 92, '#c6d3d8');
      s += p('M 556 400 q 60 -12 120 0 t 120 0 t 120 0 t 148 0', 'none', stroke(4, '#b7dcec'));
      s += c(980, 230, 44, '#f6e8b8');
      /* the hospital's name over the doors */
      s += r(500, 30, 620, 66, TEAL, 8);
      s += mark(516, 41, 44);
      s += t(576, 76, 25, 'NAWRAS GENERAL', WHITE, 'start', 800);
      /* reception, left: a desk sign with no names, and the clock */
      s += r(60, 150, 380, 180, WHITE, 8) + out(60, 150, 380, 180, '#aebcc6', 6, 8);
      s += r(60, 150, 380, 44, NAVY, 4);
      s += t(250, 182, 19, 'RECEPTION', WHITE, 'middle', 800);
      s += t(84, 240, 16, 'arrivals  ____________', '#5a6772', 'start', 600);
      s += t(84, 272, 16, 'discharges  __________', '#5a6772', 'start', 600);
      /* 2:15, in the gap between the reception sign and the doors. It used to
         sit at x=1380, where the corridor panel below is drawn OVER it and it
         disappeared completely - and on top of that the fourth actor of a
         four-hander stands at 0.85 of the stage, which is the same place.
         Unit 10 is a unit about hours, so the one clock in the room has to be
         readable (found by looking at the still). */
      s += clock(490, 205, 42, 2, 15);
      /* the corridor back into the hospital, right */
      s += r(1180, 160, 300, 440, '#dbe6ec', 8) + out(1180, 160, 300, 440, '#aebcc6', 6, 8);
      s += r(1210, 250, 110, 350, '#c3d3dd', 4) + out(1210, 250, 110, 350, '#9fb0bc', 3, 4);
      s += r(1340, 250, 110, 350, '#c3d3dd', 4) + out(1340, 250, 110, 350, '#9fb0bc', 3, 4);
      s += r(0, 592, 1600, 22, '#b9c6d0');
      return svg('0 0 1600 900', s);
    },
    mid: function () {
      /* the reception counter, LOW */
      var s = r(60, 630, 420, 24, '#cfd9df', 6) + r(60, 654, 420, 32, '#b8c6cf', 4);
      s += r(90, 520, 170, 104, SLATE, 8) + r(102, 532, 146, 80, '#16222b', 4);
      s += t(175, 580, 16, 'QIRTAS', '#7fd3e6', 'middle', 800);
      /* the row of waiting chairs along the left, beyond the desk */
      for (var i = 0; i < 3; i++) {
        var x = 530 + i * 128;
        s += r(x, 600, 104, 14, '#5f8aa3', 5) + r(x + 6, 546, 92, 58, '#6f97ae', 8);
        s += r(x + 10, 614, 9, 54, '#4f6b7c', 3) + r(x + 85, 614, 9, 54, '#4f6b7c', 3);
      }
      /* The empty wheelchair waiting by the doors, drawn side-on so it reads:
         back, seat, armrest, push handle, big rear wheel with spokes, small
         front castor, footplate. The first version was two circles and a box
         and read as nothing at all (found by looking at the still). */
      var wx = 1010;
      s += r(wx + 70, 492, 12, 96, '#55707f', 5);                    /* back post */
      s += r(wx + 56, 486, 40, 10, '#55707f', 5);                    /* push handle */
      s += r(wx + 18, 500, 56, 84, '#6f97ae', 8);                    /* backrest */
      s += r(wx - 4, 582, 92, 16, '#5f8aa3', 6);                     /* seat */
      s += r(wx + 2, 556, 76, 8, '#55707f', 4);                      /* armrest */
      s += r(wx + 74, 556, 10, 30, '#55707f', 3);                    /* armrest post */
      s += '<circle cx="' + (wx + 30) + '" cy="630" r="36" fill="none"' +
        stroke(7, '#7b8a95') + '/>';
      for (var sp = 0; sp < 6; sp++) {
        var ang = sp * Math.PI / 6;
        s += p('M ' + (wx + 30 - Math.cos(ang) * 32) + ' ' + (630 - Math.sin(ang) * 32) +
          ' L ' + (wx + 30 + Math.cos(ang) * 32) + ' ' + (630 + Math.sin(ang) * 32),
          'none', stroke(2, '#9fb0bc'));
      }
      s += c(wx + 30, 630, 8, '#7b8a95');
      s += '<circle cx="' + (wx + 104) + '" cy="652" r="14" fill="none"' +
        stroke(5, '#7b8a95') + '/>';
      s += p('M ' + (wx + 88) + ' 598 L ' + (wx + 104) + ' 638', 'none', stroke(5, '#7b8a95'));
      s += r(wx + 86, 614, 34, 9, '#55707f', 3);                     /* footplate */
      /* a porter's trolley just inside */
      s += r(1200, 596, 260, 22, '#8e9eaa', 6) + r(1212, 572, 236, 26, '#e8eff3', 6);
      s += c(1224, 650, 15, '#5d6a74') + c(1436, 650, 15, '#5d6a74');
      /* the hand-gel stand, against the LEFT wall. At x=500 it stood on the
         door frame and read as a stray bar across the glass (found by looking). */
      s += r(60, 500, 34, 130, '#aebcc6', 5) + r(54, 478, 46, 26, '#bfe0e3', 4);
      s += r(66, 470, 22, 12, STEEL, 3);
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
      /* the threshold strip, the one line the whole unit is about crossing */
      s += r(540, 700, 540, 10, '#8fa6b4', 4);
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
  A.med2Sets = Object.keys(MINE);
  NS.artMed2SetsError = null;
})(window);
