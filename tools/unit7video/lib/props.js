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
