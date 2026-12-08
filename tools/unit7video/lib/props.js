/* The tools of the counter, drawn as objects rather than line icons.

   Each prop is a full-colour illustration in a 200x150 viewBox, shown large
   on a cue card. They are deliberately the real things a pharmacy learner
   handles — a prescription, a waiting bag, a measuring spoon, the fridge
   book — so the word on the card has the object beside it.                  */
(function (global) {
  var P = {};

  /* ---- paper -------------------------------------------------------- */
  var PAPER = '#fbf7ec', PAPER_D = '#e6dfd0', RULE = '#9aa7b4', INK = '#2c3a47';

  P.prescription =
    '<path fill="' + PAPER + '" d="M46 12h108v126H46z"/>' +
    '<path fill="' + PAPER_D + '" d="M46 12h108v16H46z"/>' +
    '<rect x="58" y="16" width="52" height="8" rx="4" fill="#2f7d6a"/>' +
    '<g fill="' + RULE + '"><rect x="58" y="42" width="84" height="5"/>' +
    '<rect x="58" y="56" width="64" height="5"/><rect x="58" y="76" width="84" height="5"/>' +
    '<rect x="58" y="90" width="72" height="5"/></g>' +
    '<path fill="none" stroke="#3f6f8c" stroke-width="4" stroke-linecap="round" ' +
    'd="M60 118c8-10 14 6 22-2s12 8 22-4 14 6 22-2"/>' +
    '<rect x="58" y="128" width="46" height="4" fill="' + RULE + '"/>';

  P.prescription_gap =
    P.prescription.replace(
      '<rect x="58" y="90" width="72" height="5"/>',
      '<rect x="58" y="90" width="72" height="5" fill="#ef6e57" opacity=".25"/>') +
    '<rect x="56" y="84" width="76" height="18" rx="4" fill="none" stroke="#ef6e57" ' +
    'stroke-width="4" stroke-dasharray="7 6"/>';

  P.notice =
    '<path fill="' + PAPER + '" d="M30 10h140v130H30z"/>' +
    '<path fill="#2f7d6a" d="M30 10h140v28H30z"/>' +
    '<rect x="44" y="19" width="78" height="9" rx="4" fill="#d8f5ea"/>' +
    '<g fill="' + RULE + '"><rect x="44" y="54" width="112" height="6"/>' +
    '<rect x="44" y="70" width="86" height="6"/><rect x="44" y="86" width="112" height="6"/>' +
    '<rect x="44" y="102" width="68" height="6"/><rect x="44" y="118" width="96" height="6"/></g>' +
    '<circle cx="30" cy="10" r="7" fill="#c9d4de"/><circle cx="170" cy="10" r="7" fill="#c9d4de"/>';

  P.notepad =
    '<path fill="' + PAPER + '" d="M34 24h132v116H34z"/>' +
    '<path fill="#c23b3b" d="M34 24h132v12H34z"/>' +
    '<g fill="#cfd7e0"><circle cx="58" cy="22" r="6"/><circle cx="100" cy="22" r="6"/>' +
    '<circle cx="142" cy="22" r="6"/></g>' +
    '<g fill="' + RULE + '"><rect x="48" y="54" width="104" height="5"/>' +
    '<rect x="48" y="72" width="84" height="5"/><rect x="48" y="90" width="104" height="5"/>' +
    '<rect x="48" y="108" width="62" height="5"/></g>' +
    '<path fill="#f5b942" d="M150 56l16-16 12 12-16 16-16 4z"/>';

  P.query_book =
    '<path fill="#2f5573" d="M26 22h148v118H26z"/>' +
    '<path fill="' + PAPER + '" d="M38 32h124v98H38z"/>' +
    '<rect x="98" y="32" width="4" height="98" fill="' + PAPER_D + '"/>' +
    '<g fill="' + RULE + '"><rect x="48" y="48" width="42" height="4"/>' +
    '<rect x="48" y="62" width="42" height="4"/><rect x="48" y="76" width="34" height="4"/>' +
    '<rect x="110" y="48" width="42" height="4"/><rect x="110" y="62" width="30" height="4"/>' +
    '<rect x="110" y="76" width="42" height="4"/></g>' +
    '<path fill="none" stroke="#3f6f8c" stroke-width="3.4" stroke-linecap="round" ' +
    'd="M48 104c6-7 10 4 16-2s9 6 16-3"/>' +
    '<path fill="none" stroke="#3f6f8c" stroke-width="3.4" stroke-linecap="round" ' +
    'd="M110 104c6-7 10 4 16-2s9 6 16-3"/>';

  /* ---- the waiting bag ----------------------------------------------- */
  function bagBody(label) {
    return '<path fill="#efe7d8" d="M44 32h112v108H44z"/>' +
      '<path fill="#e0d5c1" d="M44 32h112l-14 16H58z"/>' +
      '<path fill="#d6c9b2" d="M44 32l14 16v92H44z"/>' + label;
  }
  P.waiting_bag = bagBody(
    '<rect x="64" y="60" width="76" height="52" fill="#fff"/>' +
    '<g fill="' + RULE + '"><rect x="72" y="70" width="52" height="5"/>' +
    '<rect x="72" y="82" width="40" height="5"/><rect x="72" y="94" width="58" height="5"/></g>');

  P.bag_label =
    '<rect x="20" y="26" width="160" height="100" rx="5" fill="#fff"/>' +
    '<rect x="20" y="26" width="160" height="22" fill="#2f5573"/>' +
    '<rect x="32" y="33" width="60" height="8" rx="4" fill="#cfe0ee"/>' +
    '<g font-family="Inter,sans-serif" font-size="13" font-weight="700" fill="' + INK + '">' +
    '<text x="32" y="68">DEMIR, Ayse</text>' +
    '<text x="32" y="88" font-weight="500">2 May 1958</text>' +
    '<text x="32" y="108" font-weight="500">2 items · checked: Petra</text></g>' +
    '<rect x="20" y="118" width="160" height="8" fill="#eef2f6"/>';

  P.bag_shelf =
    '<rect x="16" y="104" width="168" height="10" fill="#cfd7e0"/>' +
    '<rect x="16" y="114" width="168" height="6" fill="#9fb0c0"/>' +
    '<g>' +
    '<path fill="#efe7d8" d="M28 104V44h38v60z"/><path fill="#e0d5c1" d="M28 44h38l-6 8H34z"/>' +
    '<path fill="#efe7d8" d="M74 104V38h38v66z"/><path fill="#e0d5c1" d="M74 38h38l-6 8H80z"/>' +
    '<path fill="#efe7d8" d="M120 104V48h38v56z"/><path fill="#e0d5c1" d="M120 48h38l-6 8h-26z"/>' +
    '</g>' +
    '<g fill="#fff"><rect x="34" y="60" width="26" height="18"/><rect x="80" y="56" width="26" height="18"/>' +
    '<rect x="126" y="64" width="26" height="18"/></g>' +
    '<text x="100" y="140" text-anchor="middle" font-family="Inter,sans-serif" font-size="24" ' +
    'font-weight="800" fill="#f5b942">D</text>';

  /* ---- medicines ------------------------------------------------------ */
  P.medicine_box =
    '<path fill="#dfe8f1" d="M40 46h96v82H40z"/>' +
    '<path fill="#c3d2e0" d="M40 46l22-18h96l-22 18z"/>' +
    '<path fill="#aebecd" d="M136 46l22-18v82l-22 18z"/>' +
    '<rect x="52" y="60" width="52" height="7" fill="#2f7d6a"/>' +
    '<rect x="52" y="74" width="40" height="5" fill="#8e9bab"/>' +
    '<g fill="#8e9bab"><rect x="52" y="100" width="14" height="14"/>' +
    '<rect x="70" y="100" width="14" height="14"/><rect x="88" y="100" width="14" height="14"/></g>';

  P.bottle_spoon =
    '<path fill="#8a5a3c" d="M62 140V62c0-10 6-14 6-22V32h26v8c0 8 6 12 6 22v78z"/>' +
    '<path fill="#a97048" d="M62 62c0-10 6-14 6-22h13v100H62z"/>' +
    '<rect x="64" y="22" width="34" height="14" rx="3" fill="#39506a"/>' +
    '<rect x="62" y="78" width="38" height="34" fill="#fbf7ec"/>' +
    '<g fill="' + RULE + '"><rect x="68" y="86" width="26" height="4"/>' +
    '<rect x="68" y="96" width="18" height="4"/></g>' +
    '<path fill="#cfe0ee" d="M118 116c0-16 10-26 22-26s22 10 22 26z"/>' +
    '<path fill="#9fc3dd" d="M118 116h44c0 10-10 16-22 16s-22-6-22-16z"/>' +
    '<rect x="136" y="60" width="8" height="34" rx="4" fill="#cfe0ee"/>' +
    '<text x="140" y="146" text-anchor="middle" font-family="Inter,sans-serif" font-size="15" ' +
    'font-weight="800" fill="#9fd6ec">5 ml</text>';

  P.fridge =
    '<rect x="52" y="12" width="96" height="128" rx="7" fill="#16303f"/>' +
    '<rect x="60" y="22" width="80" height="108" fill="#2b6f8c" opacity=".55"/>' +
    '<rect x="60" y="22" width="80" height="108" fill="none" stroke="#5fa6c4" stroke-width="3"/>' +
    '<rect x="60" y="58" width="80" height="3" fill="#5fa6c4" opacity=".8"/>' +
    '<rect x="60" y="94" width="80" height="3" fill="#5fa6c4" opacity=".8"/>' +
    '<rect x="70" y="34" width="16" height="22" fill="#d6ecf6"/>' +
    '<rect x="92" y="40" width="16" height="16" fill="#c3e2f1"/>' +
    '<rect x="70" y="72" width="20" height="20" fill="#dff1f9"/>' +
    '<rect x="132" y="60" width="6" height="34" rx="3" fill="#9fd6ec"/>' +
    '<text x="100" y="122" text-anchor="middle" font-family="Inter,sans-serif" font-size="19" ' +
    'font-weight="800" fill="#49d19a">5 °C</text>';

  /* ---- the counter ---------------------------------------------------- */
  P.basket =
    '<path fill="#3f6f8c" d="M34 76h132l-14 60H48z"/>' +
    '<path fill="#5587a5" d="M34 76h132v10H34z"/>' +
    '<g fill="none" stroke="#2c536b" stroke-width="3"><path d="M58 86l6 50M100 86v50M142 86l-6 50"/></g>' +
    '<path fill="' + PAPER + '" d="M56 76V36h42v40z"/>' +
    '<path fill="#fffaf0" d="M104 76V28h44v48z"/>' +
    '<g fill="' + RULE + '"><rect x="64" y="46" width="26" height="4"/>' +
    '<rect x="64" y="56" width="20" height="4"/><rect x="112" y="40" width="28" height="4"/>' +
    '<rect x="112" y="50" width="22" height="4"/></g>';

  P.screen =
    '<rect x="26" y="22" width="148" height="92" rx="7" fill="#101d28"/>' +
    '<rect x="36" y="32" width="128" height="72" fill="#24566b"/>' +
    '<g fill="#8fd4ea"><rect x="48" y="46" width="62" height="7"/>' +
    '<rect x="48" y="62" width="86" height="7"/><rect x="48" y="78" width="48" height="7"/></g>' +
    '<rect x="88" y="114" width="24" height="18" fill="#1a2a38"/>' +
    '<rect x="62" y="132" width="76" height="9" rx="4" fill="#1a2a38"/>';

  P.handset =
    '<path fill="#1d2d3c" d="M58 26c30 0 52 20 52 44v30c0 24-22 44-52 44z"/>' +
    '<path fill="#0f1a24" d="M58 26h-14v118h14z"/>' +
    '<ellipse cx="74" cy="44" rx="15" ry="12" fill="#3a5068"/>' +
    '<ellipse cx="74" cy="126" rx="15" ry="12" fill="#3a5068"/>' +
    '<path fill="none" stroke="#1d2d3c" stroke-width="8" stroke-linecap="round" ' +
    'd="M110 128c22 6 8 22 26 28"/>' +
    '<g fill="none" stroke="#49d19a" stroke-width="5" stroke-linecap="round" opacity=".9">' +
    '<path d="M132 52a22 22 0 0 1 0 46"/><path d="M148 38a40 40 0 0 1 0 74"/></g>';

  P.clock =
    '<circle cx="100" cy="76" r="62" fill="#17293a" stroke="#476c8c" stroke-width="7"/>' +
    '<g stroke="#9fb6cc" stroke-width="4" stroke-linecap="round">' +
    '<path d="M100 22v10M100 120v10M46 76h10M144 76h10"/></g>' +
    '<path d="M100 76V40M100 76l30 18" stroke="#eef4fb" stroke-width="7" stroke-linecap="round"/>' +
    '<circle cx="100" cy="76" r="6" fill="#f5b942"/>';

  P.card_reader =
    '<path fill="#1b2a38" d="M62 140V46l54-18v94z"/>' +
    '<path fill="#24394c" d="M62 46l54-18 22 10-54 18z"/>' +
    '<rect x="76" y="58" width="34" height="22" fill="#49d19a" opacity=".85"/>' +
    '<g fill="#8fa9c4"><rect x="76" y="90" width="10" height="8"/><rect x="90" y="90" width="10" height="8"/>' +
    '<rect x="104" y="90" width="10" height="8"/><rect x="76" y="104" width="10" height="8"/>' +
    '<rect x="90" y="104" width="10" height="8"/><rect x="104" y="104" width="10" height="8"/></g>';

  P.chair =
    '<g fill="#36596f"><path d="M56 140v-44h14v44zM130 140v-44h14v44z"/>' +
    '<rect x="46" y="82" width="108" height="16" rx="6"/></g>' +
    '<rect x="46" y="26" width="108" height="56" rx="10" fill="#3f6782"/>' +
    '<rect x="58" y="38" width="84" height="6" rx="3" fill="#4e7e9c"/>';

  P.van =
    '<path fill="#e8edf2" d="M22 102V56h86v46z"/>' +
    '<path fill="#cfd9e3" d="M108 102V70h30l22 32z"/>' +
    '<rect x="116" y="76" width="26" height="18" fill="#9fc3dd"/>' +
    '<rect x="22" y="56" width="86" height="8" fill="#cfd9e3"/>' +
    '<rect x="36" y="72" width="44" height="22" fill="#2f7d6a"/>' +
    '<rect x="16" y="102" width="168" height="8" rx="4" fill="#24384b"/>' +
    '<circle cx="58" cy="116" r="15" fill="#1b2a38"/><circle cx="58" cy="116" r="6" fill="#6f8296"/>' +
    '<circle cx="142" cy="116" r="15" fill="#1b2a38"/><circle cx="142" cy="116" r="6" fill="#6f8296"/>';

  P.crate =
    '<path fill="#8a6a44" d="M34 56h132v80H34z"/>' +
    '<path fill="#a3814f" d="M34 56l22-18h132l-22 18z"/>' +
    '<path fill="#6e5234" d="M166 56l22-18v80l-22 18z"/>' +
    '<g fill="#6e5234"><rect x="34" y="82" width="132" height="7"/>' +
    '<rect x="34" y="108" width="132" height="7"/></g>' +
    '<rect x="72" y="62" width="56" height="16" fill="#efe7d8"/>';

  P.green_cross =
    '<rect x="38" y="16" width="124" height="124" rx="14" fill="#1e6b57"/>' +
    '<path fill="#d8f5ea" d="M84 38h32v30h30v32h-30v30H84v-30H54V68h30z"/>';

  /* ---- the checks ----------------------------------------------------- */
  P.dob_card =
    '<rect x="22" y="36" width="156" height="84" rx="8" fill="#fbf7ec"/>' +
    '<rect x="22" y="36" width="156" height="20" rx="8" fill="#3f6f8c"/>' +
    '<rect x="22" y="48" width="156" height="8" fill="#3f6f8c"/>' +
    '<g font-family="Inter,sans-serif" fill="' + INK + '">' +
    '<text x="38" y="80" font-size="15" font-weight="800">NAME</text>' +
    '<text x="38" y="104" font-size="15" font-weight="800">DATE OF BIRTH</text></g>' +
    '<g fill="#9fb6cc"><rect x="110" y="68" width="54" height="5"/>' +
    '<rect x="110" y="92" width="54" height="5"/></g>' +
    '<circle cx="164" cy="112" r="16" fill="#46c583"/>' +
    '<path d="M157 112l5 6 10-12" stroke="#0b2a1a" stroke-width="4" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  P.tick_vs_name =
    '<rect x="14" y="40" width="78" height="72" rx="7" fill="#ef6e57" opacity=".16"/>' +
    '<rect x="14" y="40" width="78" height="72" rx="7" fill="none" stroke="#ef6e57" stroke-width="3"/>' +
    '<path d="M38 78l10 12 20-26" stroke="#ef6e57" stroke-width="7" fill="none" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<rect x="108" y="40" width="78" height="72" rx="7" fill="#46c583" opacity=".16"/>' +
    '<rect x="108" y="40" width="78" height="72" rx="7" fill="none" stroke="#46c583" stroke-width="3"/>' +
    '<path fill="none" stroke="#46c583" stroke-width="4.6" stroke-linecap="round" ' +
    'd="M122 84c8-12 14 8 22-2s14 10 24-6"/>' +
    '<rect x="122" y="96" width="50" height="4" fill="#46c583" opacity=".6"/>';

  P.spelling =
    '<rect x="16" y="46" width="168" height="60" rx="8" fill="#fbf7ec"/>' +
    '<g font-family="Inter,sans-serif" font-size="27" font-weight="800" fill="' + INK + '" ' +
    'letter-spacing="3"><text x="100" y="88" text-anchor="middle">D-E-M-I-R</text></g>' +
    '<path d="M40 122h120" stroke="#f5b942" stroke-width="5" stroke-linecap="round"/>' +
    '<path d="M100 32v10" stroke="#9fb6cc" stroke-width="5" stroke-linecap="round"/>';

  P.read_back =
    '<rect x="18" y="34" width="86" height="82" rx="7" fill="#fbf7ec"/>' +
    '<g fill="' + RULE + '"><rect x="30" y="52" width="60" height="5"/>' +
    '<rect x="30" y="66" width="46" height="5"/><rect x="30" y="80" width="60" height="5"/>' +
    '<rect x="30" y="94" width="36" height="5"/></g>' +
    '<path fill="none" stroke="#46c583" stroke-width="6" stroke-linecap="round" ' +
    'stroke-linejoin="round" d="M120 58h40l-12-12M160 92h-40l12 12"/>' +
    '<circle cx="176" cy="75" r="14" fill="#46c583" opacity=".2"/>';

  P.stop_hand =
    '<circle cx="100" cy="76" r="58" fill="#ef6e57" opacity=".16"/>' +
    '<circle cx="100" cy="76" r="58" fill="none" stroke="#ef6e57" stroke-width="5"/>' +
    '<path fill="#e0ab7f" d="M78 112V62c0-6 9-6 9 0v-14c0-6 9-6 9 0v-6c0-6 9-6 9 0v8c0-6 9-6 9 0v12' +
    'c6-2 10 2 10 8v20c0 12-9 22-22 22h-10c-9 0-14-6-14-12z"/>';

  P.eight_seconds =
    '<circle cx="100" cy="82" r="52" fill="#17293a" stroke="#f5b942" stroke-width="7"/>' +
    '<path d="M100 82V48" stroke="#f5b942" stroke-width="7" stroke-linecap="round"/>' +
    '<rect x="86" y="14" width="28" height="12" rx="5" fill="#f5b942"/>' +
    '<rect x="94" y="24" width="12" height="10" fill="#f5b942"/>' +
    '<text x="100" y="108" text-anchor="middle" font-family="Inter,sans-serif" font-size="25" ' +
    'font-weight="800" fill="#f5b942">8s</text>';

  P.two_people_same_name =
    '<g fill="#6f8ba4"><circle cx="62" cy="52" r="20"/><path d="M30 118c0-18 14-32 32-32s32 14 32 32z"/>' +
    '<circle cx="138" cy="52" r="20"/><path d="M106 118c0-18 14-32 32-32s32 14 32 32z"/></g>' +
    '<rect x="30" y="126" width="64" height="12" rx="5" fill="#f5b942"/>' +
    '<rect x="106" y="126" width="64" height="12" rx="5" fill="#f5b942"/>';

  P.queue =
    '<g fill="#6f8ba4" opacity=".55"><circle cx="150" cy="48" r="16"/>' +
    '<path d="M124 108c0-15 12-26 26-26s26 11 26 26z"/></g>' +
    '<g fill="#8fa9c4" opacity=".8"><circle cx="100" cy="44" r="18"/>' +
    '<path d="M70 112c0-17 13-30 30-30s30 13 30 30z"/></g>' +
    '<g fill="#cfe0ee"><circle cx="48" cy="40" r="20"/>' +
    '<path d="M14 118c0-19 15-34 34-34s34 15 34 34z"/></g>' +
    '<rect x="14" y="128" width="172" height="8" rx="4" fill="#2f5573"/>';

  P.doors_open =
    '<rect x="26" y="16" width="148" height="124" rx="6" fill="#16293a"/>' +
    '<path fill="#3d6f93" d="M36 26h58v104H36z"/>' +
    '<path fill="#3d6f93" d="M106 26h58v104h-58z"/>' +
    '<path fill="#bfe3f5" opacity=".35" d="M36 26h58v104H36zM106 26h58v104h-58z"/>' +
    '<rect x="86" y="66" width="8" height="26" rx="4" fill="#cfd7e0"/>' +
    '<rect x="106" y="66" width="8" height="26" rx="4" fill="#cfd7e0"/>' +
    '<path d="M18 76h-8M182 76h8" stroke="#49d19a" stroke-width="6" stroke-linecap="round"/>' +
    '<path d="M24 60l-12 16 12 16M176 60l12 16-12 16" stroke="#49d19a" stroke-width="5" ' +
    'fill="none" stroke-linecap="round" stroke-linejoin="round"/>';

  P.pharmacist_badge =
    '<rect x="44" y="24" width="112" height="106" rx="9" fill="#fbf7ec"/>' +
    '<rect x="44" y="24" width="112" height="26" rx="9" fill="#2f7d6a"/>' +
    '<rect x="44" y="40" width="112" height="10" fill="#2f7d6a"/>' +
    '<circle cx="78" cy="78" r="18" fill="#cfd7e0"/>' +
    '<path fill="#9fb0c0" d="M60 108c0-10 8-18 18-18s18 8 18 18z"/>' +
    '<g fill="#9fb6cc"><rect x="106" y="68" width="40" height="6"/>' +
    '<rect x="106" y="82" width="32" height="6"/></g>' +
    '<rect x="88" y="8" width="24" height="18" rx="4" fill="#9fb0c0"/>';

  P.fallback_prop =
    '<circle cx="100" cy="76" r="48" fill="#8fa9c4" opacity=".2"/>' +
    '<circle cx="100" cy="76" r="48" fill="none" stroke="#8fa9c4" stroke-width="5"/>' +
    '<path d="M100 52v34M100 98v3" stroke="#8fa9c4" stroke-width="7" stroke-linecap="round"/>';

  function svg(name, cls) {
    var body = P[name] || P.fallback_prop;
    return '<svg class="prop ' + (cls || '') + '" viewBox="0 0 200 150">' + body + '</svg>';
  }

  global.PROPS = P;
  global.prop = svg;
})(window);

/* ---- pharmacy units 2 to 5 ------------------------------------------
   This block only adds. It writes new keys into global.PROPS, which the
   block above has already created, so every lesson that rendered before
   it existed draws exactly the same pixels.

   Objects are viewBox 200x150 like the ones above, with a caption on the
   bottom line at y=142 and the picture kept inside x 10..190 so nothing
   is clipped at the card edge.                                         */
(function (global) {
  var P = global.PROPS;
  var PAPER = '#fbf7ec', PAPER_D = '#e6dfd0', RULE = '#9aa7b4', INK = '#2c3a47',
      GOOD = '#3fae8f', BAD = '#ef6e57', KEY = '#2f8f84', WARN = '#f5b942',
      SKIN = '#e0a878', SKIN_D = '#c98d5f';

  function cap(t) {
    return '<text x="100" y="143" text-anchor="middle" font-family="Inter,sans-serif" ' +
      'font-size="12" font-weight="700" fill="' + RULE + '">' + t + '</text>';
  }
  function lbl(x, y, t, s, c, anchor, w) {
    return '<text x="' + x + '" y="' + y + '" text-anchor="' + (anchor || 'middle') +
      '" font-family="Inter,sans-serif" font-size="' + s + '" font-weight="' + (w || 800) +
      '" fill="' + c + '">' + t + '</text>';
  }
  function sheet(x, y, w, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h +
      '" rx="5" fill="' + PAPER + '"/>';
  }
  function rule(x, y, w, c) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="5" rx="2" fill="' +
      (c || RULE) + '"/>';
  }
  function pill(x, y, w, h, t, s, bg) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' +
      (h / 2) + '" fill="' + bg + '"/>' +
      lbl(x + w / 2, y + h / 2 + s * 0.36, t, s, '#ffffff');
  }
  function num(cx, cy, n, c) {
    return '<circle cx="' + cx + '" cy="' + cy + '" r="13" fill="' + (c || KEY) + '"/>' +
      lbl(cx, cy + 5, n, 15, '#ffffff');
  }
  function tick(cx, cy, r, c) {
    return '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + (c || GOOD) + '"/>' +
      '<path d="M' + (cx - r * 0.42) + ' ' + cy + 'l' + (r * 0.32) + ' ' + (r * 0.34) + 'l' +
      (r * 0.56) + ' -' + (r * 0.62) + '" stroke="#ffffff" stroke-width="' + (r * 0.26) +
      '" fill="none" stroke-linecap="round" stroke-linejoin="round"/>';
  }
  function cross(cx, cy, r, c) {
    return '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + (c || BAD) + '"/>' +
      '<path d="M' + (cx - r * 0.38) + ' ' + (cy - r * 0.38) + 'l' + (r * 0.76) + ' ' + (r * 0.76) +
      'M' + (cx + r * 0.38) + ' ' + (cy - r * 0.38) + 'l-' + (r * 0.76) + ' ' + (r * 0.76) +
      '" stroke="#ffffff" stroke-width="' + (r * 0.26) + '" stroke-linecap="round"/>';
  }
  function head(cx, cy, r, f, h) {
    return '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + f + '"/>' +
      '<path fill="' + h + '" d="M' + (cx - r) + ' ' + (cy - r * 0.18) + 'a' + r + ' ' + r +
      ' 0 0 1 ' + (r * 2) + ' 0z"/>' +
      '<path fill="' + f + '" d="M' + (cx - r * 1.3) + ' ' + (cy + r * 2.5) + 'c0-' + (r * 1.2) +
      ' ' + (r * 0.5) + '-' + (r * 1.5) + ' ' + (r * 1.3) + '-' + (r * 1.5) + 's' + (r * 1.3) +
      ' ' + (r * 0.3) + ' ' + (r * 1.3) + ' ' + (r * 1.5) + 'z"/>';
  }
  function palm(x, y, s, f, d) {
    return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')">' +
      '<path fill="' + d + '" d="M-24 14h48v12h-48z"/>' +
      '<path fill="' + f + '" d="M-24-10c0-7 5-12 12-12h18c9 0 16 7 16 15v12c0 8-7 15-16 15h-18' +
      'c-7 0-12-5-12-12z"/>' +
      '<g fill="' + f + '"><rect x="-9" y="-34" width="9" height="16" rx="4"/>' +
      '<rect x="3" y="-37" width="9" height="19" rx="4"/>' +
      '<rect x="15" y="-33" width="9" height="15" rx="4"/></g>' +
      '</g>';
  }

  /* ---- unit 2: taking in a prescription ----------------------------- */

  P.no_date =
    sheet(42, 10, 116, 122) +
    '<path fill="' + PAPER_D + '" d="M47 10h106v14H47z" />' +
    lbl(56, 44, 'Date', 13, INK, 'start') +
    '<rect x="96" y="31" width="52" height="19" rx="4" fill="none" stroke="' + BAD +
    '" stroke-width="4" stroke-dasharray="7 6"/>' +
    rule(56, 66, 92) + rule(56, 82, 70) + rule(56, 98, 92) +
    '<path fill="none" stroke="#3f6f8c" stroke-width="4" stroke-linecap="round" ' +
    'd="M58 118c7-8 12 5 19-2s10 7 19-3"/>' +
    cross(158, 40, 14) +
    cap('no date on the paper');

  P.one_line_missing =
    sheet(30, 14, 140, 114) +
    rule(44, 32, 112) + rule(44, 50, 88) +
    '<rect x="42" y="64" width="116" height="20" rx="5" fill="' + BAD + '" opacity=".16"/>' +
    '<rect x="42" y="64" width="116" height="20" rx="5" fill="none" stroke="' + BAD +
    '" stroke-width="4" stroke-dasharray="7 6"/>' +
    rule(44, 96, 112) + rule(44, 112, 66) +
    cap('four lines, one of them blank');

  P.two_readings =
    '<path fill="none" stroke="#3f6f8c" stroke-width="5" stroke-linecap="round" ' +
    'd="M82 36c6-9 12 7 18-2s12 8 18-3"/>' +
    '<rect x="74" y="20" width="54" height="30" rx="6" fill="none" stroke="' + WARN +
    '" stroke-width="4"/>' +
    '<path d="M86 54L52 74M116 54l34 20" stroke="' + RULE +
    '" stroke-width="4" stroke-linecap="round"/>' +
    sheet(16, 76, 68, 38) + lbl(50, 102, '50 mg', 17, INK) +
    sheet(118, 76, 68, 38) + lbl(152, 102, '500 mg', 17, INK) +
    cap('one squiggle, two readings');

  P.third_reader =
    head(42, 44, 15, SKIN, '#3b3a42') +
    head(100, 44, 15, SKIN, '#6d4a2f') +
    '<circle cx="158" cy="44" r="20" fill="none" stroke="' + BAD + '" stroke-width="4"/>' +
    head(158, 44, 15, SKIN, '#8a6a4a') +
    lbl(42, 104, 'me', 13, RULE) + lbl(100, 104, 'patient', 13, RULE) +
    lbl(158, 104, 'at home', 13, BAD) +
    '<path d="M62 120h76" stroke="' + RULE + '" stroke-width="3" stroke-dasharray="6 5"/>' +
    cap('somebody else reads it later');

  P.prescriber_only =
    sheet(28, 16, 144, 102) +
    '<path fill="none" stroke="#3f6f8c" stroke-width="5" stroke-linecap="round" ' +
    'd="M46 58c9-12 16 7 25-2s14 9 25-4"/>' +
    rule(46, 72, 84) +
    '<circle cx="146" cy="48" r="22" fill="none" stroke="' + KEY + '" stroke-width="5"/>' +
    lbl(146, 54, 'Dr', 17, KEY) +
    '<rect x="60" y="84" width="34" height="26" rx="5" fill="' + KEY + '"/>' +
    '<path d="M70 84v-7a7 7 0 0 1 14 0v7" stroke="' + KEY +
    '" stroke-width="4" fill="none"/>' +
    '<circle cx="77" cy="96" r="4" fill="#ffffff"/>' +
    cap('only the writer may change it');

  P.honest_time =
    '<circle cx="50" cy="62" r="36" fill="#eef3f7" stroke="' + KEY + '" stroke-width="5"/>' +
    '<path d="M50 62V38M50 62l17 10" stroke="' + INK +
    '" stroke-width="5" stroke-linecap="round"/>' +
    tick(108, 42, 13) +
    lbl(156, 48, 'by 2 pm', 14, GOOD) +
    cross(108, 94, 13) +
    lbl(152, 100, 'soon', 15, RULE) +
    cap('a time, not a word');

  P.basket_note =
    '<path fill="#8fa9c4" d="M30 54h140l-14 62H44z"/>' +
    '<path fill="#7d95ae" d="M30 54h140v10H30z"/>' +
    '<g fill="#6f87a0"><rect x="56" y="64" width="6" height="46"/>' +
    '<rect x="97" y="64" width="6" height="46"/><rect x="138" y="64" width="6" height="46"/></g>' +
    sheet(58, 14, 84, 44) +
    rule(68, 26, 64, KEY) + rule(68, 38, 44, KEY) +
    '<path d="M100 58v-4" stroke="' + KEY + '" stroke-width="4"/>' +
    cap('four words in the basket');

  P.promise_handover =
    palm(50, 72, 1, SKIN, SKIN_D) +
    '<g transform="scale(-1 1) translate(-150 0)">' + palm(0, 72, 1, SKIN, SKIN_D) + '</g>' +
    '<circle cx="84" cy="55" r="13" fill="' + WARN + '"/>' +
    '<circle cx="84" cy="55" r="5" fill="#0d1b28"/>' +
    '<rect x="95" y="50" width="30" height="10" rx="3" fill="' + WARN + '"/>' +
    '<rect x="109" y="60" width="7" height="9" rx="2" fill="' + WARN + '"/>' +
    '<rect x="119" y="60" width="7" height="13" rx="2" fill="' + WARN + '"/>' +
    '<path d="M74 24h52" stroke="' + GOOD + '" stroke-width="4" stroke-linecap="round"/>' +
    lbl(100, 20, 'passes to you', 13, GOOD) +
    '<path d="M64 102h72" stroke="' + GOOD + '" stroke-width="4" stroke-linecap="round"/>' +
    lbl(100, 122, 'I accept it', 13, GOOD) +
    cap('said out loud, both halves');

  P.taxi_meter =
    '<rect x="42" y="38" width="116" height="66" rx="8" fill="#39434f"/>' +
    '<rect x="54" y="52" width="92" height="36" rx="5" fill="#101820"/>' +
    lbl(100, 80, '7.40', 25, '#f7d55a') +
    '<rect x="78" y="20" width="44" height="18" rx="6" fill="' + WARN + '"/>' +
    lbl(100, 34, 'TAXI', 12, '#39434f') +
    '<path d="M100 112v14" stroke="' + BAD + '" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M94 118l6-8 6 8" fill="' + BAD + '"/>' +
    cap('the meter is still running');

  P.we_said =
    '<path fill="' + PAPER + '" d="M18 20h100v48H18z"/>' +
    '<path fill="' + PAPER + '" d="M34 68l6 14 14-14z"/>' +
    lbl(68, 50, 'after four', 17, INK) +
    '<circle cx="152" cy="80" r="34" fill="#eef3f7" stroke="' + BAD + '" stroke-width="5"/>' +
    '<path d="M152 80V58M152 80l16 10" stroke="' + INK +
    '" stroke-width="5" stroke-linecap="round"/>' +
    lbl(152, 128, '4:10', 13, BAD) +
    cap('what we said, and the clock');

  /* ---- unit 3: what is written, and what is missing ----------------- */

  P.query_held =
    sheet(26, 16, 92, 72) +
    lbl(72, 62, '?', 38, KEY) +
    '<rect x="26" y="96" width="92" height="26" rx="6" fill="' + KEY + '"/>' +
    lbl(72, 114, 'held by —', 14, '#ffffff') +
    palm(154, 78, 0.8, SKIN, SKIN_D) +
    '<path d="M124 56h22" stroke="' + RULE + '" stroke-width="4" stroke-dasharray="6 5"/>' +
    cap('a name that is in the building');

  P.and_not_but =
    sheet(14, 18, 54, 34) + sheet(132, 18, 54, 34) +
    pill(76, 20, 48, 30, 'and', 16, GOOD) +
    '<path d="M68 35h8M124 35h8" stroke="' + GOOD + '" stroke-width="4"/>' +
    sheet(14, 72, 54, 34) + sheet(132, 72, 54, 34) +
    '<rect x="76" y="74" width="48" height="30" rx="15" fill="#e3e9ef"/>' +
    lbl(100, 95, 'but', 16, RULE) +
    '<path d="M78 89h44" stroke="' + BAD + '" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M68 89h8M124 89h8" stroke="' + RULE + '" stroke-width="4" stroke-dasharray="4 4"/>' +
    cap('and keeps it, but cancels it');

  P.channel_surgery =
    '<rect x="12" y="20" width="56" height="30" rx="6" fill="' + KEY + '"/>' +
    lbl(40, 40, 'surgery', 13, '#ffffff') +
    '<rect x="128" y="20" width="58" height="30" rx="6" fill="' + KEY + '"/>' +
    lbl(157, 40, 'pharmacy', 11, '#ffffff') +
    '<path d="M72 35h52" stroke="' + GOOD + '" stroke-width="5" stroke-linecap="round"/>' +
    '<path d="M118 29l8 6-8 6" fill="' + GOOD + '"/>' +
    tick(100, 15, 11) +
    '<rect x="12" y="78" width="56" height="30" rx="6" fill="#b9c6d2"/>' +
    lbl(40, 98, 'surgery', 13, '#ffffff') +
    '<rect x="78" y="78" width="44" height="30" rx="6" fill="#b9c6d2"/>' +
    lbl(100, 98, 'patient', 12, '#ffffff') +
    '<rect x="128" y="78" width="58" height="30" rx="6" fill="#b9c6d2"/>' +
    lbl(157, 98, 'pharmacy', 11, '#ffffff') +
    '<path d="M70 93h6M124 93h2" stroke="' + BAD + '" stroke-width="4"/>' +
    cross(100, 118, 12) +
    cap('not through the patient');

  P.safe_meanwhile =
    num(30, 36, '1') +
    sheet(50, 18, 80, 36) + rule(60, 34, 60, KEY) +
    tick(158, 36, 15) +
    num(30, 94, '2') +
    sheet(50, 76, 80, 36) + rule(60, 92, 60, RULE) +
    '<rect x="144" y="80" width="28" height="28" rx="6" fill="' + WARN + '"/>' +
    '<g fill="#8a6300"><rect x="152" y="86" width="5" height="16"/>' +
    '<rect x="161" y="86" width="5" height="16"/></g>' +
    cap('one goes now, one waits');

  P.as_practicable =
    '<circle cx="100" cy="62" r="44" fill="#eef3f7" stroke="' + BAD + '" stroke-width="5"/>' +
    '<circle cx="100" cy="62" r="5" fill="' + RULE + '"/>' +
    '<g fill="' + RULE + '"><rect x="97" y="22" width="6" height="8" rx="3"/>' +
    '<rect x="97" y="94" width="6" height="8" rx="3"/>' +
    '<rect x="60" y="59" width="8" height="6" rx="3"/>' +
    '<rect x="132" y="59" width="8" height="6" rx="3"/></g>' +
    lbl(100, 124, 'as soon as practicable', 13, BAD) +
    cap('a clock with no hands');

  /* ---- unit 4: the three questions ---------------------------------- */

  P.ten_years =
    '<rect x="20" y="30" width="72" height="76" rx="8" fill="' + PAPER + '"/>' +
    '<path fill="' + KEY + '" d="M20 38a8 8 0 0 1 8-8h56a8 8 0 0 1 8 8v12H20z"/>' +
    lbl(56, 82, '10', 34, INK) + lbl(56, 100, 'years', 12, RULE) +
    '<rect x="108" y="30" width="72" height="76" rx="8" fill="' + PAPER + '"/>' +
    '<g>' + rule(118, 48, 52) + rule(118, 62, 40) + rule(118, 76, 52) + rule(118, 90, 34) + '</g>' +
    '<path d="M92 68h12" stroke="' + RULE + '" stroke-width="4"/>' +
    lbl(100, 126, 'what I handed over', 12, RULE) +
    cap('ten years of record');

  P.three_questions =
    sheet(12, 24, 52, 74) + num(38, 44, '1') + rule(22, 68, 32) + rule(22, 80, 24) +
    sheet(74, 24, 52, 74) + num(100, 44, '2') + rule(84, 68, 32) + rule(84, 80, 24) +
    sheet(136, 24, 52, 74) + num(162, 44, '3') + rule(146, 68, 32) + rule(146, 80, 24) +
    lbl(38, 118, 'who for', 12, RULE) + lbl(100, 118, 'had it', 12, RULE) +
    lbl(162, 118, 'else?', 12, RULE) +
    cap('all three, every time');

  P.neighbour_gift =
    '<g fill="#b08968"><rect x="92" y="34" width="10" height="92"/>' +
    '<rect x="26" y="52" width="148" height="9"/><rect x="26" y="80" width="148" height="9"/></g>' +
    '<rect x="40" y="18" width="34" height="56" rx="6" fill="#8f6ad0"/>' +
    '<rect x="48" y="8" width="18" height="12" rx="3" fill="#6f4fb0"/>' +
    '<rect x="45" y="36" width="24" height="20" rx="3" fill="' + PAPER + '"/>' +
    palm(140, 48, 0.78, SKIN, SKIN_D) +
    '<path d="M126 26h-32" stroke="' + BAD + '" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M100 20l-8 6 8 6" fill="' + BAD + '"/>' +
    cap('over the fence, no record');

  P.both_true =
    '<path fill="' + PAPER + '" d="M12 16h82v44H12z"/>' +
    '<path fill="' + PAPER + '" d="M30 60l5 12 12-12z"/>' +
    lbl(53, 44, 'every day', 14, INK) +
    tick(104, 36, 12) +
    '<path fill="' + PAPER + '" d="M106 86h82v44h-82z"/>' +
    '<path fill="' + PAPER + '" d="M170 86l-5-12-12 12z"/>' +
    lbl(147, 114, 'I ran out', 14, INK) +
    tick(84, 108, 12) +
    '<path d="M96 60l-12 14 16 8-14 12" stroke="' + BAD +
    '" stroke-width="5" fill="none" stroke-linecap="round"/>' +
    cap('both said in good faith');

  P.ask_everybody =
    head(32, 72, 14, SKIN, '#3b3a42') +
    head(78, 72, 14, SKIN, '#6d4a2f') +
    head(124, 72, 14, SKIN, '#8a6a4a') +
    head(170, 72, 14, SKIN, '#2f2f38') +
    '<g>' + lbl(32, 36, '?', 24, KEY) + lbl(78, 36, '?', 24, KEY) +
    lbl(124, 36, '?', 24, KEY) + lbl(170, 36, '?', 24, KEY) + '</g>' +
    '<path d="M18 46h164" stroke="' + KEY + '" stroke-width="3" stroke-dasharray="6 5"/>' +
    cap('the same questions for all');

  P.answer_first =
    num(28, 36, '1') +
    '<rect x="48" y="16" width="86" height="40" rx="8" fill="' + GOOD + '"/>' +
    lbl(91, 46, 'Yes', 27, '#ffffff') +
    num(28, 94, '2', '#b9c6d2') +
    sheet(48, 72, 138, 44) +
    rule(60, 86, 112) + rule(60, 100, 82) +
    lbl(160, 42, 'first', 13, GOOD) +
    cap('the answer, then the reason');

  /* ---- unit 5: handing it over -------------------------------------- */

  P.yes_i_know =
    '<path fill="' + PAPER + '" d="M14 20h118v54H14z"/>' +
    '<path fill="' + PAPER + '" d="M36 74l6 14 14-14z"/>' +
    lbl(73, 44, 'yes, yes,', 16, INK) + lbl(73, 64, 'I know', 16, INK) +
    palm(160, 68, 0.82, SKIN, SKIN_D) +
    '<path d="M138 96h44" stroke="' + BAD + '" stroke-width="4" stroke-linecap="round"/>' +
    lbl(160, 122, 'please stop', 12, BAD) +
    cap('a polite way to say stop');

  P.read_together =
    head(30, 56, 15, SKIN, '#3b3a42') +
    head(170, 56, 15, SKIN, '#6d4a2f') +
    sheet(62, 18, 76, 94) +
    '<g fill="#c3ccd6"><rect x="70" y="30" width="60" height="4"/>' +
    '<rect x="70" y="40" width="48" height="4"/><rect x="70" y="70" width="60" height="4"/>' +
    '<rect x="70" y="80" width="40" height="4"/><rect x="70" y="90" width="60" height="4"/></g>' +
    '<rect x="66" y="50" width="68" height="14" rx="4" fill="' + WARN + '" opacity=".45"/>' +
    rule(70, 55, 60, KEY) +
    '<path d="M48 58h10M152 58h-10" stroke="' + KEY + '" stroke-width="4"/>' +
    cap('one line, read out loud');

  P.words_my_job =
    '<rect x="14" y="30" width="72" height="62" rx="6" fill="#4f7fb5"/>' +
    '<rect x="22" y="44" width="56" height="34" rx="4" fill="' + PAPER + '"/>' +
    '<g fill="#c3ccd6"><rect x="27" y="50" width="46" height="3"/>' +
    '<rect x="27" y="57" width="38" height="3"/><rect x="27" y="64" width="46" height="3"/>' +
    '<rect x="27" y="71" width="30" height="3"/></g>' +
    '<path d="M92 60h18" stroke="' + KEY + '" stroke-width="5" stroke-linecap="round"/>' +
    '<path d="M106 54l8 6-8 6" fill="' + KEY + '"/>' +
    '<path fill="' + PAPER + '" d="M118 24h68v62h-68z"/>' +
    '<path fill="' + PAPER + '" d="M130 86l5 12 12-12z"/>' +
    lbl(152, 48, 'an hour', 16, INK) + lbl(152, 70, 'before food', 14, KEY) +
    cap('box words, then my words');

  P.who_at_nine =
    '<circle cx="54" cy="58" r="38" fill="#eef3f7" stroke="' + KEY + '" stroke-width="5"/>' +
    '<path d="M54 58V32M54 58h18" stroke="' + INK +
    '" stroke-width="5" stroke-linecap="round"/>' +
    lbl(54, 114, '9 pm', 14, KEY) +
    '<path fill="#8fa9c4" d="M112 50h66v58h-66z"/>' +
    '<path fill="#7d95ae" d="M112 50h66v10h-66z"/>' +
    '<rect x="126" y="68" width="38" height="28" rx="4" fill="#101820"/>' +
    lbl(145, 92, '?', 22, BAD) +
    lbl(145, 124, 'who is there', 12, BAD) +
    cap('a name, or nobody');

  P.who_at_home =
    '<path fill="#8fa9c4" d="M100 20l72 48v62H28V68z"/>' +
    '<path fill="#7d95ae" d="M100 20l72 48H28z"/>' +
    '<rect x="62" y="86" width="32" height="44" rx="3" fill="#6f87a0"/>' +
    '<circle cx="88" cy="108" r="3" fill="' + PAPER + '"/>' +
    '<rect x="110" y="86" width="34" height="28" rx="3" fill="' + PAPER + '"/>' +
    lbl(127, 108, '?', 22, BAD) +
    cap('who is at home with her');

})(window);

/* ---- pharmacy units 6 to 10 -----------------------------------------
   This block only adds. It writes new keys into global.PROPS, which the
   blocks above have already created, so every lesson that rendered
   before it existed draws exactly the same pixels.

   Objects are viewBox 200x150, caption on the bottom line at y=143, the
   picture kept inside x 10..190 and y 10..134.                         */
(function (global) {
  var P = global.PROPS;
  var PAPER = '#fbf7ec', PAPER_D = '#e6dfd0', RULE = '#9aa7b4', INK = '#2c3a47',
      GOOD = '#3fae8f', BAD = '#ef6e57', KEY = '#2f8f84', WARN = '#f5b942',
      DARK = '#17293a', SKIN = '#e0a878';

  function cap(t) {
    return '<text x="100" y="143" text-anchor="middle" font-family="Inter,sans-serif" ' +
      'font-size="12" font-weight="700" fill="' + RULE + '">' + t + '</text>';
  }
  function lbl(x, y, t, s, c, anchor, w) {
    return '<text x="' + x + '" y="' + y + '" text-anchor="' + (anchor || 'middle') +
      '" font-family="Inter,sans-serif" font-size="' + s + '" font-weight="' + (w || 800) +
      '" fill="' + c + '">' + t + '</text>';
  }
  function sheet(x, y, w, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h +
      '" rx="5" fill="' + PAPER + '"/>';
  }
  function rule(x, y, w, c, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + (h || 5) +
      '" rx="2" fill="' + (c || RULE) + '"/>';
  }
  function pill(x, y, w, h, t, s, bg) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' +
      (h / 2) + '" fill="' + bg + '"/>' +
      lbl(x + w / 2, y + h / 2 + s * 0.36, t, s, '#ffffff');
  }
  function box(x, y, w, h, c, cd) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h +
      '" rx="4" fill="' + c + '"/>' +
      '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + Math.round(h * 0.3) +
      '" rx="4" fill="' + (cd || c) + '"/>';
  }
  function tick(x, y, s, c) {
    return '<path fill="none" stroke="' + (c || GOOD) + '" stroke-width="' + (s / 4) +
      '" stroke-linecap="round" stroke-linejoin="round" d="M' + (x - s / 2) + ' ' + y +
      'l' + (s / 3) + ' ' + (s / 3) + 'l' + (s * 0.66) + ' -' + (s * 0.8) + '"/>';
  }
  function cross(x, y, s, c) {
    return '<path fill="none" stroke="' + (c || BAD) + '" stroke-width="' + (s / 4) +
      '" stroke-linecap="round" d="M' + (x - s / 2) + ' ' + (y - s / 2) + 'l' + s + ' ' + s +
      'M' + (x + s / 2) + ' ' + (y - s / 2) + 'l-' + s + ' ' + s + '"/>';
  }

  /* ============================================ unit 6 - saying no ==== */

  /* the four parts of a refusal that works, stacked and numbered */
  P.four_part_no =
    sheet(16, 12, 168, 118) +
    pill(26, 20, 24, 18, '1', 12, BAD) + rule(58, 26, 86, INK) + rule(58, 34, 56, RULE, 4) +
    pill(26, 46, 24, 18, '2', 12, KEY) + rule(58, 52, 100, INK) + rule(58, 60, 44, RULE, 4) +
    pill(26, 72, 24, 18, '3', 12, KEY) + rule(58, 78, 72, INK) + rule(58, 86, 88, RULE, 4) +
    pill(26, 98, 24, 18, '4', 12, GOOD) + rule(58, 104, 92, GOOD) + rule(58, 112, 36, RULE, 4) +
    cap('no, reason, what instead, and a time');

  /* the door that is shut and the door that is open on Thursday */
  P.what_i_can_do =
    '<rect x="18" y="16" width="70" height="106" rx="4" fill="' + PAPER_D + '"/>' +
    '<rect x="26" y="24" width="54" height="90" rx="3" fill="#cbbfa9"/>' +
    cross(53, 68, 26, BAD) +
    '<rect x="112" y="16" width="70" height="106" rx="4" fill="' + KEY + '"/>' +
    '<rect x="120" y="24" width="54" height="90" rx="3" fill="' + PAPER + '"/>' +
    lbl(147, 62, 'Thu', 19, KEY) + lbl(147, 84, '2 pm', 15, GOOD) +
    '<circle cx="168" cy="70" r="4" fill="' + KEY + '"/>' +
    cap('not that — this, on Thursday');

  /* whose name is at the front of the sentence */
  P.rule_at_front =
    sheet(14, 22, 172, 96) +
    '<rect x="24" y="34" width="52" height="24" rx="5" fill="' + KEY + '"/>' +
    lbl(50, 51, 'I', 17, '#ffffff') +
    rule(84, 40, 86, INK) + rule(84, 50, 62, RULE, 4) +
    '<rect x="24" y="74" width="52" height="24" rx="5" fill="' + PAPER_D + '"/>' +
    lbl(50, 91, 'they', 13, RULE) +
    rule(84, 80, 86, PAPER_D) + rule(84, 90, 62, PAPER_D, 4) +
    cross(50, 86, 20, BAD) +
    cap('“I” at the front, not “they”');

  /* why today, when the box says the eleventh */
  P.why_today =
    '<rect x="22" y="18" width="156" height="104" rx="6" fill="' + PAPER + '"/>' +
    '<rect x="22" y="18" width="156" height="22" rx="6" fill="' + KEY + '"/>' +
    lbl(100, 34, 'due the 22nd', 13, '#ffffff') +
    '<g fill="' + PAPER_D + '">' +
    '<rect x="32" y="50" width="26" height="20" rx="3"/><rect x="64" y="50" width="26" height="20" rx="3"/>' +
    '<rect x="96" y="50" width="26" height="20" rx="3"/><rect x="128" y="50" width="26" height="20" rx="3"/>' +
    '<rect x="32" y="76" width="26" height="20" rx="3"/><rect x="96" y="76" width="26" height="20" rx="3"/>' +
    '<rect x="128" y="76" width="26" height="20" rx="3"/></g>' +
    '<rect x="64" y="76" width="26" height="20" rx="3" fill="' + WARN + '"/>' +
    lbl(77, 91, '11', 13, INK) +
    lbl(100, 116, 'eleven days early — why?', 12, BAD) +
    cap('a date, and a reason nobody asked for');

  /* it is a rule, not a judgement about you */
  P.not_a_test =
    sheet(20, 20, 160, 100) +
    '<rect x="32" y="32" width="54" height="36" rx="4" fill="' + PAPER_D + '"/>' +
    '<circle cx="59" cy="46" r="8" fill="' + SKIN + '"/>' +
    '<path fill="' + KEY + '" d="M47 64c2-9 6-12 12-12s10 3 12 12z"/>' +
    rule(98, 38, 62, INK) + rule(98, 48, 46, RULE, 4) + rule(98, 58, 54, RULE, 4) +
    '<rect x="32" y="78" width="136" height="30" rx="5" fill="' + KEY + '" opacity=".14"/>' +
    lbl(100, 98, 'everybody who looks under 25', 12, KEY) +
    cap('a rule for everybody, not a test of you');

  /* the question that collects a yes and tells you nothing */
  P.yes_no_trap =
    '<path fill="' + PAPER + '" d="M24 18h152v62H112l-18 18-4-18H24z"/>' +
    lbl(100, 46, 'All right?', 18, INK) +
    '<rect x="62" y="56" width="76" height="16" rx="8" fill="' + PAPER_D + '"/>' +
    lbl(100, 68, 'yes', 12, RULE) +
    '<path fill="' + DARK + '" d="M44 104h112c0 16-25 24-56 24s-56-8-56-24z"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M100 82v22"/><path fill="' + BAD + '" d="M100 112l-7-12h14z"/>' +
    cap('a yes that falls straight through');

  /* ============================================ unit 7 - out of stock = */

  /* two kinds of nothing, and they are not the same */
  P.which_nothing =
    box(18, 24, 74, 72, PAPER, PAPER_D) +
    lbl(55, 60, 'none', 15, WARN) + lbl(55, 78, 'today', 13, INK) +
    box(108, 24, 74, 72, PAPER, PAPER_D) +
    lbl(145, 60, 'none', 15, BAD) + lbl(145, 78, 'at all', 13, INK) +
    '<path fill="none" stroke="' + RULE + '" stroke-width="4" stroke-linecap="round" ' +
    'd="M100 14v96"/>' +
    lbl(55, 118, 'Thursday', 12, GOOD) + lbl(145, 118, 'discontinued', 12, BAD) +
    cap('which kind of nothing?');

  /* the same medicine in a different coat */
  P.different_coat =
    box(18, 22, 70, 74, '#4a7fb5', '#3a6694') +
    lbl(53, 50, 'Brand', 12, '#ffffff') +
    '<circle cx="53" cy="74" r="13" fill="' + PAPER + '"/>' +
    '<rect x="46" y="71" width="14" height="6" rx="3" fill="' + KEY + '"/>' +
    box(112, 22, 70, 74, '#b56a4a', '#94543a') +
    lbl(147, 50, 'Generic', 11, '#ffffff') +
    '<circle cx="147" cy="74" r="13" fill="' + PAPER + '"/>' +
    '<rect x="140" y="71" width="14" height="6" rx="3" fill="' + KEY + '"/>' +
    '<rect x="62" y="104" width="76" height="18" rx="9" fill="' + GOOD + '"/>' +
    lbl(100, 117, 'same inside', 11, '#ffffff') +
    cap('same medicine, different coat');

  /* telephone first, then send them */
  P.ring_first =
    '<rect x="16" y="40" width="58" height="58" rx="10" fill="' + KEY + '"/>' +
    '<path fill="#ffffff" d="M35 58c0-4 3-7 7-6l5 1c3 1 4 4 3 7l-2 4c4 6 7 9 13 12l4-2c3-1 6 0 7 3l1 5c1 4-2 7-6 7-15-1-32-17-32-31z"/>' +
    tick(45, 86, 0, GOOD) +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="6" stroke-linecap="round" ' +
    'd="M82 69h26"/><path fill="' + GOOD + '" d="M118 69l-14-8v16z"/>' +
    '<path fill="' + PAPER_D + '" d="M128 96h54V56l-27-18-27 18z"/>' +
    '<rect x="142" y="70" width="26" height="26" rx="3" fill="' + KEY + '"/>' +
    '<rect x="148" y="78" width="14" height="5" rx="2" fill="' + PAPER + '"/>' +
    '<rect x="152" y="74" width="6" height="13" rx="2" fill="' + PAPER + '"/>' +
    lbl(100, 122, 'never send before you ring', 12, KEY) +
    cap('ring first, then send');

  /* the shelf, and what is actually on it */
  P.on_the_shelf =
    '<rect x="16" y="22" width="168" height="90" rx="4" fill="#d9cfbb"/>' +
    '<rect x="16" y="64" width="168" height="7" fill="#b9ad95"/>' +
    '<rect x="16" y="105" width="168" height="7" fill="#b9ad95"/>' +
    '<g>' + box(26, 32, 30, 32, '#4a7fb5', '#3a6694') + '</g>' +
    '<g>' + box(62, 32, 30, 32, '#4a7fb5', '#3a6694') + '</g>' +
    '<rect x="98" y="32" width="30" height="32" rx="4" fill="none" stroke="' + BAD +
    '" stroke-width="4" stroke-dasharray="6 5"/>' +
    '<g>' + box(134, 32, 30, 32, '#b56a4a', '#94543a') + '</g>' +
    '<g>' + box(26, 73, 30, 32, '#7a9e58', '#5f7f42') + '</g>' +
    '<g>' + box(62, 73, 30, 32, '#7a9e58', '#5f7f42') + '</g>' +
    '<g>' + box(98, 73, 30, 32, '#7a9e58', '#5f7f42') + '</g>' +
    cap('what is really on the shelf');

  /* a name, a number and one action - the whole handover */
  P.name_number_action =
    sheet(18, 16, 164, 108) +
    '<rect x="18" y="16" width="164" height="18" rx="5" fill="' + KEY + '"/>' +
    lbl(100, 30, 'three lines', 12, '#ffffff') +
    '<circle cx="36" cy="52" r="7" fill="' + KEY + '"/>' + rule(50, 48, 118, INK) +
    lbl(50, 68, 'a name', 12, RULE, 'start', 700) +
    '<circle cx="36" cy="82" r="7" fill="' + KEY + '"/>' + rule(50, 78, 96, INK) +
    lbl(50, 98, 'a number', 12, RULE, 'start', 700) +
    '<circle cx="36" cy="112" r="7" fill="' + GOOD + '"/>' + rule(50, 108, 110, GOOD) +
    cap('a name, a number, one action');

  /* a box with nothing in it */
  P.zero_box =
    box(50, 20, 100, 92, PAPER, PAPER_D) +
    '<rect x="62" y="44" width="76" height="56" rx="4" fill="#efe7d6"/>' +
    lbl(100, 86, '0', 46, BAD) +
    lbl(100, 36, 'in stock', 12, RULE) +
    cap('none, here, today');

  /* the gap between what was promised and what is here */
  P.the_gap =
    '<rect x="14" y="56" width="62" height="40" rx="5" fill="' + KEY + '"/>' +
    lbl(45, 81, 'said', 14, '#ffffff') +
    '<rect x="124" y="56" width="62" height="40" rx="5" fill="' + PAPER_D + '"/>' +
    lbl(155, 81, 'here', 14, RULE) +
    '<rect x="80" y="50" width="40" height="52" rx="5" fill="none" stroke="' + BAD +
    '" stroke-width="4" stroke-dasharray="7 6"/>' +
    lbl(100, 82, '?', 26, BAD) +
    lbl(100, 124, 'nobody told her', 12, BAD) +
    cap('the gap nobody mentioned');

  /* the card you write the telephone number on */
  P.phone_card =
    sheet(20, 28, 160, 88) +
    '<rect x="20" y="28" width="160" height="20" rx="5" fill="' + KEY + '"/>' +
    lbl(100, 43, 'Millbrook Pharmacy', 11, '#ffffff') +
    '<path fill="' + KEY + '" d="M36 70c0-4 3-7 7-6l4 1c3 1 4 4 3 6l-2 4c3 5 6 7 11 10l3-2c3-1 5 0 6 3l1 4c1 3-2 6-5 6-13-1-28-14-28-26z"/>' +
    rule(78, 62, 90, INK) + rule(78, 72, 68, RULE, 4) +
    rule(36, 92, 132, PAPER_D) + rule(36, 102, 94, PAPER_D) +
    cap('the number, in her hand');

  /* ============================================ unit 8 - reactions ==== */

  /* two dates, one day apart */
  P.since_tuesday =
    '<rect x="16" y="52" width="168" height="6" rx="3" fill="' + RULE + '"/>' +
    '<circle cx="62" cy="55" r="11" fill="' + KEY + '"/>' +
    '<circle cx="134" cy="55" r="11" fill="' + BAD + '"/>' +
    lbl(62, 36, 'Mon', 13, KEY) + lbl(134, 36, 'Tue', 13, BAD) +
    lbl(62, 84, 'started', 12, INK) + lbl(62, 100, 'the tablets', 12, RULE) +
    lbl(134, 84, 'the rash', 12, INK) + lbl(134, 100, 'began', 12, RULE) +
    '<path fill="none" stroke="' + WARN + '" stroke-width="4" stroke-linecap="round" ' +
    'stroke-dasharray="6 5" d="M62 118h72"/>' +
    lbl(98, 134, 'one day', 11, WARN) +
    cap('when did it start?');

  /* the route: say it, and write it down */
  P.the_route =
    '<circle cx="34" cy="48" r="13" fill="' + KEY + '"/>' + lbl(34, 53, '1', 14, '#ffffff') +
    '<circle cx="100" cy="48" r="13" fill="' + KEY + '"/>' + lbl(100, 53, '2', 14, '#ffffff') +
    '<circle cx="166" cy="48" r="13" fill="' + GOOD + '"/>' + lbl(166, 53, '3', 14, '#ffffff') +
    '<path fill="none" stroke="' + RULE + '" stroke-width="4" stroke-linecap="round" ' +
    'd="M49 48h36M115 48h36"/>' +
    lbl(34, 80, 'ring at', 11, INK) + lbl(34, 94, 'two', 12, KEY) +
    lbl(100, 80, 'say the', 11, INK) + lbl(100, 94, 'words', 12, KEY) +
    lbl(166, 80, 'if no —', 11, INK) + lbl(166, 94, 'come back', 11, GOOD) +
    '<rect x="20" y="106" width="160" height="20" rx="5" fill="' + PAPER + '"/>' +
    rule(28, 114, 144, PAPER_D) +
    cap('the route, said and written');

  /* the net under the whole conversation */
  P.safety_net =
    '<circle cx="100" cy="34" r="13" fill="' + BAD + '"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="4" stroke-linecap="round" ' +
    'stroke-dasharray="5 6" d="M100 50v22"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M22 80c26 26 130 26 156 0"/>' +
    '<g fill="none" stroke="' + GOOD + '" stroke-width="3" opacity=".75">' +
    '<path d="M44 85c18 14 94 14 112 0"/><path d="M62 92c12 10 64 10 76 0"/>' +
    '<path d="M52 82v9M76 88v10M100 90v12M124 88v10M148 82v9"/></g>' +
    lbl(100, 122, 'if it gets worse, do not wait', 12, GOOD) +
    cap('the safety net');

  /* the yellow card: suspected, not proved */
  P.suspected_card =
    '<rect x="26" y="18" width="148" height="104" rx="6" fill="' + WARN + '"/>' +
    '<rect x="36" y="30" width="128" height="80" rx="4" fill="' + PAPER + '"/>' +
    lbl(100, 52, 'SUSPECTED', 16, BAD) +
    rule(48, 64, 104, PAPER_D) + rule(48, 76, 78, PAPER_D) +
    '<rect x="48" y="88" width="48" height="14" rx="3" fill="none" stroke="' + RULE +
    '" stroke-width="2" stroke-dasharray="4 4"/>' +
    '<rect x="104" y="88" width="48" height="14" rx="3" fill="none" stroke="' + RULE +
    '" stroke-width="2" stroke-dasharray="4 4"/>' +
    cap('might have — not did');

  /* ============================================ unit 9 - repeats ====== */

  /* the drawer at home, full of what nobody uses */
  P.drawer_84 =
    '<path fill="#b9ad95" d="M16 44h168v72H16z"/>' +
    '<path fill="#d9cfbb" d="M16 44l18-16h132l18 16z"/>' +
    '<g>' + box(28, 52, 32, 30, '#4a7fb5', '#3a6694') + '</g>' +
    '<g>' + box(66, 52, 32, 30, '#b56a4a', '#94543a') + '</g>' +
    '<g>' + box(104, 52, 32, 30, '#4a7fb5', '#3a6694') + '</g>' +
    '<g>' + box(142, 52, 32, 30, '#7a9e58', '#5f7f42') + '</g>' +
    '<g>' + box(44, 86, 32, 26, '#4a7fb5', '#3a6694') + '</g>' +
    '<g>' + box(84, 86, 32, 26, '#4a7fb5', '#3a6694') + '</g>' +
    '<g>' + box(124, 86, 32, 26, '#b56a4a', '#94543a') + '</g>' +
    '<rect x="62" y="116" width="76" height="20" rx="10" fill="' + BAD + '"/>' +
    lbl(100, 131, '84 unopened', 12, '#ffffff') +
    cap('the drawer at home');

  /* the question that asks for a number */
  P.how_many_left =
    '<path fill="' + PAPER + '" d="M20 16h160v70H112l-18 18-4-18H20z"/>' +
    lbl(100, 44, 'How many', 17, INK) +
    lbl(100, 68, 'have you got left?', 14, KEY) +
    '<rect x="36" y="112" width="40" height="24" rx="5" fill="' + PAPER_D + '"/>' +
    lbl(56, 130, 'yes', 12, RULE) + cross(56, 124, 18, BAD) +
    '<rect x="124" y="112" width="40" height="24" rx="5" fill="' + GOOD + '"/>' +
    lbl(144, 131, '7', 16, '#ffffff') +
    cap('a number, not a yes');

  /* the patient who is never in the room */
  P.not_in_room =
    '<path fill="#b9ad95" d="M24 108h152v8H24z"/>' +
    '<circle cx="62" cy="48" r="15" fill="' + SKIN + '"/>' +
    '<path fill="' + KEY + '" d="M36 108c3-22 12-30 26-30s23 8 26 30z"/>' +
    lbl(62, 128, 'the daughter', 11, KEY) +
    '<g fill="none" stroke="' + RULE + '" stroke-width="4" stroke-dasharray="7 6">' +
    '<circle cx="140" cy="48" r="15"/>' +
    '<path d="M114 106c3-22 12-30 26-30s23 8 26 30"/></g>' +
    lbl(140, 128, 'the patient', 11, RULE) +
    cap('the person who is not here');

  /* eleven items, five of them new since 2018 */
  P.eleven_items =
    sheet(30, 12, 140, 118) +
    '<g fill="' + INK + '">' +
    '<rect x="42" y="24" width="92" height="5" rx="2"/><rect x="42" y="36" width="104" height="5" rx="2"/>' +
    '<rect x="42" y="48" width="86" height="5" rx="2"/><rect x="42" y="60" width="98" height="5" rx="2"/>' +
    '<rect x="42" y="72" width="80" height="5" rx="2"/></g>' +
    '<g fill="' + BAD + '">' +
    '<rect x="42" y="84" width="100" height="5" rx="2"/><rect x="42" y="96" width="88" height="5" rx="2"/>' +
    '<rect x="42" y="108" width="94" height="5" rx="2"/></g>' +
    '<rect x="128" y="14" width="40" height="22" rx="11" fill="' + BAD + '"/>' +
    lbl(148, 30, '11', 14, '#ffffff') +
    cap('five in 2018, eleven now');

  /* the seven-day box, and the evenings that are not empty */
  P.blister_box =
    '<rect x="14" y="40" width="172" height="70" rx="6" fill="#dcd3c0"/>' +
    '<g fill="' + PAPER + '">' +
    '<rect x="22" y="48" width="36" height="24" rx="3"/><rect x="62" y="48" width="36" height="24" rx="3"/>' +
    '<rect x="102" y="48" width="36" height="24" rx="3"/><rect x="142" y="48" width="36" height="24" rx="3"/>' +
    '<rect x="22" y="78" width="36" height="24" rx="3"/><rect x="62" y="78" width="36" height="24" rx="3"/>' +
    '<rect x="102" y="78" width="36" height="24" rx="3"/><rect x="142" y="78" width="36" height="24" rx="3"/></g>' +
    '<g fill="' + BAD + '">' +
    '<circle cx="80" cy="90" r="7"/><circle cx="120" cy="90" r="7"/><circle cx="160" cy="90" r="7"/></g>' +
    lbl(100, 32, 'morning · empty', 11, GOOD) +
    lbl(100, 124, 'evening · not empty', 11, BAD) +
    cap('who fills the box?');

  /* taking one off the list, on purpose */
  P.deprescribe =
    sheet(26, 14, 148, 112) +
    '<g fill="' + INK + '">' +
    '<rect x="40" y="28" width="90" height="5" rx="2"/><rect x="40" y="42" width="102" height="5" rx="2"/>' +
    '<rect x="40" y="84" width="88" height="5" rx="2"/><rect x="40" y="98" width="96" height="5" rx="2"/></g>' +
    '<rect x="40" y="58" width="100" height="5" rx="2" fill="' + RULE + '" opacity=".4"/>' +
    '<rect x="34" y="52" width="112" height="18" rx="4" fill="' + GOOD + '" opacity=".12"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="4" stroke-linecap="round" ' +
    'd="M34 61h112"/>' +
    '<path fill="none" stroke="' + KEY + '" stroke-width="4" stroke-linecap="round" ' +
    'd="M152 50l18 22M152 72l18-22"/>' +
    '<circle cx="152" cy="48" r="5" fill="none" stroke="' + KEY + '" stroke-width="3"/>' +
    '<circle cx="152" cy="74" r="5" fill="none" stroke="' + KEY + '" stroke-width="3"/>' +
    cap('one off, on purpose, with a plan');

  /* ============================================ unit 10 - afterwards == */

  /* the apology with an excuse inside it */
  P.apology_excuse =
    '<path fill="' + PAPER + '" d="M18 18h164v58H112l-18 18-4-18H18z"/>' +
    lbl(66, 52, 'I am sorry', 17, INK) +
    '<rect x="120" y="34" width="50" height="26" rx="5" fill="' + BAD + '"/>' +
    lbl(145, 54, 'but', 15, '#ffffff') +
    '<path fill="none" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M26 56h88"/>' +
    '<rect x="30" y="100" width="140" height="22" rx="5" fill="' + PAPER_D + '"/>' +
    lbl(100, 115, 'we are two staff down', 12, RULE) +
    cap('“but” takes the sorry back');

  /* three sentences, in order, nothing else */
  P.three_sentences =
    pill(20, 20, 160, 28, 'I am sorry.', 14, KEY) +
    pill(20, 58, 160, 28, 'This is what happened.', 13, KEY) +
    pill(20, 96, 160, 28, 'This is what I am doing.', 13, GOOD) +
    cap('three sentences, in that order');

  /* the error that was caught before the counter */
  P.near_miss =
    '<g>' + box(16, 48, 54, 56, '#b56a4a', '#94543a') + '</g>' +
    lbl(43, 90, '5 mg', 12, '#ffffff') +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="7" stroke-linecap="round" ' +
    'd="M92 28v96"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M72 76h12"/><path fill="' + BAD + '" d="M88 76l-12-7v14z"/>' +
    '<path fill="' + PAPER_D + '" d="M116 56h62v58h-62z"/>' +
    '<path fill="' + PAPER + '" d="M116 56l31-14 31 14z"/>' +
    lbl(147, 92, 'the bag', 12, RULE) +
    tick(104, 40, 18, GOOD) +
    lbl(100, 136, 'caught at the final check', 11, GOOD) +
    cap('a near miss');

  /* the book with no names in it */
  P.no_blame =
    sheet(20, 16, 160, 106) +
    '<rect x="20" y="16" width="160" height="20" rx="5" fill="' + DARK + '"/>' +
    lbl(100, 31, 'what happened', 12, '#ffffff') +
    '<rect x="32" y="46" width="60" height="18" rx="4" fill="' + PAPER_D + '"/>' +
    lbl(62, 60, 'name', 11, RULE) + cross(62, 55, 20, BAD) +
    rule(100, 52, 68, PAPER_D) +
    '<g fill="' + INK + '">' +
    '<rect x="32" y="76" width="42" height="5" rx="2"/><rect x="84" y="76" width="84" height="5" rx="2"/>' +
    '<rect x="32" y="92" width="42" height="5" rx="2"/><rect x="84" y="92" width="72" height="5" rx="2"/>' +
    '<rect x="32" y="108" width="42" height="5" rx="2"/><rect x="84" y="108" width="80" height="5" rx="2"/></g>' +
    cap('the date and the two things — no name');

  /* the first ten minutes decide everything after */
  P.first_ten =
    '<circle cx="100" cy="68" r="52" fill="' + PAPER + '"/>' +
    '<circle cx="100" cy="68" r="52" fill="none" stroke="' + PAPER_D + '" stroke-width="6"/>' +
    '<path fill="' + GOOD + '" opacity=".35" d="M100 68V16a52 52 0 0 1 30 10z"/>' +
    '<path fill="none" stroke="' + INK + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M100 68V30"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M100 68l26 14"/>' +
    '<circle cx="100" cy="68" r="6" fill="' + INK + '"/>' +
    lbl(142, 34, '10', 16, GOOD) +
    lbl(100, 134, 'the first ten minutes', 12, KEY) +
    cap('the first ten minutes');

  /* box and label, checked against each other */
  P.double_check =
    '<g>' + box(20, 32, 72, 76, '#4a7fb5', '#3a6694') + '</g>' +
    lbl(56, 76, '10 mg', 13, '#ffffff') + tick(56, 98, 18, GOOD) +
    sheet(108, 32, 72, 76) +
    lbl(144, 62, '10 mg', 13, INK) + rule(118, 72, 52, PAPER_D) + rule(118, 82, 38, PAPER_D) +
    tick(144, 100, 18, GOOD) +
    '<path fill="none" stroke="' + KEY + '" stroke-width="4" stroke-linecap="round" ' +
    'stroke-dasharray="6 5" d="M94 70h12"/>' +
    cap('the box against the label');

  /* returned medicine: destroyed, all of it */
  P.bin_waste =
    '<path fill="#7f8c99" d="M46 46h108l-10 80H56z"/>' +
    '<rect x="38" y="34" width="124" height="14" rx="5" fill="#64717d"/>' +
    '<g fill="' + PAPER_D + '" opacity=".9">' +
    '<rect x="62" y="60" width="24" height="18" rx="3"/><rect x="94" y="66" width="24" height="18" rx="3"/>' +
    '<rect x="74" y="88" width="24" height="18" rx="3"/><rect x="106" y="92" width="24" height="18" rx="3"/></g>' +
    '<g fill="' + BAD + '"><circle cx="70" cy="26" r="7"/><circle cx="100" cy="18" r="7"/>' +
    '<circle cx="130" cy="26" r="7"/></g>' +
    lbl(100, 138, 'destroyed, by law', 11, BAD) +
    cap('it cannot be reused');

})(window);

/* ---- dentistry units 6 to 10 ----------------------------------------
   Additive only. New keys into global.PROPS, which earlier blocks have
   already created, so every lesson that rendered before this block
   existed still draws exactly the same pixels.

   viewBox 200x150, caption on the bottom line at y=143, picture inside
   x 10..190 and y 10..134.                                             */
(function (global) {
  var P = global.PROPS;
  var PAPER = '#fbf7ec', PAPER_D = '#e6dfd0', RULE = '#9aa7b4', INK = '#2c3a47',
      GOOD = '#3fae8f', BAD = '#ef6e57', KEY = '#2f8f84', WARN = '#f5b942',
      DARK = '#17293a', ENAMEL = '#f4f1e8', ENAMEL_D = '#d9d4c4', GUM = '#e89a9a';

  function cap(t) {
    return '<text x="100" y="143" text-anchor="middle" font-family="Inter,sans-serif" ' +
      'font-size="12" font-weight="700" fill="' + RULE + '">' + t + '</text>';
  }
  function lbl(x, y, t, s, c, anchor, w) {
    return '<text x="' + x + '" y="' + y + '" text-anchor="' + (anchor || 'middle') +
      '" font-family="Inter,sans-serif" font-size="' + s + '" font-weight="' + (w || 800) +
      '" fill="' + c + '">' + t + '</text>';
  }
  function sheet(x, y, w, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h +
      '" rx="5" fill="' + PAPER + '"/>';
  }
  function rule(x, y, w, c, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + (h || 5) +
      '" rx="2" fill="' + (c || RULE) + '"/>';
  }
  function pill(x, y, w, h, t, s, bg) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' +
      (h / 2) + '" fill="' + bg + '"/>' +
      lbl(x + w / 2, y + h / 2 + s * 0.36, t, s, '#ffffff');
  }
  function tick(x, y, s, c) {
    return '<path fill="none" stroke="' + (c || GOOD) + '" stroke-width="' + (s / 4) +
      '" stroke-linecap="round" stroke-linejoin="round" d="M' + (x - s / 2) + ' ' + y +
      'l' + (s / 3) + ' ' + (s / 3) + 'l' + (s * 0.66) + ' -' + (s * 0.8) + '"/>';
  }
  function cross(x, y, s, c) {
    return '<path fill="none" stroke="' + (c || BAD) + '" stroke-width="' + (s / 4) +
      '" stroke-linecap="round" d="M' + (x - s / 2) + ' ' + (y - s / 2) + 'l' + s + ' ' + s +
      'M' + (x + s / 2) + ' ' + (y - s / 2) + 'l-' + s + ' ' + s + '"/>';
  }
  /* a molar seen from the front: crown, two roots */
  function tooth(x, y, s, c, cd) {
    var w = s, h = s * 0.95;
    return '<path fill="' + (c || ENAMEL) + '" d="M' + (x - w / 2) + ' ' + (y - h / 2) +
      'q0 -' + (h * 0.28) + ' ' + (w / 2) + ' -' + (h * 0.28) +
      'q' + (w / 2) + ' 0 ' + (w / 2) + ' ' + (h * 0.28) +
      'l-' + (w * 0.1) + ' ' + (h * 0.6) +
      'q-' + (w * 0.06) + ' ' + (h * 0.4) + ' -' + (w * 0.2) + ' ' + (h * 0.4) +
      'q-' + (w * 0.12) + ' 0 -' + (w * 0.16) + ' -' + (h * 0.34) +
      'l-' + (w * 0.08) + ' 0' +
      'q-' + (w * 0.04) + ' ' + (h * 0.34) + ' -' + (w * 0.16) + ' ' + (h * 0.34) +
      'q-' + (w * 0.14) + ' 0 -' + (w * 0.2) + ' -' + (h * 0.4) + 'z"/>' +
      '<path fill="' + (cd || ENAMEL_D) + '" d="M' + (x - w / 2) + ' ' + (y - h / 2) +
      'q0 -' + (h * 0.28) + ' ' + (w / 2) + ' -' + (h * 0.28) +
      'q' + (w / 2) + ' 0 ' + (w / 2) + ' ' + (h * 0.28) +
      'l-' + (w * 0.04) + ' ' + (h * 0.22) + 'l-' + (w * 0.92) + ' 0z"/>';
  }
  /* a dental chair in profile: base, seat, back at an angle */
  function chair(x, y, s, back) {
    var ang = back ? -28 : -82;
    return '<rect x="' + (x - s * 0.1) + '" y="' + (y) + '" width="' + (s * 0.2) +
      '" height="' + (s * 0.3) + '" rx="3" fill="' + DARK + '"/>' +
      '<rect x="' + (x - s * 0.34) + '" y="' + (y + s * 0.3) + '" width="' + (s * 0.68) +
      '" height="' + (s * 0.1) + '" rx="4" fill="' + DARK + '"/>' +
      '<rect x="' + (x - s * 0.42) + '" y="' + (y - s * 0.12) + '" width="' + (s * 0.84) +
      '" height="' + (s * 0.16) + '" rx="6" fill="' + KEY + '"/>' +
      '<g transform="translate(' + (x + s * 0.36) + ',' + (y - s * 0.06) + ') rotate(' +
      ang + ')"><rect x="0" y="-' + (s * 0.08) + '" width="' + (s * 0.72) + '" height="' +
      (s * 0.16) + '" rx="6" fill="' + KEY + '"/></g>';
  }

  /* ====================================== unit 6 - the price first ==== */

  /* a written estimate handed over before anything starts */
  P.estimate_card =
    sheet(20, 14, 160, 104) +
    rule(32, 26, 74, INK) +
    rule(32, 40, 62, RULE, 4) + lbl(168, 45, '£', 15, INK, 'end') +
    rule(32, 54, 80, RULE, 4) + lbl(168, 59, '£', 15, INK, 'end') +
    rule(32, 68, 56, RULE, 4) + lbl(168, 73, '£', 15, INK, 'end') +
    rule(32, 84, 136, INK, 3) +
    lbl(36, 104, 'TOTAL', 13, RULE, 'start') +
    '<rect x="104" y="90" width="64" height="20" rx="5" fill="' + KEY + '"/>' +
    lbl(136, 105, '£  £  £', 13, '#ffffff') +
    cap('in writing, first');

  /* the number said while the chair is still upright */
  P.chair_up_money =
    chair(78, 56, 92, false) +
    '<circle cx="146" cy="44" r="25" fill="' + WARN + '"/>' +
    lbl(146, 52, '£', 26, DARK) +
    tick(60, 112, 18, GOOD) +
    lbl(118, 118, 'chair still up', 13, KEY) +
    cap('say it sitting up');

  /* the patient repeating the number back */
  P.say_it_back =
    '<circle cx="54" cy="52" r="20" fill="' + KEY + '"/>' +
    '<path fill="' + KEY + '" d="M74 46h50a7 7 0 0 1 7 7v16a7 7 0 0 1 -7 7H92l-10 9v-9h-8a7 7 0 0 1 -7 -7V53a7 7 0 0 1 7 -7z"/>' +
    lbl(107, 67, '£ ?', 15, '#ffffff') +
    '<path fill="' + GOOD + '" d="M126 92h50a7 7 0 0 1 7 7v16a7 7 0 0 1 -7 7h-32l-10 9v-9h-8a7 7 0 0 1 -7 -7V99a7 7 0 0 1 7 -7z"/>' +
    lbl(151, 113, '£ !', 15, '#ffffff') +
    cap('they say the number');

  /* two columns: on the plan, and not on the plan */
  P.plan_or_private =
    sheet(14, 14, 84, 104) + sheet(102, 14, 84, 104) +
    '<rect x="14" y="14" width="84" height="22" rx="5" fill="' + GOOD + '"/>' +
    lbl(56, 30, 'ON PLAN', 12, '#ffffff') +
    '<rect x="102" y="14" width="84" height="22" rx="5" fill="' + WARN + '"/>' +
    lbl(144, 30, 'PRIVATE', 12, DARK) +
    rule(26, 48, 58, RULE, 4) + rule(26, 62, 44, RULE, 4) + rule(26, 76, 52, RULE, 4) +
    tick(40, 100, 16, GOOD) +
    rule(114, 48, 58, RULE, 4) + rule(114, 62, 48, RULE, 4) +
    lbl(144, 104, '£', 20, BAD) +
    cap('which column');

  /* ==================================== unit 7 - the word for pain ==== */

  /* sharp against an ache: a spike and a slow wave */
  P.sharp_or_ache =
    sheet(14, 14, 84, 104) + sheet(102, 14, 84, 104) +
    lbl(56, 32, 'SHARP', 13, BAD) +
    '<path fill="none" stroke="' + BAD + '" stroke-width="4" stroke-linejoin="round" ' +
    'd="M24 94l10 0l8 -46l9 46l8 -28l9 28l8 0"/>' +
    lbl(56, 112, 'seconds', 11, RULE, 'middle', 700) +
    lbl(144, 32, 'ACHE', 13, KEY) +
    '<path fill="none" stroke="' + KEY + '" stroke-width="4" stroke-linecap="round" ' +
    'd="M112 80q16 -22 32 0q16 22 32 0"/>' +
    lbl(144, 112, 'hours', 11, RULE, 'middle', 700) +
    cap('sharp, or an ache');

  /* a nought to ten scale with four marked */
  P.ten_scale =
    rule(16, 70, 168, PAPER_D, 10) +
    '<rect x="16" y="70" width="67" height="10" rx="5" fill="' + WARN + '"/>' +
    '<circle cx="83" cy="75" r="14" fill="' + BAD + '"/>' +
    lbl(83, 81, '4', 16, '#ffffff') +
    lbl(18, 54, '0', 13, RULE, 'start') + lbl(182, 54, '10', 13, RULE, 'end') +
    lbl(100, 110, 'four out of ten', 14, INK) +
    cap('a number, not a word');

  /* woke at three: a clock in the dark */
  P.woke_at_three =
    '<rect x="14" y="14" width="172" height="104" rx="8" fill="' + DARK + '"/>' +
    '<circle cx="70" cy="64" r="30" fill="none" stroke="' + PAPER + '" stroke-width="5"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M70 64l0 -18M70 64l17 0"/>' +
    lbl(142, 56, '3 a.m.', 20, WARN) +
    lbl(142, 80, 'nine nights', 12, PAPER, 'middle', 700) +
    cap('does it wake you');

  /* a history line: weeks along the bottom, pain marked on it */
  P.history_line =
    rule(18, 92, 164, RULE, 4) +
    '<circle cx="34" cy="94" r="6" fill="' + GOOD + '"/>' +
    '<circle cx="76" cy="94" r="6" fill="' + WARN + '"/>' +
    '<circle cx="118" cy="94" r="6" fill="' + BAD + '"/>' +
    '<circle cx="164" cy="94" r="9" fill="' + BAD + '"/>' +
    rule(32, 70, 5, GOOD, 20) + rule(74, 54, 5, WARN, 36) +
    rule(116, 38, 5, BAD, 52) + rule(161, 24, 7, BAD, 66) +
    lbl(34, 112, 'wk 1', 10, RULE, 'middle', 700) +
    lbl(164, 112, 'wk 9', 10, RULE, 'middle', 700) +
    cap('how long, and worse');

  /* ==================================== unit 8 - the child in chair ==== */

  /* show it on the hand before the mouth */
  P.hand_first =
    '<path fill="#e8b48a" d="M58 118V72q0 -10 9 -10t9 10v-20q0 -10 9 -10t9 10v-6q0 -10 9 -10' +
    't9 10v8q0 -9 9 -9t9 9v46q0 18 -18 18z"/>' +
    '<rect x="26" y="40" width="22" height="46" rx="8" fill="' + KEY + '"/>' +
    '<rect x="32" y="84" width="10" height="20" rx="4" fill="' + RULE + '"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="4" stroke-linecap="round" ' +
    'stroke-dasharray="5 6" d="M52 96q14 -14 30 -12"/>' +
    lbl(120, 32, 'hand', 14, KEY) +
    cap('on the hand first');

  /* counting to twenty out loud */
  P.count_twenty =
    '<circle cx="100" cy="64" r="44" fill="none" stroke="' + PAPER_D + '" stroke-width="10"/>' +
    '<path fill="none" stroke="' + KEY + '" stroke-width="10" stroke-linecap="round" ' +
    'd="M100 20a44 44 0 0 1 38 66"/>' +
    lbl(100, 72, '20', 30, INK) +
    lbl(100, 120, 'out loud, together', 13, KEY) +
    cap('count to twenty');

  /* the hands tell you, not the words */
  P.tight_hands =
    '<path fill="#e8b48a" d="M48 108V58q0 -11 11 -11t11 11v38z"/>' +
    '<path fill="#e8b48a" d="M130 108V58q0 -11 11 -11t11 11v38z"/>' +
    '<rect x="42" y="92" width="34" height="26" rx="10" fill="#e8b48a"/>' +
    '<rect x="124" y="92" width="34" height="26" rx="10" fill="#e8b48a"/>' +
    '<rect x="80" y="86" width="40" height="32" rx="8" fill="' + KEY + '"/>' +
    '<path fill="none" stroke="' + BAD + '" stroke-width="4" stroke-linecap="round" ' +
    'd="M58 42l0 -10M100 36l0 -12M142 42l0 -10"/>' +
    lbl(100, 68, '"fine"', 18, BAD) +
    cross(100, 68, 34, BAD) +
    cap('watch the hands');

  /* where the parent sits: in view, not behind */
  P.where_you_sit =
    chair(72, 50, 86, true) +
    '<circle cx="150" cy="44" r="15" fill="' + GOOD + '"/>' +
    tick(150, 44, 14, '#ffffff') +
    lbl(150, 74, 'in view', 12, GOOD) +
    '<circle cx="40" cy="108" r="13" fill="' + BAD + '"/>' +
    cross(40, 108, 12, '#ffffff') +
    lbl(90, 124, 'not behind the head', 12, BAD) +
    cap('where you sit');

  /* ==================================== unit 9 - afterwards ========== */

  /* three things on a card, and only three */
  P.three_on_card =
    sheet(20, 16, 160, 100) +
    pill(32, 26, 22, 18, '1', 12, KEY) + rule(62, 32, 92, INK) +
    pill(32, 52, 22, 18, '2', 12, KEY) + rule(62, 58, 76, INK) +
    lbl(146, 65, '2 p.m.', 12, BAD, 'end') +
    pill(32, 78, 22, 18, '3', 12, KEY) + rule(62, 84, 84, INK) +
    lbl(100, 110, 'three — not nine', 12, RULE, 'middle', 700) +
    cap('three, in the chair');

  /* the clot: do not rinse */
  P.the_clot =
    tooth(62, 62, 46, ENAMEL, ENAMEL_D) +
    '<path fill="' + GUM + '" d="M30 86h66q4 0 4 6v14H26z"/>' +
    '<circle cx="138" cy="66" r="24" fill="' + BAD + '"/>' +
    '<circle cx="138" cy="66" r="12" fill="' + DARK + '" opacity="0.25"/>' +
    '<path fill="none" stroke="' + KEY + '" stroke-width="5" stroke-linecap="round" ' +
    'd="M166 36q10 14 0 28"/>' +
    cross(138, 110, 18, BAD) +
    lbl(100, 128, 'do not rinse', 12, BAD) +
    cap('leave it alone');

  /* three reasons to ring us */
  P.ring_us_three =
    '<circle cx="46" cy="64" r="26" fill="' + KEY + '"/>' +
    '<path fill="#ffffff" d="M36 50a4 4 0 0 1 6 0l5 6a4 4 0 0 1 -1 5l-3 2q3 7 9 12l2 -3a4 4 0 0 1 5 -1l6 5a4 4 0 0 1 0 6q-5 5 -12 2q-11 -5 -17 -17q-3 -7 0 -12z"/>' +
    pill(84, 24, 96, 20, 'bleeding again', 11, BAD) +
    pill(84, 52, 96, 20, 'swelling, day 3', 11, BAD) +
    pill(84, 80, 96, 20, 'pain getting worse', 11, BAD) +
    lbl(100, 124, 'any one of these', 12, RULE, 'middle', 700) +
    cap('ring us if…');

  /* ==================================== unit 10 - when it goes wrong = */

  /* upper right against upper left, and the chart is reversed */
  P.upper_lr =
    sheet(14, 14, 172, 86) +
    rule(100, 22, 3, RULE, 70) + rule(22, 56, 156, RULE, 3) +
    lbl(58, 36, 'UR', 18, GOOD) + lbl(142, 36, 'UL', 18, BAD) +
    lbl(58, 84, 'LR', 15, RULE) + lbl(142, 84, 'LL', 15, RULE) +
    tooth(58, 46, 22, ENAMEL, ENAMEL_D) +
    '<circle cx="142" cy="44" r="15" fill="none" stroke="' + BAD + '" stroke-width="4"/>' +
    cross(142, 44, 14, BAD) +
    lbl(100, 118, 'as you see it, not as they feel it', 11, BAD) +
    cap('upper right · upper left');

  /* stop: one word, a flat palm */
  P.stop_one_word =
    '<circle cx="100" cy="60" r="42" fill="' + BAD + '"/>' +
    '<path fill="#ffffff" d="M84 86V40q0 -8 8 -8t8 8v-6q0 -8 8 -8t8 8v4q0 -7 7 -7t7 7v24q0 20 -20 20z"/>' +
    lbl(100, 122, 'STOP', 20, BAD) +
    cap('one word · not a question');

  /* hands away from the mouth */
  P.hands_off =
    tooth(100, 52, 40, ENAMEL, ENAMEL_D) +
    '<path fill="#e8b48a" d="M26 108V72q0 -9 9 -9t9 9v-14q0 -9 9 -9t9 9v22q0 15 -15 15z"/>' +
    '<path fill="#e8b48a" d="M174 108V72q0 -9 -9 -9t-9 9v-14q0 -9 -9 -9t-9 9v22q0 15 15 15z"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="4" stroke-linecap="round" ' +
    'd="M62 96l-16 0M138 96l16 0"/>' +
    '<path fill="none" stroke="' + GOOD + '" stroke-width="4" stroke-linejoin="round" ' +
    'd="M50 90l-6 6l6 6M150 90l6 6l-6 6"/>' +
    lbl(100, 128, 'hands away, then ask', 12, GOOD) +
    cap('hands away first');

  /* nothing to pay */
  P.no_charge =
    '<circle cx="100" cy="60" r="40" fill="' + GOOD + '"/>' +
    lbl(100, 72, '£0', 32, '#ffffff') +
    pill(34, 106, 132, 20, 'nothing to pay', 12, KEY) +
    cap('say it first');

}(typeof window !== 'undefined' ? window : global));
