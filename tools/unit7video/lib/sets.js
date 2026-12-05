/* Rooms and objects for the pharmacy course.

   SETS are full-colour interiors drawn at viewBox 1200x560, used behind the
   characters in place of the faint city silhouettes. PROPS are the tools of
   the job — a prescription, a waiting bag, a measuring spoon — drawn at
   viewBox 200x150 and shown on cue cards in place of the 48px line icons.

   Everything is flat vector with two or three tones per material: it has to
   read at a glance at 1080p behind a subtitle bar, not win a still-life prize. */
(function (global) {

  /* ---- shared pieces ------------------------------------------------- */

  /* a row of medicine boxes on a shelf */
  function boxes(x, y, w, seed) {
    var cols = ['#d8e4ef', '#e9d9c4', '#cfe0d6', '#e6d2d2', '#dde3ef', '#efe4cd'];
    var out = '', cx = x, i = 0;
    while (cx < x + w - 10) {
      var bw = 15 + ((seed + i * 7) % 4) * 5;
      var bh = 28 + ((seed + i * 5) % 3) * 6;
      var c = cols[(seed + i) % cols.length];
      out += '<rect x="' + cx + '" y="' + (y - bh) + '" width="' + bw + '" height="' + bh +
             '" fill="' + c + '"/>' +
             '<rect x="' + cx + '" y="' + (y - bh) + '" width="' + bw + '" height="5" fill="#00000018"/>' +
             '<rect x="' + (cx + 3) + '" y="' + (y - bh + 9) + '" width="' + (bw - 6) +
             '" height="3" fill="#00000022"/>';
      cx += bw + 3; i++;
    }
    return out;
  }

  /* white paper bags standing on a shelf, the kind a prescription waits in */
  function bags(x, y, n, seed) {
    var out = '';
    for (var i = 0; i < n; i++) {
      var bx = x + i * 46, h = 62 + ((seed + i) % 3) * 6;
      out += '<path fill="#efe7d8" d="M' + bx + ' ' + y + 'v-' + h + 'h38v' + h + 'z"/>' +
             '<path fill="#e0d5c1" d="M' + bx + ' ' + (y - h) + 'h38l-6 9H' + (bx + 6) + 'z"/>' +
             '<rect x="' + (bx + 6) + '" y="' + (y - h + 16) + '" width="26" height="18" fill="#fff"/>' +
             '<rect x="' + (bx + 9) + '" y="' + (y - h + 20) + '" width="20" height="2.5" fill="#9aa7b4"/>' +
             '<rect x="' + (bx + 9) + '" y="' + (y - h + 25) + '" width="14" height="2.5" fill="#9aa7b4"/>';
    }
    return out;
  }

  function shelfPlank(x, y, w) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="7" fill="#cfd7e0"/>' +
           '<rect x="' + x + '" y="' + (y + 7) + '" width="' + w + '" height="4" fill="#9fb0c0"/>';
  }

  /* ---- the sets ------------------------------------------------------- */
  var SETS = {};

  /* behind the counter, looking at the dispensary wall */
  SETS.counter =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#1a2f44"/>' +
    '<rect width="1200" height="430" fill="#24415c"/>' +
    /* warm wall light */
    '<ellipse cx="600" cy="150" rx="520" ry="230" fill="#355a7a" opacity=".55"/>' +
    /* dispensary shelving, four decks */
    '<rect x="70" y="36" width="1060" height="330" fill="#20394f"/>' +
    '<rect x="70" y="36" width="1060" height="330" fill="none" stroke="#2f5574" stroke-width="4"/>' +
    boxes(86, 112, 1030, 3) + shelfPlank(70, 112, 1060) +
    boxes(86, 196, 1030, 11) + shelfPlank(70, 196, 1060) +
    bags(90, 282, 11, 5) + shelfPlank(70, 282, 1060) +
    boxes(86, 362, 640, 7) +
    /* a glass-door fridge at the right of the shelving */
    '<rect x="760" y="300" width="360" height="66" fill="#16303f"/>' +
    '<rect x="770" y="306" width="340" height="54" fill="#2b6f8c" opacity=".55"/>' +
    '<rect x="770" y="306" width="340" height="54" fill="none" stroke="#5fa6c4" stroke-width="3"/>' +
    '<rect x="786" y="318" width="22" height="30" fill="#cfe6f2"/>' +
    '<rect x="816" y="322" width="22" height="26" fill="#bcdcee"/>' +
    '<rect x="846" y="316" width="22" height="32" fill="#d8eef7"/>' +
    '<text x="940" y="340" font-family="Inter,sans-serif" font-size="19" font-weight="700" ' +
    'fill="#9fd6ec">2 – 8 °C</text>' +
    /* the counter itself */
    '<rect x="0" y="412" width="1200" height="30" fill="#8a6a44"/>' +
    '<rect x="0" y="412" width="1200" height="9" fill="#ab8759"/>' +
    '<rect x="0" y="442" width="1200" height="118" fill="#2a4157"/>' +
    '<rect x="0" y="442" width="1200" height="118" fill="url(#ctrG)"/>' +
    /* a basket of prescriptions on the counter */
    '<path fill="#3f6f8c" d="M120 412v-40h150v40z"/>' +
    '<path fill="#f6f1e6" d="M136 372v-26h50v26z"/><path fill="#fffaf0" d="M190 372v-32h52v32z"/>' +
    '<rect x="142" y="352" width="36" height="2.5" fill="#9aa7b4"/>' +
    '<rect x="142" y="359" width="28" height="2.5" fill="#9aa7b4"/>' +
    '<rect x="196" y="348" width="40" height="2.5" fill="#9aa7b4"/>' +
    '<rect x="196" y="355" width="30" height="2.5" fill="#9aa7b4"/>' +
    /* card reader */
    '<path fill="#1b2a38" d="M980 412v-44l40-10v54z"/>' +
    '<rect x="988" y="374" width="24" height="16" fill="#49d19a" opacity=".8"/>' +
    /* leaflet stand */
    '<path fill="#2f5573" d="M1072 412v-62h78v62z"/>' +
    '<rect x="1082" y="360" width="26" height="36" fill="#e8dcc6"/>' +
    '<rect x="1114" y="356" width="26" height="40" fill="#d9e6ef"/>' +
    /* till screen on its stand */
    '<path fill="#1a2a38" d="M610 412v-10h96v10z"/>' +
    '<rect x="646" y="372" width="24" height="32" fill="#1a2a38"/>' +
    '<rect x="578" y="286" width="160" height="88" rx="7" fill="#101d28"/>' +
    '<rect x="588" y="296" width="140" height="68" fill="#24566b"/>' +
    '<g fill="#8fd4ea" opacity=".85"><rect x="600" y="310" width="70" height="7"/>' +
    '<rect x="600" y="324" width="96" height="7"/><rect x="600" y="338" width="54" height="7"/></g>' +
    /* two made-up bags waiting on the counter top */
    '<path fill="#efe7d8" d="M330 412v-56h40v56z"/>' +
    '<path fill="#e0d5c1" d="M330 356h40l-6 8h-28z"/>' +
    '<rect x="338" y="372" width="24" height="16" fill="#fff"/>' +
    '<path fill="#efe7d8" d="M378 412v-48h40v48z"/>' +
    '<path fill="#e0d5c1" d="M378 364h40l-6 8h-28z"/>' +
    '<rect x="386" y="378" width="24" height="16" fill="#fff"/>' +
    /* a queue post in the foreground, left of frame */
    '<rect x="60" y="442" width="16" height="118" fill="#36596f"/>' +
    '<rect x="52" y="430" width="32" height="16" rx="8" fill="#4e7e9c"/>' +
    '<defs><linearGradient id="ctrG" x1="0" y1="0" x2="0" y2="1">' +
    '<stop offset="0" stop-color="#000" stop-opacity=".0"/>' +
    '<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>' +
    '</svg>',

  /* the dispensary bench, where the bag is made up and checked */
  SETS.dispensary =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#16293a"/>' +
    '<rect width="1200" height="400" fill="#20394f"/>' +
    '<ellipse cx="420" cy="120" rx="460" ry="210" fill="#2f5273" opacity=".5"/>' +
    /* alphabet shelves of waiting bags */
    '<rect x="40" y="30" width="700" height="300" fill="#1b3245"/>' +
    '<rect x="40" y="30" width="700" height="300" fill="none" stroke="#2d5071" stroke-width="4"/>' +
    bags(56, 134, 7, 2) + shelfPlank(40, 134, 700) +
    bags(56, 238, 7, 9) + shelfPlank(40, 238, 700) +
    bags(56, 330, 7, 4) +
    '<text x="60" y="56" font-family="Inter,sans-serif" font-size="22" font-weight="800" ' +
    'fill="#7fa8c6" letter-spacing="26">A B C D E F</text>' +
    /* fridge, full height, glass door */
    '<rect x="790" y="30" width="200" height="330" fill="#15303f"/>' +
    '<rect x="800" y="44" width="180" height="300" fill="#2b6f8c" opacity=".5"/>' +
    '<rect x="800" y="44" width="180" height="300" fill="none" stroke="#5fa6c4" stroke-width="3"/>' +
    '<rect x="800" y="140" width="180" height="4" fill="#5fa6c4" opacity=".7"/>' +
    '<rect x="800" y="240" width="180" height="4" fill="#5fa6c4" opacity=".7"/>' +
    '<rect x="814" y="100" width="26" height="38" fill="#d6ecf6"/>' +
    '<rect x="846" y="108" width="26" height="30" fill="#c3e2f1"/>' +
    '<rect x="814" y="200" width="30" height="38" fill="#dff1f9"/>' +
    '<rect x="968" y="150" width="8" height="70" rx="4" fill="#9fd6ec"/>' +
    /* thermometer card on the fridge door */
    '<rect x="890" y="300" width="80" height="44" rx="6" fill="#0f2634"/>' +
    '<text x="930" y="329" text-anchor="middle" font-family="Inter,sans-serif" font-size="21" ' +
    'font-weight="800" fill="#49d19a">5 °C</text>' +
    /* the bench */
    '<rect x="0" y="392" width="1200" height="26" fill="#9c9f8e"/>' +
    '<rect x="0" y="392" width="1200" height="8" fill="#bdc0ad"/>' +
    '<rect x="0" y="418" width="1200" height="142" fill="#24384b"/>' +
    '<rect x="0" y="418" width="1200" height="142" fill="url(#bnG)"/>' +
    /* label printer */
    '<path fill="#223446" d="M1020 392v-78h150v78z"/>' +
    '<rect x="1038" y="330" width="114" height="30" fill="#101d28"/>' +
    '<path fill="#fffdf6" d="M1038 392v-24h92v24z"/>' +
    '<rect x="1046" y="374" width="70" height="3" fill="#8e9bab"/>' +
    '<rect x="1046" y="381" width="52" height="3" fill="#8e9bab"/>' +
    /* window above the bench, daylight */
    '<rect x="1020" y="40" width="150" height="180" rx="6" fill="#3d6f93"/>' +
    '<rect x="1020" y="40" width="150" height="180" fill="#bfe3f5" opacity=".22"/>' +
    '<rect x="1020" y="40" width="150" height="180" fill="none" stroke="#16293a" stroke-width="10"/>' +
    '<rect x="1090" y="40" width="8" height="180" fill="#16293a"/>' +
    /* sink */
    '<rect x="404" y="344" width="150" height="48" rx="6" fill="#9fb0c0"/>' +
    '<rect x="416" y="352" width="126" height="34" rx="4" fill="#5e6f7e"/>' +
    '<path fill="none" stroke="#c3cdd6" stroke-width="9" stroke-linecap="round" ' +
    'd="M470 344v-36c0-10 8-18 18-18h22"/>' +
    /* stacked empty baskets */
    '<g fill="#3f6f8c"><path d="M600 392v-30h120v30z"/><path d="M606 362v-28h108v28z"/>' +
    '<path d="M612 334v-26h96v26z"/></g>' +
    '<g fill="#5587a5"><rect x="600" y="362" width="120" height="6"/>' +
    '<rect x="606" y="334" width="108" height="6"/><rect x="612" y="308" width="96" height="6"/></g>' +
    /* basket of prescriptions on the bench */
    '<path fill="#3f6f8c" d="M120 392v-44h160v44z"/>' +
    '<path fill="#f8f3e8" d="M138 348v-30h56v30z"/><path fill="#fffaf0" d="M198 348v-36h58v36z"/>' +
    '<rect x="146" y="326" width="40" height="3" fill="#9aa7b4"/>' +
    '<rect x="146" y="334" width="30" height="3" fill="#9aa7b4"/>' +
    '<rect x="206" y="320" width="42" height="3" fill="#9aa7b4"/>' +
    '<defs><linearGradient id="bnG" x1="0" y1="0" x2="0" y2="1">' +
    '<stop offset="0" stop-color="#000" stop-opacity="0"/>' +
    '<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>' +
    '</svg>',

  /* the shop floor: the window, the notice on it, the chairs */
  SETS.shopfloor =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#172b3d"/>' +
    '<rect width="1200" height="420" fill="#21394f"/>' +
    /* the window, daylight behind it */
    '<rect x="620" y="40" width="520" height="330" fill="#3d6f93"/>' +
    '<rect x="620" y="40" width="520" height="330" fill="url(#dayG)"/>' +
    '<rect x="620" y="40" width="520" height="330" fill="none" stroke="#16293a" stroke-width="12"/>' +
    '<rect x="876" y="40" width="10" height="330" fill="#16293a"/>' +
    '<rect x="620" y="196" width="520" height="9" fill="#16293a"/>' +
    /* the notice taped in the window */
    '<rect x="660" y="78" width="178" height="226" rx="4" fill="#fbf7ec"/>' +
    '<rect x="660" y="78" width="178" height="34" fill="#2f7d6a"/>' +
    '<text x="749" y="102" text-anchor="middle" font-family="Inter,sans-serif" font-size="17" ' +
    'font-weight="800" fill="#eafaf4" letter-spacing="1.4">OPENING HOURS</text>' +
    '<g fill="#8c99a6">' +
    '<rect x="678" y="130" width="142" height="5"/><rect x="678" y="148" width="120" height="5"/>' +
    '<rect x="678" y="166" width="142" height="5"/><rect x="678" y="184" width="96" height="5"/>' +
    '<rect x="678" y="212" width="142" height="5"/><rect x="678" y="230" width="128" height="5"/>' +
    '<rect x="678" y="248" width="142" height="5"/><rect x="678" y="266" width="82" height="5"/>' +
    '</g>' +
    /* green cross sign on the wall */
    '<rect x="120" y="60" width="150" height="150" rx="16" fill="#1e6b57"/>' +
    '<path fill="#d8f5ea" d="M178 86h34v38h38v34h-38v38h-34v-38h-38v-34h38z"/>' +
    /* product shelving on the left */
    '<rect x="100" y="238" width="420" height="152" fill="#1d3447"/>' +
    boxes(112, 308, 398, 6) + shelfPlank(100, 308, 420) +
    boxes(112, 390, 398, 13) +
    /* two chairs by the window */
    '<g fill="#36596f">' +
    '<path d="M700 420v-54h18v54zM788 420v-54h18v54z"/>' +
    '<rect x="688" y="352" width="130" height="18" rx="6"/>' +
    '<rect x="688" y="286" width="130" height="68" rx="10" fill="#3f6782"/>' +
    '<path d="M900 420v-54h18v54zM988 420v-54h18v54z"/>' +
    '<rect x="888" y="352" width="130" height="18" rx="6"/>' +
    '<rect x="888" y="286" width="130" height="68" rx="10" fill="#3f6782"/>' +
    '</g>' +
    '<rect x="0" y="414" width="1200" height="146" fill="#24384b"/>' +
    '<rect x="0" y="414" width="1200" height="146" fill="url(#flG)"/>' +
    '<defs>' +
    '<linearGradient id="dayG" x1="0" y1="0" x2="0" y2="1">' +
    '<stop offset="0" stop-color="#bfe3f5" stop-opacity=".55"/>' +
    '<stop offset="1" stop-color="#bfe3f5" stop-opacity=".12"/></linearGradient>' +
    '<linearGradient id="flG" x1="0" y1="0" x2="0" y2="1">' +
    '<stop offset="0" stop-color="#000" stop-opacity="0"/>' +
    '<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>' +
    '</svg>',

  /* the telephone corner behind the counter */
  SETS.phone_corner =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#172b3d"/>' +
    '<rect width="1200" height="410" fill="#223c53"/>' +
    '<ellipse cx="520" cy="130" rx="440" ry="200" fill="#31567a" opacity=".5"/>' +
    /* pigeonholes */
    '<rect x="60" y="40" width="430" height="260" fill="#1c3245"/>' +
    '<g fill="none" stroke="#2f5272" stroke-width="4">' +
    '<rect x="60" y="40" width="430" height="260"/>' +
    '<path d="M60 127h430M60 214h430M203 40v260M346 40v260"/></g>' +
    '<rect x="78" y="86" width="104" height="36" fill="#efe7d8"/>' +
    '<rect x="364" y="172" width="104" height="36" fill="#efe7d8"/>' +
    '<rect x="221" y="258" width="104" height="36" fill="#efe7d8"/>' +
    /* wall telephone */
    '<rect x="610" y="70" width="170" height="240" rx="12" fill="#16222e"/>' +
    '<rect x="628" y="96" width="134" height="56" rx="6" fill="#2f8f72"/>' +
    '<g fill="#d9e5ee">' +
    '<rect x="634" y="172" width="34" height="26" rx="5"/><rect x="678" y="172" width="34" height="26" rx="5"/>' +
    '<rect x="722" y="172" width="34" height="26" rx="5"/><rect x="634" y="208" width="34" height="26" rx="5"/>' +
    '<rect x="678" y="208" width="34" height="26" rx="5"/><rect x="722" y="208" width="34" height="26" rx="5"/>' +
    '<rect x="634" y="244" width="34" height="26" rx="5"/><rect x="678" y="244" width="34" height="26" rx="5"/>' +
    '<rect x="722" y="244" width="34" height="26" rx="5"/></g>' +
    /* handset on its cradle, cord curling down */
    '<path fill="#0f1a24" d="M800 92h58v196h-58z" opacity=".9"/>' +
    '<path fill="#1d2d3c" d="M806 86c26 0 46 18 46 40v150c0 22-20 40-46 40z"/>' +
    '<path fill="none" stroke="#1d2d3c" stroke-width="9" stroke-linecap="round" ' +
    'd="M858 300c26 8 10 28 30 34s12 26 32 32"/>' +
    /* clock */
    '<circle cx="1050" cy="130" r="72" fill="#17293a" stroke="#476c8c" stroke-width="7"/>' +
    '<path d="M1050 130V84M1050 130l34 22" stroke="#cfe0ee" stroke-width="7" stroke-linecap="round"/>' +
    '<circle cx="1050" cy="130" r="7" fill="#f5b942"/>' +
    /* worktop with notepad and kettle */
    '<rect x="0" y="392" width="1200" height="24" fill="#8a6a44"/>' +
    '<rect x="0" y="392" width="1200" height="8" fill="#ab8759"/>' +
    '<rect x="0" y="416" width="1200" height="144" fill="#24384b"/>' +
    '<rect x="0" y="416" width="1200" height="144" fill="url(#pcG)"/>' +
    '<path fill="#fffaf0" d="M560 392v-58l150-8v66z"/>' +
    '<g fill="#8e9bab"><rect x="578" y="344" width="112" height="4"/>' +
    '<rect x="578" y="356" width="94" height="4"/><rect x="578" y="368" width="112" height="4"/>' +
    '<rect x="578" y="380" width="66" height="4"/></g>' +
    '<path fill="#b8c3cc" d="M930 392v-74c0-10 8-18 18-18h56c10 0 18 8 18 18v74z"/>' +
    '<path fill="#8f9aa4" d="M1022 322h18c10 0 10 36 0 36h-18z"/>' +
    '<rect x="946" y="336" width="60" height="22" fill="#5e6b75"/>' +
    '<defs><linearGradient id="pcG" x1="0" y1="0" x2="0" y2="1">' +
    '<stop offset="0" stop-color="#000" stop-opacity="0"/>' +
    '<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>' +
    '</svg>',

  /* the surgery reception, for the other end of the telephone */
  SETS.surgery =
    '<svg viewBox="0 0 1200 560" preserveAspectRatio="xMidYMax slice">' +
    '<rect width="1200" height="560" fill="#17283a"/>' +
    '<rect width="1200" height="400" fill="#243d50"/>' +
    '<ellipse cx="640" cy="120" rx="470" ry="200" fill="#345a73" opacity=".5"/>' +
    /* appointment screen on the wall */
    '<rect x="700" y="54" width="410" height="230" rx="10" fill="#13222e"/>' +
    '<rect x="714" y="68" width="382" height="202" fill="#1b3a46"/>' +
    '<g fill="#5fc4a6">' +
    '<rect x="734" y="92" width="150" height="12"/><rect x="734" y="124" width="220" height="12"/>' +
    '<rect x="734" y="156" width="186" height="12"/><rect x="734" y="188" width="240" height="12"/>' +
    '<rect x="734" y="220" width="130" height="12"/></g>' +
    '<g fill="#9fd6ec"><rect x="986" y="92" width="80" height="12"/>' +
    '<rect x="986" y="124" width="80" height="12"/><rect x="986" y="156" width="80" height="12"/>' +
    '<rect x="986" y="188" width="80" height="12"/></g>' +
    /* noticeboard */
    '<rect x="90" y="60" width="420" height="230" fill="#8a6a44"/>' +
    '<rect x="104" y="74" width="392" height="202" fill="#1f3648"/>' +
    '<rect x="126" y="96" width="120" height="84" fill="#e8dcc6"/>' +
    '<rect x="266" y="110" width="120" height="70" fill="#d9e6ef"/>' +
    '<rect x="150" y="198" width="150" height="58" fill="#e6ded0"/>' +
    '<rect x="320" y="196" width="130" height="62" fill="#dfe9f0"/>' +
    /* reception desk with a monitor */
    '<rect x="0" y="384" width="1200" height="28" fill="#6f7f8c"/>' +
    '<rect x="0" y="384" width="1200" height="9" fill="#8d9ca8"/>' +
    '<rect x="0" y="412" width="1200" height="148" fill="#24384b"/>' +
    '<rect x="0" y="412" width="1200" height="148" fill="url(#sgG)"/>' +
    '<path fill="#1a2a38" d="M250 384v-14h120v14z"/>' +
    '<rect x="296" y="330" width="28" height="42" fill="#1a2a38"/>' +
    '<rect x="196" y="236" width="228" height="96" rx="7" fill="#101d28"/>' +
    '<rect x="206" y="246" width="208" height="76" fill="#24566b"/>' +
    '<g fill="#8fd4ea" opacity=".8"><rect x="218" y="260" width="104" height="8"/>' +
    '<rect x="218" y="276" width="140" height="8"/><rect x="218" y="292" width="88" height="8"/></g>' +
    /* desk telephone */
    '<path fill="#17232f" d="M880 384v-42h148v42z"/>' +
    '<rect x="896" y="356" width="56" height="20" rx="4" fill="#2f8f72"/>' +
    '<path fill="#22323f" d="M868 342c0-9 7-16 16-16h8v28h-8c-9 0-16-7-16-12z"/>' +
    '<path fill="#22323f" d="M1016 326h8c9 0 16 7 16 16s-7 12-16 12h-8z"/>' +
    '<rect x="892" y="326" width="132" height="14" rx="7" fill="#22323f"/>' +
    '<defs><linearGradient id="sgG" x1="0" y1="0" x2="0" y2="1">' +
    '<stop offset="0" stop-color="#000" stop-opacity="0"/>' +
    '<stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>' +
    '</svg>';

  global.SETS = SETS;
})(window);
