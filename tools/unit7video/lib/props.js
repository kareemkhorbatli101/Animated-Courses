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
