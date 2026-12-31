/* ============================================================
   Unit 7 scene illustrations.
   Rule for this file: the picture must carry the evidence the
   questions ask about. If you can delete the scene and still
   answer every question, the scene is wrong.
   Each builder returns the inner SVG of a 0 0 800 380 canvas.
   People carry data-speaker so the player can light up whoever
   is talking.

   The people, labels, crates and canvas come from the shared rig
   in src/figures.js - there is one person drawing for every unit,
   not one per unit.
   ============================================================ */
window.SCENES = (function () {
  var P = window.ICONS.palette;
  var F = window.FIG;
  var ico = F.ico, person = F.person, sky = F.sky, tag = F.tag, crate = F.crate;

  var S = {};

  /* ===== 01 market: the named fruit + a VISIBLE green bag ===== */
  S.market = function () {
    return sky('#d7ecdf', '#e6d6b4') +
      '<circle cx="690" cy="60" r="38" fill="#fff3c6"/>' +
      // awning + stall
      '<path d="M40 110h470l-30-46H70z" fill="#c75e49"/>' +
      '<path d="M120 64v46m80-46v46m80-46v46m80-46v46m80-46v46" stroke="#f7d8aa" stroke-width="5"/>' +
      '<rect x="46" y="112" width="458" height="150" rx="6" fill="#fcf7e6" stroke="#8a6f50" stroke-width="5"/>' +
      // four labelled crates
      crate(60, 140, 100, 70) + ico('apple', 78, 150, 60) + tag(62, 214, 96, 'apples') +
      crate(172, 140, 100, 70) + ico('orange', 190, 150, 60) + tag(174, 214, 96, 'oranges') +
      crate(284, 140, 100, 70) + ico('banana', 302, 150, 60) + tag(286, 214, 96, 'bananas') +
      crate(396, 140, 100, 70) + ico('grapes', 414, 150, 60) + tag(398, 214, 96, 'grapes', '#e7f3e8') +
      // THE GREEN BAG - the answer to "where are the grapes?"
      '<g transform="translate(548,196)">' +
      '<path d="M0 0h86l-8 86H8z" fill="#4f9a6a"/>' +
      '<path d="M0 0h86l-8 86H8z" fill="none" stroke="#2f6f48" stroke-width="3"/>' +
      '<path d="M22 0v-12a21 21 0 0 1 42 0V0" fill="none" stroke="#2f6f48" stroke-width="5" stroke-linecap="round"/>' +
      ico('grapes', 20, 10, 48) +
      '</g>' + tag(548, 290, 86, 'green bag', '#e7f3e8') +
      person(688, 150, 0.9, { name: 'Seller', g: 'm', skin: 1, shirt: 0, hair: 0 }) +
      person(766, 158, 0.86, { name: 'Lina', g: 'f', skin: 2, shirt: 1, hair: 1 });
  };

  /* ===== 02 kitchen: the "choose one from each row" board, made real =====
     Three stacked rows, each with its two choices and the word "or",
     so the reading's table and the picture say the same thing. */
  S.kitchen = function () {
    function row(y, label, iconA, iconB, crossB) {
      return tag(44, y + 12, 104, label) +
        ico(iconA, 166, y, 52) +
        '<text x="236" y="' + (y + 34) + '" font-family="Segoe UI,Arial" font-size="16" font-weight="700" fill="' + P.ink + '" text-anchor="middle">or</text>' +
        ico(iconB, 266, y, 52) +
        (crossB ? '<g transform="translate(266,' + y + ')"><path d="M6 6l40 40M46 6L6 46" stroke="' +
          P.red + '" stroke-width="7" stroke-linecap="round"/></g>' : '');
    }
    return sky('#dcecee', '#e3d2b6') +
      '<rect x="40" y="34" width="140" height="84" rx="7" fill="#a8d0d0" stroke="#fff" stroke-width="7"/>' +
      '<rect x="32" y="134" width="470" height="184" rx="10" fill="#f5f0e4" stroke="#9f7d58" stroke-width="5"/>' +
      row(146, 'Meat', 'beef', 'lamb', false) +
      row(206, 'Grains', 'rice', 'bread', false) +
      row(260, 'Vegetables', 'broccoli', 'cabbage', true) +
      tag(334, 272, 148, 'Sara: no cabbage', '#fde8e4', P.redD) +
      person(576, 142, 0.9, { name: 'Mother', g: 'f', skin: 0, shirt: 4, scarf: '#9c6f9a' }) +
      person(672, 156, 0.86, { name: 'Ali', g: 'm', skin: 3, shirt: 2, hair: 2 }) +
      person(762, 164, 0.82, { name: 'Sara', g: 'f', skin: 2, shirt: 5, hair: 1 });
  };

  /* ===== 03 price board: readable prices, the task is on the wall ===== */
  S.priceboard = function () {
    function row(y, icon, name, price, hi) {
      return '<rect x="56" y="' + y + '" width="430" height="46" rx="8" fill="' + (hi ? '#eef7ef' : '#fffdf4') + '" stroke="#ddd3bb"/>' +
        ico(icon, 62, y + 3, 40) +
        '<text x="112" y="' + (y + 30) + '" font-family="Segoe UI,Arial" font-size="17" font-weight="600" fill="' + P.ink + '">' + name + '</text>' +
        '<text x="470" y="' + (y + 30) + '" font-family="Segoe UI,Arial" font-size="18" font-weight="800" fill="' + P.grnD + '" text-anchor="end">' + price + '</text>';
    }
    return sky('#e4eef0', '#dfd3b8') +
      '<rect x="40" y="22" width="462" height="268" rx="14" fill="#fffaec" stroke="#8a6f50" stroke-width="5"/>' +
      '<rect x="40" y="22" width="462" height="44" rx="14" fill="#c75e49"/>' +
      '<text x="271" y="52" font-family="Segoe UI,Arial" font-size="19" font-weight="800" fill="#fff6e6" text-anchor="middle">UNITED SUPERMARKET</text>' +
      row(78, 'apple', 'Apples', '$2 a pound') +
      row(130, 'banana', 'Bananas', '$1 a pound') +
      row(182, 'grapes', 'Grapes', '$3 a pound') +
      row(234, 'corn', 'Corn', '$1 each') +
      // the $5 they are carrying
      '<g transform="translate(548,56)">' +
      '<rect width="128" height="68" rx="9" fill="#cfe6d2" stroke="#4d8b63" stroke-width="3"/>' +
      '<text x="64" y="46" font-family="Segoe UI,Arial" font-size="34" font-weight="800" fill="#2f6f48" text-anchor="middle">$5</text>' +
      '</g>' + tag(548, 130, 128, 'they have', '#e7f3e8') +
      person(600, 186, 0.9, { name: 'Maya', g: 'f', skin: 4, shirt: 1, scarf: '#4b6f99' }) +
      person(710, 192, 0.9, { name: 'Omar', g: 'm', skin: 1, shirt: 3, hair: 0 });
  };

  /* ===== 04 counter: exactly what the reading lists, plus a small box ===== */
  S.counter = function () {
    function item(x, icon, label, n) {
      return ico(icon, x, 148, 58) +
        tag(x - 8, 210, 76, label) +
        '<circle cx="' + (x + 52) + '" cy="152" r="14" fill="' + P.grnD + '"/>' +
        '<text x="' + (x + 52) + '" y="158" font-family="Segoe UI,Arial" font-size="15" font-weight="800" fill="#fff" text-anchor="middle">' + n + '</text>';
    }
    return sky('#dceaee', '#e6d5bb') +
      '<rect x="30" y="40" width="140" height="84" rx="6" fill="#a8d0d0" stroke="#fff" stroke-width="7"/>' +
      // counter surface: the items stand ON it, the lunchbox beside them
      '<rect x="20" y="244" width="664" height="48" rx="8" fill="#f5f0e4" stroke="#9f7d58" stroke-width="5"/>' +
      item(40, 'apple', 'apple', 1) +
      item(136, 'cereal', 'cereal', 1) +
      item(232, 'milk', 'milk', 1) +
      item(328, 'eggs', 'eggs', 2) +
      item(424, 'tea', 'tea', 1) +
      // the small lunchbox, waiting to be filled
      '<g transform="translate(540,138)">' +
      '<rect width="110" height="74" rx="11" fill="#e07a4e" stroke="#b1573a" stroke-width="3"/>' +
      '<rect x="0" y="24" width="110" height="9" fill="#b1573a"/>' +
      '<rect x="43" y="-9" width="26" height="13" rx="7" fill="#b1573a"/>' +
      '</g>' + tag(528, 218, 134, 'small lunchbox', '#fdeee6') +
      person(718, 118, 0.84, { name: 'Dad', g: 'm', skin: 0, shirt: 2, hair: 1 }) +
      person(778, 150, 0.74, { name: 'Nina', g: 'f', skin: 2, shirt: 5, hair: 0 });
  };

  /* ===== 05 doorstep: receipt vs delivered crate, side by side =====
     Order on the right, what actually arrived in the middle, and the
     gap where the water should be. The learner reads the mismatch. */
  S.doorstep = function () {
    var slots = ['soup', 'soup', null, 'cereal', 'coffee'], g = '';
    for (var i = 0; i < slots.length; i++) {
      var x = 262 + i * 56;
      if (slots[i]) g += ico(slots[i], x, 174, 50);
      else g += '<g transform="translate(' + x + ',174)">' +
        '<rect width="50" height="50" rx="8" fill="#fff0ec" stroke="' + P.red + '" stroke-width="3" stroke-dasharray="7 5"/>' +
        '<text x="25" y="35" font-family="Segoe UI,Arial" font-size="26" font-weight="800" fill="' + P.red + '" text-anchor="middle">?</text></g>';
    }
    return sky('#dbe7ef', '#ddc49e') +
      '<rect x="18" y="20" width="190" height="280" fill="#c88d5a"/>' +
      '<rect x="46" y="52" width="134" height="248" fill="#e8b779"/>' +
      '<circle cx="158" cy="176" r="8" fill="#724f31"/>' +
      person(112, 128, 0.84, { name: 'Driver', g: 'f', skin: 3, shirt: 0, scarf: '#3f7d6b' }) +
      // what actually arrived
      '<rect x="246" y="156" width="296" height="96" rx="10" fill="' + P.brn + '" stroke="' + P.brnD + '" stroke-width="4"/>' +
      '<rect x="254" y="164" width="280" height="80" rx="6" fill="' + P.crm + '"/>' + g +
      tag(246, 120, 118, 'delivered') +
      tag(290, 262, 208, 'no bottle of water', '#fde8e4', P.redD) +
      // what was ordered
      '<g transform="translate(560,40)">' +
      '<rect width="162" height="208" rx="8" fill="#fffdf3" stroke="#c6bda4" stroke-width="3"/>' +
      '<text x="81" y="28" font-family="Segoe UI,Arial" font-size="15" font-weight="800" fill="' + P.ink + '" text-anchor="middle">ORDER</text>' +
      ico('soup', 10, 38, 32) + '<text x="50" y="61" font-family="Segoe UI,Arial" font-size="14" fill="' + P.ink + '">2 cans soup</text>' +
      ico('water', 10, 78, 32) + '<text x="50" y="101" font-family="Segoe UI,Arial" font-size="14" fill="' + P.redD + '" font-weight="800">1 bottle water</text>' +
      ico('cereal', 10, 118, 32) + '<text x="50" y="141" font-family="Segoe UI,Arial" font-size="14" fill="' + P.ink + '">1 box cereal</text>' +
      ico('coffee', 10, 158, 32) + '<text x="50" y="181" font-family="Segoe UI,Arial" font-size="14" fill="' + P.ink + '">1 can coffee</text>' +
      '</g>' +
      person(764, 150, 0.8, { name: 'Sam', g: 'm', skin: 0, shirt: 3, hair: 2 });
  };

  /* ===== 06 picnic: four labelled group zones + crossed-out meat ===== */
  S.picnic = function () {
    function zone(x, y, label, icon) {
      return '<rect x="' + x + '" y="' + y + '" width="118" height="104" rx="12" fill="#fffdf2" stroke="#9cbb9f" stroke-width="3"/>' +
        '<text x="' + (x + 59) + '" y="' + (y + 22) + '" font-family="Segoe UI,Arial" font-size="13" font-weight="800" fill="' + P.grnD + '" text-anchor="middle">' + label + '</text>' +
        ico(icon, x + 34, y + 30, 54);
    }
    return '<rect width="800" height="380" fill="#d6ecd8"/>' +
      '<path d="M0 250q110-80 230 0t250 0 240 0 200 0v130H0" fill="#8ebc7a"/>' +
      '<path d="M60 250 110 90 160 250M650 250l50-160 50 160" fill="#7aa968"/>' +
      // blanket
      '<rect x="34" y="150" width="520" height="190" rx="16" fill="#e8584f"/>' +
      '<path d="M34 190h520M34 240h520M34 290h520M120 150v190M250 150v190M380 150v190M490 150v190" stroke="#fff" stroke-width="3" opacity=".45"/>' +
      zone(50, 168, 'Fruit', 'apple') +
      zone(180, 168, 'Vegetables', 'corn') +
      zone(310, 168, 'Grains', 'bread') +
      zone(440, 168, 'Dairy', 'cheese') +
      // no meat
      '<g transform="translate(596,186)">' +
      '<circle cx="46" cy="40" r="52" fill="#fff0ec" stroke="' + P.red + '" stroke-width="5"/>' +
      ico('meat', 16, 10, 60) +
      '<path d="M10 76L82 4" stroke="' + P.red + '" stroke-width="7" stroke-linecap="round"/>' +
      '</g>' + tag(606, 292, 84, 'no meat', '#fde8e4', P.redD) +
      person(626, 100, 0.72, { name: 'Laila', g: 'f', skin: 4, shirt: 1, scarf: '#c0633f' }) +
      person(728, 106, 0.72, { name: 'Fadi', g: 'm', skin: 1, shirt: 4, hair: 3 });
  };

  /* ===== 07 dining: two plates with their real contents, owners hidden ===== */
  S.dining = function () {
    function plate(x, y, foods, label) {
      var g = '<ellipse cx="' + x + '" cy="' + y + '" rx="92" ry="58" fill="#fff" stroke="#cdd6d0" stroke-width="4"/>' +
        '<ellipse cx="' + x + '" cy="' + y + '" rx="72" ry="43" fill="#f7f8f3"/>';
      for (var i = 0; i < foods.length; i++) {
        g += ico(foods[i], x - 56 + i * 56, y - 28, 58);
      }
      g += '<g transform="translate(' + (x - 34) + ',' + (y + 48) + ')">' +
        '<rect width="68" height="30" rx="8" fill="#fffdf2" stroke="#b9c6bf" stroke-width="2"/>' +
        '<text x="34" y="21" font-family="Segoe UI,Arial" font-size="17" font-weight="800" fill="' + P.brnD + '" text-anchor="middle">' + label + '</text></g>';
      return g;
    }
    return sky('#ece7d9', '#c9a06f') +
      // the notes sit above; the plates sit on the table below them
      '<rect x="30" y="26" width="486" height="112" rx="10" fill="#fff8e9" stroke="#ddd3bb" stroke-width="3"/>' +
      '<text x="52" y="56" font-family="Segoe UI,Arial" font-size="17" font-weight="800" fill="' + P.grnD + '">Who likes what?</text>' +
      '<text x="52" y="86" font-family="Segoe UI,Arial" font-size="16" fill="' + P.ink + '">Mina: chicken, rice — no eggs</text>' +
      '<text x="52" y="116" font-family="Segoe UI,Arial" font-size="16" fill="' + P.ink + '">Fadi: eggs, bread — no chicken</text>' +
      '<rect x="20" y="236" width="520" height="26" rx="9" fill="#9d7049"/>' +
      '<path d="M100 262v90M460 262v90" stroke="#84593b" stroke-width="12"/>' +
      plate(160, 198, ['chicken', 'rice'], '?') +
      plate(400, 198, ['eggs', 'bread'], '?') +
      person(602, 126, 0.84, { name: 'Mother', g: 'f', skin: 0, shirt: 5, scarf: '#6b4d83' }) +
      person(700, 142, 0.78, { name: 'Mina', g: 'f', skin: 2, shirt: 0, hair: 1 }) +
      person(778, 150, 0.74, { name: 'Fadi', g: 'm', skin: 1, shirt: 2, hair: 3 });
  };

  /* ===== 08 pantry: what is there, and the labelled gaps that are not ===== */
  S.pantry = function () {
    function have(x, y, icon, label) {
      return ico(icon, x, y, 62) + tag(x - 14, y + 66, 90, label, '#e7f3e8');
    }
    function gap(x, y, label) {
      return '<rect x="' + x + '" y="' + y + '" width="62" height="60" rx="9" fill="#fff0ec" stroke="' + P.red + '" stroke-width="3" stroke-dasharray="7 5"/>' +
        '<text x="' + (x + 31) + '" y="' + (y + 42) + '" font-family="Segoe UI,Arial" font-size="28" font-weight="800" fill="' + P.red + '" text-anchor="middle">?</text>' +
        tag(x - 14, y + 66, 90, label, '#fde8e4', P.redD);
    }
    return sky('#e7e2d4', '#cbae85') +
      '<rect x="26" y="34" width="500" height="266" rx="10" fill="#e9d6b2" stroke="#9f7d58" stroke-width="5"/>' +
      '<path d="M26 168h500" stroke="#9f7d58" stroke-width="7"/>' +
      // top shelf: what is already at home
      have(56, 50, 'apple', 'apples') +
      have(186, 50, 'rice', 'rice') +
      have(316, 50, 'cereal', 'cereal') +
      // bottom shelf: the two gaps, then the thing not to buy
      gap(56, 184, 'no soup') +
      gap(176, 184, 'no juice') +
      '<g transform="translate(300,178)">' +
      '<circle cx="46" cy="40" r="46" fill="#fff0ec" stroke="' + P.red + '" stroke-width="5"/>' +
      ico('candy', 18, 12, 56) +
      '<path d="M12 74L80 6" stroke="' + P.red + '" stroke-width="7" stroke-linecap="round"/>' +
      '</g>' + tag(300, 262, 92, 'no candy', '#fde8e4', P.redD) +
      person(590, 150, 0.88, { name: 'Mother', g: 'f', skin: 0, shirt: 4, scarf: '#9c4b48' }) +
      person(694, 162, 0.8, { name: 'Father', g: 'm', skin: 1, shirt: 2, hair: 0 }) +
      person(774, 172, 0.72, { name: 'Rana', g: 'f', skin: 2, shirt: 1, hair: 1 });
  };

  function build(a) {
    var fn = S[a.scene] || S.market;
    return '<svg class="scene-svg" viewBox="0 0 800 380" role="img" aria-label="' +
      (a.tag || 'scene') + ': illustrated scene showing the clues for this mission">' +
      fn(a) + '</svg>';
  }

  return { build: build, names: Object.keys(S) };
})();

/* ============================================================
   Unit 7 "Do You Need Apples?"
   Augmentation content. Single source of truth.

   Grammar targets for this unit:
     - negative statements: don't like / doesn't like
     - yes/no questions + short answers: Do you need..? Yes, I do. /
       No, I don't.  Does he need..? Yes, he does. / No, he doesn't.
     - needs / doesn't need
     - count + noncount nouns, containers (a can/bottle/box of)
     - prices: "$2 a pound"
     - L1 model (): Where are the apples? They're right here.
     - L4 model (): Can I help you? / Yes, I need ___. /
       Here you go. They're $2 a pound. / Thanks. / You're welcome.
     - pronunciation (): final -s vs -es

   Every Arabic line is checked against the speaker's gender in
   CAST below: the same table drives voice choice and morphology.
   ============================================================ */
window.UNIT = {
  unitNumber: 7,
  unitTitle: 'Do You Need Apples?',
  unitTitleAr: 'هل تحتاج إلى تفاح؟',

  /* --- what the shared engine needs in order to stop saying "Unit 7" ---
     slug      prefixes every localStorage key, so two units on the same
               computer never overwrite each other's progress or settings
     label     printed in the browser tab title of a mission page
     heroIcons the row of drawings across the top of index.html
     voiceTest the sentence the "Test" button next to the voice picker says */
  slug: 'u7',
  label: 'Unit 7',
  heroIcons: ['apple', 'broccoli', 'bread', 'milk', 'corn'],
  voiceTest: 'Do you need apples? Yes, I do.',

  /* --- who speaks, what gender, how the name is written in Arabic ---
     gender drives BOTH the synthesised voice and the Arabic
     morphology of that speaker's lines and of lines addressed to them. */
  cast: {
    Lina:   { g: 'f', ar: 'لينا' },
    Seller: { g: 'm', ar: 'البائع' },
    Mother: { g: 'f', ar: 'الأم' },
    Father: { g: 'm', ar: 'الأب' },
    Ali:    { g: 'm', ar: 'علي' },
    Sara:   { g: 'f', ar: 'سارة' },
    Maya:   { g: 'f', ar: 'مايا' },
    Omar:   { g: 'm', ar: 'عمر' },
    Nina:   { g: 'f', ar: 'نينا' },
    Dad:    { g: 'm', ar: 'الأب' },
    Driver: { g: 'f', ar: 'السائقة' },
    Sam:    { g: 'm', ar: 'سام' },
    Laila:  { g: 'f', ar: 'ليلى' },
    Fadi:   { g: 'm', ar: 'فادي' },
    Mina:   { g: 'f', ar: 'مينا' },
    Rana:   { g: 'f', ar: 'رنا' }
  },

  /* --- "Practice your pronunciation" --- */
  pronunciation: {
    title: 'Final -s and -es',
    titleAr: 'نطق النهاية ‎-s‎ و‎-es',
    note: 'Say each word. Listen for the ending.',
    noteAr: 'انطق كل كلمة وانتبه إلى النهاية.',
    groups: [
      { label: '-s', hint: 'sounds like /s/ or /z/', words: ['apples', 'bananas', 'grapes', 'eggs', 'cans'] },
      { label: '-es', hint: 'adds an extra syllable /ɪz/', words: ['oranges', 'peaches', 'boxes', 'classes'] }
    ]
  },

  /* --- the keyword flash-card table: icon + English + Arabic --- */
  keywords: {
    apple: ['apple', 'تفاحة'], apples: ['apples', 'تفاح'],
    orange: ['orange', 'برتقالة'], oranges: ['oranges', 'برتقال'],
    grape: ['grapes', 'عنب'], grapes: ['grapes', 'عنب'],
    banana: ['banana', 'موزة'], bananas: ['bananas', 'موز'],
    fruit: ['fruit', 'فاكهة'],
    broccoli: ['broccoli', 'بروكلي'], cabbage: ['cabbage', 'ملفوف'],
    corn: ['corn', 'ذرة'], vegetables: ['vegetables', 'خضروات'],
    beef: ['beef', 'لحم بقر'], lamb: ['lamb', 'لحم غنم'],
    pork: ['pork', 'لحم خنزير'], chicken: ['chicken', 'دجاج'],
    meat: ['meat', 'لحم'],
    rice: ['rice', 'أرز'], bread: ['bread', 'خبز'],
    cereal: ['cereal', 'حبوب الإفطار'], grains: ['grains', 'حبوب'],
    milk: ['milk', 'حليب'], cheese: ['cheese', 'جبن'],
    eggs: ['eggs', 'بيض'], egg: ['egg', 'بيضة'], dairy: ['dairy', 'ألبان'],
    soup: ['soup', 'حساء'], juice: ['juice', 'عصير'],
    water: ['water', 'ماء'], coffee: ['coffee', 'قهوة'], tea: ['tea', 'شاي'],
    candy: ['candy', 'حلوى'],
    can: ['a can of', 'علبة معدنية'], cans: ['cans', 'علب'],
    bottle: ['a bottle of', 'زجاجة'], box: ['a box of', 'علبة'],
    boxes: ['boxes', 'علب'],
    pound: ['a pound', 'رطل'], pounds: ['pounds', 'أرطال'],
    dollar: ['a dollar', 'دولار'], dollars: ['dollars', 'دولارات'],
    buy: ['buy', 'يشتري'], shopping: ['shopping', 'تسوّق'],

    /* --- words the four reading passages bring in ---
       A passage may use a word only if it is here, in the shared glue
       list in verify.js, or in that passage's own gloss box. The check
       is what keeps 100 words of prose inside an Introduction-level
       vocabulary instead of drifting up a level a sentence at a time. */
    /* `food`, `number`, `dry` and `the body` are deliberately NOT here.
       A keyword card is a picture dictionary entry, and none of those
       four has a drawing that means anything - the card would be bare
       text pretending to be a picture. They live in GLUE (verify.js) or
       in a passage's own gloss box instead, which shows a word and its
       Arabic without promising a picture. */
    farm: ['a farm', 'مزرعة'], farms: ['farms', 'مزارع'],
    tree: ['a tree', 'شجرة'], trees: ['trees', 'أشجار'],
    truck: ['a truck', 'شاحنة'], trucks: ['trucks', 'شاحنات'],
    market: ['the market', 'السوق'], seller: ['the seller', 'البائع'],
    bag: ['a bag', 'كيس'], bags: ['bags', 'أكياس'],
    price: ['a price', 'سعر'], prices: ['prices', 'أسعار'],
    container: ['a container', 'وعاء'], containers: ['containers', 'أوعية'],
    receipt: ['a receipt', 'إيصال'], delivery: ['a delivery', 'توصيلة'],
    group: ['a group', 'مجموعة'], groups: ['groups', 'مجموعات'],
    meal: ['a meal', 'وجبة'], picnic: ['a picnic', 'نزهة'],
    dinner: ['dinner', 'عشاء'], cook: ['a cook', 'طاهٍ'],
    sweet: ['sweet', 'حلو'], bitter: ['bitter', 'مُرّ'],
    child: ['a child', 'طفل'], children: ['children', 'أطفال'],
    shopper: ['a shopper', 'متسوّق'], shoppers: ['shoppers', 'متسوّقون']
  },

  activities: [

    /* ========================= 01 ========================= */
    {
      id: '01-market-mixup',
      number: '01',
      title: 'The Mix-Up at the Produce Stall',
      titleAr: 'الالتباس عند بسطة الخضار',
      tag: 'Market mystery',
      tagAr: 'لغز السوق',
      icon: 'apple',
      scene: 'market',
      objective: 'Where is / Where are …? — They\'re right here.',
      objectiveAr: 'السؤال عن مكان الطعام والإجابة عنه',
 bookRef: 'Lesson 1',
      intro: 'Lina has a note and a green bag. Read the note, listen at the fruit stand, and find the missing fruit.',
      introAr: 'مع لينا ورقة وكيس أخضر. اقرأ الورقة، واستمع عند بسطة الفاكهة، وابحث عن الفاكهة الناقصة.',

      readingTitle: 'A note in the basket',
      readingTitleAr: 'ورقة في السلة',
      readingVisual: 'note',
      reading: [
        { t: 'Lina\'s note', head: true },
        { t: 'apples', icon: 'apple' },
        { t: 'grapes', icon: 'grapes' },
        { t: 'oranges', icon: 'orange' },
        { t: 'We have bananas at home.', note: true },
        { t: 'The green bag is Lina\'s.', note: true }
      ],
      readingAr: 'ورقة لينا: تفاح، عنب، برتقال. لدينا موز في البيت. الكيس الأخضر لِلينا.',

      listenTitle: 'At the fruit stand',
      listenTitleAr: 'عند بسطة الفاكهة',
      lines: [
        ['Lina',   'Hello. I need apples and grapes.',      'مرحبًا. أحتاج إلى تفاح وعنب.',
          { cue: 'hello . me need apples and grapes',
            p: 'Greet the seller, then ask for two kinds of fruit.',
            pAr: 'إلقاء التحية على البائع ثم طلب نوعين من الفاكهة.' }],
        ['Seller', 'The apples are right here.',            'التفاح هنا تمامًا.',
          { cue: 'apples here',
            p: 'Point out where the apples are.',
            pAr: 'الإشارة إلى مكان التفاح.' }],
        ['Lina',   'Where are the grapes?',                 'أين العنب؟',
          { cue: 'where grapes',
            p: 'Ask where the grapes are.',
            pAr: 'السؤال عن مكان العنب.' }],
        ['Seller', 'They\'re in the green bag.',            'إنه في الكيس الأخضر.',
          { cue: 'grapes in bag',
            p: 'Say which bag they are in.',
            pAr: 'ذكر الكيس الذي توجد فيه.' }],
        ['Lina',   'Do you have oranges?',                  'هل لديك برتقال؟',
          { cue: 'you have oranges ask',
            p: 'Ask if the seller has oranges.',
            pAr: 'سؤال البائع إن كان لديه برتقال.' }],
        ['Seller', 'Yes, I do. They\'re one dollar a pound.', 'نعم. سعره دولار واحد للرطل.',
          { cue: 'yes . money:1 per lb:1',
            p: 'Answer yes, then give the price for one pound.',
            pAr: 'الإجابة بنعم ثم ذكر سعر الرطل الواحد.' }],
        ['Lina',   'Thanks. We don\'t need bananas today.', 'شكرًا. لا نحتاج إلى الموز اليوم.',
          { cue: 'thanks . we not need bananas today',
            p: 'Say thank you, then say bananas are not needed today.',
            pAr: 'الشكر ثم قول إنه لا حاجة إلى الموز اليوم.' }],
        ['Seller', 'Here you go. Have a good day.',         'تفضّلي. نهارك سعيد.',
          { cue: 'give . good day',
            p: 'Hand the food over and wish a good day.',
            pAr: 'تسليم الطلب وتمني يوم سعيد.' }]
      ],

      preview: [
        { q: 'Which fruit does Lina already have at home?',
          qAr: 'أي فاكهة لدى لينا في البيت؟',
          opts: [{ t: 'Apples', icon: 'apple' }, { t: 'Grapes', icon: 'grapes' }, { t: 'Bananas', icon: 'banana' }],
          correct: 2,
          fb: 'The note says: "We have bananas at home."',
          fbAr: 'تقول الورقة: لدينا موز في البيت.' },
        { q: 'How many kinds of fruit are on the note?',
          qAr: 'كم نوعًا من الفاكهة في الورقة؟',
          opts: [{ t: 'Two' }, { t: 'Three' }, { t: 'Four' }],
          correct: 1,
          fb: 'Apples, grapes and oranges — three kinds.',
          fbAr: 'تفاح وعنب وبرتقال: ثلاثة أنواع.' }
      ],
      followup: [
        { q: 'Where are the grapes?',
          qAr: 'أين العنب؟',
          opts: [{ t: 'On the table' }, { t: 'In the green bag' }, { t: 'At home' }],
          correct: 1,
          fb: 'The seller says: "They\'re in the green bag."',
          fbAr: 'يقول البائع: إنه في الكيس الأخضر.' },
        { q: 'How much are the oranges?',
          qAr: 'كم سعر البرتقال؟',
          opts: [{ t: 'Two dollars a pound' }, { t: 'Three dollars a pound' }, { t: 'One dollar a pound' }],
          correct: 2,
          fb: '"They\'re one dollar a pound."',
          fbAr: 'سعره دولار واحد للرطل.' },
        { q: 'Complete the seller\'s answer: "Where are the apples?" — "____"',
          qAr: 'أكمل إجابة البائع.',
          opts: [{ t: 'They\'re right here.' }, { t: 'It\'s right here.' }, { t: 'I don\'t like apples.' }],
          correct: 0,
          fb: '"Apples" is plural, so the answer uses they\'re.',
          fbAr: 'كلمة apples جمع، لذلك نستخدم they\'re.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'foods',
        title: 'Fruit or vegetable?',
        titleAr: 'فاكهة أم خضار؟',
        prompt: 'Put each food in the right box.',
        promptAr: 'ضع كل طعام في الصندوق الصحيح.',
        bins: [{ id: 'fruit', label: 'Fruit', labelAr: 'فاكهة' },
               { id: 'veg', label: 'Vegetables', labelAr: 'خضروات' }],
        items: [
          { icon: 'apple', label: 'apples', bin: 'fruit' },
          { icon: 'broccoli', label: 'broccoli', bin: 'veg' },
          { icon: 'grapes', label: 'grapes', bin: 'fruit' },
          { icon: 'corn', label: 'corn', bin: 'veg' },
          { icon: 'orange', label: 'oranges', bin: 'fruit' },
          { icon: 'cabbage', label: 'cabbage', bin: 'veg' },
          { icon: 'banana', label: 'bananas', bin: 'fruit' }
        ]
      },

      speaking: {
        focus: 'Asking where food is',
        focusAr: 'السؤال عن مكان الطعام',
        tip: 'Short answers: "They\'re right here." for plural, "It\'s right here." for one thing.'
      }
    },

    /* ========================= 02 ========================= */
    {
      id: '02-family-dinner',
      number: '02',
      title: 'Dinner at the Haddad Home',
      titleAr: 'العشاء في بيت الحدّاد',
      tag: 'Family meal plan',
      tagAr: 'خطة وجبة العائلة',
      icon: 'beef',
      scene: 'kitchen',
      objective: 'don\'t like / doesn\'t like',
      objectiveAr: 'النفي في المضارع البسيط',
 bookRef: 'Lesson 3',
      intro: 'The family is choosing dinner. Everybody likes something different. Read the choices, listen, and find the meal that works.',
      introAr: 'تختار العائلة العشاء، ولكل فرد ذوق مختلف. اقرأ الخيارات واستمع، ثم اختر الوجبة المناسبة.',

      readingTitle: 'Tonight\'s choices',
      readingTitleAr: 'خيارات الليلة',
      readingVisual: 'menu',
      reading: [
        { t: 'Choose one from each row', head: true },
        { t: 'Meat: beef or lamb', icon: 'beef' },
        { t: 'Grains: rice or bread', icon: 'rice' },
        { t: 'Vegetables: broccoli or cabbage', icon: 'broccoli' },
        { t: 'Sara doesn\'t like cabbage.', note: true }
      ],
      readingAr: 'اختر صنفًا من كل سطر: لحم بقر أو لحم غنم، أرز أو خبز، بروكلي أو ملفوف. سارة لا تحب الملفوف.',

      listenTitle: 'In the kitchen',
      listenTitleAr: 'في المطبخ',
      lines: [
        ['Mother', 'What do you want for dinner?',          'ماذا تريدون للعشاء؟',
          { cue: 'what you want dinner',
            p: 'Ask what they want for dinner.',
            pAr: 'السؤال عما يريدونه للعشاء.' }],
        ['Ali',    'I like beef. I don\'t like lamb.',      'أحب لحم البقر. لا أحب لحم الغنم.',
          { cue: 'me like beef . me not like lamb',
            p: 'Name one meat you like and one you do not.',
            pAr: 'ذكر نوع لحم محبوب وآخر غير محبوب.' }],
        ['Sara',   'I like rice and broccoli.',             'أحب الأرز والبروكلي.',
          { cue: 'me like rice and broccoli',
            p: 'Name two foods you like.',
            pAr: 'ذكر نوعين من الطعام المحبوب.' }],
        ['Mother', 'Do you like cabbage, Sara?',            'هل تحبين الملفوف يا سارة؟',
          { cue: 'you like cabbage ask face:Sara',
            p: 'Ask Sara if she likes cabbage.',
            pAr: 'سؤال سارة إن كانت تحب الملفوف.' }],
        ['Sara',   'No, I don\'t. I don\'t like cabbage.',  'لا. لا أحب الملفوف.',
          { cue: 'no . me not like cabbage',
            p: 'Answer no, then say which vegetable you do not like.',
            pAr: 'الإجابة بلا ثم ذكر الخضار غير المحبوب.' }],
        ['Ali',    'Sara doesn\'t like lamb either.',       'وسارة لا تحب لحم الغنم أيضًا.',
          { cue: 'face:Sara not like lamb either',
            p: 'Say Sara does not like lamb either.',
            pAr: 'قول إن سارة أيضا لا تحب لحم الضأن.' }],
        ['Mother', 'OK. We need beef, rice and broccoli.',  'حسنًا. نحتاج إلى لحم بقر وأرز وبروكلي.',
          { cue: 'ok . we need beef and rice and broccoli',
            p: 'Agree, then list the three foods to buy.',
            pAr: 'الموافقة ثم تعداد الأطعمة الثلاثة المطلوبة.' }],
        ['Sara',   'Good. I like this dinner.',             'جيد. يعجبني هذا العشاء.',
          { cue: 'good . me like dinner',
            p: 'Say you are happy with the dinner.',
            pAr: 'التعبير عن الرضا عن العشاء.' }]
      ],

      preview: [
        { q: 'Which vegetable does Sara NOT like?',
          qAr: 'أي خضار لا تحبه سارة؟',
          opts: [{ t: 'Broccoli', icon: 'broccoli' }, { t: 'Cabbage', icon: 'cabbage' }, { t: 'Corn', icon: 'corn' }],
          correct: 1,
          fb: 'The note says: "Sara doesn\'t like cabbage."',
          fbAr: 'تقول الورقة: سارة لا تحب الملفوف.' },
        { q: 'How many meats can the family choose from?',
          qAr: 'كم نوعًا من اللحم يمكن للعائلة الاختيار منه؟',
          opts: [{ t: 'One' }, { t: 'Three' }, { t: 'Two' }],
          correct: 2,
          fb: 'Beef or lamb — two.',
          fbAr: 'لحم بقر أو لحم غنم: اثنان.' }
      ],
      followup: [
        { q: 'Which dinner matches the family?',
          qAr: 'أي عشاء يناسب العائلة؟',
          opts: [{ t: 'Lamb, bread and cabbage' }, { t: 'Beef, rice and broccoli' }, { t: 'Lamb, rice and cabbage' }],
          correct: 1,
          fb: 'Ali likes beef; Sara likes rice and broccoli, and nobody wants lamb or cabbage.',
          fbAr: 'علي يحب لحم البقر، وسارة تحب الأرز والبروكلي، ولا أحد يريد لحم الغنم أو الملفوف.' },
        { q: 'Finish the sentence: "Sara ____ lamb."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'don\'t like' }, { t: 'doesn\'t like' }, { t: 'not like' }],
          correct: 1,
          fb: 'Sara is he/she, so the negative is doesn\'t like.',
          fbAr: 'مع المفرد الغائب نستخدم doesn\'t like.' },
        { q: 'Finish the sentence: "I ____ lamb," says Ali.',
          qAr: 'أكمل جملة علي.',
          opts: [{ t: 'don\'t like' }, { t: 'doesn\'t like' }, { t: 'likes not' }],
          correct: 0,
          fb: 'With I / you / we / they the negative is don\'t like.',
          fbAr: 'مع I و you و we و they نستخدم don\'t like.' }
      ],

      challenge: {
        type: 'matchgrid',
        title: 'Who likes what?',
        titleAr: 'من يحب ماذا؟',
        prompt: 'Tap a box to change it. Use ✓ for "likes" and ✗ for "doesn\'t like".',
        promptAr: 'اضغط المربع لتغييره: ✓ يحب، ✗ لا يحب.',
        rows: [{ id: 'ali', label: 'Ali' }, { id: 'sara', label: 'Sara' }],
        cols: [{ id: 'beef', label: 'beef', icon: 'beef' },
               { id: 'lamb', label: 'lamb', icon: 'lamb' },
               { id: 'cabbage', label: 'cabbage', icon: 'cabbage' },
               { id: 'broccoli', label: 'broccoli', icon: 'broccoli' }],
        key: { 'ali:beef': 1, 'ali:lamb': 0, 'ali:cabbage': null, 'ali:broccoli': null,
               'sara:beef': null, 'sara:lamb': 0, 'sara:cabbage': 0, 'sara:broccoli': 1 },
        okLine: 'Correct. You matched every person to the food the conversation names.',
        legend: 'Grey boxes: the conversation does not say. Leave them empty.',
        legendAr: 'المربعات الرمادية: المحادثة لا تذكرها. اتركها فارغة.'
      },

      speaking: {
        focus: 'Saying what you like and don\'t like',
        focusAr: 'التعبير عن الإعجاب وعدمه',
        tip: 'Use "I don\'t like …" for yourself and "She doesn\'t like …" for one other person.'
      }
    },

    /* ========================= 03 ========================= */
    {
      id: '03-market-budget',
      number: '03',
      title: 'The Market-Budget Challenge',
      titleAr: 'تحدي ميزانية السوق',
      tag: 'Price puzzle',
      tagAr: 'لغز الأسعار',
      icon: 'dollar',
      scene: 'priceboard',
      objective: 'Prices: "$2 a pound" · Do we need …? Yes, we do.',
      objectiveAr: 'الأسعار والسؤال بـ Do we need',
 bookRef: 'Lesson 4',
      intro: 'Two shoppers have a short list and five dollars. Read the price board, listen, and check the total before they pay.',
      introAr: 'متسوّقان لديهما قائمة قصيرة وخمسة دولارات. اقرأ لوحة الأسعار واستمع، ثم تحقّق من المجموع.',

      readingTitle: 'Today\'s price board',
      readingTitleAr: 'لوحة أسعار اليوم',
      readingVisual: 'priceboard',
      reading: [
        { t: 'United Supermarket', head: true },
        { t: 'Apples', icon: 'apple', price: '$2 a pound' },
        { t: 'Bananas', icon: 'banana', price: '$1 a pound' },
        { t: 'Grapes', icon: 'grapes', price: '$3 a pound' },
        { t: 'Corn', icon: 'corn', price: '$1 each' },
        { t: 'The shoppers have $5.', note: true }
      ],
      readingAr: 'لوحة الأسعار: التفاح بدولارين للرطل، الموز بدولار للرطل، العنب بثلاثة دولارات للرطل، الذرة بدولار للحبة. مع المتسوّقَين خمسة دولارات.',

      listenTitle: 'Two shoppers decide',
      listenTitleAr: 'متسوّقان يقرّران',
      lines: [
        ['Maya', 'We need two pounds of bananas.',        'نحتاج إلى رطلين من الموز.',
          { cue: 'we need lb:2 bananas',
            p: 'Say how many pounds of bananas are needed.',
            pAr: 'ذكر عدد أرطال الموز المطلوبة.' }],
        ['Omar', 'That\'s two dollars.',                   'هذا دولاران.',
          { cue: 'is money:2',
            p: 'Give the price.',
            pAr: 'ذكر السعر.' }],
        ['Maya', 'Do we need apples?',                     'هل نحتاج إلى تفاح؟',
          { cue: 'we need apples ask',
            p: 'Ask whether apples are needed.',
            pAr: 'السؤال إن كان التفاح مطلوبا.' }],
        ['Omar', 'Yes, we do. One pound, please.',         'نعم. رطل واحد من فضلك.',
          { cue: 'yes . lb:1 please',
            p: 'Answer yes, then ask for one pound.',
            pAr: 'الإجابة بنعم ثم طلب رطل واحد.' }],
        ['Maya', 'Apples are two dollars a pound.',        'التفاح بدولارين للرطل.',
          { cue: 'apples is money:2 per lb:1',
            p: 'Give the price of apples for one pound.',
            pAr: 'ذكر سعر رطل التفاح.' }],
        ['Omar', 'Two and two is four dollars.',           'اثنان واثنان يساوي أربعة دولارات.',
          { cue: 'n:2 and n:2 is money:4',
            p: 'Add the two prices out loud.',
            pAr: 'جمع السعرين بصوت مسموع.' }],
        ['Maya', 'We have five dollars. We\'re OK.',       'لدينا خمسة دولارات. المبلغ يكفي.',
          { cue: 'we have money:5 . ok',
            p: 'Say how much money you have, then say it is enough.',
            pAr: 'ذكر المبلغ المتوفر ثم قول إنه يكفي.' }],
        ['Omar', 'We don\'t need grapes today.',           'لا نحتاج إلى عنب اليوم.',
          { cue: 'we not need grapes today',
            p: 'Say grapes are not needed today.',
            pAr: 'قول إن العنب غير مطلوب اليوم.' }]
      ],

      preview: [
        { q: 'Which food costs the LEAST for one pound?',
          qAr: 'أي صنف هو الأرخص للرطل الواحد؟',
          opts: [{ t: 'Grapes', icon: 'grapes' }, { t: 'Bananas', icon: 'banana' }, { t: 'Apples', icon: 'apple' }],
          correct: 1,
          fb: 'The board says bananas are $1 a pound.',
          fbAr: 'تقول اللوحة: الموز بدولار واحد للرطل.' },
        { q: 'Which food costs the MOST for one pound?',
          qAr: 'أي صنف هو الأغلى للرطل الواحد؟',
          opts: [{ t: 'Grapes', icon: 'grapes' }, { t: 'Corn', icon: 'corn' }, { t: 'Apples', icon: 'apple' }],
          correct: 0,
          fb: 'Grapes are $3 a pound — more than apples ($2) or bananas ($1).',
          fbAr: 'العنب بثلاثة دولارات للرطل، وهو الأغلى.' }
      ],
      followup: [
        { q: 'How much do the shoppers spend?',
          qAr: 'كم ينفق المتسوّقان؟',
          opts: [{ t: '$3' }, { t: '$5' }, { t: '$4' }],
          correct: 2,
          fb: 'Two pounds of bananas = $2, one pound of apples = $2. Total $4.',
          fbAr: 'رطلان من الموز بدولارين، ورطل من التفاح بدولارين. المجموع أربعة دولارات.' },
        { q: 'How much money do they have left?',
          qAr: 'كم بقي معهما من المال؟',
          opts: [{ t: '$1' }, { t: '$2' }, { t: 'Nothing' }],
          correct: 0,
          fb: 'They had $5 and spent $4.',
          fbAr: 'كان معهما خمسة دولارات وأنفقا أربعة.' },
        { q: 'Why do they not buy grapes?',
          qAr: 'لماذا لم يشتريا العنب؟',
          opts: [{ t: 'The store has no grapes' }, { t: 'They don\'t need grapes today' }, { t: 'Grapes are not on the board' }],
          correct: 1,
          fb: 'Omar says: "We don\'t need grapes today."',
          fbAr: 'يقول عمر: لا نحتاج إلى عنب اليوم.' }
      ],

      challenge: {
        type: 'mathrows',
        title: 'Do the math',
        titleAr: 'احسب',
        prompt: 'Use the price board. Type each answer.',
        promptAr: 'استخدم لوحة الأسعار واكتب كل إجابة.',
        pre: '$',
        okLine: 'Your math matches the price board.',
        hintLine: 'Check the price board again: the price is for ONE pound.',
        rows: [
          { label: '3 pounds of apples', icon: 'apple', unit: 2, qty: 3, answer: 6 },
          { label: '4 pounds of bananas', icon: 'banana', unit: 1, qty: 4, answer: 4 },
          { label: '2 pounds of grapes', icon: 'grapes', unit: 3, qty: 2, answer: 6 }
        ]
      },

      speaking: {
        focus: 'Asking for food and hearing the price',
        focusAr: 'طلب الطعام ومعرفة السعر',
        tip: 'The clerk\'s line is "Here you go. They\'re $2 a pound."'
      }
    },

    /* ========================= 04 ========================= */
    {
      id: '04-lunchbox-sos',
      number: '04',
      title: 'Lunchbox SOS',
      titleAr: 'نجدة صندوق الغداء',
      tag: 'Pack the lunch',
      tagAr: 'جهّز الغداء',
      icon: 'cereal',
      scene: 'counter',
      objective: 'Do you need …? Yes, I do. / No, I don\'t. · containers',
      objectiveAr: 'أسئلة نعم/لا والإجابات القصيرة، وأوعية الطعام',
 bookRef: 'Lesson 3 · Lesson 5',
      intro: 'Nina needs a snack for school and her dad is in a hurry. Read what is on the counter, listen, and pack the right lunch.',
      introAr: 'تحتاج نينا إلى وجبة خفيفة للمدرسة، ووالدها مستعجل. اقرأ ما على الطاولة واستمع، ثم جهّز الغداء الصحيح.',

      readingTitle: 'What is on the counter?',
      readingTitleAr: 'ماذا على الطاولة؟',
      readingVisual: 'counter',
      reading: [
        { t: 'On the counter', head: true },
        { t: '1 apple', icon: 'apple' },
        { t: '1 box of cereal', icon: 'cereal' },
        { t: '1 bottle of milk', icon: 'milk' },
        { t: '2 eggs', icon: 'eggs' },
        { t: '1 box of tea', icon: 'tea' },
        { t: 'The lunchbox is small.', note: true }
      ],
      readingAr: 'على الطاولة: تفاحة واحدة، علبة حبوب إفطار، زجاجة حليب، بيضتان، علبة شاي. صندوق الغداء صغير.',

      listenTitle: 'In the kitchen, 7 a.m.',
      listenTitleAr: 'في المطبخ، السابعة صباحًا',
      lines: [
        ['Nina', 'I need a snack for school.',        'أحتاج إلى وجبة خفيفة للمدرسة.',
          { cue: 'me need snack school',
            p: 'Say a snack is needed for school.',
            pAr: 'قول إن هناك حاجة إلى وجبة خفيفة للمدرسة.' }],
        ['Dad',  'Do you like cereal?',               'هل تحبين حبوب الإفطار؟',
          { cue: 'you like cereal ask',
            p: 'Ask if she likes cereal.',
            pAr: 'السؤال إن كانت تحب حبوب الإفطار.' }],
        ['Nina', 'Yes, I do. I like apples too.',     'نعم. أحب التفاح أيضًا.',
          { cue: 'yes . me like apples too',
            p: 'Answer yes, then add one more food you like.',
            pAr: 'الإجابة بنعم ثم إضافة طعام آخر محبوب.' }],
        ['Dad',  'Do you need eggs?',                 'هل تحتاجين إلى بيض؟',
          { cue: 'you need eggs ask',
            p: 'Ask if she needs eggs.',
            pAr: 'السؤال إن كانت تحتاج إلى بيض.' }],
        ['Nina', 'No, I don\'t. I need milk.',        'لا. أحتاج إلى حليب.',
          { cue: 'no . me need milk',
            p: 'Answer no, then say what is needed instead.',
            pAr: 'الإجابة بلا ثم ذكر ما هو مطلوب فعلا.' }],
        ['Dad',  'Here\'s a box of cereal.',          'هذه علبة حبوب إفطار.',
          { cue: 'give box cereal',
            p: 'Hand over a box of cereal.',
            pAr: 'تقديم علبة حبوب إفطار.' }],
        ['Nina', 'Thanks. I don\'t need the tea.',    'شكرًا. لا أحتاج إلى الشاي.',
          { cue: 'thanks . me not need tea',
            p: 'Say thank you, then refuse the tea.',
            pAr: 'الشكر ثم رفض الشاي.' }],
        ['Dad',  'Here\'s a bottle of milk too.',     'وهذه زجاجة حليب أيضًا.',
          { cue: 'give bottle milk too',
            p: 'Hand over a bottle of milk as well.',
            pAr: 'تقديم زجاجة حليب أيضا.' }]
      ],

      preview: [
        { q: 'How many eggs are on the counter?',
          qAr: 'كم بيضة على الطاولة؟',
          opts: [{ t: 'One' }, { t: 'Two' }, { t: 'Three' }],
          correct: 1,
          fb: 'The list says 2 eggs.',
          fbAr: 'تقول القائمة: بيضتان.' },
        { q: 'Cereal comes in a …',
          qAr: 'حبوب الإفطار تأتي في…',
          opts: [{ t: 'can', icon: 'can' }, { t: 'bottle', icon: 'bottle' }, { t: 'box', icon: 'box' }],
          correct: 2,
          fb: 'A box of cereal. Milk comes in a bottle.',
          fbAr: 'علبة حبوب إفطار. أما الحليب ففي زجاجة.' }
      ],
      followup: [
        { q: 'Does Nina need eggs?',
          qAr: 'هل تحتاج نينا إلى بيض؟',
          opts: [{ t: 'Yes, she does.' }, { t: 'No, she doesn\'t.' }, { t: 'The conversation does not say.' }],
          correct: 1,
          fb: 'Nina answers: "No, I don\'t."',
          fbAr: 'تجيب نينا: لا.' },
        { q: 'What goes in the lunchbox?',
          qAr: 'ماذا يوضع في صندوق الغداء؟',
          opts: [{ t: 'Cereal, an apple and milk' }, { t: 'Eggs and tea' }, { t: 'Tea and milk' }],
          correct: 0,
          fb: 'Nina likes cereal and apples, and asks for milk.',
          fbAr: 'نينا تحب حبوب الإفطار والتفاح، وطلبت الحليب.' },
        { q: 'Finish the question: "____ you need milk?"',
          qAr: 'أكمل السؤال.',
          opts: [{ t: 'Does' }, { t: 'Are' }, { t: 'Do' }],
          correct: 2,
          fb: 'With you we use Do. We use Does with he and she.',
          fbAr: 'مع you نستخدم Do، ومع he و she نستخدم Does.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'foods',
        title: 'Can, bottle or box?',
        titleAr: 'علبة معدنية أم زجاجة أم علبة؟',
        prompt: 'Put each food with its container.',
        promptAr: 'ضع كل طعام مع وعائه الصحيح.',
        bins: [{ id: 'can', label: 'a can of', labelAr: 'علبة معدنية', icon: 'can' },
               { id: 'bottle', label: 'a bottle of', labelAr: 'زجاجة', icon: 'bottle' },
               { id: 'box', label: 'a box of', labelAr: 'علبة', icon: 'box' }],
        items: [
          { icon: 'soup', label: 'soup', bin: 'can' },
          { icon: 'cereal', label: 'cereal', bin: 'box' },
          { icon: 'water', label: 'water', bin: 'bottle' },
          { icon: 'coffee', label: 'coffee', bin: 'can' },
          { icon: 'tea', label: 'tea', bin: 'box' },
          { icon: 'juice', label: 'juice', bin: 'bottle' },
          { icon: 'milk', label: 'milk', bin: 'bottle' }
        ]
      },

      speaking: {
        focus: 'Yes/no questions and short answers',
        focusAr: 'أسئلة نعم/لا والإجابات القصيرة',
        tip: 'Answer with two words: "Yes, I do." or "No, I don\'t." Do not repeat the whole sentence.'
      }
    },

    /* ========================= 05 ========================= */
    {
      id: '05-wrong-delivery',
      number: '05',
      title: 'The Wrong Grocery Delivery',
      titleAr: 'طلب البقالة الخاطئ',
      tag: 'Order detective',
      tagAr: 'محقّق الطلبات',
      icon: 'box',
      scene: 'doorstep',
      objective: 'Containers and count words · Where is …?',
      objectiveAr: 'الأوعية وأعداد الأصناف',
 bookRef: 'Lesson 5',
      intro: 'A grocery order arrives, but one item is wrong. Compare the receipt with the delivery and tell the driver what is missing.',
      introAr: 'وصل طلب البقالة، لكن صنفًا واحدًا خاطئ. قارن الفاتورة بما وصل وأخبر السائقة بالناقص.',

      readingTitle: 'The order receipt',
      readingTitleAr: 'فاتورة الطلب',
      readingVisual: 'receipt',
      reading: [
        { t: 'Sam\'s order', head: true },
        { t: '2 cans of soup', icon: 'soup' },
        { t: '1 bottle of water', icon: 'water' },
        { t: '1 box of cereal', icon: 'cereal' },
        { t: '1 can of coffee', icon: 'coffee' },
        { t: 'Please check each item.', note: true }
      ],
      readingAr: 'طلب سام: علبتا حساء، زجاجة ماء، علبة حبوب إفطار، علبة قهوة. يرجى التحقق من كل صنف.',

      listenTitle: 'At the front door',
      listenTitleAr: 'عند باب المنزل',
      lines: [
        ['Driver', 'Here\'s your order.',                   'هذا طلبك.',
          { cue: 'give delivery',
            p: 'Hand over the order.',
            pAr: 'تسليم الطلب.' }],
        ['Sam',    'I see two cans of soup.',               'أرى علبتين من الحساء.',
          { cue: 'me see n:2 cans soup',
            p: 'Say how many cans of soup you can see.',
            pAr: 'ذكر عدد علب الحساء الظاهرة.' }],
        ['Driver', 'And one box of cereal.',                'وعلبة واحدة من حبوب الإفطار.',
          { cue: 'and n:1 box cereal',
            p: 'Add the one box of cereal.',
            pAr: 'إضافة علبة حبوب الإفطار الواحدة.' }],
        ['Sam',    'Where\'s the water?',                   'أين الماء؟',
          { cue: 'where water',
            p: 'Ask where the water is.',
            pAr: 'السؤال عن مكان الماء.' }],
        ['Driver', 'I\'m sorry. I don\'t have it.',         'أنا آسفة. ليس لديّ ماء.',
          { cue: 'sorry . me not have',
            p: 'Apologise, then say you do not have it.',
            pAr: 'الاعتذار ثم قول إنه غير متوفر.' }],
        ['Sam',    'I need a bottle of water.',             'أحتاج إلى زجاجة ماء.',
          { cue: 'me need bottle water',
            p: 'Say a bottle of water is needed.',
            pAr: 'قول إن هناك حاجة إلى زجاجة ماء.' }],
        ['Driver', 'I\'ll bring it. Here\'s the coffee.',   'سأحضرها. وهذه علبة القهوة.',
          { cue: 'me bring . give coffee',
            p: 'Promise to bring it, then hand over the coffee.',
            pAr: 'الوعد بإحضاره ثم تسليم القهوة.' }],
        ['Sam',    'Thanks. The soup and cereal are right.', 'شكرًا. الحساء وحبوب الإفطار صحيحان.',
          { cue: 'thanks . soup and cereal yes',
            p: 'Say thank you, then confirm the two correct items.',
            pAr: 'الشكر ثم تأكيد صحة الصنفين.' }]
      ],

      preview: [
        { q: 'How many cans of soup does Sam order?',
          qAr: 'كم علبة حساء طلب سام؟',
          opts: [{ t: 'One' }, { t: 'Two' }, { t: 'Three' }],
          correct: 1,
          fb: 'The receipt says 2 cans of soup.',
          fbAr: 'تقول الفاتورة: علبتا حساء.' },
        { q: 'Coffee comes in a …',
          qAr: 'القهوة تأتي في…',
          opts: [{ t: 'bottle', icon: 'bottle' }, { t: 'box', icon: 'box' }, { t: 'can', icon: 'can' }],
          correct: 2,
          fb: 'A can of coffee — like a can of soup.',
          fbAr: 'علبة قهوة معدنية، مثل علبة الحساء.' }
      ],
      followup: [
        { q: 'What is missing from the delivery?',
          qAr: 'ما الصنف الناقص من الطلب؟',
          opts: [{ t: 'The cereal' }, { t: 'The soup' }, { t: 'The water' }],
          correct: 2,
          fb: 'Sam asks "Where\'s the water?" and the driver does not have it.',
          fbAr: 'يسأل سام عن الماء، والسائقة ليس لديها ماء.' },
        { q: 'What does the driver say she will do?',
          qAr: 'ماذا تقول السائقة إنها ستفعل؟',
          opts: [{ t: 'Bring the water' }, { t: 'Take back the soup' }, { t: 'Bring more cereal' }],
          correct: 0,
          fb: '"I\'ll bring it."',
          fbAr: 'تقول: سأحضرها.' },
        { q: 'Which items are correct?',
          qAr: 'أي الأصناف صحيحة؟',
          opts: [{ t: 'The water and the coffee' }, { t: 'The soup and the cereal' }, { t: 'Nothing is correct' }],
          correct: 1,
          fb: 'Sam says: "The soup and cereal are right."',
          fbAr: 'يقول سام: الحساء وحبوب الإفطار صحيحان.' }
      ],

      challenge: {
        type: 'truefalse',
        title: 'Check the delivery',
        titleAr: 'تحقّق من الطلب',
        prompt: 'Look at the receipt and listen again. True or false?',
        promptAr: 'انظر إلى الفاتورة واستمع مرة أخرى. صح أم خطأ؟',
        items: [
          { t: 'Sam needs two cans of soup.', a: true, fb: 'The receipt says 2 cans.' },
          { t: 'Sam needs three boxes of cereal.', a: false, fb: 'He needs one box.' },
          { t: 'The driver has the water.', a: false, fb: 'She says, "I don\'t have it."' },
          { t: 'Sam needs a can of coffee.', a: true, fb: 'It is on the receipt.' },
          { t: 'The cereal is wrong.', a: false, fb: 'Sam says the soup and cereal are right.' }
        ]
      },

      speaking: {
        focus: 'Saying what is missing',
        focusAr: 'الإخبار عن الناقص',
        tip: 'Use "Where\'s the …?" for one thing and "Where are the …?" for more than one.'
      }
    },

    /* ========================= 06 ========================= */
    {
      id: '06-picnic-plan',
      number: '06',
      title: 'The Picnic Team Plan',
      titleAr: 'خطة فريق النزهة',
      tag: 'Pack the basket',
      tagAr: 'جهّز السلة',
      icon: 'cheese',
      scene: 'picnic',
      objective: 'Food groups · Do we need …? Yes, we do.',
      objectiveAr: 'المجموعات الغذائية والسؤال بـ Do we need',
 bookRef: 'Lesson 2',
      intro: 'Two friends are dividing the picnic food between the food groups. Read the card, listen, and check the basket.',
      introAr: 'يقسّم صديقان طعام النزهة على المجموعات الغذائية. اقرأ البطاقة واستمع، ثم تحقّق من السلة.',

      readingTitle: 'Picnic card',
      readingTitleAr: 'بطاقة النزهة',
      readingVisual: 'card',
      reading: [
        { t: 'Bring one food from each group', head: true },
        { t: 'Fruit', icon: 'fruit' },
        { t: 'Vegetables', icon: 'vegetables' },
        { t: 'Grains', icon: 'grains' },
        { t: 'Dairy', icon: 'dairy' },
        { t: 'Please don\'t bring meat.', note: true }
      ],
      readingAr: 'أحضر صنفًا واحدًا من كل مجموعة: فاكهة، خضروات، حبوب، ألبان. من فضلك لا تحضر لحمًا.',

      listenTitle: 'The friends plan',
      listenTitleAr: 'الصديقان يخطّطان',
      lines: [
        ['Laila', 'For fruit, I have apples.',            'من الفاكهة، لديّ تفاح.',
          { cue: 'fruit me have apples',
            p: 'Name your fruit.',
            pAr: 'ذكر الفاكهة المتوفرة.' }],
        ['Fadi',  'I have corn for vegetables.',          'لديّ ذرة من الخضروات.',
          { cue: 'me have corn vegetables',
            p: 'Name your vegetable.',
            pAr: 'ذكر الخضار المتوفر.' }],
        ['Laila', 'We need grains. I have bread.',        'نحتاج إلى الحبوب. لديّ خبز.',
          { cue: 'we need grains . me have bread',
            p: 'Say grains are needed, then name yours.',
            pAr: 'قول إن الحبوب مطلوبة ثم ذكر المتوفر منها.' }],
        ['Fadi',  'Do we need dairy?',                    'هل نحتاج إلى الألبان؟',
          { cue: 'we need dairy ask',
            p: 'Ask whether dairy is needed.',
            pAr: 'السؤال إن كانت الألبان مطلوبة.' }],
        ['Laila', 'Yes, we do. Do you have cheese?',      'نعم. هل لديك جبن؟',
          { cue: 'yes . you have cheese ask',
            p: 'Answer yes, then ask if he has cheese.',
            pAr: 'الإجابة بنعم ثم السؤال إن كان لديه جبن.' }],
        ['Fadi',  'I have cheese. We don\'t need meat.',  'لديّ جبن. لا نحتاج إلى اللحم.',
          { cue: 'me have cheese . we not need meat',
            p: 'Say you have cheese, then say meat is not needed.',
            pAr: 'قول إن الجبن متوفر ثم إن اللحم غير مطلوب.' }],
        ['Laila', 'My brother doesn\'t like cheese.',     'أخي لا يحب الجبن.',
          { cue: 'brother not like cheese',
            p: 'Say your brother does not like cheese.',
            pAr: 'قول إن الأخ لا يحب الجبن.' }],
        ['Fadi',  'That\'s OK. He likes bread.',          'لا بأس. هو يحب الخبز.',
          { cue: 'ok . he like bread',
            p: 'Say it is fine, then say what he does like.',
            pAr: 'قول إن الأمر بسيط ثم ذكر ما يحبه.' }]
      ],

      preview: [
        { q: 'How many food groups are on the card?',
          qAr: 'كم مجموعة غذائية في البطاقة؟',
          opts: [{ t: 'Three' }, { t: 'Four' }, { t: 'Five' }],
          correct: 1,
          fb: 'Fruit, vegetables, grains and dairy — four.',
          fbAr: 'فاكهة وخضروات وحبوب وألبان: أربع.' },
        { q: 'Which food group is NOT allowed?',
          qAr: 'أي مجموعة غير مسموح بها؟',
          opts: [{ t: 'Meat', icon: 'meat' }, { t: 'Dairy', icon: 'dairy' }, { t: 'Grains', icon: 'grains' }],
          correct: 0,
          fb: 'The card says: "Please don\'t bring meat."',
          fbAr: 'تقول البطاقة: من فضلك لا تحضر لحمًا.' }
      ],
      followup: [
        { q: 'Which basket follows the card?',
          qAr: 'أي سلة تتبع البطاقة؟',
          opts: [{ t: 'Apples, corn, bread, cheese' }, { t: 'Apples, beef, rice, milk' }, { t: 'Corn, bread, chicken, cheese' }],
          correct: 0,
          fb: 'One food from each group, and no meat.',
          fbAr: 'صنف من كل مجموعة، وبلا لحم.' },
        { q: 'Which group is corn in?',
          qAr: 'إلى أي مجموعة تنتمي الذرة؟',
          opts: [{ t: 'Fruit' }, { t: 'Grains' }, { t: 'Vegetables' }],
          correct: 2,
          fb: 'Fadi brings corn for the vegetables group.',
          fbAr: 'يحضر فادي الذرة من مجموعة الخضروات.' },
        { q: 'Who doesn\'t like cheese?',
          qAr: 'من لا يحب الجبن؟',
          opts: [{ t: 'Fadi' }, { t: 'Laila\'s brother' }, { t: 'Laila' }],
          correct: 1,
          fb: 'Laila says: "My brother doesn\'t like cheese."',
          fbAr: 'تقول ليلى: أخي لا يحب الجبن.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'foods',
        title: 'Five food groups',
        titleAr: 'المجموعات الغذائية الخمس',
        prompt: 'Put each food in its group.',
        promptAr: 'ضع كل طعام في مجموعته.',
        bins: [{ id: 'meat', label: 'Meat', labelAr: 'لحوم' },
               { id: 'dairy', label: 'Dairy', labelAr: 'ألبان' },
               { id: 'grains', label: 'Grains', labelAr: 'حبوب' },
               { id: 'fruit', label: 'Fruit', labelAr: 'فاكهة' },
               { id: 'veg', label: 'Vegetables', labelAr: 'خضروات' }],
        items: [
          { icon: 'beef', label: 'beef', bin: 'meat' },
          { icon: 'milk', label: 'milk', bin: 'dairy' },
          { icon: 'bread', label: 'bread', bin: 'grains' },
          { icon: 'apple', label: 'apples', bin: 'fruit' },
          { icon: 'broccoli', label: 'broccoli', bin: 'veg' },
          { icon: 'cheese', label: 'cheese', bin: 'dairy' },
          { icon: 'rice', label: 'rice', bin: 'grains' },
          { icon: 'corn', label: 'corn', bin: 'veg' },
          { icon: 'chicken', label: 'chicken', bin: 'meat' },
          { icon: 'grapes', label: 'grapes', bin: 'fruit' },
          { icon: 'pork', label: 'pork', bin: 'meat' },
          { icon: 'lamb', label: 'lamb', bin: 'meat' }
        ]
      },

      speaking: {
        focus: 'Talking about food groups',
        focusAr: 'الحديث عن المجموعات الغذائية',
        tip: '"Do we need …?" → "Yes, we do." or "No, we don\'t."'
      }
    },

    /* ========================= 07 ========================= */
    {
      id: '07-food-diary',
      number: '07',
      title: 'The Family Food Diary Mystery',
      titleAr: 'لغز مفكّرة طعام العائلة',
      tag: 'Who ate what?',
      tagAr: 'من أكل ماذا؟',
      icon: 'chicken',
      scene: 'dining',
      objective: 'Does he/she like …? — No, he doesn\'t.',
      objectiveAr: 'السؤال عن الغائب والإجابة القصيرة',
 bookRef: 'Lesson 3',
      intro: 'Two plates are left on the table. Read the family notes, listen, and match each plate to its owner.',
      introAr: 'بقي طبقان على الطاولة. اقرأ ملاحظات العائلة واستمع، ثم طابق كل طبق بصاحبه.',

      readingTitle: 'Family food notes',
      readingTitleAr: 'ملاحظات طعام العائلة',
      readingVisual: 'profiles',
      reading: [
        { t: 'Mina', head: true },
        { t: 'She likes chicken and rice.', icon: 'chicken' },
        { t: 'She doesn\'t like eggs.', icon: 'eggs', neg: true },
        { t: 'Fadi', head: true },
        { t: 'He likes eggs and bread.', icon: 'bread' },
        { t: 'He doesn\'t like chicken.', icon: 'chicken', neg: true }
      ],
      readingAr: 'مينا: تحب الدجاج والأرز، ولا تحب البيض. فادي: يحب البيض والخبز، ولا يحب الدجاج.',

      listenTitle: 'After dinner',
      listenTitleAr: 'بعد العشاء',
      lines: [
        ['Mother', 'Whose plate is this?',                  'لمن هذا الطبق؟',
          { cue: 'whose plate',
            p: 'Ask whose plate it is.',
            pAr: 'السؤال عن صاحب الطبق.' }],
        ['Mina',   'My plate has chicken and rice.',        'في طبقي دجاج وأرز.',
          { cue: 'me plate have chicken and rice',
            p: 'Say what is on your plate.',
            pAr: 'ذكر ما في الطبق.' }],
        ['Fadi',   'My plate has eggs and bread.',          'في طبقي بيض وخبز.',
          { cue: 'me plate have eggs and bread',
            p: 'Say what is on your plate.',
            pAr: 'ذكر ما في الطبق.' }],
        ['Mother', 'Does Mina like eggs?',                  'هل تحب مينا البيض؟',
          { cue: 'face:Mina like eggs ask',
            p: 'Ask whether Mina likes eggs.',
            pAr: 'السؤال إن كانت مينا تحب البيض.' }],
        ['Fadi',   'No, she doesn\'t.',                     'لا، هي لا تحبه.',
          { cue: 'no . she not yes',
            p: 'Give the short negative answer about her.',
            pAr: 'إعطاء جواب قصير بالنفي عنها.' }],
        ['Mother', 'Does Fadi like chicken?',               'هل يحب فادي الدجاج؟',
          { cue: 'face:Fadi like chicken ask',
            p: 'Ask whether Fadi likes chicken.',
            pAr: 'السؤال إن كان فادي يحب الدجاج.' }],
        ['Mina',   'No, he doesn\'t. He likes bread.',      'لا، هو لا يحبه. هو يحب الخبز.',
          { cue: 'no . he not yes . he like bread',
            p: 'Answer no about him, then say what he does like.',
            pAr: 'النفي عنه ثم ذكر ما يحبه.' }],
        ['Mother', 'Good. These plates are right.',         'جيد. هذه الأطباق صحيحة.',
          { cue: 'good . plate yes',
            p: 'Say the plates are correct.',
            pAr: 'قول إن الأطباق صحيحة.' }]
      ],

      preview: [
        { q: 'Who doesn\'t like eggs?',
          qAr: 'من لا يحب البيض؟',
          opts: [{ t: 'Fadi' }, { t: 'Mina' }, { t: 'Both of them' }],
          correct: 1,
          fb: 'Mina\'s note says: "She doesn\'t like eggs."',
          fbAr: 'تقول ملاحظة مينا: هي لا تحب البيض.' },
        { q: 'What does Fadi like?',
          qAr: 'ماذا يحب فادي؟',
          opts: [{ t: 'Eggs and bread' }, { t: 'Chicken and rice' }, { t: 'Rice and eggs' }],
          correct: 0,
          fb: 'His note says eggs and bread.',
          fbAr: 'تقول ملاحظته: البيض والخبز.' }
      ],
      followup: [
        { q: 'Which plate is Mina\'s?',
          qAr: 'أي طبق لمينا؟',
          opts: [{ t: 'Eggs and bread' }, { t: 'Rice and eggs' }, { t: 'Chicken and rice' }],
          correct: 2,
          fb: 'Mina says: "My plate has chicken and rice."',
          fbAr: 'تقول مينا: في طبقي دجاج وأرز.' },
        { q: 'Answer the question: "Does Fadi like chicken?"',
          qAr: 'أجب عن السؤال.',
          opts: [{ t: 'No, he doesn\'t.' }, { t: 'No, he don\'t.' }, { t: 'No, she doesn\'t.' }],
          correct: 0,
          fb: 'Fadi is he, so the short answer is "No, he doesn\'t."',
          fbAr: 'فادي مذكّر، فالإجابة: No, he doesn\'t.' },
        { q: 'Answer the question: "Does Mina like rice?"',
          qAr: 'أجب عن السؤال.',
          opts: [{ t: 'No, she doesn\'t.' }, { t: 'Yes, she does.' }, { t: 'Yes, she do.' }],
          correct: 1,
          fb: 'Her note says she likes chicken and rice.',
          fbAr: 'تقول ملاحظتها إنها تحب الدجاج والأرز.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'foods',
        title: 'Whose plate?',
        titleAr: 'طبق من؟',
        prompt: 'Put each food on the right plate.',
        promptAr: 'ضع كل طعام في الطبق الصحيح.',
        bins: [{ id: 'mina', label: 'Mina\'s plate', labelAr: 'طبق مينا' },
               { id: 'fadi', label: 'Fadi\'s plate', labelAr: 'طبق فادي' }],
        items: [
          { icon: 'chicken', label: 'chicken', bin: 'mina' },
          { icon: 'rice', label: 'rice', bin: 'mina' },
          { icon: 'eggs', label: 'eggs', bin: 'fadi' },
          { icon: 'bread', label: 'bread', bin: 'fadi' }
        ]
      },

      speaking: {
        focus: 'Asking about another person',
        focusAr: 'السؤال عن شخص آخر',
        tip: 'With he and she, use Does … ? and answer "Yes, he does." / "No, she doesn\'t."'
      }
    },

    /* ========================= 08 ========================= */
    {
      id: '08-lost-list',
      number: '08',
      title: 'The Lost Shopping List: Final Mission',
      titleAr: 'قائمة التسوّق المفقودة: المهمة الأخيرة',
      tag: 'Final mission',
      tagAr: 'المهمة الأخيرة',
      icon: 'shopping',
      scene: 'pantry',
      objective: 'Review: needs · containers · Does she need …?',
      objectiveAr: 'مراجعة: الاحتياج والأوعية والسؤال عن الغائب',
 bookRef: 'Lesson 5',
      intro: 'The shopping list is gone. Read the pantry note, listen to the family, and rebuild the list.',
      introAr: 'ضاعت قائمة التسوّق. اقرأ ملاحظة المؤونة، واستمع إلى العائلة، ثم أعد بناء القائمة.',

      readingTitle: 'Pantry check',
      readingTitleAr: 'جرد المؤونة',
      readingVisual: 'pantry',
      reading: [
        { t: 'Already at home', head: true },
        { t: 'apples', icon: 'apple' },
        { t: 'rice', icon: 'rice' },
        { t: 'cereal', icon: 'cereal' },
        { t: 'There is no soup and no juice.', note: true },
        { t: 'Don\'t buy candy!', note: true, warn: true }
      ],
      readingAr: 'في البيت: تفاح وأرز وحبوب إفطار. لا يوجد حساء ولا عصير. لا تشترِ الحلوى!',

      listenTitle: 'A family voice message',
      listenTitleAr: 'رسالة صوتية من العائلة',
      lines: [
        ['Mother', 'We need two cans of soup.',             'نحتاج إلى علبتين من الحساء.',
          { cue: 'we need n:2 cans soup',
            p: 'Read the first item: how many cans of soup.',
            pAr: 'قراءة البند الأول: عدد علب الحساء.' }],
        ['Rana',   'Do we need cereal?',                    'هل نحتاج إلى حبوب إفطار؟',
          { cue: 'we need cereal ask',
            p: 'Ask whether cereal is on the list.',
            pAr: 'السؤال إن كانت حبوب الإفطار على القائمة.' }],
        ['Mother', 'No, we don\'t. We have cereal.',        'لا. لدينا حبوب إفطار.',
          { cue: 'no . we have cereal',
            p: 'Answer no, then say it is already at home.',
            pAr: 'الإجابة بلا ثم قول إنها متوفرة.' }],
        ['Father', 'We need one bottle of juice.',          'نحتاج إلى زجاجة واحدة من العصير.',
          { cue: 'we need n:1 bottle juice',
            p: 'Read the next item: one bottle of juice.',
            pAr: 'قراءة البند التالي: زجاجة عصير واحدة.' }],
        ['Rana',   'Does Mom need apples?',                 'هل تحتاج أمي إلى تفاح؟',
          { cue: 'mother need apples ask',
            p: 'Ask whether Mom needs apples.',
            pAr: 'السؤال إن كانت الأم تحتاج إلى تفاح.' }],
        ['Father', 'No, she doesn\'t. We have apples.',     'لا، هي لا تحتاج. لدينا تفاح.',
          { cue: 'no . we have apples',
            p: 'Answer no about her, then say they are already at home.',
            pAr: 'النفي عنها ثم قول إن التفاح متوفر.' }],
        ['Mother', 'Don\'t buy candy, please.',             'لا تشترِ الحلوى من فضلك.',
          { cue: 'not buy candy please',
            p: 'Ask them not to buy candy.',
            pAr: 'الطلب بعدم شراء الحلوى.' }],
        ['Father', 'OK. Soup and juice. Let\'s go shopping.', 'حسنًا. حساء وعصير. لنذهب للتسوّق.',
          { cue: 'ok . soup and juice . go shopping',
            p: 'Agree, repeat the two items, then suggest going.',
            pAr: 'الموافقة وتكرار الصنفين ثم اقتراح الذهاب.' }]
      ],

      preview: [
        { q: 'Which food is already at home?',
          qAr: 'أي طعام موجود في البيت؟',
          opts: [{ t: 'Soup', icon: 'soup' }, { t: 'Juice', icon: 'juice' }, { t: 'Rice', icon: 'rice' }],
          correct: 2,
          fb: 'The pantry note lists apples, rice and cereal.',
          fbAr: 'تذكر الملاحظة: تفاح وأرز وحبوب إفطار.' },
        { q: 'What does the note say about candy?',
          qAr: 'ماذا تقول الملاحظة عن الحلوى؟',
          opts: [{ t: 'Buy two boxes.' }, { t: 'Don\'t buy candy.' }, { t: 'Candy is at home.' }],
          correct: 1,
          fb: '"Don\'t buy candy!"',
          fbAr: 'لا تشترِ الحلوى!' }
      ],
      followup: [
        { q: 'What should the family buy?',
          qAr: 'ماذا يجب أن تشتري العائلة؟',
          opts: [{ t: 'Cereal and apples' }, { t: 'Candy and rice' }, { t: '2 cans of soup and 1 bottle of juice' }],
          correct: 2,
          fb: 'They already have apples, rice and cereal.',
          fbAr: 'لديهم أصلًا تفاح وأرز وحبوب إفطار.' },
        { q: 'Does Mom need apples?',
          qAr: 'هل تحتاج الأم إلى تفاح؟',
          opts: [{ t: 'No, she doesn\'t.' }, { t: 'Yes, she does.' }, { t: 'Yes, she need.' }],
          correct: 0,
          fb: 'Father answers: "No, she doesn\'t. We have apples."',
          fbAr: 'يجيب الأب: لا، هي لا تحتاج. لدينا تفاح.' },
        { q: 'How many cans of soup do they need?',
          qAr: 'كم علبة حساء يحتاجون؟',
          opts: [{ t: 'One' }, { t: 'Two' }, { t: 'Three' }],
          correct: 1,
          fb: 'Mother says two cans of soup.',
          fbAr: 'تقول الأم: علبتان من الحساء.' }
      ],

      challenge: {
        type: 'truefalse',
        title: 'Read the shopping list',
        titleAr: 'اقرأ قائمة التسوّق',
        prompt: 'Look at the pantry note and the message. True or false?',
        promptAr: 'انظر إلى الملاحظة والرسالة. صح أم خطأ؟',
        items: [
          { t: 'They need two cans of soup.', a: true, fb: 'Mother asks for two cans.' },
          { t: 'They need cereal.', a: false, fb: 'They have cereal at home.' },
          { t: 'They need one bottle of juice.', a: true, fb: 'Father asks for one bottle.' },
          { t: 'They need apples.', a: false, fb: 'Apples are already at home.' },
          { t: 'They need candy.', a: false, fb: '"Don\'t buy candy!"' },
          { t: 'They need rice.', a: false, fb: 'Rice is already at home.' }
        ]
      },

      speaking: {
        focus: 'Reading a shopping list aloud',
        focusAr: 'قراءة قائمة التسوّق بصوت عالٍ',
        tip: 'Say the number, the container and the food: "two cans of soup".'
      }
    }
  ],

  /* ============================================================
     READING PAGES
     Four pages of their own, not extra sections on a mission.

     A mission is a conversation: a note to scan, a picture, people
     talking, and a part to take in it. These are texts: about 100
     words of general facts about food, with no conversation in them
     at all. Four of them cover the eight missions, two missions
     each, and each one carries ONE link back to the conversation it
     mainly belongs to.

     Three rules hold the level down, and verify.js fails on each:
       * every word is in `keywords` above, in the shared glue list,
         or in this passage's own `gloss`
       * no sentence is longer than 8 words, present simple only
       * the passage never says "you"
     That last one is not style. Arabic second person has to choose a
     gender, so "Do you need apples?" cannot be translated without
     guessing whether the reader is a man or a woman. "we" and "he"
     and "she" carry no such guess, and "Do we need ...?" is a Unit 7
     target anyway (Lesson 2), so nothing is lost.

     The discussion questions DO say "you" - they are addressed to the
     learner on purpose. Their Arabic is written as a topic rather
     than a question, and the model answers are first person, which
     in Arabic carries no gender either.
     ============================================================ */
  readings: [

    /* ========================= R1 ========================= */
    {
      id: 'r1-food-from-farms',
      number: 'R1',
      title: 'Food Comes from Farms',
      titleAr: 'الطعام يأتي من المزارع',
      /* Not "Reading": the page already says READING R1 beside it, and a
         tag that repeats the word next to it tells the learner nothing
         about which of the four this is. */
      tag: 'From farm to market',
      tagAr: 'من المزرعة إلى السوق',
      icon: 'farm',
      covers: ['01-market-mixup', '03-market-budget'],
      primary: '01-market-mixup',
      objective: 'Where is / Where are …? · prices',
      objectiveAr: 'السؤال عن المكان والسعر',
 bookRef: 'Goes with Lesson 1 and Lesson 4',
      intro: 'Where does food start, and how does it reach the market? Read the text, then go back to the fruit stand.',
      introAr: 'من أين يبدأ الطعام، وكيف يصل إلى السوق؟ اقرأ النص ثم عد إلى بسطة الفاكهة.',

      passage: [
        { t: 'Food comes from farms. Apples and oranges grow on trees. Rice and corn grow on farms. Milk and eggs come from farms too.',
          ar: 'يأتي الطعام من المزارع. ينمو التفاح والبرتقال على الأشجار. وينمو الأرز والذرة في المزارع. ويأتي الحليب والبيض من المزارع أيضًا.' },
        { t: 'A truck takes the food to the market. The market opens very early. Many people buy food there. They bring a bag or a box.',
          ar: 'تنقل الشاحنة الطعام إلى السوق. يفتح السوق باكرًا جدًا. ويشتري كثير من الناس الطعام هناك. ويحملون كيسًا أو علبة.' },
        { t: 'The food is in many places. Where are the apples? They are right here. Where is the bread? It is right here too. The seller knows the place.',
          ar: 'الطعام موجود في أماكن كثيرة. أين التفاح؟ إنه هنا تمامًا. وأين الخبز؟ إنه هنا تمامًا أيضًا. والبائع يعرف المكان.' },
        { t: 'Every food has a price. Apples are two dollars a pound. A pound is not very heavy. The seller says the price.',
          ar: 'لكل طعام سعر. سعر التفاح دولاران للرطل. والرطل ليس ثقيلًا جدًا. والبائع يقول السعر.' }
      ],

      gloss: [
        { w: 'a farm', ar: 'مزرعة', icon: 'farm' },
        { w: 'a tree', ar: 'شجرة', icon: 'tree' },
        { w: 'a truck', ar: 'شاحنة', icon: 'truck' },
        { w: 'a price', ar: 'سعر', icon: 'price' }
      ],

      /* ---- the film: ONE frame per sentence, in order ----
         The English is NOT repeated here. The film takes every subtitle
         straight out of `passage` above and verify.js counts the frames
         against the sentences, so a sentence added to the passage fails
         the build instead of silently playing someone else's picture.
         `move` must name a .mv- rule that exists in engine.css; a typo
         would render a still frame and look like a slow computer. */
      film: [
        /* paragraph 1 */
        { ar: 'يأتي الطعام من المزارع.', ico: ['farm'], move: 'rise' },
        { ar: 'ينمو التفاح والبرتقال على الأشجار.', ico: ['apple', 'orange', 'tree'], move: 'grow' },
        { ar: 'وينمو الأرز والذرة في المزارع.', ico: ['rice', 'corn', 'farm'], move: 'grow' },
        { ar: 'ويأتي الحليب والبيض من المزارع أيضًا.', ico: ['milk', 'eggs', 'farm'], move: 'count' },
        /* paragraph 2 */
        { ar: 'تنقل الشاحنة الطعام إلى السوق.', ico: ['truck', 'market'], move: 'cross' },
        { ar: 'يفتح السوق باكرًا جدًا.', ico: ['market'], move: 'pop' },
        { ar: 'ويشتري كثير من الناس الطعام هناك.', ico: ['shopping', 'fruit', 'bread'], move: 'count' },
        { ar: 'ويحملون كيسًا أو علبة.', ico: ['bag', 'box'], move: 'rise' },
        /* paragraph 3 - the question pops, the answer glows */
        { ar: 'الطعام موجود في أماكن كثيرة.', ico: ['apple', 'bread', 'milk'], move: 'count' },
        { ar: 'أين التفاح؟', ico: ['question', 'apple'], move: 'pop' },
        { ar: 'إنه هنا تمامًا.', ico: ['apple'], move: 'glow' },
        { ar: 'وأين الخبز؟', ico: ['question', 'bread'], move: 'pop' },
        { ar: 'إنه هنا تمامًا أيضًا.', ico: ['bread'], move: 'glow' },
        { ar: 'والبائع يعرف المكان.', ico: ['seller', 'market'], move: 'pop' },
        /* paragraph 4 */
        { ar: 'لكل طعام سعر.', ico: ['price'], move: 'pop' },
        { ar: 'سعر التفاح دولاران للرطل.', ico: ['apple', 'dollar', 'pound'], move: 'count' },
        { ar: 'والرطل ليس ثقيلًا جدًا.', ico: ['pound'], move: 'rise' },
        { ar: 'والبائع يقول السعر.', ico: ['seller', 'price'], move: 'glow' }
      ],

      preview: [
        { q: 'Where does an apple grow?',
          qAr: 'أين تنمو التفاحة؟',
          opts: [{ t: 'On a tree', icon: 'tree' }, { t: 'In a box', icon: 'box' }, { t: 'In a bottle', icon: 'bottle' }],
          correct: 0,
          fb: 'Apples grow on trees. Oranges grow on trees too.',
          fbAr: 'ينمو التفاح على الأشجار، والبرتقال كذلك.' }
      ],
      /* THREE questions, one per part of the text: the truck is in
         paragraph 2, the price in paragraph 4, the seller in paragraph 3.
         The right answer sits in slot 0, then 1, then 2, so the position
         never becomes the answer. */
      followup: [
        { q: 'What takes the food to the market?',
          qAr: 'ما الذي ينقل الطعام إلى السوق؟',
          opts: [{ t: 'A truck', icon: 'truck' }, { t: 'A tree', icon: 'tree' }, { t: 'A bag', icon: 'bag' }],
          correct: 0,
          fb: 'The text says: "A truck takes the food to the market."',
          fbAr: 'يقول النص: تنقل الشاحنة الطعام إلى السوق.' },
        { q: 'How much are the apples?',
          qAr: 'كم سعر التفاح؟',
          opts: [{ t: 'One dollar a pound', icon: 'dollar' }, { t: 'Two dollars a pound', icon: 'dollars' }, { t: 'Ten dollars a pound', icon: 'price' }],
          correct: 1,
          fb: '"Apples are two dollars a pound." A pound is not very heavy.',
          fbAr: 'سعر التفاح دولاران للرطل، والرطل ليس ثقيلًا جدًا.' },
        { q: 'Who knows where the food is?',
          qAr: 'من يعرف مكان الطعام؟',
          opts: [{ t: 'The shopper', icon: 'shopper' }, { t: 'The child', icon: 'child' }, { t: 'The seller', icon: 'seller' }],
          correct: 2,
          fb: '"The seller knows the place." Ask the seller: Where are the apples?',
          fbAr: 'البائع يعرف المكان. اسأل البائع: أين التفاح؟' }
      ],

      discuss: [
        { q: 'What fruit is in your home today?',
          qAr: 'الفاكهة الموجودة في البيت اليوم',
          model: 'We have apples and bananas at home.',
          modelAr: 'عندنا تفاح وموز في البيت.' },
        { q: 'Where do you buy food?',
          qAr: 'مكان شراء الطعام',
          model: 'I buy food at the market near my home.',
          modelAr: 'أشتري الطعام من السوق القريب من بيتي.' },
        { q: 'What food do you buy every week?',
          qAr: 'الطعام الذي يُشترى كل أسبوع',
          model: 'I buy bread, milk and eggs every week.',
          modelAr: 'أشتري خبزًا وحليبًا وبيضًا كل أسبوع.' }
      ]
    },

    /* ========================= R2 ========================= */
    {
      id: 'r2-different-tastes',
      number: 'R2',
      title: 'People Like Different Food',
      titleAr: 'الناس يحبون أطعمة مختلفة',
      tag: 'Sweet and bitter',
      tagAr: 'الحلو والمُرّ',
      icon: 'candy',
      covers: ['02-family-dinner', '07-food-diary'],
      primary: '02-family-dinner',
      objective: 'don\'t like / doesn\'t like · Does he like …?',
      objectiveAr: 'النفي والسؤال عن تفضيلات الآخرين',
 bookRef: 'Goes with Lesson 3',
      intro: 'Nobody likes everything, and that is normal. Read the text, then plan the family dinner again.',
      introAr: 'لا أحد يحب كل شيء، وهذا أمر عادي. اقرأ النص ثم خطّط لعشاء العائلة من جديد.',

      passage: [
        { t: 'People do not like the same food. One child likes rice. Another child does not like rice. Every family is different.',
          ar: 'لا يحب الناس الطعام نفسه. طفل يحب الأرز، وطفل آخر لا يحب الأرز. كل عائلة مختلفة.' },
        { t: 'Sweet food is easy to like. Many children like sweet fruit. They do not like bitter vegetables. Bitter food is harder.',
          ar: 'الطعام الحلو سهل المحبة. كثير من الأطفال يحبون الفاكهة الحلوة. وهم لا يحبون الخضروات المُرّة. الطعام المُرّ أصعب.' },
        { t: 'Food notes help a family. Does he like cheese? Maybe he does not. Does she like milk? Maybe she does not.',
          ar: 'ملاحظات الطعام تساعد العائلة. هل يحب الجبن؟ ربما لا يحب. هل تحب الحليب؟ ربما لا تحب.' },
        { t: 'A cook asks before dinner. One person does not like lamb. Another does not like cabbage. The cook makes one good dinner. Everybody eats together.',
          ar: 'يسأل الطاهي قبل العشاء. شخص لا يحب لحم الغنم، وآخر لا يحب الملفوف. يصنع الطاهي عشاءً جيدًا واحدًا. ويأكل الجميع معًا.' }
      ],

      gloss: [
        /* These three carried no icon until the film needed cards for
           them. The drawings existed all along - the gloss box simply
           was not asking for them. */
        { w: 'sweet', ar: 'حلو', icon: 'candy' },
        { w: 'bitter', ar: 'مُرّ', icon: 'broccoli' },
        { w: 'a cook', ar: 'طاهٍ', icon: 'cook' },
        { w: 'a child', ar: 'طفل', icon: 'child' }
      ],

      film: [
        /* paragraph 1. The Arabic of this paragraph joined two English
           sentences with a comma; a subtitle is one sentence, so it is
           split here. Same words, one terminator more. */
        { ar: 'لا يحب الناس الطعام نفسه.', ico: ['child', 'apple', 'broccoli'], move: 'count' },
        { ar: 'طفل يحب الأرز.', ico: ['child', 'rice'], move: 'pop' },
        { ar: 'وطفل آخر لا يحب الأرز.', ico: ['child', 'rice'], move: 'shake' },
        { ar: 'كل عائلة مختلفة.', ico: ['group'], move: 'grow' },
        /* paragraph 2 */
        { ar: 'الطعام الحلو سهل المحبة.', ico: ['candy'], move: 'pop' },
        { ar: 'كثير من الأطفال يحبون الفاكهة الحلوة.', ico: ['child', 'fruit', 'grapes'], move: 'count' },
        { ar: 'وهم لا يحبون الخضروات المُرّة.', ico: ['broccoli', 'cabbage'], move: 'shake' },
        { ar: 'الطعام المُرّ أصعب.', ico: ['broccoli'], move: 'glow' },
        /* paragraph 3 - "does not" shakes its head, every time */
        { ar: 'ملاحظات الطعام تساعد العائلة.', ico: ['list', 'group'], move: 'rise' },
        { ar: 'هل يحب الجبن؟', ico: ['question', 'cheese'], move: 'pop' },
        { ar: 'ربما لا يحب.', ico: ['cheese'], move: 'shake' },
        { ar: 'هل تحب الحليب؟', ico: ['question', 'milk'], move: 'pop' },
        { ar: 'ربما لا تحب.', ico: ['milk'], move: 'shake' },
        /* paragraph 4 - the Arabic is split here for the same reason */
        { ar: 'يسأل الطاهي قبل العشاء.', ico: ['cook', 'plate'], move: 'rise' },
        { ar: 'شخص لا يحب لحم الغنم.', ico: ['lamb'], move: 'shake' },
        { ar: 'وآخر لا يحب الملفوف.', ico: ['cabbage'], move: 'shake' },
        { ar: 'يصنع الطاهي عشاءً جيدًا واحدًا.', ico: ['cook', 'meal'], move: 'grow' },
        { ar: 'ويأكل الجميع معًا.', ico: ['group', 'plate'], move: 'count' }
      ],

      preview: [
        { q: 'Do all people like the same food?',
          qAr: 'هل يحب جميع الناس الطعام نفسه؟',
          opts: [{ t: 'Yes, all people' }, { t: 'No, people are different' }, { t: 'Only children' }],
          correct: 1,
          fb: 'The text says: "People do not like the same food."',
          fbAr: 'يقول النص: لا يحب الناس الطعام نفسه.' }
      ],
      /* The third question is the unit's own grammar as a question the
         learner answers rather than reads: "Does she like milk?" and the
         text's own reply. Paragraphs 2, 4 and 3; slots 1, 0 and 2. */
      followup: [
        { q: 'Which food is harder to like?',
          qAr: 'أي طعام يصعب حبّه أكثر؟',
          opts: [{ t: 'Sweet fruit', icon: 'fruit' }, { t: 'Bitter vegetables', icon: 'broccoli' }, { t: 'Bread', icon: 'bread' }],
          correct: 1,
          fb: '"Bitter food is harder." Sweet food is easy to like.',
          fbAr: 'الطعام المُرّ أصعب، أما الحلو فسهل المحبة.' },
        { q: 'Who asks before dinner?',
          qAr: 'من يسأل قبل العشاء؟',
          opts: [{ t: 'The cook', icon: 'cook' }, { t: 'The child', icon: 'child' }, { t: 'The shopper', icon: 'shopper' }],
          correct: 0,
          fb: '"A cook asks before dinner." Then everybody eats together.',
          fbAr: 'يسأل الطاهي قبل العشاء، ثم يأكل الجميع معًا.' },
        { q: 'Does she like milk?',
          qAr: 'هل تحب الحليب؟',
          opts: [{ t: 'Yes, she does' }, { t: 'She likes cheese', icon: 'cheese' }, { t: 'Maybe she does not' }],
          correct: 2,
          fb: 'The text says: "Does she like milk? Maybe she does not."',
          fbAr: 'يقول النص: هل تحب الحليب؟ ربما لا تحب.' }
      ],

      discuss: [
        { q: 'What food do you like?',
          qAr: 'الطعام المحبَّب',
          model: 'I like rice and chicken.',
          modelAr: 'أحبّ الأرز والدجاج.' },
        { q: 'What food do you not like?',
          qAr: 'الطعام غير المحبَّب',
          model: 'I don\'t like cabbage.',
          modelAr: 'لا أحبّ الملفوف.' },
        { q: 'Who cooks the dinner in your home?',
          qAr: 'من يطبخ العشاء في البيت',
          model: 'My mother cooks the dinner.',
          modelAr: 'أمي تطبخ العشاء.' }
      ]
    },

    /* ========================= R3 ========================= */
    {
      id: 'r3-cans-and-boxes',
      number: 'R3',
      title: 'Cans, Bottles and Boxes',
      titleAr: 'علب وزجاجات وصناديق',
      tag: 'What holds the food',
      tagAr: 'ما يحفظ الطعام',
      icon: 'can',
      covers: ['04-lunchbox-sos', '05-wrong-delivery'],
      primary: '04-lunchbox-sos',
      objective: 'Do we need …? · containers',
      objectiveAr: 'السؤال عن الحاجة وأسماء الأوعية',
 bookRef: 'Goes with Lesson 3 and Lesson 5',
      intro: 'Why does food come in a can, a bottle or a box? Read the text, then pack the lunchbox.',
      introAr: 'لماذا يأتي الطعام في علبة أو زجاجة أو صندوق؟ اقرأ النص ثم جهّز علبة الغداء.',

      passage: [
        { t: 'Food comes in many containers. Milk comes in a bottle. Soup comes in a can. Cereal comes in a box.',
          ar: 'يأتي الطعام في أوعية كثيرة. يأتي الحليب في زجاجة. ويأتي الحساء في علبة معدنية. وتأتي حبوب الإفطار في علبة.' },
        { t: 'A container keeps food clean. It also keeps food cold or dry. A box of rice stays dry. A bottle of juice stays cold.',
          ar: 'يحفظ الوعاء الطعام نظيفًا. ويحفظه أيضًا باردًا أو جافًا. علبة الأرز تبقى جافة. وزجاجة العصير تبقى باردة.' },
        { t: 'Do we need a can of soup? Yes, we do. Do we need two boxes? No, we do not. The list says how many.',
          ar: 'هل نحتاج إلى علبة حساء؟ نعم نحتاج. هل نحتاج إلى علبتين؟ لا، لا نحتاج. القائمة تقول كم العدد.' },
        { t: 'Every box has a number. The number says how much is inside. A delivery has a receipt. The receipt lists every food.',
          ar: 'لكل علبة رقم. والرقم يقول كم فيها. وللتوصيلة إيصال. والإيصال يذكر كل طعام.' }
      ],

      gloss: [
        { w: 'a container', ar: 'وعاء', icon: 'box' },
        /* no drawing: "dry" is not a thing. Its card shows the word at
           size instead of a picture that would be guessing. */
        { w: 'dry', ar: 'جاف' },
        { w: 'a delivery', ar: 'توصيلة', icon: 'truck' },
        { w: 'a receipt', ar: 'إيصال', icon: 'list' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'يأتي الطعام في أوعية كثيرة.', ico: ['container', 'bottle', 'can'], move: 'count' },
        { ar: 'يأتي الحليب في زجاجة.', ico: ['milk', 'bottle'], move: 'pop' },
        { ar: 'ويأتي الحساء في علبة معدنية.', ico: ['soup', 'can'], move: 'pop' },
        { ar: 'وتأتي حبوب الإفطار في علبة.', ico: ['cereal', 'box'], move: 'pop' },
        /* paragraph 2 */
        { ar: 'يحفظ الوعاء الطعام نظيفًا.', ico: ['container'], move: 'glow' },
        { ar: 'ويحفظه أيضًا باردًا أو جافًا.', ico: ['bottle', 'box'], move: 'count' },
        { ar: 'علبة الأرز تبقى جافة.', ico: ['box', 'rice'], move: 'pop' },
        { ar: 'وزجاجة العصير تبقى باردة.', ico: ['bottle', 'juice'], move: 'pop' },
        /* paragraph 3 - yes glows, no shakes */
        { ar: 'هل نحتاج إلى علبة حساء؟', ico: ['question', 'can', 'soup'], move: 'pop' },
        { ar: 'نعم نحتاج.', ico: ['can'], move: 'glow' },
        { ar: 'هل نحتاج إلى علبتين؟', ico: ['question', 'box'], move: 'pop' },
        { ar: 'لا، لا نحتاج.', ico: ['box'], move: 'shake' },
        { ar: 'القائمة تقول كم العدد.', ico: ['list'], move: 'rise' },
        /* paragraph 4 */
        { ar: 'لكل علبة رقم.', ico: ['box'], move: 'pop' },
        { ar: 'والرقم يقول كم فيها.', ico: ['box', 'cereal'], move: 'count' },
        { ar: 'وللتوصيلة إيصال.', ico: ['truck', 'receipt'], move: 'cross' },
        { ar: 'والإيصال يذكر كل طعام.', ico: ['receipt', 'soup', 'rice'], move: 'count' }
      ],

      preview: [
        { q: 'What comes in a bottle?',
          qAr: 'ما الذي يأتي في زجاجة؟',
          opts: [{ t: 'Milk', icon: 'milk' }, { t: 'Rice', icon: 'rice' }, { t: 'Bread', icon: 'bread' }],
          correct: 0,
          fb: '"Milk comes in a bottle." Rice comes in a box.',
          fbAr: 'يأتي الحليب في زجاجة، والأرز في علبة.' }
      ],
      /* Paragraphs 4, 1 and 2; slots 0, 1 and 2. The second question is the
         plainest one on the page on purpose - a learner who read only the
         first four sentences can answer it, and the other two then tell
         the teacher whether they read the rest. */
      followup: [
        { q: 'What does a receipt list?',
          qAr: 'ماذا يذكر الإيصال؟',
          opts: [{ t: 'Every food in the delivery', icon: 'list' }, { t: 'The name of the truck', icon: 'truck' }, { t: 'The price of the market', icon: 'price' }],
          correct: 0,
          fb: '"The receipt lists every food."',
          fbAr: 'الإيصال يذكر كل طعام.' },
        { q: 'What comes in a can?',
          qAr: 'ما الذي يأتي في علبة معدنية؟',
          opts: [{ t: 'Cereal', icon: 'cereal' }, { t: 'Soup', icon: 'soup' }, { t: 'Juice', icon: 'juice' }],
          correct: 1,
          fb: '"Soup comes in a can." Cereal comes in a box.',
          fbAr: 'يأتي الحساء في علبة معدنية، وحبوب الإفطار في علبة.' },
        { q: 'What does a container do for the food?',
          qAr: 'ماذا يفعل الوعاء للطعام؟',
          opts: [{ t: 'It makes the food sweet', icon: 'sweet' }, { t: 'It opens the box', icon: 'box' }, { t: 'It keeps it clean, cold or dry', icon: 'container' }],
          correct: 2,
          fb: '"A container keeps food clean. It also keeps food cold or dry."',
          fbAr: 'يحفظ الوعاء الطعام نظيفًا، ويحفظه أيضًا باردًا أو جافًا.' }
      ],

      discuss: [
        { q: 'What is in a can in your kitchen?',
          qAr: 'ما يوجد في علبة معدنية في المطبخ',
          model: 'I have a can of soup in my kitchen.',
          modelAr: 'عندي علبة حساء في المطبخ.' },
        { q: 'What do you need from the store today?',
          qAr: 'ما يُحتاج من المتجر اليوم',
          model: 'I need a box of rice and a bottle of water.',
          modelAr: 'أحتاج إلى علبة أرز وزجاجة ماء.' },
        { q: 'Do you carry your food in a bag or a box?',
          qAr: 'حمل الطعام في كيس أو علبة',
          model: 'I carry my food in a bag.',
          modelAr: 'أحمل طعامي في كيس.' }
      ]
    },

    /* ========================= R4 ========================= */
    {
      id: 'r4-groups-and-lists',
      number: 'R4',
      title: 'Food Groups and a Good List',
      titleAr: 'مجموعات الطعام والقائمة الجيدة',
      tag: 'Five groups, one list',
      tagAr: 'خمس مجموعات وقائمة واحدة',
      icon: 'list',
      covers: ['06-picnic-plan', '08-lost-list'],
      primary: '06-picnic-plan',
      objective: 'Food groups · Do we need …? · Does she need …?',
      objectiveAr: 'مجموعات الطعام والسؤال عن الحاجة',
 bookRef: 'Goes with Lesson 2 and Lesson 5',
      intro: 'Five groups, and one list that remembers them all. Read the text, then plan the picnic.',
      introAr: 'خمس مجموعات، وقائمة واحدة تتذكرها كلها. اقرأ النص ثم خطّط للنزهة.',

      passage: [
        { t: 'Food has five groups. Fruit and vegetables are two groups. Grains are a third group. Meat and dairy are the last two.',
          ar: 'للطعام خمس مجموعات. الفاكهة والخضروات مجموعتان. والحبوب مجموعة ثالثة. واللحم والألبان هما الأخيرتان.' },
        { t: 'Each group helps the body. A good meal has food from many groups. A picnic needs fruit, bread and cheese. It needs water too.',
          ar: 'كل مجموعة تساعد الجسم. الوجبة الجيدة فيها طعام من مجموعات كثيرة. والنزهة تحتاج إلى فاكهة وخبز وجبن. وتحتاج إلى ماء أيضًا.' },
        { t: 'Do we need bread? Yes, we do. Does she need eggs? Yes, she does. A list answers every question.',
          ar: 'هل نحتاج إلى خبز؟ نعم نحتاج. هل تحتاج هي إلى بيض؟ نعم تحتاج. القائمة تجيب عن كل سؤال.' },
        { t: 'People write a list before shopping. A list saves time and money. Most shoppers forget one or two things. A list helps.',
          ar: 'يكتب الناس قائمة قبل التسوّق. القائمة توفّر الوقت والمال. وأكثر المتسوّقين ينسون شيئًا أو شيئين. القائمة تساعد.' }
      ],

      gloss: [
        { w: 'a group', ar: 'مجموعة', icon: 'vegetables' },
        { w: 'a meal', ar: 'وجبة', icon: 'soup' },
        { w: 'the body', ar: 'الجسم' },          /* no drawing: see R3 "dry" */
        { w: 'a shopper', ar: 'متسوّق', icon: 'shopping' }
      ],

      film: [
        /* paragraph 1 - five drawings at once; the n5 class shrinks them */
        { ar: 'للطعام خمس مجموعات.', ico: ['fruit', 'vegetables', 'grains', 'meat', 'dairy'], move: 'count' },
        { ar: 'الفاكهة والخضروات مجموعتان.', ico: ['fruit', 'vegetables'], move: 'pop' },
        { ar: 'والحبوب مجموعة ثالثة.', ico: ['grains'], move: 'pop' },
        { ar: 'واللحم والألبان هما الأخيرتان.', ico: ['meat', 'dairy'], move: 'count' },
        /* paragraph 2 */
        { ar: 'كل مجموعة تساعد الجسم.', ico: ['group'], move: 'glow' },
        { ar: 'الوجبة الجيدة فيها طعام من مجموعات كثيرة.', ico: ['meal', 'fruit', 'grains', 'meat'], move: 'count' },
        { ar: 'والنزهة تحتاج إلى فاكهة وخبز وجبن.', ico: ['fruit', 'bread', 'cheese'], move: 'count' },
        { ar: 'وتحتاج إلى ماء أيضًا.', ico: ['water'], move: 'drop' },
        /* paragraph 3 */
        { ar: 'هل نحتاج إلى خبز؟', ico: ['question', 'bread'], move: 'pop' },
        { ar: 'نعم نحتاج.', ico: ['bread'], move: 'glow' },
        { ar: 'هل تحتاج هي إلى بيض؟', ico: ['question', 'eggs'], move: 'pop' },
        { ar: 'نعم تحتاج.', ico: ['eggs'], move: 'glow' },
        { ar: 'القائمة تجيب عن كل سؤال.', ico: ['list', 'question'], move: 'rise' },
        /* paragraph 4 */
        { ar: 'يكتب الناس قائمة قبل التسوّق.', ico: ['list', 'shopping'], move: 'rise' },
        { ar: 'القائمة توفّر الوقت والمال.', ico: ['list', 'dollar'], move: 'pop' },
        { ar: 'وأكثر المتسوّقين ينسون شيئًا أو شيئين.', ico: ['shopping', 'bread', 'milk'], move: 'shake' },
        { ar: 'القائمة تساعد.', ico: ['list'], move: 'glow' }
      ],

      preview: [
        { q: 'How many food groups are there?',
          qAr: 'كم مجموعة للطعام؟',
          opts: [{ t: 'Three' }, { t: 'Four' }, { t: 'Five' }],
          correct: 2,
          fb: '"Food has five groups": fruit, vegetables, grains, meat and dairy.',
          fbAr: 'خمس مجموعات: فاكهة وخضروات وحبوب ولحم وألبان.' }
      ],
      /* Paragraphs 4, 1 and 2; slots 0, 1 and 2. The first answer is keyed
         on "money", not on its first word: "It saves time and money" began
         with a pronoun, and the gate's old proxy found "it" inside "Fruit"
         in paragraph 1 and credited this question to the wrong part of the
         text. See answerKey() in verify.js. */
      followup: [
        { q: 'Why do people write a list?',
          qAr: 'لماذا يكتب الناس قائمة؟',
          opts: [{ t: 'It saves time and money', icon: 'list' }, { t: 'It keeps food cold', icon: 'milk' }, { t: 'It opens the market', icon: 'shopping' }],
          correct: 0,
          fb: '"A list saves time and money." Most shoppers forget one or two things.',
          fbAr: 'القائمة توفّر الوقت والمال، وأكثر المتسوّقين ينسون شيئًا أو شيئين.' },
        { q: 'Which two of these are food groups?',
          qAr: 'أيّ اثنتين من هذه مجموعات طعام؟',
          opts: [{ t: 'Bread and water', icon: 'bread' }, { t: 'Fruit and vegetables', icon: 'vegetables' }, { t: 'Soup and tea', icon: 'soup' }],
          correct: 1,
          fb: '"Fruit and vegetables are two groups." The other three are grains, meat and dairy.',
          fbAr: 'الفاكهة والخضروات مجموعتان، والثلاث الأخرى هي الحبوب واللحم والألبان.' },
        { q: 'What does a picnic need?',
          qAr: 'ماذا تحتاج النزهة؟',
          opts: [{ t: 'Only water', icon: 'water' }, { t: 'Only meat', icon: 'meat' }, { t: 'Fruit, bread and cheese', icon: 'cheese' }],
          correct: 2,
          fb: '"A picnic needs fruit, bread and cheese. It needs water too."',
          fbAr: 'النزهة تحتاج إلى فاكهة وخبز وجبن، وتحتاج إلى ماء أيضًا.' }
      ],

      discuss: [
        { q: 'What is on your shopping list today?',
          qAr: 'ما في قائمة التسوّق اليوم',
          model: 'Bread, milk and fruit are on my list.',
          modelAr: 'في قائمتي خبز وحليب وفاكهة.' },
        { q: 'What food do you take to a picnic?',
          qAr: 'الطعام الذي يُؤخذ إلى النزهة',
          model: 'I take bread, cheese and water to a picnic.',
          modelAr: 'آخذ خبزًا وجبنًا وماءً إلى النزهة.' },
        { q: 'Do you forget things at the market?',
          qAr: 'نسيان أشياء في السوق',
          model: 'Yes, I forget one or two things.',
          modelAr: 'نعم، أنسى شيئًا أو شيئين.' }
      ]
    }
  ]
};
