/* ============================================================
   Unit 8 scene illustrations.
   Rule for this file: the picture must carry the evidence the
   questions ask about. If you can delete the scene and still
   answer every question, the scene is wrong.
   Each builder returns the inner SVG of a 0 0 800 380 canvas.
   People carry data-speaker so the player can light up whoever
   is talking.

   The people, labels, cards and canvas come from the shared rig
   in src/figures.js - there is one person drawing for every unit,
   not one per unit.
   ============================================================ */
window.SCENES = (function () {
  var P = window.ICONS.palette;
  var F = window.FIG;
  var ico = F.ico, person = F.person, patient = F.patient, sky = F.sky;
  var tag = F.tag, txt = F.txt, card = F.card, bubble = F.bubble, tick = F.tick;

  /* a wall, a floor and a strip of skirting: every indoor scene here */
  function room(wall, floor) {
    return '<rect width="800" height="380" fill="' + wall + '"/>' +
      '<rect y="296" width="800" height="84" fill="' + floor + '"/>' +
      '<rect y="288" width="800" height="10" fill="#000" opacity=".10"/>';
  }

  /* the red cross that marks every medical place in this unit */
  function cross(x, y, s, color) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<path d="M8 0h8v8h8v8h-8v8H8v-8H0V8h8z" fill="' + (color || P.red) + '"/></g>';
  }

  var S = {};

  /* ===== 01 waiting room =====
     The sign-in board names four people and what is wrong with each.
     That board IS the reading, so the questions about who has what
     can be answered from the picture as well as the text. */
  S.waiting = function () {
    function row(y, name, problem, icon) {
      return card(56, y, 404, 42, '#fffdf4', '#d5cbb4') +
        ico(icon, 62, y + 3, 36) +
        txt(108, y + 28, name, 17, 700) +
        txt(452, y + 28, problem, 17, 600, P.redD, 'end');
    }
    return room('#e7f0f4', '#d9cdb6') +
      /* the clinic wall */
      cross(560, 28, 1.4) +
      txt(606, 54, 'DOWNTOWN CLINIC', 18, 800, P.redD) +
      card(40, 24, 436, 50, '#3b7596', '#2c5c77') +
      txt(58, 56, 'DOWNTOWN CLINIC &#183; TODAY', 20, 800, '#ffffff') +
      row(86, 'Adam', 'an earache', 'earache') +
      row(136, 'Marge', 'a cough', 'cough') +
      row(186, 'Paula', 'a headache', 'headache') +
      row(236, 'Harry', 'the flu', 'flu') +
      tag(56, 292, 250, 'Four people are waiting', '#fde8e4', P.redD) +
      /* The four of them, each showing the symptom on the board.
         Scale 0.72 keeps head (y) to feet (y + 96*0.72 = y + 69) inside
         the canvas; 0.80 at y=158 ran off the bottom edge. The last
         name tag has to END by x=800, not start near it.
         y=226 puts the feet ON the floor line at 296. At y=150 they
         stood 77 units above it, which reads as four people hovering
         in front of the wall rather than waiting in the room. */
      patient(532, 226, 0.72, { name: 'Adam', g: 'm', skin: 1, shirt: 2, hair: 0, sym: 'pain', spot: { x: 20, y: 0 } }) +
      patient(606, 226, 0.72, { name: 'Marge', g: 'f', skin: 2, shirt: 1, hair: 1, sym: 'cough' }) +
      patient(680, 226, 0.72, { name: 'Paula', g: 'f', skin: 0, shirt: 5, scarf: '#8d69a7', sym: 'pain', spot: { x: 0, y: -16 } }) +
      patient(754, 226, 0.72, { name: 'Harry', g: 'm', skin: 3, shirt: 4, hair: 2, sym: 'hot' }) +
      tag(498, 316, 68, 'Adam', '#fff3d6') +
      tag(570, 316, 72, 'Marge', '#fff3d6') +
      tag(646, 316, 68, 'Paula', '#fff3d6') +
      tag(722, 316, 68, 'Harry', '#fff3d6') +
      /* The Nurse SPEAKS this conversation and was drawn nowhere, so the
         ring that marks the speaker had nothing to land on and her half
         of the mission lit up no one at all. She stands in the
         foreground: person() centres the head on (x,y), so at s=0.70 she
         spans y 279..368, which clears the sign-in board (it ends at 278)
         without covering the row text the questions are answered from,
         and still leaves floor under her feet. At 0.76 her body ended on
         the canvas edge at 377 and read as cropped. */
      person(390, 301, 0.70, { name: 'Nurse', g: 'f', skin: 1, shirt: 2, hair: 1 }) +
      tag(420, 330, 76, 'Nurse', '#fff3d6');
  };

  /* ===== 02 body chart =====
     The classroom poster from Lesson 1, with the ten parts numbered.
     The numbers are the answer key for "point to your ___", and the
     ONE / TWO columns are the Test Yourself chart. */
  S.bodychart = function () {
    /* The figure is 64 units wide at scale 1. At scale 3.6 it is 230 wide,
       which is most of the left-hand card - the first layout put the
       call-out words on top of it. The figure's span is computed here so
       the words can be placed clear of it rather than guessed at. */
    var FX = 182, FY = 72, FS = 3.4;               /* 218 wide: 182 -> 400 */
    /* A leader line must END ON the part it names. Drawing it to a fixed
       column instead left every line pointing into empty paper, which
       looks tidy and teaches nothing: the chart is the answer key for
       "point to your ___", so px/py below are the part's own coordinates
       inside the icon, converted to the canvas here. */
    function at(px, py) { return [FX + px * FS, FY + py * FS]; }
    function call(mx, my, n, word, px, py, anchor) {
      var t = at(px, py);
      return '<path d="M' + mx + ' ' + my + 'L' + t[0] + ' ' + t[1] + '" stroke="' + P.red +
        '" stroke-width="2" stroke-dasharray="5 4"/>' +
        '<circle cx="' + t[0] + '" cy="' + t[1] + '" r="3.4" fill="' + P.red + '"/>' +
        '<circle cx="' + mx + '" cy="' + my + '" r="12" fill="' + P.red + '"/>' +
        txt(mx, my + 5, String(n), 14, 800, '#ffffff', 'middle') +
        txt(mx + (anchor === 'end' ? -18 : 18), my + 6, word, 17, 700, P.ink, anchor);
    }
    return room('#eef3ee', '#ccd8cf') +
      card(22, 18, 496, 344, '#fffdf4', '#b7c7bd') +
      txt(42, 48, 'PARTS OF THE BODY', 19, 800, P.grnD) +
      '<path d="M36 60h470" stroke="#dfe7e1" stroke-width="2"/>' +
      '<g transform="translate(' + FX + ',' + FY + ') scale(' + FS + ')">' + window.ICONS.raw.body + '</g>' +
      /* left ladder: odd numbers, words right-aligned into a straight edge */
      call(126, 104, 1, 'head', 32, 4, 'end') +
      call(126, 148, 3, 'ear', 22, 12, 'end') +
      call(126, 196, 5, 'arm', 17, 33, 'end') +
      call(126, 244, 7, 'hand', 13, 46, 'end') +
      call(126, 300, 9, 'foot', 25, 58, 'end') +
      /* right ladder: even numbers, mirrored */
      call(416, 104, 2, 'eye', 36, 11, 'start') +
      call(416, 148, 4, 'nose', 32, 13, 'start') +
      call(416, 196, 6, 'stomach', 32, 38, 'start') +
      call(416, 244, 8, 'leg', 37, 50, 'start') +
      call(416, 300, 10, 'back', 43, 32, 'start') +
      /* the ONE / TWO chart: the second half of the lesson */
      card(538, 18, 244, 186, '#f3f8f4', '#9dc0a8') +
      txt(558, 48, 'I have ONE', 18, 800, P.bluD) +
      txt(558, 76, 'head &#183; nose &#183; mouth', 15, 600) +
      txt(558, 98, 'stomach &#183; back', 15, 600) +
      '<path d="M552 114h216" stroke="#9dc0a8" stroke-width="2"/>' +
      txt(558, 142, 'I have TWO', 18, 800, P.redD) +
      txt(558, 170, 'eyes &#183; ears &#183; arms', 15, 600) +
      txt(558, 192, 'hands &#183; legs &#183; feet', 15, 600) +
      /* Both speakers are drawn BESIDE the model sentence, not under it:
         putting them under the bubble hid their heads behind its tail. */
      bubble(532, 214, 164, 38, 'Point to your head.', 15) +
      /* 772 + 64*0.54 = 807: Noor's right shoulder was outside the 800
         canvas and clipped by it. Both moved in. */
      person(700, 250, 0.56, { name: 'Sami', g: 'm', skin: 1, shirt: 3, hair: 0 }) +
      person(748, 256, 0.54, { name: 'Noor', g: 'f', skin: 2, shirt: 0, hair: 1 });
  };

  /* ===== 03 the phone call =====
     Two rooms at once, because the conversation has two ends. What
     the receptionist says and what Kara answers are both on screen,
     so "what is the matter?" and "what time?" are in the picture. */
  S.phonecall = function () {
    return room('#f0ece2', '#d7c7ad') +
      '<path d="M400 0v380" stroke="#c2b69c" stroke-width="5" stroke-dasharray="12 9"/>' +
      /* left: the clinic desk */
      txt(28, 40, 'AT THE CLINIC', 15, 800, P.gryD) +
      '<rect x="24" y="236" width="340" height="60" rx="8" fill="#9d7049"/>' +
      '<rect x="24" y="226" width="340" height="14" rx="6" fill="#b58757"/>' +
      cross(36, 60, 1.1) +
      card(84, 54, 160, 48, '#ffffff', '#c3b89c') +
      txt(164, 84, 'Downtown Clinic', 16, 700, P.bluD, 'middle') +
      /* Both of these are the CLERK's lines in the conversation. The first
         draft hung "Is 2:00 OK?" over Kara, which put a line in the wrong
         mouth - the picture and the transcript have to agree, or the
         scene teaches the opposite of the listening. */
      bubble(190, 108, 186, 42, 'What&#8217;s the matter?', 16) +
      bubble(190, 172, 186, 40, 'Is 2:00 OK?', 16) +
      person(120, 164, 0.92, { name: 'Clerk', g: 'f', skin: 0, shirt: 2, hair: 1 }) +
      /* the headset, so it reads as a receptionist taking a call */
      '<path d="M99 150a21 21 0 0 1 42 0" fill="none" stroke="#2f3b44" stroke-width="5"/>' +
      '<rect x="92" y="148" width="12" height="18" rx="5" fill="#2f3b44"/>' +
      '<rect x="136" y="148" width="12" height="18" rx="5" fill="#2f3b44"/>' +
      tag(76, 300, 90, 'Clerk', '#fff3d6') +
      /* right: Kara at home, holding her stomach */
      txt(776, 40, 'AT HOME', 15, 800, P.gryD, 'end') +
      card(430, 48, 196, 60, '#ffffff', '#c3b89c') +
      txt(528, 72, 'I have', 15, 600, P.ink, 'middle') +
      txt(528, 94, 'a stomachache.', 16, 800, P.redD, 'middle') +
      bubble(430, 124, 196, 44, 'I need to see the doctor.', 14) +
      patient(492, 196, 0.88, { name: 'Kara', g: 'f', skin: 3, shirt: 1, hair: 0, sym: 'pain', spot: { x: 0, y: 42 } }) +
      /* the phone she holds, at her ear and clear of her face */
      '<g transform="translate(521,178) rotate(14)"><rect width="17" height="33" rx="4" fill="#2f3b44"/>' +
      '<rect x="2.4" y="4" width="12.2" height="23" rx="2" fill="#8fb9d4"/></g>' +
      tag(448, 300, 88, 'Kara', '#fff3d6') +
      /* the clock that makes the offered time checkable */
      ico('clock', 652, 186, 88) +
      tag(628, 280, 140, 'the appointment', '#e7f3e8', P.grnD);
  };

  /* ===== 04 the appointment book =====
     The grid with real ticks in real cells. Every question
     about a day or a time is read straight off this. */
  S.calendar = function () {
    var days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'];
    var times = ['8:00', '8:30', '9:00', '9:30'];
    /* who is booked where: [col, row, name] */
    var booked = [[2, 0, 'Kara'], [0, 2, 'Adam'], [3, 1, 'Marge'], [4, 3, 'Harry']];
    var g = '';
    days.forEach(function (d, i) {
      g += txt(150 + i * 104, 84, d, 17, 800, P.bluD, 'middle');
    });
    times.forEach(function (t, r) {
      g += txt(92, 124 + r * 52, t, 16, 700, P.ink, 'end');
      days.forEach(function (_, c) {
        g += '<rect x="' + (104 + c * 104) + '" y="' + (100 + r * 52) + '" width="92" height="42" rx="6" ' +
          'fill="#ffffff" stroke="#b9c9d3" stroke-width="2"/>';
      });
    });
    booked.forEach(function (b) {
      var x = 104 + b[0] * 104, y = 100 + b[1] * 52;
      g += '<rect x="' + x + '" y="' + y + '" width="92" height="42" rx="6" fill="#dff0e4" stroke="' +
        P.grnD + '" stroke-width="2.4"/>' +
        tick(x + 8, y + 12, 1) +
        txt(x + 56, y + 27, b[2], 15, 800, P.grnD, 'middle');
    });
    return room('#e9eff3', '#cfd6cf') +
      card(28, 24, 640, 300, '#f7fbfd', '#9ab4c2') +
      txt(48, 58, 'DOCTOR&#8217;S APPOINTMENT BOOK', 19, 800, P.bluD) +
      g +
      tag(104, 322, 300, 'Kara: Wednesday at 8:00', '#e7f3e8', P.grnD) +
      tag(420, 322, 248, 'Adam: Monday at 9:00', '#fff3d6') +
      person(734, 170, 0.78, { name: 'Clerk', g: 'f', skin: 0, shirt: 2, hair: 1 }) +
      /* The Doctor asks every question in this conversation and was drawn
         nowhere. Foreground right, below the Clerk: the book card ends at
         x=668, so x 705..755 is clear of it. He ends at y=364 rather than
         on the canvas edge - every other figure in this unit has its base
         near the floor line at 296, and one standing lower with no floor
         under it reads as cut off, not as nearer. */
      person(730, 293, 0.74, { name: 'Doctor', g: 'm', skin: 2, shirt: 4, hair: 2 });
  };

  /* ===== 05 the medicine shelf =====
     Four labels, each readable: what it is for, how much, how often.
     The whole Lesson 5 reading is here, in the sizes the book uses. */
  S.pharmacy = function () {
    /* Two columns of labels that END by x=560, so the reading note has
       somewhere to go. At 290 wide the second column reached x=626 and
       the note sat on top of it. */
    var LW = 258;
    function label(x, y, what, dose, when, color) {
      return card(x, y, LW, 100, '#fffdf4', '#c9bda2') +
        '<rect x="' + x + '" y="' + y + '" width="' + LW + '" height="29" rx="8" fill="' + color + '"/>' +
        txt(x + 13, y + 21, what, 16, 800, '#ffffff') +
        txt(x + 13, y + 54, dose, 16, 700, P.ink) +
        txt(x + 13, y + 80, when, 16, 700, P.redD);
    }
    return room('#eef0e9', '#cdbfa4') +
      label(26, 30, 'For Cough', 'Take 2 tbs', 'every 6 hours', P.pur) +
      label(296, 30, 'For Headache', 'Take 2 tablets', 'every 4 hours', P.org) +
      label(26, 142, 'Cold Medicine', 'Take 1 tsp', 'three times a day', P.grn) +
      label(296, 142, 'Cough Medicine', 'Take 1 tbs', 'twice a day', P.blu) +
      /* the shelf, with the real things the labels talk about on it */
      '<rect x="20" y="290" width="534" height="12" rx="4" fill="#9d7049"/>' +
      ico('bottle', 30, 222, 68) +
      ico('medicine', 110, 222, 68) +
      ico('teaspoon', 192, 224, 66) +
      ico('tablespoon', 272, 224, 66) +
      ico('tablet', 356, 228, 60) +
      tag(424, 250, 126, 'a tbs is bigger', '#e7f3e8', P.grnD) +
      card(574, 30, 208, 142, '#f3f8f4', '#9dc0a8') +
      txt(594, 62, 'READING NOTE', 16, 800, P.redD) +
      txt(594, 94, 'tsp. = teaspoon', 17, 700) +
      txt(594, 124, 'tbs. = tablespoon', 17, 700) +
      txt(594, 154, '24 hours = one day', 15, 600, P.gryD) +
      person(664, 206, 0.84, { name: 'Nurse', g: 'f', skin: 1, shirt: 2, hair: 1 }) +
      cross(726, 196, 1.2) +
      tag(610, 300, 108, 'Nurse', '#fff3d6') +
      /* Lucas is the learner's own part here and was drawn nowhere. He
         stands in the gap between the end of the shelf (x=554) and the
         Nurse's name tag (x=610), at x 557..606 / y 272..364. In front of
         the shelf instead, the plank crossed his chin and he read as
         sunk into it; above it he covered the "Take 1 tbs" label, which
         is one of the doses the questions ask about. His name tag goes
         beside him: below him there are only 16 units before the frame. */
      patient(582, 295, 0.72, { name: 'Lucas', g: 'm', skin: 2, shirt: 2, hair: 1, sym: 'cough' }) +
      tag(496, 332, 80, 'Lucas', '#fff3d6');
  };

  /* ===== 06 the sickness report =====
     The phone form, filled in, next to an empty chair at
     work. Who is out, why, and when the appointment is. */
  S.office = function () {
    return room('#eceff2', '#c9bda4') +
      /* the desk, with the empty chair behind it */
      '<rect x="476" y="206" width="300" height="18" rx="6" fill="#9d7049"/>' +
      '<rect x="496" y="224" width="16" height="72" fill="#86613f"/>' +
      '<rect x="740" y="224" width="16" height="72" fill="#86613f"/>' +
      '<rect x="604" y="150" width="76" height="60" rx="8" fill="#6f8a99"/>' +
      '<rect x="630" y="210" width="20" height="50" fill="#5d7484"/>' +
      '<ellipse cx="640" cy="266" rx="36" ry="9" fill="#5d7484"/>' +
      tag(566, 290, 150, 'nobody here', '#fde8e4', P.redD) +
      /* the phone with the report on it */
      '<rect x="60" y="24" width="300" height="330" rx="26" fill="#2f3b44"/>' +
      '<rect x="76" y="56" width="268" height="268" rx="6" fill="#ffffff"/>' +
      '<rect x="76" y="56" width="268" height="34" fill="#3d7a4f"/>' +
      txt(92, 79, 'VACATION', 14, 700, '#bfe0c7') +
      txt(184, 79, 'SICKNESS', 14, 800, '#ffffff') +
      txt(286, 79, 'OTHER', 14, 700, '#bfe0c7') +
      txt(92, 118, 'Who', 15, 700, P.gryD) +
      card(136, 102, 150, 24, '#f3f6f8', '#c3cdd3') +
      txt(146, 120, 'Allie Thomas', 15, 700) +
      txt(92, 156, 'Start', 15, 700, P.gryD) +
      card(136, 140, 86, 24, '#f3f6f8', '#c3cdd3') + txt(144, 158, '07/19', 15, 700) +
      txt(234, 156, 'End', 15, 700, P.gryD) +
      card(272, 140, 62, 24, '#f3f6f8', '#c3cdd3') + txt(280, 158, '07/19', 15, 700) +
      txt(92, 194, 'Notes', 15, 700, P.gryD) +
      card(92, 204, 242, 70, '#f3f6f8', '#c3cdd3') +
      txt(104, 228, 'My daughter is sick.', 15, 600) +
      txt(104, 252, 'I have a doctor', 15, 600) +
      txt(104, 268, 'appointment in the morning.', 14, 600) +
      '<rect x="222" y="286" width="112" height="26" rx="6" fill="' + P.red + '"/>' +
      txt(278, 304, 'Report sickness', 13, 800, '#ffffff', 'middle') +
      /* Allie, on the phone, not at work */
      patient(440, 148, 0.86, { name: 'Allie', g: 'f', skin: 2, shirt: 1, hair: 1, sym: 'sad' }) +
      '<g transform="translate(468,132) rotate(14)"><rect width="16" height="31" rx="4" fill="#2f3b44"/>' +
      '<rect x="2.2" y="4" width="11.6" height="21" rx="2" fill="#8fb9d4"/></g>' +
      tag(392, 240, 96, 'Allie', '#fff3d6') +
      ico('clock', 716, 36, 62) +
      tag(708, 104, 78, '9:00', '#e7f3e8', P.grnD) +
      /* Sami is at work asking where Allie is, and was drawn nowhere.
         x 365..414 / y 272..364 sits between the phone (ends x=360) and
         the desk (starts x=476), below Allie's name tag (ends y=266),
         with floor left under him rather than ending on the frame. */
      person(390, 295, 0.72, { name: 'Sami', g: 'm', skin: 3, shirt: 4, hair: 2 }) +
      tag(424, 338, 80, 'Sami', '#fff3d6');
  };

  /* ===== 07 the examination room =====
     The doctor's chart carries the yes/no answers the conversation
     gives, so the grid challenge can be checked against the picture. */
  S.exam = function () {
    /* the yes/no column sits at x=270, which leaves the right third of
       the clipboard clear: the thermometer used to be drawn straight
       over the last row's answer */
    function line(y, q, yes) {
      return txt(60, y, q, 16, 600) +
        (yes
          ? tick(268, y - 12, 1) + txt(298, y, 'yes', 15, 800, P.grnD)
          : '<path d="M270 ' + (y - 11) + 'l14 14M284 ' + (y - 11) + 'l-14 14" stroke="' + P.redD +
            '" stroke-width="3.4" stroke-linecap="round"/>' + txt(298, y, 'no', 15, 800, P.redD));
    }
    return room('#e8f1f0', '#cbd6cf') +
      /* the examination table */
      '<rect x="470" y="232" width="300" height="28" rx="8" fill="#8fb9d4"/>' +
      '<rect x="470" y="260" width="300" height="14" rx="4" fill="#6f99b5"/>' +
      '<rect x="486" y="274" width="14" height="30" fill="#5d7484"/>' +
      '<rect x="742" y="274" width="14" height="30" fill="#5d7484"/>' +
      /* the clipboard: the evidence */
      card(34, 26, 404, 272, '#fffdf4', '#c3b89c') +
      '<rect x="166" y="16" width="140" height="22" rx="7" fill="#8a948f"/>' +
      txt(60, 70, 'EVA &#8212; TODAY', 18, 800, P.bluD) +
      '<path d="M54 84h364" stroke="#ddd3bb" stroke-width="2"/>' +
      line(118, 'a sore throat?', true) +
      line(160, 'a stomachache?', false) +
      line(202, 'a fever?', true) +
      line(244, 'an earache?', false) +
      tag(54, 262, 230, 'She has a sore throat.', '#fde8e4', P.redD) +
      ico('thermometer', 352, 150, 70) +
      txt(60, 338, 'Does she have a fever? &#8212; Yes, she does.', 17, 700, P.grnD) +
      /* the doctor, in a coat that follows the body rather than a white
         rectangle laid over it */
      person(560, 126, 0.88, { name: 'Doctor', g: 'm', skin: 1, shirt: 2, hair: 0 }) +
      '<path d="M530 176q30 -14 60 0 10 10 10 46h-26l-4-30-10 30h-20l-4-30-6 30h-10q0-36 10-46z" ' +
      'fill="#fdfcf7" stroke="#cfd8d4" stroke-width="2"/>' +
      '<path d="M548 180l12 20 12-20" fill="none" stroke="#9fb3ab" stroke-width="3"/>' +
      '<path d="M546 184v26a18 18 0 0 0 32 10" fill="none" stroke="#36454f" stroke-width="3" stroke-linecap="round"/>' +
      '<circle cx="580" cy="222" r="8.4" fill="#d2dad7" stroke="#36454f" stroke-width="2.6"/>' +
      tag(516, 300, 88, 'Doctor', '#fff3d6') +
      patient(706, 140, 0.84, { name: 'Eva', g: 'f', skin: 3, shirt: 5, hair: 1, sym: 'hot', spot: { x: 0, y: 26 } }) +
      tag(668, 300, 76, 'Eva', '#fff3d6');
  };

  /* ===== 08 Lucas's bedroom =====
     The Teamwork picture. Everything the review asks
     about is on the nightstand: the medicine, the tissues, the
     clock at 8:00 and the note saying the doctor is at 10. */
  S.bedroom = function () {
    return room('#efe7f1', '#b9876b') +
      /* the bed */
      '<rect x="20" y="150" width="30" height="170" rx="8" fill="#a9754d"/>' +
      '<rect x="20" y="236" width="330" height="60" rx="10" fill="#7b5ea8"/>' +
      '<rect x="20" y="226" width="330" height="18" rx="8" fill="#f3eee6"/>' +
      '<rect x="40" y="178" width="110" height="52" rx="12" fill="#fdfcf7" stroke="#d6cdbb" stroke-width="3"/>' +
      '<rect x="20" y="296" width="330" height="18" rx="6" fill="#a9754d"/>' +
      /* Lucas, sitting on the edge of it with a thermometer */
      patient(214, 136, 0.92, { name: 'Lucas', g: 'm', skin: 2, shirt: 2, hair: 1, sym: 'hot' }) +
      '<path d="M214 152h26" stroke="#fdfcf7" stroke-width="7" stroke-linecap="round"/>' +
      '<circle cx="244" cy="152" r="5.4" fill="' + P.red + '"/>' +
      tag(160, 300, 110, 'Lucas', '#fff3d6') +
      /* the nightstand and everything on it */
      '<rect x="404" y="210" width="230" height="130" rx="8" fill="#6f7a84"/>' +
      '<rect x="404" y="196" width="238" height="18" rx="6" fill="#8894a0"/>' +
      '<rect x="420" y="228" width="198" height="28" rx="4" fill="#5d666f"/>' +
      '<rect x="420" y="264" width="198" height="28" rx="4" fill="#5d666f"/>' +
      ico('medicine', 416, 130, 70) +
      ico('bottle', 492, 144, 56) +
      ico('tissue', 548, 138, 66) +
      tag(410, 346, 112, 'medicine', '#e7f3e8') +
      tag(528, 346, 102, 'tissues', '#e7f3e8') +
      /* the clock and the note: the two times the questions compare */
      card(656, 118, 120, 60, '#2f3b44', '#1f272e') +
      txt(716, 158, '8:00 am', 25, 800, '#8fd4e8', 'middle') +
      card(656, 198, 128, 86, '#fff7d6', '#d8c98a') +
      txt(672, 230, 'Doctor', 18, 800, P.redD) +
      txt(672, 258, '10 a.m.', 18, 800, P.redD) +
      '<path d="M662 268h110" stroke="#d8c98a" stroke-width="2"/>' +
      tag(656, 296, 128, 'his appointment', '#fde8e4', P.redD) +
      tag(398, 60, 180, 'He has a fever.', '#fde8e4', P.redD) +
      /* Rana speaks first in this conversation and was drawn nowhere.
         She stands beside the bed at x 301..359 / y 123..231: clear of
         Lucas (he ends at x=245), of the fever tag (starts x=398) and of
         the mattress top at y=236. */
      person(330, 150, 0.84, { name: 'Rana', g: 'f', skin: 1, shirt: 5, hair: 1 }) +
      tag(290, 240, 84, 'Rana', '#fff3d6');
  };

  function build(a) {
    var fn = S[a.scene] || S.waiting;
    return '<svg class="scene-svg" viewBox="0 0 800 380" role="img" aria-label="' +
      (a.tag || 'scene') + ': illustrated scene showing the clues for this mission">' +
      fn(a) + '</svg>';
  }

  return { build: build, names: Object.keys(S) };
})();

/* ============================================================
   Unit 8 "What's the Matter?"
   Augmentation content. Single source of truth.

   Grammar and vocabulary targets for this unit:
     - parts of the body; I have one ___ / I have two ___   (L1)
     - health problems with a / an / the:
         a cold, a cough, a headache, a stomachache, a fever,
         a sore throat, a backache, a toothache,
         AN earache, THE flu                                 (L2)
     - have and has: I/you/we/they have, he/she has          (L3)
     - yes/no questions: Do you have..? Yes, I do. / No, I don't.
       Does he have..? Yes, he does. / No, he doesn't.       (L3)
     - making an appointment: What's the matter? /
       I need to see the doctor. / Is 2:00 OK?               (L4)
     - days and times: When is the appointment? It's on
       Wednesday at 8:00.                                    (L4)
     - pronunciation: the two sounds of a, matter vs ache    (L4)
     - medicine labels: tsp / tbs, twice a day, three times a
       day, every four hours, every six hours                (L5)
     - reporting sickness at work                            (L2 At Work)
     - review: Lucas is sick; go to work / see the doctor /
       stay home                                             (review)

   Every Arabic line is checked against the speaker's gender in
   CAST below: the same table drives voice choice and morphology.
   Arabic addressed to the LEARNER (not to a character) never
   guesses a gender - it uses verbal nouns, not gendered verbs.
   ============================================================ */
window.UNIT = {
  unitNumber: 8,
  unitTitle: "What's the Matter?",
  unitTitleAr: 'ما المشكلة؟',

  /* --- what the shared engine needs in order to stop saying "Unit 7" ---
     slug      prefixes every localStorage key, so two units on the same
               computer never overwrite each other's progress or settings
     label     printed in the browser tab title of a mission page
     heroIcons the row of drawings across the top of index.html
     voiceTest the sentence the "Test" button next to the voice picker says */
  slug: 'u8',
  label: 'Unit 8',
  heroIcons: ['thermometer', 'medicine', 'clinic', 'appointment', 'tablet'],
  voiceTest: "What's the matter? I have a headache.",

  /* --- who speaks, what gender, how the name is written in Arabic ---
     gender drives BOTH the synthesised voice and the Arabic
     morphology of that speaker's lines and of lines addressed to them. */
  cast: {
    Kara:   { g: 'f', ar: 'كارا' },
    Clerk:  { g: 'f', ar: 'موظفة الاستقبال' },
    Doctor: { g: 'm', ar: 'الطبيب' },
    Nurse:  { g: 'f', ar: 'الممرضة' },
    Adam:   { g: 'm', ar: 'آدم' },
    Marge:  { g: 'f', ar: 'مارج' },
    Paula:  { g: 'f', ar: 'باولا' },
    Harry:  { g: 'm', ar: 'هاري' },
    Eva:    { g: 'f', ar: 'إيفا' },
    Lucas:  { g: 'm', ar: 'لوكاس' },
    Allie:  { g: 'f', ar: 'آلي' },
    Noor:   { g: 'f', ar: 'نور' },
    Sami:   { g: 'm', ar: 'سامي' },
    Rana:   { g: 'f', ar: 'رنا' }
  },

  /* --- "Practice your pronunciation" ---
     The unit's own title carries both sounds: the a of "matter"
     and the a of "ache". */
  pronunciation: {
    title: 'Two sounds of a: matter / ache',
    titleAr: 'صوتا الحرف a في matter و ache',
    note: 'Say each word. Listen to the vowel in the middle.',
    noteAr: 'انطق كل كلمة واستمع إلى حركة الحرف a في وسطها.',
    groups: [
      { label: 'matter /æ/', hint: 'short and flat, the mouth opens wide',
        words: ['have', 'has', 'sad', 'hand', 'happy', 'back'] },
      { label: 'ache /eɪ/', hint: 'long: it says the name of the letter A',
        words: ['ache', 'say', 'name', 'plane', 'day', 'make'] }
    ]
  },

  /* --- the keyword flash-card table: icon + English + Arabic --- */
  keywords: {
    head: ['head', 'رأس'], eye: ['eye', 'عين'], eyes: ['eyes', 'عينان'],
    ear: ['ear', 'أذن'], ears: ['ears', 'أذنان'], nose: ['nose', 'أنف'],
    mouth: ['mouth', 'فم'], tooth: ['tooth', 'سن'],
    arm: ['arm', 'ذراع'], arms: ['arms', 'ذراعان'],
    hand: ['hand', 'يد'], hands: ['hands', 'يدان'],
    stomach: ['stomach', 'معدة'], back: ['back', 'ظهر'],
    /* The whole, not a part. Lesson 1 is headed "parts of the body", so
       the word belongs to this unit rather than to the shared everyday
       list, and the reading pages use it on three of six. */
    body: ['body', 'جسم'],
    leg: ['leg', 'ساق'], legs: ['legs', 'ساقان'],
    foot: ['foot', 'قدم'], feet: ['feet', 'قدمان'],

    cold: ['a cold', 'زكام'], cough: ['a cough', 'سعال'],
    earache: ['an earache', 'ألم في الأذن'],
    sorethroat: ['a sore throat', 'التهاب في الحلق'],
    headache: ['a headache', 'صداع'],
    stomachache: ['a stomachache', 'ألم في المعدة'],
    backache: ['a backache', 'ألم في الظهر'],
    toothache: ['a toothache', 'ألم في الأسنان'],
    fever: ['a fever', 'حمّى'], flu: ['the flu', 'إنفلونزا'],
    sick: ['sick', 'مريض'], well: ['well', 'بصحة جيدة'],

    doctor: ['doctor', 'طبيب'], nurse: ['nurse', 'ممرضة'],
    clinic: ['clinic', 'عيادة'], appointment: ['appointment', 'موعد'],
    calendar: ['calendar', 'تقويم'], clock: ['clock', 'ساعة'],
    phone: ['phone', 'هاتف'], thermometer: ['thermometer', 'ميزان حرارة'],
    medicine: ['medicine', 'دواء'], label: ['label', 'ملصق التعليمات'],
    teaspoon: ['a teaspoon', 'ملعقة صغيرة'],
    tablespoon: ['a tablespoon', 'ملعقة كبيرة'],
    tablet: ['a tablet', 'قرص'], bottle: ['a bottle', 'زجاجة'],
    tissue: ['tissues', 'مناديل'], bed: ['bed', 'سرير'],
    email: ['an email', 'بريد إلكتروني'], form: ['a form', 'استمارة'],
    water: ['water', 'ماء'], work: ['work', 'عمل'], home: ['home', 'البيت']
  },

  activities: [

    /* ========================= 01 ========================= */
    {
      id: '01-waiting-room',
      number: '01',
      title: 'Four People in the Waiting Room',
      titleAr: 'أربعة أشخاص في غرفة الانتظار',
      tag: 'Clinic board',
      tagAr: 'لوحة العيادة',
      icon: 'clinic',
      scene: 'waiting',
      objective: 'has + a / an / the with a health problem',
      objectiveAr: 'استعمال a و an و the مع المشكلات الصحية',
 bookRef: 'Lesson 2',
      intro: 'Four people are waiting at Downtown Clinic. Read the board, listen to the nurse, and find out who has what.',
      introAr: 'أربعة أشخاص ينتظرون في عيادة وسط المدينة. اقرأ اللوحة، واستمع إلى الممرضة، واعرف ماذا عند كل واحد منهم.',

      readingTitle: "Today's board",
      readingTitleAr: 'لوحة اليوم',
      reading: [
        { t: 'Downtown Clinic — today', head: true },
        { t: 'Adam', icon: 'earache', price: 'an earache' },
        { t: 'Marge', icon: 'cough', price: 'a cough' },
        { t: 'Paula', icon: 'headache', price: 'a headache' },
        { t: 'Harry', icon: 'flu', price: 'the flu' },
        { t: 'We say a cold, an earache, the flu.', note: true }
      ],
      readingAr: 'لوحة عيادة وسط المدينة اليوم: آدم عنده ألم في الأذن، ومارج عندها سعال، وباولا عندها صداع، وهاري عنده إنفلونزا. نقول a cold و an earache و the flu.',

      listenTitle: 'The nurse checks the board',
      listenTitleAr: 'الممرضة تراجع اللوحة',
      lines: [
        ['Nurse', "Good morning. What's the matter?",        'صباح الخير. ما المشكلة؟',
          { cue: 'hello morning . what hurt',
            p: 'Greet, then ask what is wrong.',
            pAr: 'إلقاء تحية الصباح والسؤال عن المشكلة.' }],
        ['Adam',  'I have an earache.',                       'عندي ألم في الأذن.',
          { cue: 'me have earache',
            p: 'Say which part of you hurts.',
            pAr: 'الإخبار بوجود ألم في الأذن.' }],
        ['Nurse', 'Does Marge have a cough?',                 'هل عند مارج سعال؟',
          { cue: 'face:Marge have cough ask',
            p: 'Ask whether Marge is coughing.',
            pAr: 'السؤال إن كان عند مارج سعال.' }],
        ['Adam',  'Yes, she does.',                           'نعم، عندها سعال.',
          { cue: 'yes . she have cough',
            p: 'Answer yes.',
            pAr: 'الإجابة بنعم.' }],
        ['Nurse', 'Does Paula have a fever?',                 'هل عند باولا حمّى؟',
          { cue: 'face:Paula have fever ask',
            p: 'Ask whether Paula has a fever.',
            pAr: 'السؤال إن كان عند باولا حمّى.' }],
        ['Adam',  "No, she doesn't. She has a headache.",     'لا، ليس عندها حمّى. عندها صداع.',
          { cue: 'no . she not have fever . she have headache',
            p: 'Answer no, then say what Paula has instead.',
            pAr: 'الإجابة بلا ثم ذكر ما تشكو منه باولا.' }],
        ['Nurse', 'Do you need the doctor now, Adam?',        'هل تحتاج إلى الطبيب الآن يا آدم؟',
          { cue: 'face:Adam you need doctor ask',
            p: 'Ask Adam whether he needs the doctor now.',
            pAr: 'سؤال آدم إن كان يحتاج إلى الطبيب الآن.' }],
        ['Adam',  'Yes, I do. Thank you.',                    'نعم، أحتاج إليه. شكرًا لكِ.',
          { cue: 'yes . thanks',
            p: 'Answer yes, then thank her.',
            pAr: 'الإجابة بنعم ثم الشكر.' }]
      ],

      preview: [
        { q: 'Who has an earache?',
          qAr: 'من عنده ألم في الأذن؟',
          opts: [{ t: 'Marge', icon: 'cough' }, { t: 'Adam', icon: 'earache' }, { t: 'Harry', icon: 'flu' }],
          correct: 1,
          fb: 'The board says: Adam — an earache.',
          fbAr: 'تقول اللوحة: آدم عنده ألم في الأذن.' },
        { q: 'Which word goes with flu: a, an or the?',
          qAr: 'أي أداة تسبق كلمة flu؟',
          opts: [{ t: 'a' }, { t: 'an' }, { t: 'the' }],
          correct: 2,
          fb: 'The flu is the one illness that takes the. A cold, a cough — but the flu.',
          fbAr: 'كلمة flu وحدها تأخذ the، بينما نقول a cold و a cough.' }
      ],
      followup: [
        { q: 'Does Paula have a fever?',
          qAr: 'هل عند باولا حمّى؟',
          opts: [{ t: "No, she doesn't. She has a headache." }, { t: 'Yes, she does.' }, { t: 'She has a cough.' }],
          correct: 0,
          fb: 'Adam answers: "No, she doesn\'t. She has a headache."',
          fbAr: 'يجيب آدم: لا، ليس عندها حمّى، بل صداع.' },
        { q: 'Complete: "Marge ____ a cough."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'have' }, { t: 'has' }, { t: 'having' }],
          correct: 1,
          fb: 'Marge is he/she, so the verb is has.',
          fbAr: 'مع المفرد الغائب نستخدم has.' },
        { q: 'What does Adam answer at the end?',
          qAr: 'بماذا يجيب آدم في النهاية؟',
          opts: [{ t: "No, I don't." }, { t: 'I have a cough.' }, { t: 'Yes, I do.' }],
          correct: 2,
          fb: 'The question is "Do you need…?", so the short answer is "Yes, I do."',
          fbAr: 'السؤال بـ Do you، لذلك الجواب القصير Yes, I do.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'words',
        title: 'a, an or the?',
        titleAr: 'أي أداة: a أم an أم the؟',
        prompt: 'Put each health problem under the right word.',
        promptAr: 'ضع كل مشكلة صحية تحت الأداة الصحيحة.',
        bins: [{ id: 'a', label: 'a …', labelAr: 'مع a' },
               { id: 'an', label: 'an …', labelAr: 'مع an' },
               { id: 'the', label: 'the …', labelAr: 'مع the' }],
        items: [
          { icon: 'cold', label: 'cold', bin: 'a' },
          { icon: 'earache', label: 'earache', bin: 'an' },
          { icon: 'flu', label: 'flu', bin: 'the' },
          { icon: 'headache', label: 'headache', bin: 'a' },
          { icon: 'cough', label: 'cough', bin: 'a' },
          { icon: 'fever', label: 'fever', bin: 'a' },
          { icon: 'sorethroat', label: 'sore throat', bin: 'a' },
          { icon: 'backache', label: 'backache', bin: 'a' },
          { icon: 'toothache', label: 'toothache', bin: 'a' }
        ]
      },

      speaking: {
        focus: 'Saying what is the matter',
        focusAr: 'التعبير عن المشكلة الصحية',
        tip: 'Nearly every problem takes a. Only earache takes an, and only flu takes the.'
      }
    },

    /* ========================= 02 ========================= */
    {
      id: '02-body-parts',
      number: '02',
      title: 'One Nose, Two Ears',
      titleAr: 'أنف واحد وأذنان',
      tag: 'Body chart',
      tagAr: 'لوحة الجسم',
      icon: 'body',
      scene: 'bodychart',
      objective: 'Parts of the body · I have one … / I have two …',
      objectiveAr: 'أجزاء الجسم والمفرد والمثنى',
 bookRef: 'Lesson 1',
      intro: 'Noor and Sami are at the body chart. Read the two columns, listen, and learn which parts come in twos.',
      introAr: 'نور وسامي أمام لوحة الجسم. اقرأ العمودين واستمع، واعرف أي الأجزاء يأتي اثنين.',

      readingTitle: 'The body chart',
      readingTitleAr: 'لوحة الجسم',
      reading: [
        { t: 'I have one', head: true },
        { t: 'head', icon: 'head' },
        { t: 'nose', icon: 'nose' },
        { t: 'stomach', icon: 'stomach' },
        { t: 'back', icon: 'back' },
        { t: 'I have two', head: true },
        { t: 'eyes', icon: 'eye' },
        { t: 'ears', icon: 'ear' },
        { t: 'arms', icon: 'arm' },
        { t: 'hands', icon: 'hand' },
        { t: 'legs', icon: 'leg' },
        { t: 'feet', icon: 'foot' },
        { t: 'One foot — two feet. One tooth — two teeth.', note: true }
      ],
      readingAr: 'لدي واحد: رأس، أنف، معدة، ظهر. ولدي اثنان: عينان، أذنان، ذراعان، يدان، ساقان، قدمان. قدم واحدة ← قدمان، وسن واحد ← سنّان.',

      listenTitle: 'At the chart',
      listenTitleAr: 'عند اللوحة',
      lines: [
        ['Sami', 'Point to your head, Noor.',        'أشيري إلى رأسك يا نور.',
          { cue: 'face:Noor point head',
            p: 'Name a part of the body for Noor to point at.',
            pAr: 'الطلب من نور الإشارة إلى الرأس.' }],
        ['Noor', 'This is my head.',                 'هذا رأسي.',
          { cue: 'me head',
            p: 'Point at it and name it.',
            pAr: 'الإشارة إلى الرأس وتسميته.' }],
        ['Sami', 'Now point to your foot.',          'الآن أشيري إلى قدمك.',
          { cue: 'point foot',
            p: 'Name the next part to point at.',
            pAr: 'الطلب من نور الإشارة إلى القدم.' }],
        ['Noor', 'I have two feet.',                 'لديّ قدمان.',
          { cue: 'me have n:2 feet',
            p: 'Say how many of them you have.',
            pAr: 'ذكر عدد القدمين.' }],
        ['Sami', 'Do you have two noses?',           'هل لديكِ أنفان؟',
          { cue: 'you have n:2 noses ask',
            p: 'Ask a question you both know is wrong.',
            pAr: 'السؤال عن وجود أنفين.' }],
        ['Noor', "No, I don't. I have one nose.",    'لا. لديّ أنف واحد.',
          { cue: 'no . me have n:1 nose',
            p: 'Answer no, then give the right number.',
            pAr: 'الإجابة بلا ثم ذكر العدد الصحيح.' }],
        ['Sami', 'How many ears do you have?',       'كم أذنًا لديكِ؟',
          { cue: 'you have howmany ears',
            p: 'Ask for a number this time.',
            pAr: 'السؤال عن عدد الآذان.' }],
        ['Noor', 'I have two ears.',                 'لديّ أذنان.',
          { cue: 'me have n:2 ears',
            p: 'Give the number.',
            pAr: 'ذكر عدد الأذنين.' }]
      ],

      preview: [
        { q: 'How many eyes do you have?',
          qAr: 'كم عينًا لديك؟',
          opts: [{ t: 'Two', icon: 'eye' }, { t: 'One' }, { t: 'Three' }],
          correct: 0,
          fb: 'Eyes are in the "I have two" column.',
          fbAr: 'كلمة eyes في عمود «لدي اثنان».' },
        { q: 'Which one do you have only ONE of?',
          qAr: 'أي جزء لديك منه واحد فقط؟',
          opts: [{ t: 'ears', icon: 'ear' }, { t: 'hands', icon: 'hand' }, { t: 'nose', icon: 'nose' }],
          correct: 2,
          fb: 'Nose is in the "I have one" column; ears and hands are in the other one.',
          fbAr: 'كلمة nose في عمود «لدي واحد»، أما ears و hands ففي العمود الآخر.' }
      ],
      followup: [
        { q: 'Sami asks: "Do you have two noses?" Noor answers:',
          qAr: 'يسأل سامي: هل لديكِ أنفان؟ فتجيب نور:',
          opts: [{ t: 'Yes, I do.' }, { t: "No, I don't." }, { t: 'Yes, she does.' }],
          correct: 1,
          fb: 'A Do you…? question about yourself is answered with I, not she.',
          fbAr: 'السؤال بـ Do you يُجاب عنه بـ I وليس بـ she.' },
        { q: 'One foot, two ____',
          qAr: 'قدم واحدة، قدمان: ما الجمع الصحيح؟',
          opts: [{ t: 'foots' }, { t: 'feet', icon: 'foot' }, { t: 'feets' }],
          correct: 1,
          fb: 'Foot has an irregular plural: feet.',
          fbAr: 'جمع foot شاذ: feet.' },
        { q: 'How many ears does Noor have?',
          qAr: 'كم أذنًا لدى نور؟',
          opts: [{ t: 'Two' }, { t: 'One' }, { t: 'Ten' }],
          correct: 0,
          fb: 'She says: "I have two ears."',
          fbAr: 'تقول نور: لديّ أذنان.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'body parts',
        title: 'One or two?',
        titleAr: 'واحد أم اثنان؟',
        prompt: 'Put each body part in the right column.',
        promptAr: 'ضع كل جزء من الجسم في العمود الصحيح.',
        bins: [{ id: 'one', label: 'I have one', labelAr: 'لدي واحد' },
               { id: 'two', label: 'I have two', labelAr: 'لدي اثنان' }],
        items: [
          { icon: 'head', label: 'head', bin: 'one' },
          { icon: 'eye', label: 'eyes', bin: 'two' },
          { icon: 'nose', label: 'nose', bin: 'one' },
          { icon: 'ear', label: 'ears', bin: 'two' },
          { icon: 'hand', label: 'hands', bin: 'two' },
          { icon: 'stomach', label: 'stomach', bin: 'one' },
          { icon: 'leg', label: 'legs', bin: 'two' },
          { icon: 'back', label: 'back', bin: 'one' },
          { icon: 'arm', label: 'arms', bin: 'two' }
        ]
      },

      speaking: {
        focus: 'Naming parts of the body',
        focusAr: 'تسمية أجزاء الجسم',
        tip: 'Count before you speak: one nose, but two eyes, two ears, two hands.'
      }
    },

    /* ========================= 03 ========================= */
    {
      id: '03-clinic-call',
      number: '03',
      title: 'The Call to Downtown Clinic',
      titleAr: 'المكالمة إلى عيادة وسط المدينة',
      tag: 'Phone call',
      tagAr: 'مكالمة هاتفية',
      icon: 'phone',
      scene: 'phonecall',
      objective: "I need to see the doctor. · What's the matter? · Is 2:00 OK?",
      objectiveAr: 'حجز موعد عند الطبيب عبر الهاتف',
 bookRef: 'Lesson 4',
      intro: 'Kara is calling the clinic. Read the note by the phone, listen to the call, then make the call yourself.',
      introAr: 'كارا تتصل بالعيادة. اقرأ الورقة بجانب الهاتف، واستمع إلى المكالمة، ثم أجرِ المكالمة بنفسك.',

      readingTitle: 'A note by the phone',
      readingTitleAr: 'ورقة بجانب الهاتف',
      reading: [
        { t: 'Before you call', head: true },
        { t: 'Say your name', icon: 'form' },
        { t: 'Say: I need to see the doctor.', icon: 'doctor' },
        { t: 'Say the problem', icon: 'stomachache' },
        { t: 'Ask about the time', icon: 'clock' },
        { t: 'Downtown Clinic', icon: 'clinic', price: '(555) 2000' },
        { t: 'Kara has a stomachache.', note: true }
      ],
      readingAr: 'قبل الاتصال: قل اسمك، وقل I need to see the doctor، واذكر المشكلة، واسأل عن الوقت. عيادة وسط المدينة. كارا عندها ألم في المعدة.',

      listenTitle: 'The phone call',
      listenTitleAr: 'المكالمة',
      lines: [
        ['Clerk', 'Hello, Downtown Clinic.',          'مرحبًا، عيادة وسط المدينة.',
          { cue: 'hello clinic phone',
            p: 'Answer the phone and name the clinic.',
            pAr: 'الرد على الهاتف وذكر اسم العيادة.' }],
        ['Kara',  'This is Kara Woods.',              'معك كارا وودز.',
          { cue: 'me is face:Kara',
            p: 'Say who is calling.',
            pAr: 'التعريف بالنفس.' }],
        ['Kara',  'I need to see the doctor.',        'أحتاج إلى رؤية الطبيب.',
          { cue: 'me need see doctor',
            p: 'Say what you are calling for.',
            pAr: 'ذكر سبب الاتصال: الحاجة إلى رؤية الطبيب.' }],
        ['Clerk', "What's the matter?",               'ما المشكلة؟',
          { cue: 'what hurt',
            p: 'Ask what is wrong.',
            pAr: 'السؤال عن المشكلة.' }],
        ['Kara',  'I have a stomachache.',            'عندي ألم في المعدة.',
          { cue: 'me have stomachache',
            p: 'Say which part of you hurts.',
            pAr: 'الإخبار بوجود ألم في المعدة.' }],
        ['Clerk', 'Is 2:00 OK?',                      'هل الساعة الثانية مناسبة؟',
          { cue: 'time:200 ok ask',
            p: 'Offer a time and ask whether it suits her.',
            pAr: 'عرض موعد الساعة الثانية والسؤال إن كان مناسبًا.' }],
        ['Kara',  'Yes, thank you.',                  'نعم، شكرًا لكِ.',
          { cue: 'yes . thanks',
            p: 'Accept, then thank her.',
            pAr: 'القبول ثم الشكر.' }],
        ['Clerk', 'See you at 2:00, Mrs. Woods.',     'أراكِ في الثانية يا سيدة وودز.',
          { cue: 'see you time:200',
            p: 'Close the call by repeating the time.',
            pAr: 'إنهاء المكالمة بتكرار وقت الموعد.' }]
      ],

      preview: [
        { q: 'What does Kara say first?',
          qAr: 'ماذا تقول كارا أولًا؟',
          opts: [{ t: 'I have a stomachache.' }, { t: 'This is Kara Woods.' }, { t: 'Is 2:00 OK?' }],
          correct: 1,
          fb: 'The note says: say your name first.',
          fbAr: 'تقول الورقة: ابدأ باسمك.' },
        { q: 'What should you ask about?',
          qAr: 'عمّ ينبغي أن تسأل؟',
          opts: [{ t: 'The time', icon: 'clock' }, { t: 'The price' }, { t: 'The weather' }],
          correct: 0,
          fb: 'The note says: ask about the time.',
          fbAr: 'تقول الورقة: اسأل عن الوقت.' }
      ],
      followup: [
        { q: 'What is the matter with Kara?',
          qAr: 'ما المشكلة التي تشكو منها كارا؟',
          opts: [{ t: 'A headache', icon: 'headache' }, { t: 'An earache', icon: 'earache' }, { t: 'A stomachache', icon: 'stomachache' }],
          correct: 2,
          fb: 'She says: "I have a stomachache."',
          fbAr: 'تقول: عندي ألم في المعدة.' },
        { q: 'What time does the clerk offer?',
          qAr: 'أي وقت تعرضه الموظفة؟',
          opts: [{ t: '10:00' }, { t: '2:00' }, { t: '4:30' }],
          correct: 1,
          fb: 'The clerk asks: "Is 2:00 OK?"',
          fbAr: 'تسأل الموظفة: هل الساعة الثانية مناسبة؟' },
        { q: 'Complete: "I need to ____ the doctor."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'see' }, { t: 'sees' }, { t: 'seeing' }],
          correct: 0,
          fb: 'After to the verb has no ending: to see.',
          fbAr: 'بعد to يأتي الفعل بلا نهاية: to see.' }
      ],

      challenge: {
        type: 'truefalse',
        title: 'Did you hear it right?',
        titleAr: 'هل سمعت جيدًا؟',
        prompt: 'True or false? Listen again if you are not sure.',
        promptAr: 'صح أم خطأ؟ استمع مرة أخرى إذا لم تكن متأكدًا.',
        items: [
          { t: 'Kara calls the Downtown Clinic.', a: true,
            fb: 'The clerk answers "Hello, Downtown Clinic."' },
          { t: 'Kara has a headache.', a: false,
            fb: 'She says "I have a stomachache."' },
          { t: 'Kara needs to see the doctor.', a: true,
            fb: 'Her second line is "I need to see the doctor."' },
          { t: 'The appointment is at 10:00.', a: false,
            fb: 'The clerk asks "Is 2:00 OK?" and Kara says yes.' },
          { t: 'Kara says yes to the time.', a: true,
            fb: 'She answers "Yes, thank you."' }
        ]
      },

      speaking: {
        focus: 'Making a doctor\'s appointment',
        focusAr: 'حجز موعد عند الطبيب',
        tip: 'Four moves: your name, "I need to see the doctor", the problem, then yes to a time.'
      }
    },

    /* ========================= 04 ========================= */
    {
      id: '04-appointment-book',
      number: '04',
      title: 'Four Names in the Appointment Book',
      titleAr: 'أربعة أسماء في دفتر المواعيد',
      tag: 'Days and times',
      tagAr: 'الأيام والأوقات',
      icon: 'appointment',
      scene: 'calendar',
      objective: "When is the appointment? — It's on Wednesday at 8:00.",
      objectiveAr: 'السؤال عن موعد والإجابة باليوم والساعة',
 bookRef: 'Lesson 4',
      intro: 'The clinic book is full this week. Read the list, listen to the doctor and the clerk, and put each person on the right day.',
      introAr: 'دفتر العيادة ممتلئ هذا الأسبوع. اقرأ القائمة، واستمع إلى الطبيب والموظفة، وضع كل شخص في يومه الصحيح.',

      readingTitle: 'This week at the clinic',
      readingTitleAr: 'هذا الأسبوع في العيادة',
      reading: [
        { t: 'This week at the clinic', head: true },
        { t: 'Kara', icon: 'appointment', price: 'Wednesday, 8:00' },
        { t: 'Adam', icon: 'appointment', price: 'Monday, 9:00' },
        { t: 'Marge', icon: 'appointment', price: 'Thursday, 8:30' },
        { t: 'Harry', icon: 'appointment', price: 'Friday, 9:30' },
        { t: 'The clinic opens at 8:00 every morning.', note: true }
      ],
      readingAr: 'هذا الأسبوع في العيادة: كارا يوم الأربعاء في الثامنة، وآدم يوم الاثنين في التاسعة، ومارج يوم الخميس في الثامنة والنصف، وهاري يوم الجمعة في التاسعة والنصف. تفتح العيادة في الثامنة كل صباح.',

      listenTitle: 'The doctor checks the book',
      listenTitleAr: 'الطبيب يراجع الدفتر',
      lines: [
        ['Doctor', "When is Kara's appointment?",          'متى موعد كارا؟',
          { cue: 'when appointment',
            p: 'Ask for the time of Kara\'s appointment.',
            pAr: 'السؤال عن موعد كارا.' }],
        ['Clerk',  "It's on Wednesday at 8:00.",           'موعدها يوم الأربعاء في الثامنة.',
          { cue: 'dow:3 time:800',
            p: 'Give the day and the time.',
            pAr: 'ذكر اليوم والساعة.' }],
        ['Doctor', 'Does Adam come on Monday?',            'هل يأتي آدم يوم الاثنين؟',
          { cue: 'he come dow:1 ask',
            p: 'Ask whether Adam comes on the first day of the week.',
            pAr: 'السؤال إن كان آدم يأتي يوم الاثنين.' }],
        ['Clerk',  'Yes, he does. At 9:00.',               'نعم، يأتي يوم الاثنين في التاسعة.',
          { cue: 'yes . he come time:900',
            p: 'Answer yes, then add the time.',
            pAr: 'الإجابة بنعم ثم ذكر الساعة.' }],
        ['Doctor', 'Is Marge on Friday?',                  'هل موعد مارج يوم الجمعة؟',
          { cue: 'she is dow:5 ask',
            p: 'Ask whether Marge is booked on Friday.',
            pAr: 'السؤال إن كان موعد مارج يوم الجمعة.' }],
        ['Clerk',  "No, she isn't. She's on Thursday.",    'لا. موعدها يوم الخميس.',
          { cue: 'no . she not dow:5 . she dow:4',
            p: 'Answer no, then give the right day.',
            pAr: 'الإجابة بلا ثم ذكر اليوم الصحيح.' }],
        ['Doctor', 'Thank you. You have a full week.',     'شكرًا لكِ. أسبوعكِ مزدحم.',
          { cue: 'thanks . you have calendar full',
            p: 'Thank her, then say the week has no room left.',
            pAr: 'الشكر ثم قول إن الأسبوع ممتلئ.' }],
        ['Clerk',  'Four people need the doctor.',         'أربعة أشخاص يحتاجون إلى الطبيب.',
          { cue: 'n:4 people need doctor',
            p: 'Say how many are booked in.',
            pAr: 'ذكر عدد الأشخاص الذين يحتاجون إلى الطبيب.' }]
      ],

      preview: [
        { q: "What day is Kara's appointment?",
          qAr: 'في أي يوم موعد كارا؟',
          opts: [{ t: 'Monday' }, { t: 'Wednesday' }, { t: 'Friday' }],
          correct: 1,
          fb: 'The list says: Kara — Wednesday, 8:00.',
          fbAr: 'تقول القائمة: كارا يوم الأربعاء في الثامنة.' },
        { q: 'Who comes on Monday?',
          qAr: 'من يأتي يوم الاثنين؟',
          opts: [{ t: 'Adam' }, { t: 'Marge' }, { t: 'Harry' }],
          correct: 0,
          fb: 'The list says: Adam — Monday, 9:00.',
          fbAr: 'تقول القائمة: آدم يوم الاثنين في التاسعة.' }
      ],
      followup: [
        { q: 'What time does Adam come?',
          qAr: 'في أي ساعة يأتي آدم؟',
          opts: [{ t: '8:00' }, { t: '8:30' }, { t: '9:00' }],
          correct: 2,
          fb: 'The clerk says: "Yes, he does. At 9:00."',
          fbAr: 'تقول الموظفة: نعم، في التاسعة.' },
        { q: 'Complete: "It\'s ____ Wednesday at 8:00."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'in' }, { t: 'on' }, { t: 'at' }],
          correct: 1,
          fb: 'Days take on; clock times take at.',
          fbAr: 'نستخدم on مع الأيام، و at مع الساعات.' },
        { q: 'Is Marge on Friday?',
          qAr: 'هل موعد مارج يوم الجمعة؟',
          opts: [{ t: 'Yes, she is.' }, { t: 'She has no appointment.' }, { t: "No, she isn't. She's on Thursday." }],
          correct: 2,
          fb: 'Friday belongs to Harry. Marge is on Thursday.',
          fbAr: 'الجمعة موعد هاري، أما مارج فيوم الخميس.' }
      ],

      challenge: {
        type: 'matchgrid',
        title: 'Who comes on which day?',
        titleAr: 'من يأتي في أي يوم؟',
        prompt: 'Tap a box to change it. Use ✓ for the right day and ✗ for a wrong one.',
        promptAr: 'اضغط المربع لتغييره: ✓ لليوم الصحيح، ✗ لليوم الخطأ.',
        okLine: 'Correct. Every person is on the right day.',
        rows: [{ id: 'kara', label: 'Kara' }, { id: 'adam', label: 'Adam' }, { id: 'marge', label: 'Marge' }],
        cols: [{ id: 'mon', label: 'Monday' }, { id: 'wed', label: 'Wednesday' },
               { id: 'thu', label: 'Thursday' }, { id: 'fri', label: 'Friday' }],
        key: { 'kara:mon': 0, 'kara:wed': 1, 'kara:thu': 0, 'kara:fri': 0,
               'adam:mon': 1, 'adam:wed': 0, 'adam:thu': 0, 'adam:fri': 0,
               'marge:mon': 0, 'marge:wed': 0, 'marge:thu': 1, 'marge:fri': 0 },
        legend: 'Each person has exactly one ✓. Every other box is ✗.',
        legendAr: 'لكل شخص علامة ✓ واحدة فقط، وبقية المربعات ✗.'
      },

      speaking: {
        focus: 'Asking when an appointment is',
        focusAr: 'السؤال عن موعد',
        tip: 'The answer has two halves: the day with on, then the time with at.'
      }
    },

    /* ========================= 05 ========================= */
    {
      id: '05-medicine-label',
      number: '05',
      title: 'What the Medicine Label Says',
      titleAr: 'ماذا يقول ملصق الدواء',
      tag: 'Reading a label',
      tagAr: 'قراءة الملصق',
      icon: 'label',
      scene: 'pharmacy',
      objective: 'How much and how often: 1 tsp, 2 tbs, every four hours',
      objectiveAr: 'الكمية وعدد المرات على ملصق الدواء',
 bookRef: 'Lesson 5',
      intro: 'Four medicines, four labels. Read how much and how often, listen to the nurse, and work out one whole day.',
      introAr: 'أربعة أدوية وأربعة ملصقات. اقرأ الكمية وعدد المرات، واستمع إلى الممرضة، ثم احسب يومًا كاملًا.',

      readingTitle: 'Four labels',
      readingTitleAr: 'أربعة ملصقات',
      reading: [
        { t: 'Read the label first', head: true },
        { t: 'For Cough', icon: 'bottle', price: '2 tbs every 6 hours' },
        { t: 'For Headache', icon: 'tablet', price: '2 tablets every 4 hours' },
        { t: 'Cold Medicine', icon: 'medicine', price: '1 tsp three times a day' },
        { t: 'Cough Medicine', icon: 'teaspoon', price: '1 tbs twice a day' },
        { t: 'tsp. = teaspoon · tbs. = tablespoon', note: true },
        { t: 'Ask the nurse if you are not sure.', note: true }
      ],
      readingAr: 'اقرأ الملصق أولًا: دواء السعال ملعقتان كبيرتان كل ست ساعات، ودواء الصداع قرصان كل أربع ساعات، ودواء الزكام ملعقة صغيرة ثلاث مرات في اليوم، وشراب السعال ملعقة كبيرة مرتين في اليوم. اسأل الممرضة إذا لم تكن متأكدًا.',

      listenTitle: 'The nurse explains',
      listenTitleAr: 'الممرضة تشرح',
      lines: [
        ['Nurse', 'This medicine is for your cough.',      'هذا الدواء لسعالك.',
          { cue: 'medicine is cough',
            p: 'Say what the medicine is for.',
            pAr: 'ذكر الغرض من هذا الدواء.' }],
        ['Lucas', 'How much do I take?',                   'كم أتناول منه؟',
          { cue: 'me take howmany',
            p: 'Ask for the amount.',
            pAr: 'السؤال عن المقدار.' }],
        ['Nurse', 'Take two tablespoons.',                 'تناول ملعقتين كبيرتين.',
          { cue: 'take n:2 tablespoons',
            p: 'Give the amount and the spoon.',
            pAr: 'ذكر المقدار ونوع الملعقة.' }],
        ['Lucas', 'How often do I take it?',               'كم مرة أتناوله؟',
          { cue: 'me take howoften',
            p: 'Ask how many times, not how much.',
            pAr: 'السؤال عن عدد مرات تناوله.' }],
        ['Nurse', 'Every six hours. Four times a day.',    'كل ست ساعات، أي أربع مرات في اليوم.',
          { cue: 'every n:6 hours . n:4 per day',
            p: 'Give the gap between doses, then the number a day.',
            pAr: 'ذكر الفاصل الزمني بين الجرعات ثم عدد المرات في اليوم.' }],
        ['Lucas', 'Do I take it with water?',              'هل أتناوله مع الماء؟',
          { cue: 'me take and water ask',
            p: 'Ask what to take it with.',
            pAr: 'السؤال إن كان يؤخذ مع الماء.' }],
        ['Nurse', 'Yes, you do. Read the label again.',    'نعم. اقرأ الملصق مرة أخرى.',
          { cue: 'yes . see label again',
            p: 'Answer yes, then send him back to the label.',
            pAr: 'الإجابة بنعم ثم الطلب بقراءة الملصق مرة أخرى.' }],
        ['Lucas', 'A tablespoon is bigger than a teaspoon.', 'الملعقة الكبيرة أكبر من الملعقة الصغيرة.',
          { cue: 'tablespoon bigger teaspoon',
            p: 'Compare the two spoons.',
            pAr: 'المقارنة بين الملعقة الكبيرة والملعقة الصغيرة.' }]
      ],

      preview: [
        { q: 'How often do you take the headache tablets?',
          qAr: 'كم مرة تُؤخذ أقراص الصداع؟',
          opts: [{ t: 'Every 4 hours', icon: 'clock' }, { t: 'Every 6 hours' }, { t: 'Twice a day' }],
          correct: 0,
          fb: 'The label says: 2 tablets every 4 hours.',
          fbAr: 'يقول الملصق: قرصان كل أربع ساعات.' },
        { q: 'What does tbs. mean?',
          qAr: 'ماذا تعني tbs؟',
          opts: [{ t: 'teaspoon', icon: 'teaspoon' }, { t: 'tablespoon', icon: 'tablespoon' }, { t: 'tablet', icon: 'tablet' }],
          correct: 1,
          fb: 'The reading note says tbs. = tablespoon, the big spoon.',
          fbAr: 'تقول الملاحظة: tbs تعني الملعقة الكبيرة.' }
      ],
      followup: [
        { q: 'How much cold medicine do you take?',
          qAr: 'كم مقدار دواء الزكام؟',
          opts: [{ t: '1 tablespoon' }, { t: '2 tablets' }, { t: '1 teaspoon', icon: 'teaspoon' }],
          correct: 2,
          fb: 'The label says: 1 tsp three times a day. A tsp is a teaspoon.',
          fbAr: 'يقول الملصق: ملعقة صغيرة ثلاث مرات في اليوم.' },
        { q: 'Which spoon is bigger?',
          qAr: 'أي ملعقة أكبر؟',
          opts: [{ t: 'A teaspoon' }, { t: 'A tablespoon', icon: 'tablespoon' }, { t: 'They are the same' }],
          correct: 1,
          fb: 'Lucas says it at the end: "A tablespoon is bigger than a teaspoon."',
          fbAr: 'يقول لوكاس في النهاية: الملعقة الكبيرة أكبر من الصغيرة.' },
        { q: 'How many times a day is "every six hours"?',
          qAr: 'كم مرة في اليوم تعني «كل ست ساعات»؟',
          opts: [{ t: 'Two' }, { t: 'Three' }, { t: 'Four' }],
          correct: 2,
          fb: 'A day has 24 hours, and 24 ÷ 6 = 4. The nurse says so too.',
          fbAr: 'اليوم أربع وعشرون ساعة، و24 ÷ 6 = 4، وهذا ما تقوله الممرضة.' }
      ],

      challenge: {
        type: 'mathrows',
        title: 'How much in one whole day?',
        titleAr: 'كم المقدار في يوم كامل؟',
        prompt: 'Each label says how much and how many times. Type the total for ONE DAY.',
        promptAr: 'يذكر كل ملصق المقدار وعدد المرات. اكتب المجموع ليوم كامل.',
        pre: '',
        post: 'in one day',
        okLine: 'That is how much goes in you in one whole day.',
        hintLine: 'Count again: how much each time, times how many times a day.',
        rows: [
          { label: 'Cough: 2 tbs, 4 times a day', icon: 'bottle', unit: 2, qty: 4, answer: 8 },
          { label: 'Headache: 2 tablets, 6 times a day', icon: 'tablet', unit: 2, qty: 6, answer: 12 },
          { label: 'Cold: 1 tsp, 3 times a day', icon: 'medicine', unit: 1, qty: 3, answer: 3 }
        ]
      },

      speaking: {
        focus: 'Asking how much and how often',
        focusAr: 'السؤال عن المقدار وعدد المرات',
        tip: 'Two questions do all the work: "How much do I take?" and "How often do I take it?"'
      }
    },

    /* ========================= 06 ========================= */
    {
      id: '06-sick-day',
      number: '06',
      title: 'Allie Is Not at Work',
      titleAr: 'آلي ليست في العمل',
      tag: 'Reporting sickness',
      tagAr: 'الإبلاغ عن المرض',
      icon: 'form',
      scene: 'office',
      objective: 'Telling work you are sick · an appointment in the morning',
      objectiveAr: 'إبلاغ العمل بالمرض وذكر الموعد',
 bookRef: 'Lesson 2, At Work',
      intro: 'Allie is not at her desk. Read the sickness report on her phone, listen to the call, and find out why.',
      introAr: 'آلي ليست على مكتبها. اقرأ تقرير المرض على هاتفها، واستمع إلى المكالمة، واعرف السبب.',

      readingTitle: 'The sickness report',
      readingTitleAr: 'تقرير المرض',
      reading: [
        { t: 'Sickness report', head: true },
        { t: 'Who', icon: 'form', price: 'Allie Thomas' },
        { t: 'Start', price: '07/19' },
        { t: 'End', price: '07/19' },
        { t: 'Notes', icon: 'email', price: 'My daughter is sick.' },
        { t: 'Allie has a doctor appointment in the morning.', note: true }
      ],
      readingAr: 'تقرير المرض: الاسم آلي توماس، من 19/07 إلى 19/07، والملاحظة: ابنتي مريضة. عند آلي موعد عند الطبيب في الصباح.',

      listenTitle: 'The call to the manager',
      listenTitleAr: 'المكالمة مع المدير',
      lines: [
        ['Sami',  'Good morning. Where is Allie?',           'صباح الخير. أين آلي؟',
          { cue: 'hello morning . where face:Allie',
            p: 'Greet, then ask where Allie is.',
            pAr: 'إلقاء تحية الصباح والسؤال عن مكان آلي.' }],
        ['Allie', "I'm not going to work today.",            'لن أذهب إلى العمل اليوم.',
          { cue: 'me not go work today',
            p: 'Say you are staying away from work today.',
            pAr: 'الإخبار بعدم الذهاب إلى العمل اليوم.' }],
        ['Sami',  "What's the matter?",                      'ما المشكلة؟',
          { cue: 'what hurt',
            p: 'Ask what is wrong.',
            pAr: 'السؤال عن المشكلة.' }],
        ['Allie', 'My daughter is sick. She has a fever.',   'ابنتي مريضة. عندها حمّى.',
          { cue: 'me daughter sick . she have fever',
            p: 'Say who is ill, then what she has.',
            pAr: 'ذكر أن الابنة مريضة ثم ذكر ما تشكو منه.' }],
        ['Sami',  'Do you have an appointment?',             'هل لديكِ موعد؟',
          { cue: 'you have appointment ask',
            p: 'Ask whether she has booked a doctor.',
            pAr: 'السؤال عن وجود موعد.' }],
        ['Allie', "Yes, I do. It's in the morning.",         'نعم، لديّ موعد في الصباح.',
          { cue: 'yes . morning',
            p: 'Answer yes, then say which part of the day.',
            pAr: 'الإجابة بنعم ثم ذكر أن الموعد في الصباح.' }],
        ['Sami',  'OK. Send the sickness report.',           'حسنًا. أرسلي تقرير المرض.',
          { cue: 'ok . you give form',
            p: 'Agree, then ask for the form.',
            pAr: 'الموافقة ثم الطلب بإرسال تقرير المرض.' }],
        ['Allie', 'I have it on my phone.',                  'التقرير على هاتفي.',
          { cue: 'me have form phone',
            p: 'Say where the form is.',
            pAr: 'ذكر مكان التقرير: على الهاتف.' }]
      ],

      preview: [
        { q: 'Who is sick?',
          qAr: 'من المريض؟',
          opts: [{ t: 'Allie' }, { t: 'Sami' }, { t: "Allie's daughter" }],
          correct: 2,
          fb: 'The note says: "My daughter is sick."',
          fbAr: 'تقول الملاحظة: ابنتي مريضة.' },
        { q: 'When is the doctor appointment?',
          qAr: 'متى الموعد عند الطبيب؟',
          opts: [{ t: 'In the morning', icon: 'clock' }, { t: 'In the afternoon' }, { t: 'At night' }],
          correct: 0,
          fb: 'The report says the appointment is in the morning.',
          fbAr: 'يقول التقرير إن الموعد في الصباح.' }
      ],
      followup: [
        { q: 'Is Allie going to work today?',
          qAr: 'هل ستذهب آلي إلى العمل اليوم؟',
          opts: [{ t: 'Yes, she is.' }, { t: "No, she isn't." }, { t: 'She is at work now.' }],
          correct: 1,
          fb: 'Her first line is "I\'m not going to work today."',
          fbAr: 'تقول في أول جملة: لن أذهب إلى العمل اليوم.' },
        { q: 'What does Sami ask Allie to send?',
          qAr: 'ماذا يطلب سامي من آلي أن ترسل؟',
          opts: [{ t: 'The sickness report', icon: 'form' }, { t: 'An email', icon: 'email' }, { t: 'A photo' }],
          correct: 0,
          fb: 'He says: "Send the sickness report."',
          fbAr: 'يقول: أرسلي تقرير المرض.' },
        { q: 'Complete: "My daughter ____ a fever."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'have' }, { t: 'has' }, { t: 'having' }],
          correct: 1,
          fb: 'My daughter is one person, he/she, so the verb is has.',
          fbAr: 'الفاعل مفرد غائب، لذلك نستخدم has.' }
      ],

      challenge: {
        type: 'truefalse',
        title: 'Read the report again',
        titleAr: 'اقرأ التقرير مرة أخرى',
        prompt: 'True or false? Every answer is on the phone or in the call.',
        promptAr: 'صح أم خطأ؟ كل إجابة موجودة في الهاتف أو في المكالمة.',
        items: [
          { t: 'Allie is going to work today.', a: false,
            fb: 'She says "I\'m not going to work today."' },
          { t: "Allie's daughter has a fever.", a: true,
            fb: '"My daughter is sick. She has a fever."' },
          { t: 'Allie has a doctor appointment in the morning.', a: true,
            fb: 'The report and her own answer both say the morning.' },
          { t: 'Allie sends the report by letter.', a: false,
            fb: 'She says "I have it on my phone."' },
          { t: 'Sami is at work.', a: true,
            fb: 'He is the one asking where Allie is.' }
        ]
      },

      speaking: {
        focus: 'Telling work that you are sick',
        focusAr: 'إبلاغ العمل بالمرض',
        tip: 'Say three things: you are not coming, what the matter is, and when the appointment is.'
      }
    },

    /* ========================= 07 ========================= */
    {
      id: '07-doctor-questions',
      number: '07',
      title: "Yes, I Do. No, I Don't.",
      titleAr: 'نعم أعاني، لا لا أعاني',
      tag: "Doctor's questions",
      tagAr: 'أسئلة الطبيب',
      icon: 'doctor',
      scene: 'exam',
      objective: "Do you have …? Yes, I do. / Does he have …? No, he doesn't.",
      objectiveAr: 'أسئلة نعم/لا بـ have والإجابات القصيرة',
 bookRef: 'Lesson 3',
      intro: 'The doctor asks Eva four questions and writes the answers down. Read the chart, listen, and answer for her.',
      introAr: 'يسأل الطبيب إيفا أربعة أسئلة ويكتب الإجابات. اقرأ الورقة، واستمع، ثم أجب بدلًا منها.',

      readingTitle: "The doctor's chart",
      readingTitleAr: 'ورقة الطبيب',
      reading: [
        { t: 'Eva — today', head: true },
        { t: 'sore throat', icon: 'sorethroat', price: 'yes' },
        { t: 'stomachache', icon: 'stomachache', price: 'no' },
        { t: 'fever', icon: 'fever', price: 'yes' },
        { t: 'earache', icon: 'earache', price: 'no' },
        { t: 'I have · you have · we have — he has · she has', note: true }
      ],
      readingAr: 'ورقة إيفا اليوم: التهاب في الحلق نعم، ألم في المعدة لا، حمّى نعم، ألم في الأذن لا. نقول I have و you have و we have، ونقول he has و she has.',

      listenTitle: 'In the examination room',
      listenTitleAr: 'في غرفة الفحص',
      lines: [
        ['Doctor', 'Do you have a sore throat?',            'هل عندكِ التهاب في الحلق؟',
          { cue: 'you have sorethroat ask',
            p: 'Ask about the throat.',
            pAr: 'السؤال عن وجود ألم في الحلق.' }],
        ['Eva',    'Yes, I do. It hurts.',                  'نعم، عندي التهاب في الحلق.',
          { cue: 'yes . throat hurt',
            p: 'Answer yes, then say it is painful.',
            pAr: 'الإجابة بنعم ثم قول إنه مؤلم.' }],
        ['Doctor', 'Do you have a stomachache?',            'هل عندكِ ألم في المعدة؟',
          { cue: 'you have stomachache ask',
            p: 'Ask about a different part.',
            pAr: 'السؤال عن وجود ألم في المعدة.' }],
        ['Eva',    "No, I don't.",                          'لا، ليس عندي ألم في المعدة.',
          { cue: 'no . me not have stomachache',
            p: 'Answer no.',
            pAr: 'الإجابة بلا.' }],
        ['Doctor', 'You have a fever. Take this medicine.',  'عندكِ حمّى. تناولي هذا الدواء.',
          { cue: 'you have fever . take medicine',
            p: 'Give the finding, then the instruction.',
            pAr: 'الإخبار بوجود حمّى ثم الطلب بتناول هذا الدواء.' }],
        ['Eva',    'Does my son have the flu?',             'هل عند ابني إنفلونزا؟',
          { cue: 'me son have flu ask',
            p: 'Ask about someone in your family.',
            pAr: 'السؤال إن كان الابن مصابًا بالإنفلونزا.' }],
        ['Doctor', "No, he doesn't. He has a cold.",        'لا، ليس عنده إنفلونزا. عنده زكام.',
          { cue: 'no . he not have flu . he have cold',
            p: 'Answer no, then say what he has instead.',
            pAr: 'الإجابة بلا ثم ذكر ما يشكو منه بدلًا من ذلك.' }],
        ['Eva',    'Thank you. We have many questions.',    'شكرًا لك. لدينا أسئلة كثيرة.',
          { cue: 'thanks . we have many question',
            p: 'Thank him, then say there is a lot to ask.',
            pAr: 'الشكر ثم قول إن هناك أسئلة كثيرة.' }]
      ],

      preview: [
        { q: 'Does Eva have a fever?',
          qAr: 'هل عند إيفا حمّى؟',
          opts: [{ t: 'Yes, she does.', icon: 'fever' }, { t: "No, she doesn't." }, { t: 'The chart does not say.' }],
          correct: 0,
          fb: 'The chart says: fever — yes.',
          fbAr: 'تقول الورقة: حمّى — نعم.' },
        { q: 'Does Eva have a stomachache?',
          qAr: 'هل عند إيفا ألم في المعدة؟',
          opts: [{ t: 'Yes, she does.' }, { t: "No, she doesn't." }, { t: 'She has an earache.' }],
          correct: 1,
          fb: 'The chart says: stomachache — no.',
          fbAr: 'تقول الورقة: ألم في المعدة — لا.' }
      ],
      followup: [
        { q: 'Eva asks about her son. What does the doctor answer?',
          qAr: 'تسأل إيفا عن ابنها. بماذا يجيب الطبيب؟',
          opts: [{ t: 'Yes, he does.' }, { t: 'He has the flu.' }, { t: "No, he doesn't. He has a cold." }],
          correct: 2,
          fb: 'The son has a cold, not the flu.',
          fbAr: 'عند الابن زكام وليس إنفلونزا.' },
        { q: 'Complete: "She ____ a fever."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'have' }, { t: 'has' }, { t: 'haves' }],
          correct: 1,
          fb: 'He and she take has.',
          fbAr: 'مع he و she نستخدم has.' },
        { q: 'Complete: "I ____ a sore throat."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'have' }, { t: 'has' }, { t: 'haves' }],
          correct: 0,
          fb: 'I, you, we and they all take have.',
          fbAr: 'مع I و you و we و they نستخدم have.' }
      ],

      challenge: {
        type: 'matchgrid',
        title: 'Who has what?',
        titleAr: 'من عنده ماذا؟',
        prompt: 'Tap a box to change it. Use ✓ for "has it" and ✗ for "does not have it".',
        promptAr: 'اضغط المربع لتغييره: ✓ يعاني منه، ✗ لا يعاني منه.',
        okLine: 'Correct. You matched each person to the problem the doctor names.',
        rows: [{ id: 'eva', label: 'Eva' }, { id: 'son', label: 'Her son' }],
        cols: [{ id: 'sorethroat', label: 'sore throat', icon: 'sorethroat' },
               { id: 'fever', label: 'fever', icon: 'fever' },
               { id: 'flu', label: 'flu', icon: 'flu' },
               { id: 'cold', label: 'cold', icon: 'cold' }],
        key: { 'eva:sorethroat': 1, 'eva:fever': 1, 'eva:flu': null, 'eva:cold': null,
               'son:sorethroat': null, 'son:fever': null, 'son:flu': 0, 'son:cold': 1 },
        legend: 'Grey boxes: the conversation does not say. Leave them empty.',
        legendAr: 'المربعات الرمادية: المحادثة لا تذكرها. اتركها فارغة.'
      },

      speaking: {
        focus: 'Answering the doctor in short answers',
        focusAr: 'الإجابة عن أسئلة الطبيب بإجابات قصيرة',
        tip: 'Do you…? → Yes, I do. / No, I don\'t.   Does he…? → Yes, he does. / No, he doesn\'t.'
      }
    },

    /* ========================= 08 ========================= */
    {
      id: '08-lucas-morning',
      number: '08',
      title: "Lucas's Bad Morning",
      titleAr: 'صباح لوكاس السيئ',
      tag: 'Unit review',
      tagAr: 'مراجعة الوحدة',
      icon: 'bed',
      scene: 'bedroom',
      objective: 'Review: have and has · sick, medicine, appointment, work',
      objectiveAr: 'مراجعة: have و has والمفردات الصحية',
 bookRef: 'Teamwork & Language Review',
      intro: 'It is 8:00 in the morning and Lucas is still on his bed. Read what is on the table, listen, and decide what he should do.',
      introAr: 'الساعة الثامنة صباحًا ولا يزال لوكاس على سريره. اقرأ ما على الطاولة، واستمع، ثم قرّر ماذا ينبغي أن يفعل.',

      readingTitle: "On Lucas's table",
      readingTitleAr: 'على طاولة لوكاس',
      reading: [
        { t: "In Lucas's room", head: true },
        { t: 'cold medicine', icon: 'medicine' },
        { t: 'a bottle of tablets', icon: 'bottle', price: 'one every four hours' },
        { t: 'tissues', icon: 'tissue' },
        { t: 'the clock', icon: 'clock', price: '8:00 a.m.' },
        { t: 'a note', icon: 'form', price: 'Doctor — 10 a.m.' },
        { t: 'Lucas is sick. He is not going to work.', note: true }
      ],
      readingAr: 'في غرفة لوكاس: دواء زكام، وزجاجة أقراص قرص واحد كل أربع ساعات، ومناديل، والساعة تشير إلى الثامنة صباحًا، وورقة مكتوب عليها: الطبيب في العاشرة. لوكاس مريض ولن يذهب إلى العمل.',

      listenTitle: 'A friend calls',
      listenTitleAr: 'صديقة تتصل',
      lines: [
        ['Rana',  'Good morning, Lucas. How are you?',      'صباح الخير يا لوكاس. كيف حالك؟',
          { cue: 'hello morning face:Lucas . you ok ask',
            p: 'Greet Lucas by name, then ask after him.',
            pAr: 'تحية لوكاس والسؤال عن حاله.' }],
        ['Lucas', "I'm sick. I have a fever.",              'أنا مريض. عندي حمّى.',
          { cue: 'me sick . me have fever',
            p: 'Say you are ill, then what you have.',
            pAr: 'الإخبار بالمرض ثم ذكر وجود حمّى.' }],
        ['Rana',  'Do you have medicine at home?',          'هل عندك دواء في البيت؟',
          { cue: 'you have medicine in home ask',
            p: 'Ask whether there is any medicine in the house.',
            pAr: 'السؤال عن وجود دواء في البيت.' }],
        ['Lucas', "Yes, I do. It's on the table.",          'نعم، الدواء على الطاولة.',
          { cue: 'yes . medicine here',
            p: 'Answer yes, then say where it is.',
            pAr: 'الإجابة بنعم ثم ذكر مكان الدواء.' }],
        ['Rana',  'Do you have an appointment today?',      'هل عندك موعد اليوم؟',
          { cue: 'you have appointment today ask',
            p: 'Ask about today.',
            pAr: 'السؤال عن وجود موعد اليوم.' }],
        ['Lucas', 'Yes. The doctor is at 10 a.m.',          'نعم. الطبيب في العاشرة صباحًا.',
          { cue: 'yes . doctor time:1000 morning',
            p: 'Answer yes, then give the hour.',
            pAr: 'الإجابة بنعم ثم ذكر وقت الموعد.' }],
        ['Rana',  "Stay home. Don't go to work.",           'ابقَ في البيت. لا تذهب إلى العمل.',
          { cue: 'you in home . not go work',
            p: 'Tell him where to be, and where not to go.',
            pAr: 'الطلب بالبقاء في البيت وعدم الذهاب إلى العمل.' }],
        ['Lucas', 'I take one tablet every four hours.',    'أتناول قرصًا واحدًا كل أربع ساعات.',
          { cue: 'me take n:1 tablet every n:4 hours',
            p: 'Say how many you take and how often.',
            pAr: 'ذكر عدد الأقراص وكل كم ساعة تؤخذ.' }]
      ],

      preview: [
        { q: 'What does the clock say?',
          qAr: 'ماذا تشير إليه الساعة؟',
          opts: [{ t: '8:00 a.m.', icon: 'clock' }, { t: '10 a.m.' }, { t: '4:00 p.m.' }],
          correct: 0,
          fb: 'The clock on the table says 8:00 a.m.',
          fbAr: 'الساعة على الطاولة تشير إلى الثامنة صباحًا.' },
        { q: 'When is the doctor?',
          qAr: 'متى موعد الطبيب؟',
          opts: [{ t: 'At 8 a.m.' }, { t: 'At 10 a.m.', icon: 'appointment' }, { t: 'Tomorrow' }],
          correct: 1,
          fb: 'The note says: Doctor — 10 a.m.',
          fbAr: 'تقول الورقة: الطبيب في العاشرة صباحًا.' }
      ],
      followup: [
        { q: 'Is Lucas going to work today?',
          qAr: 'هل سيذهب لوكاس إلى العمل اليوم؟',
          opts: [{ t: 'Yes, he is.' }, { t: "No, he isn't." }, { t: 'He is at work now.' }],
          correct: 1,
          fb: 'He is sick, and Rana tells him to stay home.',
          fbAr: 'هو مريض، ورنا تطلب منه البقاء في البيت.' },
        { q: 'How often does Lucas take a tablet?',
          qAr: 'كم مرة يتناول لوكاس قرصًا؟',
          opts: [{ t: 'Twice a day' }, { t: 'Every day' }, { t: 'Every four hours', icon: 'clock' }],
          correct: 2,
          fb: 'His last line: "I take one tablet every four hours."',
          fbAr: 'يقول في آخر جملة: أتناول قرصًا واحدًا كل أربع ساعات.' },
        { q: 'What does Rana tell Lucas to do?',
          qAr: 'بماذا تنصح رنا لوكاس؟',
          opts: [{ t: 'Go to work', icon: 'work' }, { t: 'Stay home', icon: 'home' }, { t: 'Call the office' }],
          correct: 1,
          fb: 'She says: "Stay home. Don\'t go to work."',
          fbAr: 'تقول: ابقَ في البيت ولا تذهب إلى العمل.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'words',
        title: 'Three columns',
        titleAr: 'ثلاثة أعمدة',
        prompt: 'Put every word you know in the right column.',
        promptAr: 'ضع كل كلمة تعرفها في العمود الصحيح.',
        bins: [{ id: 'body', label: 'Parts of the body', labelAr: 'أجزاء الجسم' },
               { id: 'problem', label: 'Health problems', labelAr: 'مشكلات صحية' },
               { id: 'other', label: 'Other', labelAr: 'أخرى' }],
        items: [
          { icon: 'head', label: 'head', bin: 'body' },
          { icon: 'fever', label: 'fever', bin: 'problem' },
          { icon: 'medicine', label: 'medicine', bin: 'other' },
          { icon: 'stomach', label: 'stomach', bin: 'body' },
          { icon: 'cough', label: 'cough', bin: 'problem' },
          { icon: 'appointment', label: 'appointment', bin: 'other' },
          { icon: 'back', label: 'back', bin: 'body' },
          { icon: 'flu', label: 'flu', bin: 'problem' },
          { icon: 'tablet', label: 'tablet', bin: 'other' }
        ]
      },

      speaking: {
        focus: 'Saying how you are and what you will do',
        focusAr: 'التعبير عن حالتك وما ستفعله',
        tip: 'Answer with I\'m sick / I have a ___, then say the medicine and the appointment.'
      }
    }

  ],

  /* ============================================================
     THE READING PAGES

     SIX, not four. Unit 7 had eight missions that fell into four
     natural pairs, so four texts covered it. Unit 8's eight do not
     pair that way: the body, the symptoms, the phone call, the
     appointment book, the label and the sick day are six separate
     things, and forcing the label under the same text as the body
     parts would have produced a text about nothing. Only two pairs
     were honest - the waiting room with the doctor's questions, and
     the sick day with the review - so six it is.

     Three questions after the text, not one. One question cannot
     tell a learner who read a hundred words from one who read the
     first line.
     ============================================================ */
  readings: [

    /* ========================= R1 ========================= */
    {
      id: 'r1-parts-of-the-body',
      number: 'R1',
      title: 'The Parts of the Body',
      titleAr: 'أجزاء الجسم',
      tag: 'One of this, two of these',
      tagAr: 'واحد من هذا، اثنان من هذه',
      icon: 'body',
      covers: ['02-body-parts'],
      primary: '02-body-parts',
      objective: 'Parts of the body · one … / two …',
      objectiveAr: 'أجزاء الجسم: واحد واثنان',
 bookRef: 'Goes with Lesson 1',
      intro: 'Some parts of the body come one at a time. Others come in a pair. Read the text, then go back to the body parts.',
      introAr: 'بعض أجزاء الجسم مفرد، وبعضها زوج. اقرأ النص ثم عد إلى درس أجزاء الجسم.',

      passage: [
        { t: 'The body has many parts. A person has one head. A person has one nose and one mouth. One back carries many parts.',
          ar: 'للجسم أجزاء كثيرة. للشخص رأس واحد. وله أنف واحد وفم واحد. وظهر واحد يحمل أجزاء كثيرة.' },
        { t: 'Some parts come in a pair. Two eyes make a pair. Two ears hear the nurse. Two feet carry the body all day.',
          ar: 'بعض الأجزاء تأتي في زوج. العينان تصنعان زوجًا. والأذنان تسمعان الممرضة. والقدمان تحملان الجسم طوال اليوم.' },
        { t: 'The arm and the hand work together. The leg and the foot work together. One arm has one hand. One leg has one foot.',
          ar: 'الذراع واليد تعملان معًا. والساق والقدم تعملان معًا. لكل ذراع يد واحدة. ولكل ساق قدم واحدة.' },
        { t: 'A doctor asks about one part. The answer names that part. The nurse writes it on a form. The right name helps the doctor.',
          ar: 'يسأل الطبيب عن جزء واحد. والجواب يذكر ذلك الجزء. وتكتب الممرضة ذلك في استمارة. والاسم الصحيح يساعد الطبيب.' }
      ],

      gloss: [
        { w: 'a part', ar: 'جزء', icon: 'body' },
        /* No icon: a pair is a number, not a thing, so the film plays
           the word itself at size rather than a drawing of nothing. */
        { w: 'a pair', ar: 'زوج' },
        { w: 'an arm', ar: 'ذراع', icon: 'arm' },
        { w: 'a form', ar: 'استمارة', icon: 'form' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'للجسم أجزاء كثيرة.', ico: ['body'], move: 'pop' },
        { ar: 'للشخص رأس واحد.', ico: ['head'], move: 'pop' },
        { ar: 'وله أنف واحد وفم واحد.', ico: ['nose', 'mouth'], move: 'count' },
        { ar: 'وظهر واحد يحمل أجزاء كثيرة.', ico: ['back', 'body'], move: 'rise' },
        /* paragraph 2 - the pairs arrive two at a time */
        { ar: 'بعض الأجزاء تأتي في زوج.', ico: ['eyes', 'ears', 'feet'], move: 'count' },
        { ar: 'العينان تصنعان زوجًا.', ico: ['eyes'], move: 'pop' },
        { ar: 'والأذنان تسمعان الممرضة.', ico: ['ears', 'nurse'], move: 'pop' },
        { ar: 'والقدمان تحملان الجسم طوال اليوم.', ico: ['feet', 'body'], move: 'cross' },
        /* paragraph 3 */
        { ar: 'الذراع واليد تعملان معًا.', ico: ['arm', 'hand'], move: 'count' },
        { ar: 'والساق والقدم تعملان معًا.', ico: ['leg', 'foot'], move: 'count' },
        { ar: 'لكل ذراع يد واحدة.', ico: ['arm', 'hand'], move: 'pop' },
        { ar: 'ولكل ساق قدم واحدة.', ico: ['leg', 'foot'], move: 'pop' },
        /* paragraph 4 - the question pops, the answer glows */
        { ar: 'يسأل الطبيب عن جزء واحد.', ico: ['doctor', 'question'], move: 'pop' },
        { ar: 'والجواب يذكر ذلك الجزء.', ico: ['body'], move: 'glow' },
        { ar: 'وتكتب الممرضة ذلك في استمارة.', ico: ['nurse', 'form'], move: 'rise' },
        { ar: 'والاسم الصحيح يساعد الطبيب.', ico: ['form', 'doctor'], move: 'glow' }
      ],

      preview: [
        { q: 'How many eyes does a person have?',
          qAr: 'كم عينًا للشخص؟',
          opts: [{ t: 'One', icon: 'eye' }, { t: 'Two', icon: 'eyes' }, { t: 'Three' }],
          correct: 1,
          fb: 'Two eyes make a pair. Two ears and two feet are pairs too.',
          fbAr: 'العينان زوج، والأذنان والقدمان زوجان أيضًا.' }
      ],
      followup: [
        { q: 'What does a person have only one of?',
          qAr: 'ما الذي للشخص واحد منه فقط؟',
          opts: [{ t: 'A nose', icon: 'nose' }, { t: 'An eye', icon: 'eye' }, { t: 'A hand', icon: 'hand' }],
          correct: 0,
          fb: 'The text says: "A person has one nose and one mouth."',
          fbAr: 'يقول النص: وله أنف واحد وفم واحد.' },
        { q: 'What do two feet do?',
          qAr: 'ماذا تفعل القدمان؟',
          opts: [{ t: 'Hear the nurse', icon: 'ears' },
                 { t: 'Carry the body all day', icon: 'feet' },
                 { t: 'Write on a form', icon: 'form' }],
          correct: 1,
          fb: 'The text says: "Two feet carry the body all day."',
          fbAr: 'يقول النص: والقدمان تحملان الجسم طوال اليوم.' },
        { q: 'Where does the nurse write the part?',
          qAr: 'أين تكتب الممرضة الجزء؟',
          opts: [{ t: 'A form', icon: 'form' }, { t: 'A bottle', icon: 'bottle' }, { t: 'A calendar', icon: 'calendar' }],
          correct: 0,
          fb: 'The text says: "The nurse writes it on a form."',
          fbAr: 'يقول النص: وتكتب الممرضة ذلك في استمارة.' }
      ],

      discuss: [
        { q: 'What part of the body hurts today?',
          qAr: 'الجزء الذي يؤلم اليوم',
          model: 'My head hurts today. I have a headache.',
          modelAr: 'رأسي يؤلمني اليوم، عندي صداع.' },
        { q: 'What part of the body do you use at work?',
          qAr: 'الجزء المستخدم في العمل',
          model: 'I use my hands and my arms at work.',
          modelAr: 'أستخدم يديّ وذراعيّ في العمل.' },
        { q: 'How do you say "my ears" in your first language?',
          qAr: 'كلمة «الأذنان» باللغة الأولى',
          model: 'In Arabic I say udhunay. In English I say my ears.',
          modelAr: 'بالعربية أقول «أذنايَ»، وبالإنجليزية my ears.' }
      ]
    },

    /* ========================= R2 ========================= */
    {
      id: 'r2-feeling-sick',
      number: 'R2',
      title: 'When People Feel Sick',
      titleAr: 'عندما يمرض الناس',
      tag: 'Who has what',
      tagAr: 'من عنده ماذا',
      icon: 'sick',
      covers: ['01-waiting-room', '07-doctor-questions'],
      primary: '01-waiting-room',
      objective: 'has / have a health problem · Does he have …?',
      objectiveAr: 'has و have · هل عنده…؟',
 bookRef: 'Goes with Lesson 2 and Lesson 3',
      intro: 'A cold, a fever, a cough - the clinic sees them every day. Read the text, then go back to the waiting room.',
      introAr: 'الزكام والحُمّى والسعال: تراها العيادة كل يوم. اقرأ النص ثم عد إلى غرفة الانتظار.',

      passage: [
        { t: 'People come to the clinic every day. One person has a cold. Another person has a fever. The nurse writes every name.',
          ar: 'يأتي الناس إلى العيادة كل يوم. شخص عنده زكام. وشخص آخر عنده حُمّى. والممرضة تكتب كل اسم.' },
        { t: 'A cold is very common. It gives a cough and a sore throat. A fever makes the body hot. A thermometer shows the fever.',
          ar: 'الزكام شائع جدًا. يسبّب السعال والتهاب الحلق. والحُمّى تجعل الجسم ساخنًا. ومقياس الحرارة يُظهر الحُمّى.' },
        { t: 'The doctor asks many questions. Does he have a headache? Yes, he does. Does she have a cough? No, she does not.',
          ar: 'يسأل الطبيب أسئلة كثيرة. هل عنده صداع؟ نعم، عنده. هل عندها سعال؟ لا، ليس عندها.' },
        { t: 'Every answer helps the doctor. A cold needs rest and water. A fever needs rest too. The right answer brings the right medicine.',
          ar: 'كل جواب يساعد الطبيب. الزكام يحتاج راحة وماء. والحُمّى تحتاج راحة أيضًا. والجواب الصحيح يجلب الدواء الصحيح.' }
      ],

      gloss: [
        { w: 'a clinic', ar: 'عيادة', icon: 'clinic' },
        { w: 'common', ar: 'شائع' },
        { w: 'a headache', ar: 'صداع', icon: 'headache' },
        { w: 'medicine', ar: 'دواء', icon: 'medicine' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'يأتي الناس إلى العيادة كل يوم.', ico: ['clinic'], move: 'rise' },
        { ar: 'شخص عنده زكام.', ico: ['cold'], move: 'pop' },
        { ar: 'وشخص آخر عنده حُمّى.', ico: ['fever'], move: 'pop' },
        { ar: 'والممرضة تكتب كل اسم.', ico: ['nurse', 'form'], move: 'count' },
        /* paragraph 2 */
        { ar: 'الزكام شائع جدًا.', ico: ['cold'], move: 'glow' },
        { ar: 'يسبّب السعال والتهاب الحلق.', ico: ['cough', 'sorethroat'], move: 'count' },
        { ar: 'والحُمّى تجعل الجسم ساخنًا.', ico: ['fever', 'body'], move: 'shake' },
        { ar: 'ومقياس الحرارة يُظهر الحُمّى.', ico: ['thermometer', 'temperature'], move: 'rise' },
        /* paragraph 3 - yes glows, no shakes */
        { ar: 'يسأل الطبيب أسئلة كثيرة.', ico: ['doctor', 'question'], move: 'pop' },
        { ar: 'هل عنده صداع؟', ico: ['question', 'headache'], move: 'pop' },
        { ar: 'نعم، عنده.', ico: ['headache'], move: 'glow' },
        { ar: 'هل عندها سعال؟', ico: ['question', 'cough'], move: 'pop' },
        { ar: 'لا، ليس عندها.', ico: ['cough'], move: 'shake' },
        /* paragraph 4 */
        { ar: 'كل جواب يساعد الطبيب.', ico: ['doctor', 'form'], move: 'pop' },
        { ar: 'الزكام يحتاج راحة وماء.', ico: ['bed', 'water'], move: 'count' },
        { ar: 'والحُمّى تحتاج راحة أيضًا.', ico: ['fever', 'bed'], move: 'count' },
        { ar: 'والجواب الصحيح يجلب الدواء الصحيح.', ico: ['medicine', 'check'], move: 'glow' }
      ],

      preview: [
        { q: 'What shows a fever?',
          qAr: 'ما الذي يُظهر الحُمّى؟',
          opts: [{ t: 'A thermometer', icon: 'thermometer' }, { t: 'A calendar', icon: 'calendar' }, { t: 'A phone', icon: 'phone' }],
          correct: 0,
          fb: 'A thermometer shows the fever. A fever makes the body hot.',
          fbAr: 'مقياس الحرارة يُظهر الحُمّى، والحُمّى تجعل الجسم ساخنًا.' }
      ],
      followup: [
        { q: 'What does a cold give?',
          qAr: 'ماذا يسبّب الزكام؟',
          opts: [{ t: 'A cough and a sore throat', icon: 'cough' },
                 { t: 'A toothache', icon: 'toothache' },
                 { t: 'A backache', icon: 'backache' }],
          correct: 0,
          fb: 'The text says: "It gives a cough and a sore throat."',
          fbAr: 'يقول النص: يسبّب السعال والتهاب الحلق.' },
        { q: 'Who writes every name at the clinic?',
          qAr: 'من يكتب كل اسم في العيادة؟',
          opts: [{ t: 'The doctor', icon: 'doctor' }, { t: 'The nurse', icon: 'nurse' }, { t: 'The sick person', icon: 'sick' }],
          correct: 1,
          fb: 'The text says: "The nurse writes every name."',
          fbAr: 'يقول النص: والممرضة تكتب كل اسم.' },
        { q: 'What does a cold need?',
          qAr: 'ماذا يحتاج الزكام؟',
          opts: [{ t: 'A tablet every hour', icon: 'tablet' },
                 { t: 'A new form', icon: 'form' },
                 { t: 'Rest and water', icon: 'water' }],
          correct: 2,
          fb: 'The text says: "A cold needs rest and water."',
          fbAr: 'يقول النص: الزكام يحتاج راحة وماء.' }
      ],

      discuss: [
        { q: 'When do you go to the clinic?',
          qAr: 'موعد الذهاب إلى العيادة',
          model: 'I go to the clinic when I have a fever.',
          modelAr: 'أذهب إلى العيادة عندما تكون عندي حُمّى.' },
        { q: 'What do you do for a cold?',
          qAr: 'ما يُفعل عند الإصابة بالزكام',
          model: 'I rest at home and drink water.',
          modelAr: 'أرتاح في البيت وأشرب الماء.' },
        { q: 'Who in your family is sick today?',
          qAr: 'المريض في العائلة اليوم',
          model: 'Nobody is sick today. Everybody is well.',
          modelAr: 'لا أحد مريض اليوم، الجميع بخير.' }
      ]
    },

    /* ========================= R3 ========================= */
    {
      id: 'r3-calling-the-clinic',
      number: 'R3',
      title: 'Calling the Clinic',
      titleAr: 'الاتصال بالعيادة',
      tag: 'The call before the visit',
      tagAr: 'المكالمة قبل الزيارة',
      icon: 'phone',
      covers: ['03-clinic-call'],
      primary: '03-clinic-call',
      objective: 'I need to see the doctor · What is the matter?',
      objectiveAr: 'أحتاج أن أرى الطبيب · ما الشكوى؟',
 bookRef: 'Goes with Lesson 4',
      intro: 'A visit starts with a phone call. Read the text, then make the call yourself.',
      introAr: 'تبدأ الزيارة بمكالمة هاتفية. اقرأ النص ثم أجرِ المكالمة بنفسك.',

      passage: [
        { t: 'A sick person calls the clinic first. The clerk answers the phone. The clerk asks for the name. Then the clerk asks one question.',
          ar: 'يتصل المريض بالعيادة أولًا. يردّ الموظّف على الهاتف. ويسأل عن الاسم. ثم يسأل سؤالًا واحدًا.' },
        { t: 'What is the matter? The person says the problem. I need to see the doctor. I have a bad cough.',
          ar: 'ما الشكوى؟ يقول المريض المشكلة. أحتاج أن أرى الطبيب. عندي سعال شديد.' },
        { t: 'The clerk looks at the appointment book. Is Tuesday at ten o\'clock OK? The person says yes. The clerk writes the name on that day.',
          ar: 'ينظر الموظّف في دفتر المواعيد. هل الثلاثاء الساعة العاشرة مناسب؟ يقول المريض نعم. ويكتب الموظّف الاسم في ذلك اليوم.' },
        { t: 'The call is short and easy. A good call needs the name. It needs the day and the time. Then the clinic is ready.',
          ar: 'المكالمة قصيرة وسهلة. المكالمة الجيدة تحتاج الاسم. وتحتاج اليوم والوقت. ثم تصبح العيادة جاهزة.' }
      ],

      gloss: [
        { w: 'a clerk', ar: 'موظّف الاستقبال' },
        { w: 'the matter', ar: 'الشكوى', icon: 'question' },
        { w: 'an appointment', ar: 'موعد', icon: 'appointment' },
        { w: 'ready', ar: 'جاهز', icon: 'check' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'يتصل المريض بالعيادة أولًا.', ico: ['sick', 'phone'], move: 'pop' },
        { ar: 'يردّ الموظّف على الهاتف.', ico: ['phone', 'clinic'], move: 'pop' },
        { ar: 'ويسأل عن الاسم.', ico: ['form'], move: 'rise' },
        { ar: 'ثم يسأل سؤالًا واحدًا.', ico: ['question'], move: 'pop' },
        /* paragraph 2 */
        { ar: 'ما الشكوى؟', ico: ['question', 'sick'], move: 'pop' },
        { ar: 'يقول المريض المشكلة.', ico: ['sick', 'cough'], move: 'shake' },
        { ar: 'أحتاج أن أرى الطبيب.', ico: ['doctor'], move: 'glow' },
        { ar: 'عندي سعال شديد.', ico: ['cough'], move: 'shake' },
        /* paragraph 3 */
        { ar: 'ينظر الموظّف في دفتر المواعيد.', ico: ['appointment', 'calendar'], move: 'rise' },
        { ar: 'هل الثلاثاء الساعة العاشرة مناسب؟', ico: ['calendar', 'clock', 'question'], move: 'count' },
        { ar: 'يقول المريض نعم.', ico: ['check'], move: 'pop' },
        { ar: 'ويكتب الموظّف الاسم في ذلك اليوم.', ico: ['calendar', 'form'], move: 'grow' },
        /* paragraph 4 */
        { ar: 'المكالمة قصيرة وسهلة.', ico: ['phone'], move: 'pop' },
        { ar: 'المكالمة الجيدة تحتاج الاسم.', ico: ['phone', 'form'], move: 'count' },
        { ar: 'وتحتاج اليوم والوقت.', ico: ['days', 'clock'], move: 'count' },
        { ar: 'ثم تصبح العيادة جاهزة.', ico: ['clinic', 'check'], move: 'glow' }
      ],

      preview: [
        { q: 'What comes before a clinic visit?',
          qAr: 'ما الذي يأتي قبل زيارة العيادة؟',
          opts: [{ t: 'A phone call', icon: 'phone' }, { t: 'A medicine bottle', icon: 'bottle' }, { t: 'A thermometer', icon: 'thermometer' }],
          correct: 0,
          fb: 'A sick person calls the clinic first, then comes in.',
          fbAr: 'يتصل المريض بالعيادة أولًا، ثم يأتي إليها.' }
      ],
      followup: [
        { q: 'Who answers the phone at the clinic?',
          qAr: 'من يردّ على الهاتف في العيادة؟',
          opts: [{ t: 'The doctor', icon: 'doctor' }, { t: 'The clerk' }, { t: 'The nurse', icon: 'nurse' }],
          correct: 1,
          fb: 'The text says: "The clerk answers the phone."',
          fbAr: 'يقول النص: يردّ الموظّف على الهاتف.' },
        { q: 'What day is the appointment?',
          qAr: 'في أي يوم الموعد؟',
          opts: [{ t: 'Tuesday', icon: 'calendar' }, { t: 'Monday', icon: 'calendar' }, { t: 'Friday', icon: 'calendar' }],
          correct: 0,
          fb: 'The text says: "Is Tuesday at ten o\'clock OK?"',
          fbAr: 'يقول النص: هل الثلاثاء الساعة العاشرة مناسب؟' },
        { q: 'What is the clinic after a good call?',
          qAr: 'كيف تصبح العيادة بعد مكالمة جيدة؟',
          opts: [{ t: 'Busy', icon: 'clock' }, { t: 'Closed' }, { t: 'Ready', icon: 'check' }],
          correct: 2,
          fb: 'A good call gives the name, the day and the time. Then the clinic is ready.',
          fbAr: 'المكالمة الجيدة تعطي الاسم واليوم والوقت، فتصبح العيادة جاهزة.' }
      ],

      discuss: [
        { q: 'What do you say on the phone to the clinic?',
          qAr: 'ما يُقال في الهاتف للعيادة',
          model: 'I say my name and I need to see the doctor.',
          modelAr: 'أقول اسمي وأنني أحتاج أن أرى الطبيب.' },
        { q: 'What day is good for your appointment?',
          qAr: 'اليوم المناسب للموعد',
          model: 'Friday is good for me. I do not work then.',
          modelAr: 'الجمعة مناسب لي، فأنا لا أعمل فيه.' },
        { q: 'Is a morning time or an afternoon time better for you?',
          qAr: 'الوقت الأفضل: الصباح أم بعد الظهر',
          model: 'A morning time is better. I come early.',
          modelAr: 'وقت الصباح أفضل، فأنا آتي باكرًا.' }
      ]
    },

    /* ========================= R4 ========================= */
    {
      id: 'r4-days-and-times',
      number: 'R4',
      title: 'Days and Times at the Clinic',
      titleAr: 'الأيام والأوقات في العيادة',
      tag: 'What day, what time',
      tagAr: 'أي يوم، وأي ساعة',
      icon: 'calendar',
      covers: ['04-appointment-book'],
      primary: '04-appointment-book',
      objective: 'When is the appointment? · days and times',
      objectiveAr: 'متى الموعد؟ الأيام والأوقات',
 bookRef: 'Goes with Lesson 4',
      intro: 'Every appointment has a day and a time. Read the text, then read the appointment book again.',
      introAr: 'لكل موعد يوم ووقت. اقرأ النص ثم اقرأ دفتر المواعيد من جديد.',

      passage: [
        { t: 'The clinic is open six days a week. Monday is the busy day. Many people come on Monday. Friday is quiet.',
          ar: 'العيادة مفتوحة ستة أيام في الأسبوع. الاثنين هو اليوم المزدحم. يأتي كثير من الناس يوم الاثنين. والجمعة هادئ.' },
        { t: 'Every appointment has a day and a time. One appointment is on Wednesday. It is at eight o\'clock. The person comes early.',
          ar: 'لكل موعد يوم ووقت. أحد المواعيد يوم الأربعاء. وهو في الساعة الثامنة. ويأتي الشخص باكرًا.' },
        { t: 'The clerk reads the appointment book every morning. The clerk says each name and each time. Nine o\'clock is the first one. Ten o\'clock is the next one.',
          ar: 'يقرأ الموظّف دفتر المواعيد كل صباح. ويقول كل اسم وكل وقت. الساعة التاسعة هي الأولى. والساعة العاشرة هي التالية.' },
        { t: 'A late person loses the appointment. The clerk gives a new day. It is better to come early. The clinic calls before every visit.',
          ar: 'الشخص المتأخر يفقد الموعد. يعطيه الموظّف يومًا جديدًا. من الأفضل أن يأتي باكرًا. والعيادة تتصل قبل كل زيارة.' }
      ],

      gloss: [
        { w: 'a week', ar: 'أسبوع', icon: 'calendar' },
        { w: 'an appointment', ar: 'موعد', icon: 'appointment' },
        { w: 'a clerk', ar: 'موظّف الاستقبال' },
        { w: 'late', ar: 'متأخر', icon: 'clock' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'العيادة مفتوحة ستة أيام في الأسبوع.', ico: ['clinic', 'calendar'], move: 'rise' },
        { ar: 'الاثنين هو اليوم المزدحم.', ico: ['calendar'], move: 'pop' },
        { ar: 'يأتي كثير من الناس يوم الاثنين.', ico: ['clinic', 'sick', 'nurses'], move: 'count' },
        { ar: 'والجمعة هادئ.', ico: ['calendar'], move: 'glow' },
        /* paragraph 2 */
        { ar: 'لكل موعد يوم ووقت.', ico: ['appointment', 'calendar', 'clock'], move: 'count' },
        { ar: 'أحد المواعيد يوم الأربعاء.', ico: ['calendar', 'appointment'], move: 'pop' },
        { ar: 'وهو في الساعة الثامنة.', ico: ['clock'], move: 'pop' },
        { ar: 'ويأتي الشخص باكرًا.', ico: ['clock', 'check'], move: 'rise' },
        /* paragraph 3 */
        { ar: 'يقرأ الموظّف دفتر المواعيد كل صباح.', ico: ['appointment', 'days'], move: 'grow' },
        { ar: 'ويقول كل اسم وكل وقت.', ico: ['form', 'clock'], move: 'count' },
        { ar: 'الساعة التاسعة هي الأولى.', ico: ['clock'], move: 'pop' },
        { ar: 'والساعة العاشرة هي التالية.', ico: ['clock', 'calendar'], move: 'pop' },
        /* paragraph 4 - being late shakes, being early glows */
        { ar: 'الشخص المتأخر يفقد الموعد.', ico: ['clock', 'appointment'], move: 'shake' },
        { ar: 'يعطيه الموظّف يومًا جديدًا.', ico: ['calendar', 'check'], move: 'grow' },
        { ar: 'من الأفضل أن يأتي باكرًا.', ico: ['clock', 'check'], move: 'glow' },
        { ar: 'والعيادة تتصل قبل كل زيارة.', ico: ['phone', 'clinic'], move: 'pop' }
      ],

      preview: [
        { q: 'What does an appointment always have?',
          qAr: 'ماذا يحمل الموعد دائمًا؟',
          opts: [{ t: 'A day and a time', icon: 'calendar' }, { t: 'A medicine bottle', icon: 'bottle' }, { t: 'A thermometer', icon: 'thermometer' }],
          correct: 0,
          fb: 'Every appointment has a day and a time. Both, never one.',
          fbAr: 'لكل موعد يوم ووقت، الاثنان معًا لا واحد منهما.' }
      ],
      followup: [
        { q: 'What day is busy at the clinic?',
          qAr: 'أي يوم مزدحم في العيادة؟',
          opts: [{ t: 'Friday', icon: 'calendar' }, { t: 'Monday', icon: 'calendar' }, { t: 'Wednesday', icon: 'calendar' }],
          correct: 1,
          fb: 'The text says: "Monday is the busy day."',
          fbAr: 'يقول النص: الاثنين هو اليوم المزدحم.' },
        { q: 'What time is the Wednesday appointment?',
          qAr: 'في أي ساعة موعد الأربعاء؟',
          opts: [{ t: 'Eight o\'clock', icon: 'clock' }, { t: 'Nine o\'clock', icon: 'clock' }, { t: 'Ten o\'clock', icon: 'clock' }],
          correct: 0,
          fb: 'The text says: "It is at eight o\'clock."',
          fbAr: 'يقول النص: وهو في الساعة الثامنة.' },
        { q: 'What does the clerk give a late person?',
          qAr: 'ماذا يعطي الموظّف الشخص المتأخر؟',
          opts: [{ t: 'A tablet', icon: 'tablet' }, { t: 'A thermometer', icon: 'thermometer' }, { t: 'A new day', icon: 'calendar' }],
          correct: 2,
          fb: 'The text says: "The clerk gives a new day."',
          fbAr: 'يقول النص: يعطيه الموظّف يومًا جديدًا.' }
      ],

      discuss: [
        { q: 'What day is busy for you?',
          qAr: 'اليوم المزدحم في الأسبوع',
          model: 'Monday is busy for me. I work all day.',
          modelAr: 'الاثنين مزدحم عندي، فأنا أعمل طوال اليوم.' },
        { q: 'What time do you come home from work?',
          qAr: 'وقت العودة من العمل',
          model: 'I come home at five o\'clock.',
          modelAr: 'أعود إلى البيت في الساعة الخامسة.' },
        { q: 'Where do you write your appointments?',
          qAr: 'مكان كتابة المواعيد',
          model: 'I write every appointment on my phone.',
          modelAr: 'أكتب كل موعد على هاتفي.' }
      ]
    },

    /* ========================= R5 ========================= */
    {
      id: 'r5-medicine-label',
      number: 'R5',
      title: 'What a Medicine Label Says',
      titleAr: 'ماذا يقول ملصق الدواء',
      tag: 'How much, how often',
      tagAr: 'كم الكمية، وكم مرة',
      icon: 'label',
      covers: ['05-medicine-label'],
      primary: '05-medicine-label',
      objective: 'How much and how often · teaspoon, tablespoon, hours',
      objectiveAr: 'الكمية وعدد المرات',
 bookRef: 'Goes with Lesson 5',
      intro: 'The label is small, and every word on it matters. Read the text, then read the label again.',
      introAr: 'الملصق صغير، وكل كلمة فيه مهمة. اقرأ النص ثم اقرأ الملصق من جديد.',

      passage: [
        { t: 'Every medicine bottle has a label. The label is small but important. It says how much to take. It says how often to take it.',
          ar: 'لكل زجاجة دواء ملصق. الملصق صغير لكنه مهم. يقول كم الكمية. ويقول كم مرة في اليوم.' },
        { t: 'How much is one teaspoon or one tablespoon. A teaspoon is small. A tablespoon is bigger. One tablet is also a dose.',
          ar: 'الكمية هي ملعقة صغيرة أو ملعقة كبيرة. الملعقة الصغيرة صغيرة. والملعقة الكبيرة أكبر. والقرص الواحد جرعة أيضًا.' },
        { t: 'How often is every four hours. Four hours is not four times. A clock helps a sick person. The label is clear about this.',
          ar: 'وعدد المرات هو كل أربع ساعات. أربع ساعات ليست أربع مرات. والساعة تساعد المريض. والملصق واضح في هذا.' },
        { t: 'A person reads the label before every dose. Too much medicine is not good. The nurse says the same thing. The label and the nurse agree.',
          ar: 'يقرأ الشخص الملصق قبل كل جرعة. الدواء الزائد ليس جيدًا. والممرضة تقول الشيء نفسه. والملصق والممرضة متّفقان.' }
      ],

      gloss: [
        { w: 'a label', ar: 'ملصق', icon: 'label' },
        { w: 'a dose', ar: 'جرعة', icon: 'teaspoon' },
        { w: 'an hour', ar: 'ساعة', icon: 'hours' },
        { w: 'a nurse', ar: 'ممرضة', icon: 'nurse' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'لكل زجاجة دواء ملصق.', ico: ['bottle', 'label'], move: 'pop' },
        { ar: 'الملصق صغير لكنه مهم.', ico: ['label'], move: 'grow' },
        { ar: 'يقول كم الكمية.', ico: ['teaspoon', 'question'], move: 'pop' },
        { ar: 'ويقول كم مرة في اليوم.', ico: ['clock', 'question'], move: 'pop' },
        /* paragraph 2 - the two spoons side by side */
        { ar: 'الكمية هي ملعقة صغيرة أو ملعقة كبيرة.', ico: ['teaspoon', 'tablespoon'], move: 'count' },
        { ar: 'الملعقة الصغيرة صغيرة.', ico: ['teaspoon'], move: 'pop' },
        { ar: 'والملعقة الكبيرة أكبر.', ico: ['tablespoon'], move: 'grow' },
        { ar: 'والقرص الواحد جرعة أيضًا.', ico: ['tablet', 'pill'], move: 'pop' },
        /* paragraph 3 - "four hours" is not "four times" */
        { ar: 'وعدد المرات هو كل أربع ساعات.', ico: ['hours', 'clock'], move: 'count' },
        { ar: 'أربع ساعات ليست أربع مرات.', ico: ['clock', 'tablet'], move: 'shake' },
        { ar: 'والساعة تساعد المريض.', ico: ['clock', 'sick'], move: 'glow' },
        { ar: 'والملصق واضح في هذا.', ico: ['label', 'check'], move: 'glow' },
        /* paragraph 4 */
        { ar: 'يقرأ الشخص الملصق قبل كل جرعة.', ico: ['label', 'teaspoon'], move: 'rise' },
        { ar: 'الدواء الزائد ليس جيدًا.', ico: ['medicine', 'bottles'], move: 'shake' },
        { ar: 'والممرضة تقول الشيء نفسه.', ico: ['nurse', 'label'], move: 'pop' },
        { ar: 'والملصق والممرضة متّفقان.', ico: ['label', 'nurse', 'check'], move: 'glow' }
      ],

      preview: [
        { q: 'Where does a person read how much medicine to take?',
          qAr: 'أين تُقرأ كمية الدواء؟',
          opts: [{ t: 'On the label', icon: 'label' }, { t: 'On a calendar', icon: 'calendar' }, { t: 'On a form', icon: 'form' }],
          correct: 0,
          fb: 'Every medicine bottle has a label, and the label says how much.',
          fbAr: 'لكل زجاجة دواء ملصق، والملصق يقول الكمية.' }
      ],
      followup: [
        { q: 'What is bigger, a teaspoon or a tablespoon?',
          qAr: 'أيهما أكبر: الملعقة الصغيرة أم الكبيرة؟',
          opts: [{ t: 'A tablespoon', icon: 'tablespoon' }, { t: 'A teaspoon', icon: 'teaspoon' }, { t: 'They are the same' }],
          correct: 0,
          fb: 'The text says: "A tablespoon is bigger."',
          fbAr: 'يقول النص: والملعقة الكبيرة أكبر.' },
        { q: 'How often is the dose in this text?',
          qAr: 'كم مرة تُؤخذ الجرعة في هذا النص؟',
          opts: [{ t: 'Four times a day' }, { t: 'Every four hours', icon: 'hours' }, { t: 'One time a week', icon: 'calendar' }],
          correct: 1,
          fb: '"Every four hours" is not the same as "four times".',
          fbAr: '«كل أربع ساعات» ليست مثل «أربع مرات».' },
        { q: 'Who says the same thing as the label?',
          qAr: 'من يقول الشيء نفسه الذي يقوله الملصق؟',
          opts: [{ t: 'The clerk' }, { t: 'The doctor', icon: 'doctor' }, { t: 'The nurse', icon: 'nurse' }],
          correct: 2,
          fb: 'The text says: "The label and the nurse agree."',
          fbAr: 'يقول النص: والملصق والممرضة متّفقان.' }
      ],

      discuss: [
        { q: 'Where do you keep medicine at home?',
          qAr: 'مكان حفظ الدواء في البيت',
          model: 'I keep the medicine in a box, high up.',
          modelAr: 'أحفظ الدواء في علبة في مكان عالٍ.' },
        { q: 'Do you read the label before every dose?',
          qAr: 'قراءة الملصق قبل كل جرعة',
          model: 'Yes, I read the label every time.',
          modelAr: 'نعم، أقرأ الملصق في كل مرة.' },
        { q: 'Who helps you with medicine when you are sick?',
          qAr: 'من يساعد في أمر الدواء عند المرض',
          model: 'My family helps me. My sister reads the label.',
          modelAr: 'تساعدني عائلتي، وأختي تقرأ الملصق.' }
      ]
    },

    /* ========================= R6 ========================= */
    {
      id: 'r6-sick-day',
      number: 'R6',
      title: 'A Sick Day Away from Work',
      titleAr: 'يوم مرضي بعيدًا عن العمل',
      tag: 'When work has to wait',
      tagAr: 'حين ينتظر العمل',
      icon: 'email',
      covers: ['06-sick-day', '08-lucas-morning'],
      primary: '06-sick-day',
      objective: 'Telling work about a sick day · sick, rest, medicine',
      objectiveAr: 'إبلاغ العمل بيوم مرضي',
 bookRef: 'Goes with Lesson 2 and the review',
      intro: 'A sick day is not a lost day. Read the text, then send the message to work.',
      introAr: 'اليوم المرضي ليس يومًا ضائعًا. اقرأ النص ثم أرسل الرسالة إلى العمل.',

      passage: [
        { t: 'A sick person stays at home. Work has to wait. The body needs rest and sleep. A sick day helps the body.',
          ar: 'يبقى المريض في البيت. وينتظر العمل. يحتاج الجسم راحة ونومًا. واليوم المرضي يساعد الجسم.' },
        { t: 'The person sends an email to work. The email says two things. I am sick. I am not at work today.',
          ar: 'يرسل الشخص بريدًا إلكترونيًا إلى العمل. يقول البريد شيئين. أنا مريض. ولست في العمل اليوم.' },
        { t: 'A sick person does not go to work. A cough moves from person to person. A day at home keeps the office well. The office waits one day.',
          ar: 'لا يذهب المريض إلى العمل. ينتقل السعال من شخص إلى شخص. ويوم في البيت يُبقي المكتب بخير. ينتظر المكتب يومًا واحدًا.' },
        { t: 'The next morning is better. The fever goes and the cough stops. The person takes the last medicine. Then work begins again.',
          ar: 'الصباح التالي أفضل. تذهب الحُمّى ويتوقف السعال. يأخذ الشخص آخر جرعة من الدواء. ثم يبدأ العمل من جديد.' }
      ],

      gloss: [
        { w: 'a sick day', ar: 'إجازة مرضية', icon: 'bed' },
        { w: 'an email', ar: 'بريد إلكتروني', icon: 'email' },
        { w: 'an office', ar: 'مكتب', icon: 'work' },
        { w: 'better', ar: 'أفضل', icon: 'check' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'يبقى المريض في البيت.', ico: ['sick', 'home'], move: 'pop' },
        { ar: 'وينتظر العمل.', ico: ['work', 'clock'], move: 'rise' },
        { ar: 'يحتاج الجسم راحة ونومًا.', ico: ['body', 'bed'], move: 'count' },
        { ar: 'واليوم المرضي يساعد الجسم.', ico: ['bed', 'body'], move: 'glow' },
        /* paragraph 2 - the email crosses to work */
        { ar: 'يرسل الشخص بريدًا إلكترونيًا إلى العمل.', ico: ['email', 'work'], move: 'cross' },
        { ar: 'يقول البريد شيئين.', ico: ['email'], move: 'pop' },
        { ar: 'أنا مريض.', ico: ['sick'], move: 'shake' },
        { ar: 'ولست في العمل اليوم.', ico: ['work', 'calendar'], move: 'pop' },
        /* paragraph 3 - the cough travels from one person to the next */
        { ar: 'لا يذهب المريض إلى العمل.', ico: ['sick', 'work'], move: 'shake' },
        { ar: 'ينتقل السعال من شخص إلى شخص.', ico: ['cough', 'coughs'], move: 'cross' },
        { ar: 'ويوم في البيت يُبقي المكتب بخير.', ico: ['home', 'bed', 'well'], move: 'glow' },
        { ar: 'ينتظر المكتب يومًا واحدًا.', ico: ['work', 'calendar'], move: 'rise' },
        /* paragraph 4 */
        { ar: 'الصباح التالي أفضل.', ico: ['check'], move: 'rise' },
        { ar: 'تذهب الحُمّى ويتوقف السعال.', ico: ['fever', 'cough'], move: 'count' },
        { ar: 'يأخذ الشخص آخر جرعة من الدواء.', ico: ['medicine', 'tablet'], move: 'pop' },
        { ar: 'ثم يبدأ العمل من جديد.', ico: ['work', 'well'], move: 'glow' }
      ],

      preview: [
        { q: 'What does a sick person send to work?',
          qAr: 'ماذا يرسل المريض إلى العمل؟',
          opts: [{ t: 'A thermometer', icon: 'thermometer' }, { t: 'An email', icon: 'email' }, { t: 'A calendar', icon: 'calendar' }],
          correct: 1,
          fb: 'The person sends an email that says: "I am sick."',
          fbAr: 'يرسل الشخص بريدًا إلكترونيًا يقول فيه: أنا مريض.' }
      ],
      followup: [
        { q: 'What does the body need on a sick day?',
          qAr: 'ماذا يحتاج الجسم في اليوم المرضي؟',
          opts: [{ t: 'Rest and sleep', icon: 'bed' }, { t: 'More work', icon: 'work' }, { t: 'A new form', icon: 'form' }],
          correct: 0,
          fb: 'The text says: "The body needs rest and sleep."',
          fbAr: 'يقول النص: يحتاج الجسم راحة ونومًا.' },
        { q: 'Why does a sick person stay away from work?',
          qAr: 'لماذا يبتعد المريض عن العمل؟',
          opts: [{ t: 'Work is closed' },
                 { t: 'A cough moves from person to person', icon: 'coughs' },
                 { t: 'The clinic is busy', icon: 'clinic' }],
          correct: 1,
          fb: 'The text says: "A cough moves from person to person."',
          fbAr: 'يقول النص: ينتقل السعال من شخص إلى شخص.' },
        { q: 'What happens the next morning?',
          qAr: 'ماذا يحدث في الصباح التالي؟',
          opts: [{ t: 'The fever goes and the cough stops', icon: 'well' },
                 { t: 'The person goes to the clinic', icon: 'clinic' },
                 { t: 'The office closes', icon: 'work' }],
          correct: 0,
          fb: 'The text says: "The fever goes and the cough stops."',
          fbAr: 'يقول النص: تذهب الحُمّى ويتوقف السعال.' }
      ],

      discuss: [
        { q: 'What do you do on a sick day?',
          qAr: 'ما يُفعل في اليوم المرضي',
          model: 'I stay at home and sleep.',
          modelAr: 'أبقى في البيت وأنام.' },
        { q: 'How do you tell work that you are sick?',
          qAr: 'طريقة إبلاغ العمل بالمرض',
          model: 'I send an email early in the morning.',
          modelAr: 'أرسل بريدًا إلكترونيًا باكرًا في الصباح.' },
        { q: 'Who helps at home when you are sick?',
          qAr: 'من يساعد في البيت عند المرض',
          model: 'My mother helps me. She brings water and medicine.',
          modelAr: 'تساعدني أمي، وتجلب الماء والدواء.' }
      ]
    }

  ]
};
