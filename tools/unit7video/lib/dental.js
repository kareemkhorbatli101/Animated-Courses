/* The dental practice: four rooms, eighteen objects and seven faces.

   This file only adds. It writes new keys into CHAR.LOOKS, SETS and PROPS,
   which characters.js, sets.js and props.js have already created, so no
   lesson that was rendering yesterday draws a single different pixel.

   Rooms are viewBox 1200x560 like the pharmacy rooms; objects are 200x150.
   Fairgate is a small practice, so the rooms are small: one chair, one desk,
   one notice board with too much on it.                                     */
(function (global) {

  /* ================================================== faces ============ */
  var L = global.CHAR.LOOKS;

  /* clinical tunics rather than jackets - the garment is the `jacket` field */
  L.nadia = {
    skin: '#c98f63', skinShade: '#ab7548', hair: '#1b1410', hairLight: '#2e241c',
    shirt: '#ffffff', jacket: '#2f8f84', jacketDark: '#1f6a61', tie: null,
    style: 'bob', beard: false, glasses: false, earring: true
  };
  L.meiling = {
    skin: '#ecc8a4', skinShade: '#d2ab86', hair: '#16131a', hairLight: '#2a2430',
    shirt: '#f4fbf9', jacket: '#3f9ec4', jacketDark: '#2c7694', tie: null,
    style: 'long', beard: false, glasses: false, earring: true
  };
  L.beatriz = {
    skin: '#dcae84', skinShade: '#bf9063', hair: '#4a2d1a', hairLight: '#653f26',
    shirt: '#ffffff', jacket: '#8c3350', jacketDark: '#67253b', tie: null,
    style: 'bob', beard: false, glasses: true, earring: true
  };
  L.hugo = {
    skin: '#e8c3a0', skinShade: '#cfa77f', hair: '#a8864f', hairLight: '#c1a068',
    shirt: '#f2f8fb', jacket: '#4e86b0', jacketDark: '#376a90', tie: null,
    style: 'short', beard: true, glasses: false
  };
  L.lena = {
    skin: '#e4bf9c', skinShade: '#c8a37e', hair: '#8e8a84', hairLight: '#a9a5a0',
    shirt: '#ffffff', jacket: '#2b4668', jacketDark: '#1d314a', tie: null,
    style: 'bob', beard: false, glasses: true, earring: true
  };
  L.pedro = {
    skin: '#b97f4f', skinShade: '#9c683c', hair: '#1d1610', hairLight: '#30251a',
    shirt: '#f4fbf9', jacket: '#3f9ec4', jacketDark: '#2c7694', tie: null,
    style: 'short', beard: true, glasses: false
  };
  L.amina = {
    skin: '#8a5a3a', skinShade: '#71482d', hair: '#120e0a', hairLight: '#221a12',
    shirt: '#f4fbf9', jacket: '#7fc4bd', jacketDark: '#5aa39b', tie: null,
    style: 'long', beard: false, glasses: false, earring: true
  };

  /* ================================================== rooms ============ */
  var SETS = global.SETS;

  /* a shelf of lever-arch files, the practice's paper memory */
  function files(x, y, n, seed) {
    var cols = ['#4e6f8c', '#7c5a7f', '#5f7f63', '#8c6a46', '#4a6b84', '#7a4f52'];
    var out = '';
    for (var i = 0; i < n; i++) {
      var fx = x + i * 26, h = 86 + ((seed + i) % 3) * 6;
      out += '<rect x="' + fx + '" y="' + (y - h) + '" width="21" height="' + h +
             '" fill="' + cols[(seed + i) % cols.length] + '"/>' +
             '<rect x="' + fx + '" y="' + (y - h + 16) + '" width="21" height="16" fill="#f3efe4"/>' +
             '<rect x="' + (fx + 4) + '" y="' + (y - h + 21) + '" width="13" height="3" fill="#8b96a2"/>' +
             '<rect x="' + fx + '" y="' + (y - h) + '" width="21" height="5" fill="#00000026"/>';
    }
    return out;
  }

  /* a row of waiting-room chairs on one frame */
  function chairRow(x, y, n) {
    var out = '<rect x="' + (x - 10) + '" y="' + (y + 4) + '" width="' + (n * 74 + 20) +
              '" height="7" rx="3" fill="#30475c"/>';
    for (var i = 0; i < n; i++) {
      var cx = x + i * 74;
      out += '<rect x="' + cx + '" y="' + (y - 34) + '" width="62" height="38" rx="7" fill="#3f7f86"/>' +
             '<rect x="' + cx + '" y="' + (y - 92) + '" width="62" height="56" rx="9" fill="#357078"/>' +
             '<rect x="' + (cx + 8) + '" y="' + (y + 11) + '" width="7" height="30" fill="#2a3e50"/>' +
             '<rect x="' + (cx + 47) + '" y="' + (y + 11) + '" width="7" height="30" fill="#2a3e50"/>';
    }
    return out;
  }

  /* one page pinned on a wall: the thing every lesson in this unit is about */
  function wallList(x, y, w, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h +
           '" rx="3" fill="#f6f2e7"/>' +
           '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + (h * 0.17) +
           '" fill="#2f8f84"/>' +
           '<g fill="#aab6c2">' +
           '<rect x="' + (x + 7) + '" y="' + (y + h * 0.3) + '" width="' + (w * 0.3) + '" height="4"/>' +
           '<rect x="' + (x + w * 0.4) + '" y="' + (y + h * 0.3) + '" width="' + (w * 0.22) + '" height="4"/>' +
           '<rect x="' + (x + w * 0.68) + '" y="' + (y + h * 0.3) + '" width="' + (w * 0.24) + '" height="4"/>' +
           '<rect x="' + (x + 7) + '" y="' + (y + h * 0.48) + '" width="' + (w * 0.3) + '" height="4"/>' +
           '<rect x="' + (x + w * 0.4) + '" y="' + (y + h * 0.48) + '" width="' + (w * 0.22) + '" height="4"/>' +
           '<rect x="' + (x + w * 0.68) + '" y="' + (y + h * 0.48) + '" width="' + (w * 0.24) + '" height="4"/>' +
           '<rect x="' + (x + 7) + '" y="' + (y + h * 0.66) + '" width="' + (w * 0.3) + '" height="4"/>' +
           '<rect x="' + (x + w * 0.4) + '" y="' + (y + h * 0.66) + '" width="' + (w * 0.22) + '" height="4"/>' +
           '<rect x="' + (x + w * 0.68) + '" y="' + (y + h * 0.66) + '" width="' + (w * 0.24) + '" height="4"/>' +
           '</g>';
  }

  function floorFade(id) {
    return '<rect x="0" y="408" width="1200" height="152" fill="url(#' + id + ')"/>' +
           '<defs><linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1">' +
           '<stop offset="0" stop-color="#000" stop-opacity="0"/>' +
           '<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>';
  }

  /* -- the treatment room: chair, light, bracket table, x-ray arm -------- */
  SETS.dental_surgery =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#16303c"/>' +
    '<rect width="1200" height="408" fill="#1f4454"/>' +
    '<ellipse cx="620" cy="150" rx="540" ry="235" fill="#2b6073" opacity=".5"/>' +
    /* window, left */
    '<rect x="42" y="56" width="196" height="210" rx="6" fill="#0f2731"/>' +
    '<rect x="54" y="68" width="172" height="186" fill="#4e8fa6" opacity=".55"/>' +
    '<rect x="136" y="68" width="6" height="186" fill="#0f2731"/>' +
    '<rect x="54" y="156" width="172" height="6" fill="#0f2731"/>' +
    /* the one page on the wall, dated */
    wallList(286, 74, 150, 112) +
    /* x-ray arm, wall mounted */
    '<rect x="470" y="96" width="18" height="78" rx="6" fill="#9fb3c2"/>' +
    '<rect x="470" y="96" width="112" height="16" rx="8" fill="#b7c8d4"/>' +
    '<rect x="566" y="104" width="16" height="64" rx="7" fill="#b7c8d4"/>' +
    '<rect x="548" y="160" width="52" height="42" rx="9" fill="#d7e3eb"/>' +
    '<circle cx="574" cy="206" r="13" fill="#9fb3c2"/>' +
    /* operating light on its arm, over the chair */
    '<rect x="812" y="54" width="14" height="86" rx="6" fill="#9fb3c2"/>' +
    '<rect x="760" y="132" width="180" height="14" rx="7" fill="#b7c8d4"/>' +
    '<path fill="#e8f3f8" d="M792 146h116l-22 42H814z"/>' +
    '<rect x="814" y="186" width="72" height="9" rx="4" fill="#fdfbe8"/>' +
    '<path fill="#fdfbe8" opacity=".22" d="M814 195h72l96 160H718z"/>' +
    /* the dental chair, reclined, facing right */
    '<rect x="700" y="372" width="300" height="16" rx="8" fill="#1a3240"/>' +
    '<rect x="828" y="318" width="34" height="58" fill="#24455a"/>' +
    '<path fill="#2d7f8c" d="M706 318h224c14 0 24 10 24 22s-10 22-24 22H706z"/>' +
    '<path fill="#36949f" d="M700 268c0-14 10-24 24-24h86c14 0 22 10 22 24v50H700z"/>' +
    '<path fill="#36949f" d="M636 282c0-16 12-28 28-28h46v64h-46c-16 0-28-12-28-20z"/>' +
    '<rect x="612" y="258" width="38" height="30" rx="13" fill="#2d7f8c"/>' +
    /* bracket table with instruments */
    '<rect x="1016" y="236" width="150" height="12" rx="5" fill="#9fb3c2"/>' +
    '<rect x="1078" y="248" width="12" height="124" fill="#7f94a4"/>' +
    '<g fill="#dfe9f0"><rect x="1028" y="226" width="42" height="8" rx="4"/>' +
    '<rect x="1078" y="224" width="36" height="10" rx="5"/>' +
    '<rect x="1122" y="228" width="30" height="6" rx="3"/></g>' +
    /* suction tubes hanging from the unit */
    '<path fill="none" stroke="#c9d8e2" stroke-width="7" stroke-linecap="round" ' +
    'd="M1052 248c-18 26-6 52 10 74"/>' +
    '<path fill="none" stroke="#9ec6d6" stroke-width="7" stroke-linecap="round" ' +
    'd="M1092 248c16 30 2 56-14 76"/>' +
    /* stool */
    '<circle cx="470" cy="330" r="38" fill="#2d7f8c"/>' +
    '<rect x="462" y="358" width="16" height="36" fill="#7f94a4"/>' +
    '<rect x="432" y="390" width="76" height="9" rx="4" fill="#7f94a4"/>' +
    /* scrub sink, far left */
    '<rect x="60" y="300" width="150" height="14" rx="5" fill="#9fb3c2"/>' +
    '<rect x="94" y="314" width="82" height="26" rx="7" fill="#c9d8e2"/>' +
    '<path fill="none" stroke="#b7c8d4" stroke-width="9" stroke-linecap="round" ' +
    'd="M136 268v22c0 8 10 10 18 10"/>' +
    floorFade('dsG') +
    '</svg>';

  /* -- the practice manager's office: desk, files, the procedure --------- */
  SETS.practice_office =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#1b2a3a"/>' +
    '<rect width="1200" height="408" fill="#26394d"/>' +
    '<ellipse cx="520" cy="140" rx="500" ry="220" fill="#345168" opacity=".5"/>' +
    /* shelving with the files */
    '<rect x="56" y="48" width="430" height="302" fill="#1d2d3d"/>' +
    '<rect x="56" y="48" width="430" height="302" fill="none" stroke="#33506a" stroke-width="4"/>' +
    files(72, 158, 15, 3) +
    '<rect x="56" y="158" width="430" height="9" fill="#c6d2dc"/>' +
    files(72, 272, 15, 8) +
    '<rect x="56" y="272" width="430" height="9" fill="#c6d2dc"/>' +
    files(72, 350, 9, 5) +
    /* wall planner */
    '<rect x="524" y="66" width="228" height="150" rx="5" fill="#f3efe4"/>' +
    '<rect x="524" y="66" width="228" height="26" fill="#8c3350"/>' +
    '<g fill="#c3ccd6">' +
    '<rect x="538" y="104" width="200" height="4"/><rect x="538" y="122" width="200" height="4"/>' +
    '<rect x="538" y="140" width="200" height="4"/><rect x="538" y="158" width="200" height="4"/>' +
    '<rect x="538" y="176" width="200" height="4"/><rect x="538" y="194" width="200" height="4"/></g>' +
    '<rect x="634" y="118" width="40" height="12" fill="#2f8f84" opacity=".8"/>' +
    '<rect x="566" y="172" width="54" height="12" fill="#d08a3a" opacity=".8"/>' +
    /* desk */
    '<rect x="470" y="340" width="640" height="22" rx="7" fill="#8a6a46"/>' +
    '<rect x="470" y="362" width="640" height="12" fill="#6b5134"/>' +
    '<rect x="506" y="374" width="22" height="86" fill="#5c452d"/>' +
    '<rect x="1052" y="374" width="22" height="86" fill="#5c452d"/>' +
    /* monitor */
    '<rect x="760" y="224" width="212" height="102" rx="8" fill="#101d28"/>' +
    '<rect x="772" y="236" width="188" height="78" fill="#2a5a72"/>' +
    '<g fill="#93cde2" opacity=".82"><rect x="786" y="250" width="110" height="8"/>' +
    '<rect x="786" y="266" width="148" height="8"/><rect x="786" y="282" width="92" height="8"/></g>' +
    '<rect x="852" y="326" width="28" height="16" fill="#101d28"/>' +
    '<rect x="820" y="334" width="92" height="8" rx="4" fill="#101d28"/>' +
    /* the written procedure, open on the desk */
    '<path fill="#f6f2e7" d="M496 340l82-20 82 20-82 14z"/>' +
    '<path fill="#e3dccc" d="M496 340l82 14v-6l-82-14z"/>' +
    '<g fill="#aab6c2"><rect x="524" y="330" width="42" height="3"/>' +
    '<rect x="592" y="330" width="42" height="3"/></g>' +
    /* desk telephone */
    '<rect x="1000" y="318" width="90" height="24" rx="5" fill="#1b2935"/>' +
    '<rect x="1012" y="306" width="66" height="14" rx="6" fill="#2f8f84"/>' +
    floorFade('poG') +
    '</svg>';

  /* -- the staff room: kettle, lockers, a board nobody reads ------------- */
  SETS.staff_room =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#2a2434"/>' +
    '<rect width="1200" height="408" fill="#3a3348"/>' +
    '<ellipse cx="560" cy="150" rx="520" ry="230" fill="#4c4463" opacity=".48"/>' +
    /* lockers */
    '<rect x="52" y="62" width="268" height="330" fill="#2f4f63"/>' +
    '<g fill="#3c6479" stroke="#25404f" stroke-width="4">' +
    '<rect x="62" y="72" width="118" height="152"/><rect x="192" y="72" width="118" height="152"/>' +
    '<rect x="62" y="232" width="118" height="152"/><rect x="192" y="232" width="118" height="152"/></g>' +
    '<g fill="#cfdbe4"><circle cx="166" cy="148" r="6"/><circle cx="296" cy="148" r="6"/>' +
    '<circle cx="166" cy="308" r="6"/><circle cx="296" cy="308" r="6"/></g>' +
    /* notice board with too much pinned on it */
    '<rect x="356" y="64" width="330" height="214" rx="5" fill="#8a6a46"/>' +
    '<rect x="366" y="74" width="310" height="194" fill="#6b5134"/>' +
    '<g>' +
    '<rect x="382" y="90" width="92" height="66" fill="#f6f2e7"/>' +
    '<rect x="488" y="96" width="78" height="54" fill="#eef4ea"/>' +
    '<rect x="580" y="88" width="80" height="72" fill="#f6f2e7"/>' +
    '<rect x="386" y="174" width="106" height="76" fill="#eaf1f6"/>' +
    '<rect x="508" y="168" width="150" height="86" fill="#f6f2e7"/>' +
    '</g>' +
    '<g fill="#b9c4ce">' +
    '<rect x="392" y="104" width="64" height="4"/><rect x="392" y="116" width="48" height="4"/>' +
    '<rect x="518" y="186" width="118" height="4"/><rect x="518" y="200" width="92" height="4"/>' +
    '<rect x="518" y="214" width="118" height="4"/></g>' +
    '<g fill="#c0392b"><circle cx="428" cy="96" r="5"/><circle cx="527" cy="102" r="5"/>' +
    '<circle cx="620" cy="94" r="5"/><circle cx="439" cy="180" r="5"/><circle cx="583" cy="174" r="5"/></g>' +
    /* counter with kettle and mugs */
    '<rect x="724" y="298" width="430" height="18" rx="6" fill="#b9a98a"/>' +
    '<rect x="724" y="316" width="430" height="76" fill="#6b5134"/>' +
    '<rect x="792" y="214" width="56" height="84" rx="9" fill="#cfdbe4"/>' +
    '<rect x="800" y="226" width="40" height="34" rx="5" fill="#8fb6cc"/>' +
    '<path fill="#9fb3c2" d="M848 236h16c7 0 7 10 0 10h-16z"/>' +
    '<g fill="#e4ece6"><rect x="884" y="268" width="34" height="30" rx="4"/>' +
    '<rect x="930" y="268" width="34" height="30" rx="4"/><rect x="976" y="268" width="34" height="30" rx="4"/></g>' +
    '<g fill="none" stroke="#e4ece6" stroke-width="5">' +
    '<path d="M918 276h9c7 0 7 12 0 12h-9"/><path d="M964 276h9c7 0 7 12 0 12h-9"/></g>' +
    /* table and two chairs */
    '<rect x="470" y="392" width="300" height="16" rx="7" fill="#8a6a46"/>' +
    '<rect x="606" y="408" width="24" height="76" fill="#5c452d"/>' +
    '<rect x="556" y="480" width="124" height="10" rx="5" fill="#5c452d"/>' +
    floorFade('srG') +
    '</svg>';

  /* -- reception: the desk, the day list, the chairs -------------------- */
  SETS.reception =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#172c3c"/>' +
    '<rect width="1200" height="408" fill="#21415a"/>' +
    '<ellipse cx="600" cy="140" rx="540" ry="225" fill="#2e5a78" opacity=".5"/>' +
    /* practice name on the back wall */
    '<rect x="432" y="58" width="336" height="64" rx="8" fill="#13283a"/>' +
    '<rect x="454" y="78" width="180" height="12" rx="6" fill="#4fbfae"/>' +
    '<rect x="454" y="98" width="118" height="8" rx="4" fill="#5e7d93"/>' +
    '<circle cx="716" cy="90" r="19" fill="#4fbfae" opacity=".85"/>' +
    '<path fill="#13283a" d="M710 80h12v8h8v12h-8v8h-12v-8h-8V88h8z"/>' +
    /* wall clock */
    '<circle cx="968" cy="112" r="40" fill="#eef4f8"/>' +
    '<circle cx="968" cy="112" r="40" fill="none" stroke="#9fb3c2" stroke-width="5"/>' +
    '<path stroke="#2c3a47" stroke-width="6" stroke-linecap="round" d="M968 112V86"/>' +
    '<path stroke="#2c3a47" stroke-width="5" stroke-linecap="round" d="M968 112l20 12"/>' +
    /* day list pinned beside the clock */
    wallList(822, 72, 112, 92) +
    /* reception desk */
    '<rect x="112" y="282" width="560" height="20" rx="7" fill="#b9a98a"/>' +
    '<rect x="112" y="302" width="560" height="106" fill="#6b5134"/>' +
    '<rect x="132" y="322" width="520" height="66" fill="#5c452d"/>' +
    /* screen on the desk, turned away */
    '<rect x="196" y="186" width="188" height="96" rx="7" fill="#101d28"/>' +
    '<rect x="206" y="196" width="168" height="72" fill="#27566d"/>' +
    '<g fill="#8fd0e4" opacity=".8"><rect x="218" y="208" width="96" height="7"/>' +
    '<rect x="218" y="222" width="130" height="7"/><rect x="218" y="236" width="80" height="7"/>' +
    '<rect x="218" y="250" width="112" height="7"/></g>' +
    /* the printed day list lying on the desk */
    '<path fill="#f6f2e7" d="M452 282l106-16 44 16-106 12z"/>' +
    '<g fill="#aab6c2"><rect x="482" y="272" width="54" height="3"/>' +
    '<rect x="486" y="279" width="54" height="3"/></g>' +
    /* waiting chairs */
    chairRow(744, 372, 5) +
    /* plant in the corner */
    '<path fill="#2f6b4f" d="M1140 300c-34 0-44-40-18-58 8 30 30 32 30 32s4-34 26-40c10 28-4 66-38 66z"/>' +
    '<path fill="#8a6a46" d="M1108 300h66l-9 62h-48z"/>' +
    floorFade('rcG') +
    '</svg>';

  /* ================================================== objects ========== */
  var P = global.PROPS;
  var PAPER = '#fbf7ec', PAPER_D = '#e6dfd0', RULE = '#9aa7b4';
  var GOOD = '#3fae8f', BAD = '#ef6e57', KEY = '#2f8f84';

  /* a radiograph: the picture that shows what is under the surface */
  P.xray_film =
    '<rect x="44" y="16" width="112" height="118" rx="5" fill="#101a22"/>' +
    '<rect x="52" y="24" width="96" height="102" fill="#1d2d39"/>' +
    '<path fill="#cfd9e0" d="M100 38c15 0 24 11 24 26 0 18-7 24-9 38-2 11-5 16-9 16s-4-13-6-13-2 13-6 13-7-5-9-16c-2-14-9-20-9-38 0-15 9-26 24-26z"/>' +
    '<path fill="#8f9fab" d="M100 46c-9 0-15 6-15 15 0 7 3 11 6 17h18c3-6 6-10 6-17 0-9-6-15-15-15z"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="4" stroke-linecap="round" d="M110 60l-14 20"/>';

  /* the wall-mounted x-ray arm */
  P.xray_arm =
    '<rect x="30" y="26" width="16" height="92" rx="7" fill="#9fb3c2"/>' +
    '<rect x="30" y="26" width="104" height="15" rx="7" fill="#c3d2dd"/>' +
    '<rect x="120" y="34" width="15" height="54" rx="7" fill="#c3d2dd"/>' +
    '<rect x="100" y="82" width="56" height="44" rx="10" fill="#dde8ef"/>' +
    '<circle cx="128" cy="130" r="13" fill="#9fb3c2"/>' +
    '<path fill="#ffe9a8" opacity=".55" d="M112 126h32l22 20h-76z"/>';

  /* the file that says what a person has been taught to do */
  P.training_record =
    '<rect x="34" y="14" width="132" height="122" rx="5" fill="' + PAPER + '"/>' +
    '<rect x="34" y="14" width="132" height="22" fill="#4e86b0"/>' +
    '<rect x="46" y="20" width="58" height="9" rx="4" fill="#dcecf6"/>' +
    '<g fill="' + RULE + '"><rect x="68" y="52" width="86" height="5"/>' +
    '<rect x="68" y="74" width="86" height="5"/><rect x="68" y="96" width="86" height="5"/></g>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="5" stroke-linecap="round" ' +
    'stroke-linejoin="round" d="M46 53l6 6 10-13"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="5" stroke-linecap="round" ' +
    'stroke-linejoin="round" d="M46 75l6 6 10-13"/>' +
    '<rect x="44" y="90" width="20" height="18" rx="4" fill="none" stroke="' + BAD +
    '" stroke-width="4" stroke-dasharray="6 5"/>' +
    '<rect x="68" y="116" width="52" height="5" fill="' + RULE + '"/>';

  /* today's list of surgeries, times and names */
  P.day_list =
    '<rect x="36" y="12" width="128" height="126" rx="5" fill="' + PAPER + '"/>' +
    '<rect x="36" y="12" width="128" height="20" fill="#2f8f84"/>' +
    '<rect x="46" y="17" width="48" height="9" rx="4" fill="#d8f5ea"/>' +
    '<g fill="#c7d0da"><rect x="46" y="44" width="30" height="7"/><rect x="46" y="64" width="30" height="7"/>' +
    '<rect x="46" y="84" width="30" height="7"/><rect x="46" y="104" width="30" height="7"/></g>' +
    '<g fill="' + RULE + '"><rect x="86" y="44" width="68" height="7"/><rect x="86" y="64" width="54" height="7"/>' +
    '<rect x="86" y="84" width="68" height="7"/><rect x="86" y="104" width="46" height="7"/></g>' +
    '<rect x="36" y="56" width="128" height="2" fill="#dfd8c8"/>' +
    '<rect x="36" y="76" width="128" height="2" fill="#dfd8c8"/>' +
    '<rect x="36" y="96" width="128" height="2" fill="#dfd8c8"/>';

  /* the same list with no evidence behind one of the names */
  P.blank_name =
    P.day_list.replace('<rect x="86" y="64" width="54" height="7"/>', '') +
    '<rect x="84" y="58" width="72" height="19" rx="4" fill="none" stroke="' + BAD +
    '" stroke-width="4" stroke-dasharray="7 6"/>';

  /* one page: task, role, name on today, who you ask */
  P.roles_list =
    '<rect x="22" y="14" width="156" height="122" rx="5" fill="' + PAPER + '"/>' +
    '<rect x="22" y="14" width="156" height="20" fill="' + KEY + '"/>' +
    '<g fill="#d8f5ea"><rect x="30" y="20" width="26" height="8"/><rect x="66" y="20" width="26" height="8"/>' +
    '<rect x="102" y="20" width="26" height="8"/><rect x="138" y="20" width="32" height="8"/></g>' +
    '<g fill="' + RULE + '">' +
    '<rect x="30" y="46" width="28" height="6"/><rect x="66" y="46" width="28" height="6"/>' +
    '<rect x="102" y="46" width="22" height="6"/><rect x="138" y="46" width="32" height="6"/>' +
    '<rect x="30" y="68" width="28" height="6"/><rect x="66" y="68" width="28" height="6"/>' +
    '<rect x="102" y="68" width="22" height="6"/><rect x="138" y="68" width="32" height="6"/>' +
    '<rect x="30" y="90" width="28" height="6"/><rect x="66" y="90" width="28" height="6"/>' +
    '<rect x="102" y="90" width="22" height="6"/><rect x="138" y="90" width="32" height="6"/>' +
    '<rect x="30" y="112" width="28" height="6"/><rect x="66" y="112" width="28" height="6"/>' +
    '<rect x="102" y="112" width="22" height="6"/><rect x="138" y="112" width="32" height="6"/></g>' +
    '<g fill="#dfd8c8"><rect x="60" y="40" width="2" height="92"/><rect x="96" y="40" width="2" height="92"/>' +
    '<rect x="132" y="40" width="2" height="92"/></g>';

  /* the written rules, with the line that was never read */
  P.procedure_doc =
    '<path fill="' + PAPER + '" d="M30 24h140v112H30z"/>' +
    '<path fill="' + PAPER_D + '" d="M30 24h140v10H30z"/>' +
    '<rect x="30" y="24" width="12" height="112" fill="#4e6f8c"/>' +
    '<g fill="' + RULE + '"><rect x="54" y="44" width="100" height="5"/>' +
    '<rect x="54" y="60" width="78" height="5"/><rect x="54" y="92" width="100" height="5"/>' +
    '<rect x="54" y="108" width="64" height="5"/></g>' +
    '<rect x="50" y="70" width="110" height="16" fill="#ffd966" opacity=".55"/>' +
    '<rect x="54" y="76" width="92" height="5" fill="#6b5f3a"/>';

  /* the requirement: two trained people in the room */
  P.second_person =
    '<rect x="22" y="104" width="156" height="12" rx="5" fill="#8fa9c4" opacity=".35"/>' +
    '<circle cx="66" cy="40" r="18" fill="#2f8f84"/>' +
    '<path fill="#2f8f84" d="M66 62c20 0 32 14 32 32v10H34V94c0-18 12-32 32-32z"/>' +
    '<circle cx="134" cy="40" r="18" fill="#4e86b0"/>' +
    '<path fill="#4e86b0" d="M134 62c20 0 32 14 32 32v10h-64V94c0-18 12-32 32-32z"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="6" stroke-linecap="round" ' +
    'stroke-linejoin="round" d="M86 128l10 10 20-24"/>';

  /* one person where two are required */
  P.working_alone =
    '<rect x="22" y="104" width="156" height="12" rx="5" fill="#8fa9c4" opacity=".35"/>' +
    '<circle cx="66" cy="40" r="18" fill="#4e86b0"/>' +
    '<path fill="#4e86b0" d="M66 62c20 0 32 14 32 32v10H34V94c0-18 12-32 32-32z"/>' +
    '<circle cx="134" cy="40" r="18" fill="none" stroke="' + BAD +
    '" stroke-width="4" stroke-dasharray="7 6"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="4" stroke-dasharray="7 6" ' +
    'd="M102 104V94c0-18 12-32 32-32s32 14 32 32v10z"/>';

  /* the official record that says a person may work */
  P.registration_card =
    '<rect x="26" y="26" width="148" height="100" rx="7" fill="' + PAPER + '"/>' +
    '<rect x="26" y="26" width="148" height="24" rx="7" fill="#4e86b0"/>' +
    '<rect x="26" y="42" width="148" height="8" fill="#4e86b0"/>' +
    '<rect x="38" y="32" width="62" height="9" rx="4" fill="#dcecf6"/>' +
    '<rect x="40" y="62" width="44" height="44" rx="5" fill="#cfdbe4"/>' +
    '<circle cx="62" cy="76" r="10" fill="#9fb3c2"/>' +
    '<path fill="#9fb3c2" d="M62 90c11 0 17 8 17 16H45c0-8 6-16 17-16z"/>' +
    '<g fill="' + RULE + '"><rect x="94" y="64" width="62" height="6"/>' +
    '<rect x="94" y="80" width="46" height="6"/></g>' +
    '<circle cx="142" cy="102" r="16" fill="' + GOOD + '" opacity=".22"/>' +
    '<circle cx="142" cy="102" r="16" fill="none" stroke="' + GOOD + '" stroke-width="4"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="4" stroke-linecap="round" ' +
    'stroke-linejoin="round" d="M135 102l5 5 10-12"/>';

  /* the letter from the agency that did not arrive */
  P.agency_letter =
    '<rect x="28" y="36" width="144" height="92" rx="5" fill="' + PAPER + '"/>' +
    '<path fill="' + PAPER_D + '" d="M28 36h144L100 92z"/>' +
    '<path fill="none" stroke="#c7cfd8" stroke-width="3" d="M28 128l54-44M172 128l-54-44"/>' +
    '<rect x="112" y="18" width="62" height="46" rx="4" fill="#f6f2e7"/>' +
    '<rect x="112" y="18" width="62" height="10" fill="#8c3350"/>' +
    '<g fill="' + RULE + '"><rect x="120" y="36" width="42" height="4"/>' +
    '<rect x="120" y="46" width="30" height="4"/></g>';

  /* the documents that were sitting in a drafts folder */
  P.drafts_folder =
    '<path fill="#d9a03a" d="M24 40h58l12 14h82v76H24z"/>' +
    '<path fill="#f6f2e7" d="M62 48h84v62H62z"/>' +
    '<g fill="' + RULE + '"><rect x="72" y="60" width="62" height="5"/>' +
    '<rect x="72" y="74" width="46" height="5"/><rect x="72" y="88" width="62" height="5"/></g>' +
    '<path fill="#e8b457" d="M24 62h152v68H24z"/>' +
    '<circle cx="150" cy="40" r="22" fill="#fdfbf4"/>' +
    '<circle cx="150" cy="40" r="22" fill="none" stroke="' + BAD + '" stroke-width="4"/>' +
    '<path stroke="' + BAD + '" stroke-width="4" stroke-linecap="round" d="M150 40V26M150 40l11 7"/>';

  /* the chair itself, with the light over it */
  P.dental_chair =
    /* light, on its arm */
    '<rect x="150" y="12" width="10" height="26" rx="4" fill="#9fb3c2"/>' +
    '<rect x="96" y="8" width="64" height="11" rx="5" fill="#c3d2dd"/>' +
    '<path fill="#eef6fa" d="M100 19h40l-7 17h-26z"/>' +
    '<rect x="104" y="36" width="28" height="7" rx="3" fill="#fdfbe8"/>' +
    '<path fill="#fff6cf" opacity=".5" d="M104 43h28l22 34H82z"/>' +
    /* base and column */
    '<rect x="84" y="122" width="68" height="11" rx="5" fill="#7f94a4"/>' +
    '<rect x="108" y="96" width="20" height="28" fill="#9fb3c2"/>' +
    /* seat, leg rest, reclined back, headrest */
    '<rect x="94" y="74" width="60" height="23" rx="7" fill="#36949f"/>' +
    '<path fill="#2d7f8c" d="M152 76h24c6 0 10 4 10 10s-4 9-10 9h-24z"/>' +
    '<path fill="#36949f" d="M30 86l66-12 6 23-66 12z"/>' +
    '<ellipse cx="26" cy="94" rx="15" ry="12" fill="#2d7f8c"/>' +
    '<path fill="#2d7f8c" d="M96 97h58v8H96z"/>';

  /* why Mei-Ling was away */
  P.arm_cast =
    /* upper arm, down from the shoulder to the elbow */
    '<path fill="none" stroke="#e8c3a0" stroke-width="24" stroke-linecap="round" ' +
    'd="M44 36L60 78"/>' +
    /* forearm, in a cast */
    '<path fill="none" stroke="#f1f4f7" stroke-width="30" stroke-linecap="round" ' +
    'd="M62 88h72"/>' +
    '<path fill="none" stroke="#dfe6ec" stroke-width="9" stroke-linecap="round" ' +
    'd="M62 99h72"/>' +
    '<g fill="none" stroke="#c7cfd8" stroke-width="3">' +
    '<path d="M80 74v28M100 74v28M120 74v28"/></g>' +
    /* the hand out of the end of it */
    '<circle cx="150" cy="88" r="14" fill="#e8c3a0"/>' +
    '<g fill="none" stroke="#d3ab86" stroke-width="3" stroke-linecap="round">' +
    '<path d="M156 80v-6M163 86h5M160 96l4 4"/></g>' +
    /* the sling */
    '<path fill="none" stroke="#4e86b0" stroke-width="9" stroke-linecap="round" ' +
    'd="M150 104c22-10 26-34 10-54"/>' +
    /* and what happened to it */
    '<path fill="none" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'stroke-linejoin="round" d="M96 66l-7 10 10 5-7 10"/>';

  /* half past five, and the last patient still in the chair */
  P.clock_530 =
    '<circle cx="100" cy="74" r="56" fill="#f3f7fa"/>' +
    '<circle cx="100" cy="74" r="56" fill="none" stroke="#9fb3c2" stroke-width="7"/>' +
    '<g fill="#c3ccd6"><rect x="97" y="26" width="6" height="12" rx="3"/>' +
    '<rect x="97" y="110" width="6" height="12" rx="3"/><rect x="52" y="71" width="12" height="6" rx="3"/>' +
    '<rect x="136" y="71" width="12" height="6" rx="3"/></g>' +
    '<path stroke="' + BAD + '" stroke-width="8" stroke-linecap="round" d="M100 74l-20 20"/>' +
    '<path stroke="#2c3a47" stroke-width="6" stroke-linecap="round" d="M100 74v38"/>' +
    '<circle cx="100" cy="74" r="7" fill="#2c3a47"/>';

  /* the tooth that brought the patient in at half past five */
  P.tooth_crack =
    '<path fill="#f6f8fa" d="M100 24c20 0 32 14 32 34 0 24-9 32-12 50-3 15-7 22-12 22s-5-18-8-18-3 18-8 18-9-7-12-22c-3-18-12-26-12-50 0-20 12-34 32-34z"/>' +
    '<path fill="#dfe6ec" d="M100 24c-20 0-32 14-32 34 0 10 2 17 5 24h54c3-7 5-14 5-24 0-20-12-34-32-34z" opacity=".55"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="6" stroke-linejoin="round" ' +
    'd="M104 36l-10 24 14 10-12 28"/>' +
    '<g fill="none" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" opacity=".8">' +
    '<path d="M46 40l-14-10M50 68H34M154 40l14-10M150 68h16"/></g>';

  /* three months into her training is not the same as trained */
  P.trainee_badge =
    '<rect x="42" y="30" width="116" height="92" rx="9" fill="' + PAPER + '"/>' +
    '<rect x="42" y="30" width="116" height="22" rx="9" fill="#7fc4bd"/>' +
    '<rect x="42" y="44" width="116" height="8" fill="#7fc4bd"/>' +
    '<rect x="56" y="35" width="44" height="9" rx="4" fill="#e6f7f4"/>' +
    '<circle cx="74" cy="78" r="16" fill="#cfdbe4"/>' +
    '<path fill="#9fb3c2" d="M74 96c12 0 18 8 18 16H56c0-8 6-16 18-16z"/>' +
    '<g fill="' + RULE + '"><rect x="100" y="70" width="44" height="6"/>' +
    '<rect x="100" y="84" width="30" height="6"/></g>' +
    '<rect x="86" y="14" width="28" height="18" rx="4" fill="#9fb3c2"/>' +
    '<g fill="#d9a03a"><circle cx="110" cy="104" r="5"/><circle cx="126" cy="104" r="5"/>' +
    '<circle cx="142" cy="104" r="5" opacity=".28"/></g>';

  /* the page on the wall, with today's date on it */
  P.wall_page =
    '<rect x="34" y="18" width="132" height="116" rx="4" fill="' + PAPER + '"/>' +
    '<rect x="34" y="18" width="132" height="20" fill="' + KEY + '"/>' +
    '<rect x="44" y="23" width="44" height="9" rx="4" fill="#d8f5ea"/>' +
    '<rect x="116" y="22" width="42" height="12" rx="4" fill="#0e4b45"/>' +
    '<g fill="' + RULE + '"><rect x="44" y="52" width="48" height="5"/><rect x="100" y="52" width="46" height="5"/>' +
    '<rect x="44" y="70" width="48" height="5"/><rect x="100" y="70" width="46" height="5"/>' +
    '<rect x="44" y="88" width="48" height="5"/><rect x="100" y="88" width="46" height="5"/>' +
    '<rect x="44" y="106" width="48" height="5"/><rect x="100" y="106" width="46" height="5"/></g>' +
    '<circle cx="100" cy="18" r="8" fill="#c0392b"/>';

  /* who you ask, when the task is not on the page */
  P.who_you_ask =
    '<circle cx="76" cy="52" r="26" fill="#8c3350"/>' +
    '<path fill="#8c3350" d="M76 84c24 0 38 16 38 36v8H38v-8c0-20 14-36 38-36z"/>' +
    '<circle cx="146" cy="44" r="28" fill="' + PAPER + '"/>' +
    '<path fill="' + PAPER + '" d="M128 64l4 20 16-12z"/>' +
    '<path fill="none" stroke="#8c3350" stroke-width="7" stroke-linecap="round" ' +
    'd="M138 36c0-6 4-10 9-10s9 4 9 10c0 7-9 7-9 14"/>' +
    '<circle cx="147" cy="60" r="4.5" fill="#8c3350"/>';

  /* a full list and no nurse for it */
  P.full_list =
    '<rect x="34" y="12" width="132" height="126" rx="5" fill="' + PAPER + '"/>' +
    '<rect x="34" y="12" width="132" height="18" fill="#4e86b0"/>' +
    '<g fill="' + RULE + '">' +
    '<rect x="62" y="40" width="92" height="5"/><rect x="62" y="56" width="78" height="5"/>' +
    '<rect x="62" y="72" width="92" height="5"/><rect x="62" y="88" width="70" height="5"/>' +
    '<rect x="62" y="104" width="92" height="5"/><rect x="62" y="120" width="60" height="5"/></g>' +
    '<g fill="#c7d0da"><circle cx="48" cy="42" r="5"/><circle cx="48" cy="58" r="5"/>' +
    '<circle cx="48" cy="74" r="5"/><circle cx="48" cy="90" r="5"/>' +
    '<circle cx="48" cy="106" r="5"/><circle cx="48" cy="122" r="5"/></g>' +
    '<rect x="58" y="66" width="104" height="16" fill="' + BAD + '" opacity=".2"/>' +
    '<rect x="58" y="82" width="104" height="16" fill="' + BAD + '" opacity=".2"/>';
  /* ============================================ Unit 2: the first two
     minutes. One more face (a patient, not staff) and eighteen more
     objects. Additive, like everything above it.                       */

  /* Thandiwe Mabaso: a patient of eleven years, not in a tunic - the
     garment colour is what tells a class at a glance who is staff.     */
  L.thandiwe = {
    skin: '#7a4f33', skinShade: '#633e26', hair: '#3b3330', hairLight: '#6d625c',
    shirt: '#fdf3e2', jacket: '#c08a2e', jacketDark: '#9a6c1f', tie: null,
    style: 'short', beard: false, glasses: false, earring: true
  };

  /* the patient says it: an open mouth speaking a name onto the card */
  P.say_own_name =
    '<rect x="96" y="30" width="92" height="66" rx="8" fill="' + PAPER + '"/>' +
    '<rect x="96" y="30" width="92" height="15" rx="8" fill="' + KEY + '"/>' +
    '<rect x="96" y="39" width="92" height="6" fill="' + KEY + '"/>' +
    '<g fill="' + RULE + '"><rect x="108" y="58" width="56" height="6"/>' +
    '<rect x="108" y="76" width="42" height="6"/></g>' +
    '<g fill="#8fa9c4"><circle cx="48" cy="48" r="19"/>' +
    '<path d="M18 112c0-17 13-30 30-30s30 13 30 30z"/></g>' +
    '<path fill="' + GOOD + '" d="M74 60l20-8v22z"/>' +
    '<path d="M120 118l10 11 22-26" stroke="' + GOOD + '" stroke-width="8" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  /* a question that hands the patient the answer: a pre-ticked yes */
  P.closed_question =
    '<path fill="' + PAPER + '" d="M20 22h160a8 8 0 018 8v62a8 8 0 01-8 8H70l-26 22v-22H20a8 8 0 01-8-8V30a8 8 0 018-8z"/>' +
    '<g fill="' + RULE + '"><rect x="30" y="40" width="98" height="6"/>' +
    '<rect x="30" y="56" width="74" height="6"/></g>' +
    '<rect x="30" y="72" width="22" height="22" rx="4" fill="' + BAD + '" opacity=".2"/>' +
    '<rect x="30" y="72" width="22" height="22" rx="4" fill="none" stroke="' + BAD + '" stroke-width="3"/>' +
    '<path d="M35 83l5 6 9-11" stroke="' + BAD + '" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<text x="62" y="90" font-family="Inter,sans-serif" font-size="18" font-weight="800" ' +
    'fill="' + BAD + '">YES</text>';

  /* a question that leaves the answer blank for the patient to fill */
  P.open_question =
    '<path fill="' + PAPER + '" d="M20 22h160a8 8 0 018 8v62a8 8 0 01-8 8H70l-26 22v-22H20a8 8 0 01-8-8V30a8 8 0 018-8z"/>' +
    '<g fill="' + RULE + '"><rect x="30" y="40" width="112" height="6"/>' +
    '<rect x="30" y="56" width="86" height="6"/></g>' +
    '<rect x="30" y="72" width="130" height="22" rx="4" fill="none" stroke="' + GOOD +
    '" stroke-width="3" stroke-dasharray="8 6"/>' +
    '<text x="168" y="52" font-family="Inter,sans-serif" font-size="34" font-weight="800" ' +
    'fill="' + GOOD + '" text-anchor="middle">?</text>';

  /* ask once more: the second bubble, smaller and behind */
  P.ask_twice =
    '<path fill="#cfd9e0" opacity=".55" d="M26 16h110a8 8 0 018 8v42a8 8 0 01-8 8H70l-20 17V74H26a8 8 0 01-8-8V24a8 8 0 018-8z"/>' +
    '<g fill="#9fb0c0" opacity=".8"><rect x="36" y="34" width="66" height="5"/>' +
    '<rect x="36" y="48" width="48" height="5"/></g>' +
    '<path fill="' + PAPER + '" d="M64 70h110a8 8 0 018 8v44a8 8 0 01-8 8h-66l-20 17v-17H64a8 8 0 01-8-8V78a8 8 0 018-8z"/>' +
    '<g fill="' + RULE + '"><rect x="74" y="90" width="74" height="6"/>' +
    '<rect x="74" y="106" width="52" height="6"/></g>' +
    '<circle cx="170" cy="78" r="16" fill="' + GOOD + '"/>' +
    '<path d="M170 70v16M162 78h16" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>';

  /* three visits on a strip, and the pain that was there before all of them */
  P.since_easter =
    '<rect x="14" y="52" width="172" height="46" rx="6" fill="' + PAPER + '"/>' +
    '<g font-family="Inter,sans-serif" font-size="13" font-weight="800" fill="' + RULE + '" ' +
    'text-anchor="middle"><text x="54" y="82">MAR</text><text x="100" y="82">JUL</text>' +
    '<text x="146" y="82">OCT</text></g>' +
    '<g fill="' + BAD + '"><circle cx="54" cy="40" r="7"/><circle cx="100" cy="40" r="7"/></g>' +
    '<circle cx="146" cy="40" r="7" fill="' + GOOD + '"/>' +
    '<path d="M14 118h156" stroke="' + BAD + '" stroke-width="7" stroke-linecap="round"/>' +
    '<path d="M22 108v20" stroke="' + BAD + '" stroke-width="7" stroke-linecap="round"/>' +
    '<text x="22" y="30" font-family="Inter,sans-serif" font-size="14" font-weight="800" ' +
    'fill="' + BAD + '">EASTER</text>';

  /* the chair still up, and the patient sitting in it */
  P.chair_up =
    '<rect x="70" y="120" width="76" height="12" rx="5" fill="#9fb3c2"/>' +
    '<rect x="100" y="86" width="14" height="36" fill="#b8c6d1"/>' +
    '<rect x="74" y="72" width="68" height="18" rx="7" fill="#4e86b0"/>' +
    '<rect x="78" y="18" width="24" height="58" rx="10" fill="#4e86b0"/>' +
    '<rect x="74" y="8" width="32" height="16" rx="7" fill="#376a90"/>' +
    '<circle cx="132" cy="62" r="13" fill="#e0ab7f"/>' +
    '<path fill="#f0f6fa" d="M112 92c0-13 9-22 20-22s20 9 20 22z"/>' +
    '<circle cx="168" cy="38" r="18" fill="' + GOOD + '"/>' +
    '<path d="M160 38l6 7 11-14" stroke="#ffffff" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  /* the chair already back, before anybody has spoken */
  P.chair_back_early =
    '<rect x="26" y="118" width="60" height="11" rx="5" fill="#9fb3c2"/>' +
    '<rect x="48" y="92" width="14" height="28" fill="#b8c6d1"/>' +
    '<rect x="26" y="78" width="140" height="18" rx="8" fill="#4e86b0"/>' +
    '<rect x="150" y="70" width="34" height="16" rx="7" fill="#376a90"/>' +
    '<circle cx="166" cy="66" r="12" fill="#e0ab7f"/>' +
    '<path fill="#f0f6fa" d="M74 78c0-10 10-16 30-16s34 6 34 16z"/>' +
    '<circle cx="64" cy="34" r="22" fill="' + BAD + '" opacity=".18"/>' +
    '<circle cx="64" cy="34" r="22" fill="none" stroke="' + BAD + '" stroke-width="4"/>' +
    '<path d="M54 24l20 20M74 24l-20 20" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round"/>';

  /* flat, and talking to the ceiling */
  P.ceiling_talk =
    '<path d="M12 20h176" stroke="#9fb3c2" stroke-width="7" stroke-linecap="round"/>' +
    '<g stroke="#9fb3c2" stroke-width="4" opacity=".5"><path d="M30 20v8M60 20v8M90 20v8M120 20v8M150 20v8M174 20v8"/></g>' +
    '<rect x="20" y="118" width="150" height="14" rx="6" fill="#4e86b0"/>' +
    '<circle cx="158" cy="106" r="13" fill="#e0ab7f"/>' +
    '<path fill="#f0f6fa" d="M56 118c0-10 12-17 42-17s44 7 44 17z"/>' +
    '<path fill="' + PAPER + '" d="M120 40h58a6 6 0 016 6v26a6 6 0 01-6 6h-30l-14 13V78h-14a6 6 0 01-6-6V46a6 6 0 016-6z"/>' +
    '<g fill="' + RULE + '"><rect x="130" y="54" width="38" height="5"/>' +
    '<rect x="130" y="65" width="26" height="5"/></g>' +
    '<path d="M160 100v-14" stroke="' + RULE + '" stroke-width="4" stroke-dasharray="5 5"/>';

  /* a coat still over the knees: nobody ever settled him */
  P.coat_knees =
    '<rect x="52" y="112" width="96" height="12" rx="5" fill="#9fb3c2"/>' +
    '<rect x="62" y="56" width="20" height="58" rx="8" fill="#4e86b0"/>' +
    '<rect x="62" y="98" width="78" height="16" rx="7" fill="#4e86b0"/>' +
    '<circle cx="104" cy="44" r="15" fill="#e0ab7f"/>' +
    '<path fill="#f0f6fa" d="M82 82c0-14 10-24 22-24s22 10 22 24z"/>' +
    '<path fill="#8c6a4a" d="M74 88h68c6 0 9 5 7 10l-5 14H72l-5-14c-2-5 1-10 7-10z"/>' +
    '<path d="M108 88v24" stroke="#6d5038" stroke-width="4"/>' +
    '<circle cx="152" cy="36" r="17" fill="' + BAD + '" opacity=".18"/>' +
    '<circle cx="152" cy="36" r="17" fill="none" stroke="' + BAD + '" stroke-width="4"/>' +
    '<path d="M152 27v12M152 44v2" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round"/>';

  /* the plan first, the permission second */
  P.plan_then_ask =
    '<rect x="10" y="40" width="74" height="60" rx="8" fill="' + PAPER + '"/>' +
    '<g fill="' + RULE + '"><rect x="22" y="58" width="50" height="6"/>' +
    '<rect x="22" y="72" width="38" height="6"/><rect x="22" y="86" width="46" height="6"/></g>' +
    '<text x="22" y="34" font-family="Inter,sans-serif" font-size="14" font-weight="800" ' +
    'fill="' + KEY + '">1</text>' +
    '<path d="M92 70h20" stroke="' + KEY + '" stroke-width="6" stroke-linecap="round"/>' +
    '<path d="M106 62l10 8-10 8" stroke="' + KEY + '" stroke-width="6" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path fill="' + PAPER + '" d="M128 40h58a6 6 0 016 6v40a6 6 0 01-6 6h-30l-14 13V92h-14a6 6 0 01-6-6V46a6 6 0 016-6z"/>' +
    '<text x="140" y="34" font-family="Inter,sans-serif" font-size="14" font-weight="800" ' +
    'fill="' + GOOD + '">2</text>' +
    '<text x="157" y="76" font-family="Inter,sans-serif" font-size="30" font-weight="800" ' +
    'fill="' + GOOD + '" text-anchor="middle">?</text>';

  /* may I: an open hand beside the chair control, asking */
  P.may_i =
    '<circle cx="100" cy="76" r="58" fill="' + GOOD + '" opacity=".14"/>' +
    '<circle cx="100" cy="76" r="58" fill="none" stroke="' + GOOD + '" stroke-width="5"/>' +
    '<path fill="#e0ab7f" d="M80 110V66c0-6 8-6 8 0V52c0-6 8-6 8 0v-4c0-6 8-6 8 0v6c0-6 8-6 8 0v12' +
    'c6-2 9 2 9 8v16c0 11-8 20-20 20h-9c-8 0-12-5-12-10z"/>' +
    '<path d="M100 32v-8M78 42l-6-6M122 42l6-6" stroke="' + GOOD + '" stroke-width="5" ' +
    'stroke-linecap="round"/>';

  /* 168 of 220: a block of appointments, most of them the wrong way round */
  P.count_220 =
    '<rect x="14" y="20" width="172" height="78" rx="7" fill="#17293a"/>' +
    '<g fill="' + BAD + '" opacity=".85">' +
    '<rect x="24" y="30" width="14" height="14" rx="3"/><rect x="44" y="30" width="14" height="14" rx="3"/>' +
    '<rect x="64" y="30" width="14" height="14" rx="3"/><rect x="84" y="30" width="14" height="14" rx="3"/>' +
    '<rect x="104" y="30" width="14" height="14" rx="3"/><rect x="124" y="30" width="14" height="14" rx="3"/>' +
    '<rect x="144" y="30" width="14" height="14" rx="3"/><rect x="164" y="30" width="14" height="14" rx="3"/>' +
    '<rect x="24" y="50" width="14" height="14" rx="3"/><rect x="44" y="50" width="14" height="14" rx="3"/>' +
    '<rect x="64" y="50" width="14" height="14" rx="3"/><rect x="84" y="50" width="14" height="14" rx="3"/>' +
    '<rect x="104" y="50" width="14" height="14" rx="3"/><rect x="124" y="50" width="14" height="14" rx="3"/>' +
    '</g><g fill="#3d5668">' +
    '<rect x="144" y="50" width="14" height="14" rx="3"/><rect x="164" y="50" width="14" height="14" rx="3"/>' +
    '<rect x="24" y="70" width="14" height="14" rx="3"/><rect x="44" y="70" width="14" height="14" rx="3"/>' +
    '<rect x="64" y="70" width="14" height="14" rx="3"/><rect x="84" y="70" width="14" height="14" rx="3"/>' +
    '<rect x="104" y="70" width="14" height="14" rx="3"/><rect x="124" y="70" width="14" height="14" rx="3"/>' +
    '<rect x="144" y="70" width="14" height="14" rx="3"/><rect x="164" y="70" width="14" height="14" rx="3"/></g>' +
    '<text x="100" y="130" text-anchor="middle" font-family="Inter,sans-serif" font-size="26" ' +
    'font-weight="800" fill="' + BAD + '">168 / 220</text>';

  /* four seconds: what putting the chair back early actually saves */
  P.four_seconds =
    '<circle cx="100" cy="82" r="52" fill="#17293a" stroke="#f5b942" stroke-width="7"/>' +
    '<path d="M100 82V48" stroke="#f5b942" stroke-width="7" stroke-linecap="round"/>' +
    '<rect x="86" y="14" width="28" height="12" rx="5" fill="#f5b942"/>' +
    '<rect x="94" y="24" width="12" height="10" fill="#f5b942"/>' +
    '<text x="100" y="108" text-anchor="middle" font-family="Inter,sans-serif" font-size="25" ' +
    'font-weight="800" fill="#f5b942">4s</text>';

  /* thirty minutes behind */
  P.thirty_late =
    '<circle cx="100" cy="74" r="56" fill="#f3f7fa"/>' +
    '<circle cx="100" cy="74" r="56" fill="none" stroke="#9fb3c2" stroke-width="7"/>' +
    '<g fill="#c3ccd6"><rect x="97" y="26" width="6" height="12" rx="3"/>' +
    '<rect x="97" y="110" width="6" height="12" rx="3"/><rect x="52" y="71" width="12" height="6" rx="3"/>' +
    '<rect x="136" y="71" width="12" height="6" rx="3"/></g>' +
    '<path stroke="' + BAD + '" stroke-width="8" stroke-linecap="round" d="M100 74V40"/>' +
    '<path stroke="' + BAD + '" stroke-width="8" stroke-linecap="round" d="M100 74h30"/>' +
    '<circle cx="100" cy="74" r="7" fill="' + BAD + '"/>' +
    '<rect x="52" y="124" width="96" height="24" rx="10" fill="' + BAD + '"/>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="17" ' +
    'font-weight="800" fill="#ffffff">-30 MIN</text>';

  /* a bus at twelve */
  P.bus_twelve =
    '<rect x="14" y="44" width="126" height="68" rx="10" fill="#4e86b0"/>' +
    '<rect x="22" y="54" width="34" height="26" rx="4" fill="#cfe7f5"/>' +
    '<rect x="64" y="54" width="34" height="26" rx="4" fill="#cfe7f5"/>' +
    '<rect x="106" y="54" width="26" height="26" rx="4" fill="#cfe7f5"/>' +
    '<rect x="14" y="92" width="126" height="10" fill="#376a90"/>' +
    '<circle cx="42" cy="116" r="12" fill="#2c3a47"/><circle cx="112" cy="116" r="12" fill="#2c3a47"/>' +
    '<circle cx="42" cy="116" r="5" fill="#9fb3c2"/><circle cx="112" cy="116" r="5" fill="#9fb3c2"/>' +
    '<circle cx="164" cy="48" r="30" fill="' + PAPER + '" stroke="' + BAD + '" stroke-width="5"/>' +
    '<path d="M164 48V30M164 48h12" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round"/>' +
    '<text x="164" y="104" text-anchor="middle" font-family="Inter,sans-serif" font-size="20" ' +
    'font-weight="800" fill="' + BAD + '">12:00</text>';

  /* the card new staff get on their first morning: six lines, one of them
     the line that cannot be obeyed */
  P.induction_card =
    '<rect x="26" y="14" width="148" height="124" rx="6" fill="' + PAPER + '"/>' +
    '<rect x="26" y="14" width="148" height="20" rx="6" fill="#4e86b0"/>' +
    '<rect x="26" y="26" width="148" height="8" fill="#4e86b0"/>' +
    '<g fill="' + RULE + '"><rect x="38" y="46" width="112" height="6"/>' +
    '<rect x="38" y="90" width="104" height="6"/><rect x="38" y="104" width="86" height="6"/>' +
    '<rect x="38" y="118" width="110" height="6"/></g>' +
    '<rect x="32" y="60" width="136" height="22" rx="4" fill="' + BAD + '" opacity=".2"/>' +
    '<g fill="' + BAD + '"><rect x="38" y="64" width="118" height="6"/>' +
    '<rect x="38" y="74" width="72" height="6"/></g>' +
    '<text x="46" y="30" font-family="Inter,sans-serif" font-size="13" font-weight="800" ' +
    'fill="#d8e9f5">FIRST MORNING</text>';

  /* "in the usual way" - a phrase with nothing inside it */
  P.usual_way =
    '<rect x="12" y="44" width="176" height="62" rx="8" fill="' + PAPER + '"/>' +
    '<text x="100" y="82" text-anchor="middle" font-family="Inter,sans-serif" font-size="21" ' +
    'font-weight="800" fill="#2c3a47">the usual way</text>' +
    '<path d="M38 94h124" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'stroke-dasharray="9 7"/>' +
    '<circle cx="168" cy="34" r="22" fill="' + BAD + '"/>' +
    '<text x="168" y="44" text-anchor="middle" font-family="Inter,sans-serif" font-size="27" ' +
    'font-weight="800" fill="#ffffff">?</text>';

  /* the replacement: one line somebody can actually obey */
  P.one_line_rule =
    '<rect x="14" y="40" width="172" height="70" rx="8" fill="' + PAPER + '"/>' +
    '<rect x="14" y="40" width="9" height="70" rx="4" fill="' + GOOD + '"/>' +
    '<g fill="#2c3a47"><rect x="36" y="58" width="132" height="7" rx="3"/>' +
    '<rect x="36" y="74" width="106" height="7" rx="3"/></g>' +
    '<rect x="36" y="90" width="84" height="7" rx="3" fill="' + GOOD + '"/>' +
    '<path d="M146 92l8 9 16-19" stroke="' + GOOD + '" stroke-width="7" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  /* a complaint, three weeks later */
  P.complaint =
    '<rect x="22" y="38" width="156" height="98" rx="7" fill="' + PAPER + '"/>' +
    '<path fill="' + PAPER_D + '" d="M22 45l78 50 78-50v-7H22z"/>' +
    '<path fill="none" stroke="' + RULE + '" stroke-width="4" d="M22 45l78 50 78-50"/>' +
    '<circle cx="158" cy="34" r="24" fill="' + BAD + '"/>' +
    '<path d="M158 22v16M158 44v3" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>' +
    '<text x="86" y="126" text-anchor="middle" font-family="Inter,sans-serif" font-size="15" ' +
    'font-weight="800" fill="' + RULE + '">3 WEEKS LATER</text>';

  /* a nurse with a name, said out loud - the answer to blank_name */
  P.nurse_named =
    '<g fill="#3f9ec4"><circle cx="66" cy="50" r="21"/>' +
    '<path d="M32 118c0-19 15-34 34-34s34 15 34 34z"/></g>' +
    '<path fill="' + PAPER + '" d="M112 40h66a7 7 0 017 7v32a7 7 0 01-7 7h-32l-16 15V86h-2a7 7 0 01-7-7V47a7 7 0 017-7z"/>' +
    '<g fill="' + RULE + '"><rect x="124" y="56" width="44" height="6"/>' +
    '<rect x="124" y="68" width="30" height="6"/></g>' +
    '<rect x="44" y="96" width="44" height="15" rx="4" fill="' + PAPER + '"/>' +
    '<rect x="50" y="101" width="32" height="5" fill="' + KEY + '"/>' +
    '<path d="M112 112l8 9 16-19" stroke="' + GOOD + '" stroke-width="7" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';
  /* ============================================ Unit 3: the four minutes
     before the mirror. One more patient and twelve more objects.      */

  /* Teodor Varga: a new patient. Not a tunic, so the class can see at a
     glance that he is not staff.                                      */
  L.teodor = {
    skin: '#e3bb93', skinShade: '#c79c74', hair: '#6b5747', hairLight: '#8a7260',
    shirt: '#eef2f6', jacket: '#7b5e46', jacketDark: '#5c4532', tie: null,
    style: 'short', beard: true, glasses: false
  };

  /* the form the patient filled in at the desk: useful, and not a history */
  P.tick_form =
    '<rect x="34" y="10" width="132" height="130" rx="6" fill="' + PAPER + '"/>' +
    '<rect x="34" y="10" width="132" height="18" rx="6" fill="#4e86b0"/>' +
    '<rect x="34" y="22" width="132" height="6" fill="#4e86b0"/>' +
    '<g fill="' + GOOD + '">' +
    '<path d="M48 44l6 7 11-13" stroke="' + GOOD + '" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M48 70l6 7 11-13" stroke="' + GOOD + '" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M48 96l6 7 11-13" stroke="' + GOOD + '" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path d="M48 122l6 7 11-13" stroke="' + GOOD + '" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/></g>' +
    '<g fill="' + RULE + '"><rect x="76" y="42" width="76" height="6"/>' +
    '<rect x="76" y="68" width="60" height="6"/><rect x="76" y="94" width="76" height="6"/>' +
    '<rect x="76" y="120" width="52" height="6"/></g>';

  /* once the mirror is in, the patient cannot answer */
  P.mirror_too_late =
    /* the silenced question, first, because it is the point */
    '<path fill="' + PAPER + '" d="M96 26h84a8 8 0 018 8v50a8 8 0 01-8 8h-52l-20 18V92h-12a8 8 0 01-8-8V34a8 8 0 018-8z"/>' +
    '<g fill="' + RULE + '"><rect x="110" y="46" width="56" height="6"/>' +
    '<rect x="110" y="62" width="40" height="6"/></g>' +
    '<path d="M104 34l72 54M176 34l-72 54" stroke="' + BAD + '" stroke-width="7" ' +
    'stroke-linecap="round"/>' +
    /* a dental mirror: a long slim handle and a small round head */
    '<rect x="26" y="78" width="11" height="62" rx="5" fill="#b8c6d1" ' +
    'transform="rotate(-22 31 109)"/>' +
    '<rect x="33" y="60" width="9" height="30" rx="4" fill="#8fa3b2" ' +
    'transform="rotate(-22 37 75)"/>' +
    '<circle cx="48" cy="48" r="20" fill="#9fb3c2"/>' +
    '<circle cx="48" cy="48" r="15" fill="#dfeaf2"/>' +
    '<path fill="#ffffff" opacity=".75" d="M38 42a15 15 0 0115-7 15 15 0 00-8 19z"/>';

  /* "a while" - a date that is a feeling */
  P.a_while =
    '<rect x="12" y="46" width="176" height="58" rx="8" fill="' + PAPER + '"/>' +
    '<text x="94" y="84" text-anchor="middle" font-family="Inter,sans-serif" font-size="23" ' +
    'font-weight="800" fill="#2c3a47">a while now</text>' +
    '<path d="M30 112h128" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'stroke-dasharray="9 7"/>' +
    '<rect x="150" y="18" width="42" height="34" rx="6" fill="' + BAD + '"/>' +
    '<path d="M158 26v8M158 40v2" stroke="#ffffff" stroke-width="5" stroke-linecap="round" ' +
    'transform="translate(13 0)"/>';

  /* give me a month: a year strip with one month circled */
  P.give_me_a_month =
    '<rect x="10" y="54" width="180" height="44" rx="6" fill="' + PAPER + '"/>' +
    '<g font-family="Inter,sans-serif" font-size="12" font-weight="800" fill="' + RULE + '" ' +
    'text-anchor="middle"><text x="28" y="82">J</text><text x="52" y="82">F</text>' +
    '<text x="76" y="82">M</text><text x="100" y="82">A</text><text x="124" y="82">M</text>' +
    '<text x="148" y="82">J</text><text x="172" y="82">J</text></g>' +
    '<circle cx="100" cy="76" r="19" fill="none" stroke="' + GOOD + '" stroke-width="5"/>' +
    '<text x="100" y="36" text-anchor="middle" font-family="Inter,sans-serif" font-size="17" ' +
    'font-weight="800" fill="' + GOOD + '">EASTER</text>' +
    '<path d="M100 42v12" stroke="' + GOOD + '" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M74 120l10 11 24-28" stroke="' + GOOD + '" stroke-width="7" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  /* their word, and yours: one kept, one struck out */
  P.their_word =
    '<rect x="8" y="22" width="184" height="46" rx="8" fill="' + PAPER + '"/>' +
    '<rect x="8" y="22" width="9" height="46" rx="4" fill="' + GOOD + '"/>' +
    '<text x="108" y="54" text-anchor="middle" font-family="Inter,sans-serif" font-size="22" ' +
    'font-weight="800" fill="#2c3a47">“grumbles”</text>' +
    '<rect x="8" y="84" width="184" height="46" rx="8" fill="#ddd6c6"/>' +
    '<rect x="8" y="84" width="9" height="46" rx="4" fill="' + BAD + '"/>' +
    '<text x="108" y="116" text-anchor="middle" font-family="Inter,sans-serif" font-size="22" ' +
    'font-weight="800" fill="#5c6670">aching</text>' +
    '<path d="M36 107h136" stroke="' + BAD + '" stroke-width="6" stroke-linecap="round"/>';

  /* what they have stopped doing */
  P.stopped_apples =
    '<path fill="#d4584d" d="M100 44c16 0 30 14 30 36 0 24-14 42-30 42s-30-18-30-42c0-22 14-36 30-36z"/>' +
    '<path fill="#e8766a" d="M100 44c-9 0-17 5-22 14 7 4 14 6 22 6s15-2 22-6c-5-9-13-14-22-14z"/>' +
    '<path d="M100 44V26" stroke="#6d5038" stroke-width="6" stroke-linecap="round"/>' +
    '<path fill="#4f9d6b" d="M100 32c8-12 22-12 26-8-3 10-16 14-26 8z"/>' +
    '<circle cx="100" cy="80" r="62" fill="none" stroke="' + BAD + '" stroke-width="8" ' +
    'opacity=".9"/>' +
    '<path d="M58 40l84 80" stroke="' + BAD + '" stroke-width="8" stroke-linecap="round"/>';

  /* "fine" - a polite word, not an answer */
  P.fine_word =
    '<path fill="' + PAPER + '" d="M20 24h130a8 8 0 018 8v54a8 8 0 01-8 8H76l-24 20V94H20a8 8 0 01-8-8V32a8 8 0 018-8z"/>' +
    '<text x="85" y="72" text-anchor="middle" font-family="Inter,sans-serif" font-size="32" ' +
    'font-weight="800" fill="#2c3a47">“fine”</text>' +
    '<circle cx="168" cy="34" r="24" fill="' + BAD + '"/>' +
    '<text x="168" y="44" text-anchor="middle" font-family="Inter,sans-serif" font-size="29" ' +
    'font-weight="800" fill="#ffffff">?</text>';

  /* eleven weeks between what was ticked and what was said */
  P.eleven_weeks =
    '<text x="12" y="36" font-family="Inter,sans-serif" font-size="13" font-weight="800" ' +
    'fill="' + RULE + '">FORM</text>' +
    '<rect x="12" y="44" width="40" height="18" rx="8" fill="#6f8ba4"/>' +
    '<text x="12" y="86" font-family="Inter,sans-serif" font-size="13" font-weight="800" ' +
    'fill="' + RULE + '">SAID</text>' +
    '<rect x="12" y="94" width="168" height="18" rx="8" fill="' + KEY + '"/>' +
    '<path d="M56 53h124" stroke="' + BAD + '" stroke-width="4" stroke-dasharray="6 5"/>' +
    '<path d="M56 68v38M180 60v38" stroke="' + BAD + '" stroke-width="3" stroke-dasharray="5 5"/>' +
    '<text x="118" y="140" text-anchor="middle" font-family="Inter,sans-serif" font-size="20" ' +
    'font-weight="800" fill="' + BAD + '">11 WEEKS</text>';

  /* a history that added nothing the form did not already say */
  P.empty_history =
    '<rect x="16" y="14" width="78" height="122" rx="5" fill="' + PAPER + '"/>' +
    '<rect x="16" y="14" width="78" height="14" fill="#4e86b0"/>' +
    '<g fill="' + RULE + '"><rect x="26" y="42" width="56" height="5"/>' +
    '<rect x="26" y="58" width="44" height="5"/><rect x="26" y="74" width="56" height="5"/>' +
    '<rect x="26" y="90" width="38" height="5"/></g>' +
    '<rect x="106" y="14" width="78" height="122" rx="5" fill="' + PAPER + '"/>' +
    '<rect x="106" y="14" width="78" height="14" fill="#2f8f84"/>' +
    '<g fill="' + RULE + '"><rect x="116" y="42" width="56" height="5"/>' +
    '<rect x="116" y="58" width="44" height="5"/><rect x="116" y="74" width="56" height="5"/>' +
    '<rect x="116" y="90" width="38" height="5"/></g>' +
    '<rect x="106" y="100" width="78" height="36" rx="5" fill="' + BAD + '" opacity=".16"/>' +
    '<text x="145" y="126" text-anchor="middle" font-family="Inter,sans-serif" font-size="22" ' +
    'font-weight="800" fill="' + BAD + '">61/90</text>';

  /* four minutes before the mirror */
  P.four_minutes =
    '<circle cx="100" cy="74" r="56" fill="#f3f7fa"/>' +
    '<circle cx="100" cy="74" r="56" fill="none" stroke="#9fb3c2" stroke-width="7"/>' +
    '<g fill="#c3ccd6"><rect x="97" y="26" width="6" height="12" rx="3"/>' +
    '<rect x="97" y="110" width="6" height="12" rx="3"/><rect x="52" y="71" width="12" height="6" rx="3"/>' +
    '<rect x="136" y="71" width="12" height="6" rx="3"/></g>' +
    '<path fill="' + KEY + '" opacity=".25" d="M100 74V26a48 48 0 0133 13z"/>' +
    '<path stroke="' + KEY + '" stroke-width="8" stroke-linecap="round" d="M100 74V34"/>' +
    '<path stroke="' + KEY + '" stroke-width="8" stroke-linecap="round" d="M100 74l24 14"/>' +
    '<circle cx="100" cy="74" r="7" fill="' + KEY + '"/>' +
    '<rect x="56" y="124" width="88" height="24" rx="10" fill="' + KEY + '"/>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="17" ' +
    'font-weight="800" fill="#ffffff">4 MIN</text>';

  /* the questions with no answer against them */
  P.gap_list =
    '<rect x="26" y="12" width="148" height="126" rx="6" fill="' + PAPER + '"/>' +
    '<rect x="26" y="12" width="148" height="18" rx="6" fill="#2f8f84"/>' +
    '<rect x="26" y="24" width="148" height="6" fill="#2f8f84"/>' +
    '<g fill="' + RULE + '"><rect x="38" y="44" width="78" height="6"/>' +
    '<rect x="38" y="74" width="78" height="6"/><rect x="38" y="118" width="64" height="6"/></g>' +
    '<g stroke="' + GOOD + '" stroke-width="5" fill="none" stroke-linecap="round" ' +
    'stroke-linejoin="round"><path d="M128 44l6 7 12-14"/><path d="M128 74l6 7 12-14"/>' +
    '<path d="M128 118l6 7 12-14"/></g>' +
    '<rect x="32" y="88" width="136" height="22" rx="4" fill="' + BAD + '" opacity=".2"/>' +
    '<rect x="38" y="96" width="78" height="6" fill="' + BAD + '"/>' +
    '<rect x="126" y="92" width="22" height="16" rx="4" fill="none" stroke="' + BAD +
    '" stroke-width="3" stroke-dasharray="5 4"/>';

  /* six lines, and what is wrong with each of them */
  P.six_line_brief =
    '<rect x="20" y="12" width="160" height="126" rx="6" fill="' + PAPER + '"/>' +
    '<g fill="' + RULE + '"><rect x="34" y="28" width="118" height="6"/>' +
    '<rect x="34" y="68" width="112" height="6"/><rect x="34" y="108" width="98" height="6"/></g>' +
    '<g fill="' + BAD + '" opacity=".2"><rect x="30" y="42" width="140" height="16" rx="3"/>' +
    '<rect x="30" y="82" width="140" height="16" rx="3"/>' +
    '<rect x="30" y="122" width="140" height="12" rx="3"/></g>' +
    '<g fill="' + BAD + '"><rect x="34" y="47" width="86" height="6"/>' +
    '<rect x="34" y="87" width="64" height="6"/><rect x="34" y="125" width="74" height="6"/></g>' +
    '<text x="166" y="54" font-family="Inter,sans-serif" font-size="15" font-weight="800" ' +
    'fill="' + BAD + '" text-anchor="middle">?</text>' +
    '<text x="166" y="94" font-family="Inter,sans-serif" font-size="15" font-weight="800" ' +
    'fill="' + BAD + '" text-anchor="middle">?</text>';

  /* read a year later, by somebody who was not there */
  P.year_later =
    '<rect x="14" y="26" width="118" height="110" rx="6" fill="' + PAPER + '"/>' +
    '<g fill="' + RULE + '"><rect x="28" y="48" width="86" height="6"/>' +
    '<rect x="28" y="66" width="68" height="6"/><rect x="28" y="84" width="86" height="6"/>' +
    '<rect x="28" y="102" width="52" height="6"/></g>' +
    '<g fill="#8fa9c4"><circle cx="156" cy="50" r="18"/>' +
    '<path d="M128 112c0-16 13-28 28-28s28 12 28 28z"/></g>' +
    '<circle cx="156" cy="128" r="17" fill="' + BAD + '"/>' +
    '<text x="156" y="137" text-anchor="middle" font-family="Inter,sans-serif" font-size="21" ' +
    'font-weight="800" fill="#ffffff">?</text>' +
    '<text x="24" y="20" font-family="Inter,sans-serif" font-size="14" font-weight="800" ' +
    'fill="' + RULE + '">A YEAR LATER</text>';


  // ---- Units 4 & 5 ------------------------------------------------------
  L.colm = {
    skin: '#eccaa8', skinShade: '#d0a983', hair: '#8e8178', hairLight: '#a99c92',
    shirt: '#dfe6ec', jacket: '#4f6472', jacketDark: '#3a4b57', tie: null,
    style: 'short', beard: false, glasses: false
  };
  L.priya = {
    skin: '#c89468', skinShade: '#a9784f', hair: '#2b2220', hairLight: '#453733',
    shirt: '#f3e7ef', jacket: '#8c4f6d', jacketDark: '#6b3a53', tie: null,
    style: 'bob', beard: false, glasses: true
  };

  // --- a raised hand, as the patient's one instrument ---
  function handShape(cx, cy, fill, shade) {
    return '<g>' +
      '<path fill="' + fill + '" d="M' + (cx - 26) + ' ' + (cy + 44) +
        'c-4-18 0-32 8-40l0-30a7 7 0 0114 0l0 22 0-30a7 7 0 0114 0l0 30 0-26' +
        'a7 7 0 0114 0l0 26 0-18a7 7 0 0113 0l0 46c0 16-8 28-20 34z"/>' +
      '<rect x="' + (cx - 24) + '" y="' + (cy + 40) + '" width="48" height="12" rx="5" fill="' + shade + '"/>' +
      '</g>';
  }

  P.raised_hand =
    handShape(92, 44, '#f0c89b', '#d3a87b') +
    '<circle cx="158" cy="42" r="19" fill="' + GOOD + '"/>' +
    '<path d="M149 42l6 7 12-14" stroke="#ffffff" stroke-width="4.5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<text x="20" y="142" font-family="Inter,sans-serif" font-size="14" font-weight="800" ' +
    'fill="' + RULE + '">A HAND GOES UP</text>';

  P.stop_hand =
    '<circle cx="78" cy="72" r="54" fill="' + BAD + '" opacity=".16"/>' +
    handShape(78, 34, '#f0c89b', '#d3a87b') +
    '<text x="144" y="66" text-anchor="middle" font-family="Inter,sans-serif" font-size="22" ' +
    'font-weight="800" fill="' + BAD + '">STOP</text>' +
    '<text x="144" y="90" text-anchor="middle" font-family="Inter,sans-serif" font-size="15" ' +
    'font-weight="700" fill="' + RULE + '">at once</text>';

  P.left_hand_signal =
    '<rect x="8" y="100" width="184" height="42" rx="8" fill="' + PAPER + '"/>' +
    '<g transform="translate(50 36) scale(.78)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<path d="M98 54h34" stroke="' + KEY + '" stroke-width="5" stroke-linecap="round"/>' +
    '<path d="M124 46l10 8-10 8" stroke="' + KEY + '" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<text x="164" y="46" text-anchor="middle" font-family="Inter,sans-serif" font-size="30" ' +
    'font-weight="800" fill="' + KEY + '">11</text>' +
    '<text x="164" y="68" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="700" fill="' + RULE + '">words</text>' +
    '<text x="100" y="127" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" ' +
    'font-weight="800" fill="' + KEY + '">left hand = I will stop</text>';

  // --- the patient who tried to speak ---
  P.tried_to_speak =
    '<path fill="' + PAPER + '" d="M18 20h120a8 8 0 018 8v50a8 8 0 01-8 8H66l-24 20v-20H18a8 8 0 01-8-8V28a8 8 0 018-8z"/>' +
    '<g fill="' + RULE + '" opacity=".5"><rect x="30" y="40" width="80" height="7" rx="3"/>' +
    '<rect x="30" y="58" width="58" height="7" rx="3"/></g>' +
    '<path d="M24 26l110 62" stroke="' + BAD + '" stroke-width="7" stroke-linecap="round"/>' +
    '<g transform="translate(150 86)">' +
    '<ellipse cx="0" cy="0" rx="26" ry="18" fill="#c9566a"/>' +
    '<ellipse cx="0" cy="2" rx="17" ry="11" fill="#5d2630"/>' +
    '<rect x="-4" y="-34" width="8" height="34" rx="4" fill="#9fb0c0"/>' +
    '<circle cx="0" cy="-40" r="10" fill="#dfe8f0" stroke="#9fb0c0" stroke-width="3"/>' +
    '</g>' +
    '<text x="100" y="140" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" ' +
    'font-weight="800" fill="' + BAD + '">a sound, not a sentence</text>';

  // --- nobody told them they could ---
  P.no_signal =
    '<path fill="none" stroke="' + RULE + '" stroke-width="5" stroke-dasharray="9 8" ' +
    'd="M48 118c-4-18 0-32 8-40l0-30a7 7 0 0114 0l0 22 0-30a7 7 0 0114 0l0 30 0-26' +
    'a7 7 0 0114 0l0 26 0-18a7 7 0 0113 0l0 46c0 16-8 28-20 34z"/>' +
    '<circle cx="152" cy="62" r="27" fill="' + BAD + '"/>' +
    '<text x="152" y="76" text-anchor="middle" font-family="Inter,sans-serif" font-size="36" ' +
    'font-weight="800" fill="#ffffff">?</text>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" ' +
    'font-weight="800" fill="' + RULE + '">nobody said it was allowed</text>';

  // --- four seconds between the hand and the stop ---
  P.four_sec_wait =
    '<circle cx="62" cy="70" r="42" fill="' + PAPER + '" stroke="' + RULE + '" stroke-width="5"/>' +
    '<rect x="54" y="16" width="16" height="12" rx="3" fill="' + RULE + '"/>' +
    '<path d="M62 70V40" stroke="#44515e" stroke-width="6" stroke-linecap="round"/>' +
    '<path d="M62 70l25 15" stroke="' + BAD + '" stroke-width="6" stroke-linecap="round"/>' +
    '<text x="62" y="104" text-anchor="middle" font-family="Inter,sans-serif" font-size="19" ' +
    'font-weight="800" fill="' + BAD + '">4 s</text>' +
    '<g transform="translate(150 34) scale(.72)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<text x="100" y="140" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + RULE + '">hand up, still waiting</text>';

  // --- the hand that will never go up again ---
  P.wont_again =
    '<g opacity=".4">' + handShape(62, 30, '#d8c3ad', '#bda98f') + '</g>' +
    '<path d="M24 30l84 84" stroke="' + BAD + '" stroke-width="9" stroke-linecap="round"/>' +
    '<text x="156" y="62" text-anchor="middle" font-family="Inter,sans-serif" font-size="34" ' +
    'font-weight="800" fill="' + BAD + '">9</text>' +
    '<rect x="132" y="70" width="48" height="4" rx="2" fill="' + RULE + '"/>' +
    '<text x="156" y="96" text-anchor="middle" font-family="Inter,sans-serif" font-size="24" ' +
    'font-weight="800" fill="' + RULE + '">14</text>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + BAD + '">would not raise it again</text>';

  // --- everything out of the mouth before the question ---
  P.out_first =
    // the patient, mouth open
    '<g fill="#8fa9c4"><circle cx="52" cy="54" r="30"/>' +
    '<path d="M10 124c0-23 19-42 42-42s42 19 42 42z"/></g>' +
    '<ellipse cx="52" cy="66" rx="14" ry="9" fill="#5d2630"/>' +
    '<rect x="41" y="58" width="22" height="6" rx="2" fill="#f4f7fa"/>' +
    // the instruments on their way out, with an arrow away from the mouth
    '<g stroke="#9fb0c0" stroke-width="7" stroke-linecap="round">' +
    '<path d="M74 52l26-20"/><path d="M78 80l26 20"/></g>' +
    '<circle cx="104" cy="28" r="9" fill="#dfe8f0" stroke="#9fb0c0" stroke-width="3"/>' +
    '<circle cx="108" cy="104" r="8" fill="#dfe8f0" stroke="#9fb0c0" stroke-width="3"/>' +
    '<g stroke="' + KEY + '" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round">' +
    '<path d="M118 22h20"/><path d="M131 15l8 7-8 7"/></g>' +
    '<circle cx="24" cy="24" r="14" fill="' + KEY + '"/>' +
    '<text x="24" y="30" text-anchor="middle" font-family="Inter,sans-serif" font-size="16" ' +
    'font-weight="800" fill="#ffffff">1</text>' +
    // then, and only then, the question
    '<path fill="' + GOOD + '" d="M124 56h62a7 7 0 017 7v32a7 7 0 01-7 7h-30l-16 14V102h-16a7 7 0 01-7-7V63a7 7 0 017-7z"/>' +
    '<text x="155" y="89" text-anchor="middle" font-family="Inter,sans-serif" font-size="30" ' +
    'font-weight="800" fill="#ffffff">?</text>' +
    '<circle cx="128" cy="52" r="12" fill="' + KEY + '"/>' +
    '<text x="128" y="57" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" ' +
    'font-weight="800" fill="#ffffff">2</text>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" ' +
    'font-weight="800" fill="' + KEY + '">out first, then the question</text>';

  // --- the line in the notes ---
  P.notes_line =
    '<rect x="10" y="14" width="180" height="122" rx="6" fill="' + PAPER + '"/>' +
    '<rect x="10" y="14" width="180" height="16" rx="6" fill="' + PAPER_D + '"/>' +
    '<g fill="' + RULE + '" opacity=".55"><rect x="24" y="42" width="104" height="6" rx="3"/>' +
    '<rect x="24" y="56" width="78" height="6" rx="3"/>' +
    '<rect x="24" y="118" width="96" height="6" rx="3"/></g>' +
    '<rect x="18" y="70" width="164" height="38" rx="5" fill="' + GOOD + '" opacity=".22"/>' +
    '<rect x="18" y="70" width="5" height="38" fill="' + GOOD + '"/>' +
    '<text x="32" y="88" font-family="Inter,sans-serif" font-size="14" font-weight="800" ' +
    'fill="#2c6b57">Stop signal agreed:</text>' +
    '<text x="32" y="103" font-family="Inter,sans-serif" font-size="14" font-weight="800" ' +
    'fill="#2c6b57">left hand</text>';

  // --- the fallback: not the left hand, the agreed hand ---
  P.other_hand =
    '<g opacity=".45" transform="translate(50 40) scale(.72)">' +
      handShape(0, 0, '#d8c3ad', '#bda98f') + '</g>' +
    '<path d="M26 22l50 68" stroke="' + BAD + '" stroke-width="8" stroke-linecap="round"/>' +
    '<g transform="translate(144 40) scale(-.72 .72)">' +
      handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<circle cx="176" cy="30" r="16" fill="' + GOOD + '"/>' +
    '<path d="M169 30l5 6 10-12" stroke="#ffffff" stroke-width="4" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + RULE + '">whichever hand they can lift</text>';

  // --- stop me as often as you like ---
  P.never_nuisance =
    '<g transform="translate(34 46) scale(.5)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<g transform="translate(78 46) scale(.5)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<g transform="translate(122 46) scale(.5)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<circle cx="172" cy="40" r="20" fill="' + GOOD + '"/>' +
    '<path d="M162 40l6 7 13-15" stroke="#ffffff" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<text x="100" y="122" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" ' +
    'font-weight="800" fill="' + GOOD + '">as often as you like</text>' +
    '<text x="100" y="140" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" ' +
    'font-weight="700" fill="' + RULE + '">never a nuisance</text>';

  // --- the word that approves whatever you already do ---
  P.appropriately =
    '<rect x="12" y="24" width="176" height="94" rx="6" fill="' + PAPER + '"/>' +
    '<g fill="' + RULE + '" opacity=".5"><rect x="26" y="40" width="60" height="6" rx="3"/>' +
    '<rect x="26" y="94" width="110" height="6" rx="3"/></g>' +
    '<text x="30" y="76" font-family="Inter,sans-serif" font-size="17" font-weight="800" ' +
    'fill="#5c6670">appropriately</text>' +
    '<ellipse cx="78" cy="69" rx="62" ry="22" fill="none" stroke="' + BAD + '" stroke-width="5"/>' +
    '<circle cx="166" cy="60" r="19" fill="' + BAD + '"/>' +
    '<text x="166" y="68" text-anchor="middle" font-family="Inter,sans-serif" font-size="24" ' +
    'font-weight="800" fill="#ffffff">?</text>' +
    '<text x="100" y="138" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" ' +
    'font-weight="800" fill="' + BAD + '">by whom? in what words? when?</text>';

  // --- 40 interruptions became 46 ---
  P.interruptions_46 =
    '<rect x="26" y="64" width="54" height="58" rx="4" fill="' + RULE + '" opacity=".55"/>' +
    '<rect x="120" y="54" width="54" height="68" rx="4" fill="' + GOOD + '"/>' +
    '<text x="53" y="52" text-anchor="middle" font-family="Inter,sans-serif" font-size="25" ' +
    'font-weight="800" fill="' + RULE + '">40</text>' +
    '<text x="147" y="42" text-anchor="middle" font-family="Inter,sans-serif" font-size="25" ' +
    'font-weight="800" fill="' + GOOD + '">46</text>' +
    '<path d="M86 88h26" stroke="' + KEY + '" stroke-width="5" stroke-linecap="round"/>' +
    '<path d="M104 81l9 7-9 7" stroke="' + KEY + '" stroke-width="5" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + RULE + '">six more interruptions</text>';

  // --- the locum who read the line ---
  P.locum_card =
    '<rect x="20" y="30" width="96" height="94" rx="6" fill="' + PAPER + '"/>' +
    '<g fill="' + RULE + '" opacity=".5"><rect x="32" y="50" width="62" height="6" rx="3"/>' +
    '<rect x="32" y="84" width="48" height="6" rx="3"/></g>' +
    '<rect x="28" y="62" width="80" height="14" rx="4" fill="' + GOOD + '" opacity=".3"/>' +
    '<g fill="#8fa9c4"><circle cx="152" cy="54" r="19"/>' +
    '<path d="M124 118c0-17 13-30 28-30s28 13 28 30z"/></g>' +
    '<rect x="130" y="96" width="44" height="15" rx="4" fill="' + KEY + '"/>' +
    '<text x="152" y="107" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" ' +
    'font-weight="800" fill="#ffffff">LOCUM</text>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + RULE + '">he read the line first</text>';

  // --- first … then …: the order, with the numbers on it ---
  P.first_then =
    '<rect x="14" y="24" width="172" height="42" rx="6" fill="' + PAPER + '"/>' +
    '<rect x="14" y="80" width="172" height="42" rx="6" fill="' + PAPER + '"/>' +
    '<circle cx="40" cy="45" r="15" fill="' + KEY + '"/>' +
    '<text x="40" y="51" text-anchor="middle" font-family="Inter,sans-serif" font-size="17" ' +
    'font-weight="800" fill="#ffffff">1</text>' +
    '<circle cx="40" cy="101" r="15" fill="' + KEY + '"/>' +
    '<text x="40" y="107" text-anchor="middle" font-family="Inter,sans-serif" font-size="17" ' +
    'font-weight="800" fill="#ffffff">2</text>' +
    '<text x="64" y="51" font-family="Inter,sans-serif" font-size="15" font-weight="800" ' +
    'fill="#44515e">First — look</text>' +
    '<text x="64" y="107" font-family="Inter,sans-serif" font-size="15" font-weight="800" ' +
    'fill="#44515e">Then — tell</text>' +
    '<path d="M40 66v8" stroke="' + KEY + '" stroke-width="4" stroke-linecap="round"/>' +
    '<text x="100" y="140" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" ' +
    'font-weight="700" fill="' + RULE + '">in order, with a number</text>';

  // --- nothing is happening today ---
  P.not_today =
    '<rect x="34" y="20" width="132" height="110" rx="7" fill="' + PAPER + '"/>' +
    '<rect x="34" y="20" width="132" height="22" rx="7" fill="' + PAPER_D + '"/>' +
    '<g fill="' + RULE + '" opacity=".45">' +
    '<rect x="48" y="54" width="24" height="18" rx="3"/><rect x="88" y="54" width="24" height="18" rx="3"/>' +
    '<rect x="128" y="54" width="24" height="18" rx="3"/><rect x="48" y="82" width="24" height="18" rx="3"/>' +
    '<rect x="128" y="82" width="24" height="18" rx="3"/></g>' +
    '<circle cx="100" cy="91" r="34" fill="none" stroke="' + GOOD + '" stroke-width="7"/>' +
    '<path d="M77 68l46 46" stroke="' + GOOD + '" stroke-width="7" stroke-linecap="round"/>' +
    '<text x="100" y="146" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" ' +
    'font-weight="800" fill="' + GOOD + '">no treatment today</text>';

  // --- something he can repeat at home ---
  P.tell_at_home =
    '<path fill="' + PAPER_D + '" d="M14 74L54 40l40 34v54H14z"/>' +
    '<rect x="40" y="94" width="26" height="34" rx="2" fill="' + RULE + '" opacity=".5"/>' +
    '<path fill="' + PAPER + '" d="M96 26h92a8 8 0 018 8v46a8 8 0 01-8 8h-52l-22 18V88H96a8 8 0 01-8-8V34a8 8 0 018-8z"/>' +
    '<g fill="' + KEY + '"><rect x="108" y="44" width="62" height="7" rx="3"/>' +
    '<rect x="108" y="62" width="44" height="7" rx="3"/></g>' +
    '<text x="100" y="146" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + RULE + '">it has to leave the room</text>';

  // --- words a patient can repeat ---
  P.plain_words =
    '<rect x="14" y="22" width="172" height="44" rx="6" fill="' + PAPER + '"/>' +
    '<text x="28" y="51" font-family="Inter,sans-serif" font-size="16" font-weight="700" ' +
    'fill="#8a939c">periapical</text>' +
    '<path d="M24 44h86" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round"/>' +
    '<circle cx="164" cy="44" r="15" fill="' + BAD + '"/>' +
    '<path d="M158 38l12 12M170 38l-12 12" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>' +
    '<rect x="14" y="80" width="172" height="46" rx="6" fill="' + PAPER + '"/>' +
    '<text x="28" y="110" font-family="Inter,sans-serif" font-size="16" font-weight="800" ' +
    'fill="#2c6b57">at the root</text>' +
    '<circle cx="164" cy="103" r="15" fill="' + GOOD + '"/>' +
    '<path d="M157 103l5 6 11-13" stroke="#ffffff" stroke-width="4" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  // --- the feeling, named before it arrives ---
  P.feel_cold =
    '<path fill="#f2f6f9" stroke="#c6d3dd" stroke-width="3" ' +
    'd="M100 32c16 0 26 10 26 26 0 18-6 24-8 44-2 16-6 24-18 24s-16-8-18-24c-2-20-8-26-8-44 0-16 10-26 26-26z"/>' +
    '<g stroke="#4f9fd8" stroke-width="5" stroke-linecap="round">' +
    '<path d="M36 50v44"/><path d="M18 60l36 24"/><path d="M54 60L18 84"/>' +
    '<path d="M164 50v44"/><path d="M146 60l36 24"/><path d="M182 60l-36 24"/></g>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="14" ' +
    'font-weight="800" fill="#4f9fd8">it will feel cold</text>';

  // --- nodding is not asking ---
  P.nodding =
    '<g fill="#8fa9c4"><circle cx="70" cy="52" r="26"/>' +
    '<path d="M32 124c0-22 17-38 38-38s38 16 38 38z"/></g>' +
    '<g stroke="' + RULE + '" stroke-width="5" stroke-linecap="round" fill="none">' +
    '<path d="M104 38c10 4 10 12 0 16"/><path d="M104 66c10 4 10 12 0 16"/></g>' +
    '<path fill="' + PAPER + '" d="M128 28h58a6 6 0 016 6v40a6 6 0 01-6 6h-28l-16 14V80h-14a6 6 0 01-6-6V34a6 6 0 016-6z"/>' +
    '<rect x="140" y="46" width="34" height="6" rx="3" fill="' + RULE + '" opacity=".5"/>' +
    '<rect x="140" y="60" width="22" height="6" rx="3" fill="' + RULE + '" opacity=".5"/>' +
    '<path d="M132 30l56 50" stroke="' + BAD + '" stroke-width="6" stroke-linecap="round"/>' +
    '<text x="100" y="144" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + BAD + '">nodding is not asking</text>';

  // --- ninety seconds ---
  P.ninety_seconds =
    '<circle cx="100" cy="74" r="52" fill="' + PAPER + '" stroke="' + RULE + '" stroke-width="6"/>' +
    '<rect x="90" y="12" width="20" height="13" rx="3" fill="' + RULE + '"/>' +
    '<path d="M100 74V36" stroke="#44515e" stroke-width="6" stroke-linecap="round"/>' +
    '<path d="M100 74l30 18" stroke="' + KEY + '" stroke-width="6" stroke-linecap="round"/>' +
    '<text x="100" y="112" text-anchor="middle" font-family="Inter,sans-serif" font-size="23" ' +
    'font-weight="800" fill="' + KEY + '">90 s</text>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="700" fill="' + RULE + '">before the chair goes back</text>';

  // --- I may find more than I can see now ---
  P.may_find_more =
    '<path fill="#f2f6f9" stroke="#c6d3dd" stroke-width="3" ' +
    'd="M72 34c14 0 22 9 22 23 0 16-5 21-7 39-2 14-5 21-15 21s-13-7-15-21c-2-18-7-23-7-39 0-14 8-23 22-23z"/>' +
    '<circle cx="134" cy="62" r="30" fill="none" stroke="#6f8496" stroke-width="7"/>' +
    '<path d="M155 84l22 24" stroke="#6f8496" stroke-width="9" stroke-linecap="round"/>' +
    '<text x="134" y="73" text-anchor="middle" font-family="Inter,sans-serif" font-size="30" ' +
    'font-weight="800" fill="' + KEY + '">+?</text>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + KEY + '">more than I can see now</text>';

  // --- a noise nobody mentioned ---
  P.noise_warn =
    '<g fill="#6f8496"><path d="M30 60h22l26-22v72L52 88H30z"/></g>' +
    '<g stroke="' + BAD + '" stroke-width="6" stroke-linecap="round" fill="none">' +
    '<path d="M92 56c9 10 9 28 0 38"/><path d="M110 42c17 18 17 48 0 66"/></g>' +
    '<path fill="' + BAD + '" d="M160 32l30 54h-60z"/>' +
    '<text x="160" y="80" text-anchor="middle" font-family="Inter,sans-serif" font-size="24" ' +
    'font-weight="800" fill="#ffffff">!</text>' +
    '<text x="100" y="140" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + BAD + '">a noise nobody mentioned</text>';

  // --- the suction: the thin tube ---
  P.suction =
    '<path fill="none" stroke="#9fb0c0" stroke-width="12" stroke-linecap="round" ' +
    'd="M28 124c0-44 26-66 58-66h34"/>' +
    '<path fill="none" stroke="#dfe8f0" stroke-width="5" stroke-linecap="round" ' +
    'd="M28 124c0-44 26-66 58-66h34"/>' +
    '<rect x="118" y="44" width="40" height="28" rx="7" fill="#c6d3dd" stroke="#9fb0c0" stroke-width="3"/>' +
    '<g fill="#5aa6dd"><circle cx="150" cy="96" r="7"/><circle cx="168" cy="112" r="5"/>' +
    '<circle cx="136" cy="116" r="4"/></g>' +
    '<text x="100" y="142" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" ' +
    'font-weight="800" fill="' + RULE + '">the suction · the thin tube</text>';

  // --- twenty-two raised hands ---
  P.hands_22 =
    '<g transform="translate(26 50) scale(.46)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<g transform="translate(66 50) scale(.46)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<g transform="translate(106 50) scale(.46)">' + handShape(0, 0, '#f0c89b', '#d3a87b') + '</g>' +
    '<text x="163" y="72" text-anchor="middle" font-family="Inter,sans-serif" font-size="42" ' +
    'font-weight="800" fill="' + BAD + '">22</text>' +
    '<text x="100" y="134" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" ' +
    'font-weight="800" fill="' + RULE + '">hands up, in 150 appointments</text>';

})(window);
