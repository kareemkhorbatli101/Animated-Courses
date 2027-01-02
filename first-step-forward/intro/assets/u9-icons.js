/* ============================================================
   Unit 9 colours, clothes and weather icon set.
   One flat SVG per Unit 9 word.
   Every icon is a 0 0 64 64 inner-SVG string: no <svg> wrapper,
   so the same shape can be dropped into a scene, an answer
   option, a keyword card or a drag chip at any size.

   Three families, drawn to one rule each:

   COLOURS are all the SAME shoe, in nine colours - the shoe rack
   on. A learner sorting colour words compares nine pictures
   of one object, so the only thing that differs between them is
   the answer. Nine different objects would teach the objects.

   CLOTHES are garment silhouettes in a neutral grey-blue. They
   must NOT be coloured, because the questions ask what colour a
   garment is: an icon that answers the question gives the game
   away. The scenes colour their own clothes.

   WEATHER is a sky, because "It's raining" is about the sky and
   not about a thermometer; hot/warm/cool/cold are the thermometer
   pair, which is a different question in the book ( vs).
   ============================================================ */
window.ICONS = (function () {
  var P = {
    red: '#d23b2f', redD: '#9e2a20', redP: '#f4c6bf',
    org: '#e8822c', orgD: '#bf6316',
    yel: '#e9c22f', yelD: '#c09a14',
    grn: '#3f8f4e', grnD: '#2c6a39', grnP: '#c3e2cb',
    blu: '#2f6fb5', bluD: '#1f4e82', bluP: '#d2e6f3',
    pur: '#7f4fa0', purD: '#5d3579',
    brn: '#8a5a33', brnD: '#633f22',
    skn: '#e0ab7d', sknD: '#c08356',
    crm: '#f6ecd8', wht: '#fdfcf7',
    gry: '#d2dad7', gryD: '#93a19c',
    ink: '#36454f',
    /* the garment grey-blue: a colour that is not one of the nine */
    cloth: '#9fb6c6', clothD: '#6d8798', clothL: '#c6d6e0'
  };

  var I = {};

  /* ---------- the nine colours: one shoe, nine times ---------- */
  var COLOR = {
    black:  ['#2b2b2b', '#000000'],
    white:  ['#f7f7f4', '#b9b9b1'],
    red:    [P.red, P.redD],
    blue:   [P.blu, P.bluD],
    yellow: [P.yel, P.yelD],
    green:  [P.grn, P.grnD],
    brown:  [P.brn, P.brnD],
    orange: [P.org, P.orgD],
    purple: [P.pur, P.purD]
  };
  function shoe(fill, edge) {
    return '<path d="M12 45V31c0-6 3-11 8-13l4 8 6-4 5 7 8-2c7 2 12 7 12 14v4z" fill="' + fill +
      '" stroke="' + edge + '" stroke-width="2.4" stroke-linejoin="round"/>' +
      /* laces: white on every colour, so the object stays one object */
      '<path d="M23 27l7 11M29 23l7 11M35 21l7 11" stroke="#fdfcf7" stroke-width="2.6" ' +
      'stroke-linecap="round" opacity=".92"/>' +
      '<rect x="9" y="45" width="46" height="8" rx="4" fill="#f3efe6" stroke="' + edge +
      '" stroke-width="2"/>';
  }
  Object.keys(COLOR).forEach(function (k) { I[k] = shoe(COLOR[k][0], COLOR[k][1]); });
  /* a colour swatch for headings and bins, same nine colours */
  function swatch(fill, edge) {
    return '<rect x="10" y="10" width="44" height="44" rx="10" fill="' + fill +
      '" stroke="' + edge + '" stroke-width="2.6"/>';
  }
  Object.keys(COLOR).forEach(function (k) {
    I[k + 'swatch'] = swatch(COLOR[k][0], COLOR[k][1]);
  });
  I.palette =
    '<circle cx="32" cy="34" r="22" fill="' + P.crm + '" stroke="' + P.sknD + '" stroke-width="2.4"/>' +
    '<circle cx="24" cy="26" r="5" fill="' + P.red + '"/><circle cx="38" cy="24" r="5" fill="' + P.blu + '"/>' +
    '<circle cx="45" cy="36" r="5" fill="' + P.yel + '"/><circle cx="24" cy="42" r="5" fill="' + P.grn + '"/>' +
    '<circle cx="34" cy="46" r="5" fill="' + P.pur + '"/>';

  /* ---------- clothes: silhouettes, deliberately colourless ---------- */
  var C = P.cloth, CD = P.clothD, CL = P.clothL;
  function g(d, fill) {
    return '<path d="' + d + '" fill="' + (fill || C) + '" stroke="' + CD +
      '" stroke-width="2.4" stroke-linejoin="round"/>';
  }

  I.tshirt =
    g('M22 14h20l12 7-5 10-7-3v26H22V28l-7 3-5-10z') +
    '<path d="M26 14q6 6 12 0" fill="none" stroke="' + CD + '" stroke-width="2.4"/>';

  I.shirt =
    g('M22 13h20l12 8-5 9-6-3v27H21V27l-6 3-5-9z') +
    '<path d="M32 15v39" stroke="' + CD + '" stroke-width="2"/>' +
    '<circle cx="32" cy="26" r="1.8" fill="' + CD + '"/><circle cx="32" cy="36" r="1.8" fill="' + CD + '"/>' +
    '<circle cx="32" cy="46" r="1.8" fill="' + CD + '"/>' +
    '<path d="M26 13l6 6 6-6" fill="' + CL + '" stroke="' + CD + '" stroke-width="2"/>';

  I.sweater =
    g('M21 15h22l11 9-6 10-5-3v23H21V31l-5 3-6-10z') +
    '<path d="M24 15q8 7 16 0" fill="none" stroke="' + CD + '" stroke-width="3"/>' +
    '<path d="M21 46h22" stroke="' + CD + '" stroke-width="2" opacity=".7"/>';

  I.jacket =
    g('M22 13h20l12 9-6 9-5-3v26H21V28l-5 3-6-9z') +
    '<path d="M32 15v39" stroke="' + CD + '" stroke-width="2.6"/>' +
    '<path d="M27 54v-9M37 54v-9" stroke="' + CD + '" stroke-width="2" opacity=".6"/>' +
    '<circle cx="36" cy="30" r="2" fill="' + P.yel + '"/>';

  I.coat =
    g('M21 12h22l11 10-6 9-4-3v26H20V28l-4 3-6-9z') +
    '<path d="M32 14v37" stroke="' + CD + '" stroke-width="2.4"/>' +
    '<rect x="14" y="36" width="8" height="2.6" rx="1.3" fill="' + CD + '"/>' +
    '<rect x="42" y="36" width="8" height="2.6" rx="1.3" fill="' + CD + '"/>' +
    '<circle cx="36" cy="24" r="2" fill="' + CD + '"/><circle cx="36" cy="34" r="2" fill="' + CD + '"/>';

  I.dress =
    g('M24 12h16l4 8-5 4 9 30H20l9-30-5-4z') +
    '<path d="M27 24h10" stroke="' + CD + '" stroke-width="2" opacity=".7"/>';

  I.skirt =
    g('M18 24h28l6 28H12z') +
    '<rect x="17" y="21" width="30" height="6" rx="2" fill="' + CL + '" stroke="' + CD + '" stroke-width="2"/>';

  I.pants =
    g('M20 14h24v10l-3 30h-8l-1-22-1 22h-8l-3-30z') +
    '<path d="M32 26v28" stroke="' + CD + '" stroke-width="2"/>' +
    '<rect x="19" y="12" width="26" height="6" rx="2" fill="' + CL + '" stroke="' + CD + '" stroke-width="2"/>';

  I.shorts =
    g('M20 18h24v8l-3 20h-8l-1-13-1 13h-8l-3-20z') +
    '<rect x="19" y="16" width="26" height="6" rx="2" fill="' + CL + '" stroke="' + CD + '" stroke-width="2"/>';

  I.belt =
    '<rect x="6" y="26" width="52" height="12" rx="4" fill="' + P.brn + '" stroke="' + P.brnD + '" stroke-width="2.4"/>' +
    '<rect x="36" y="22" width="16" height="20" rx="3" fill="none" stroke="' + P.yelD + '" stroke-width="3.4"/>' +
    '<path d="M44 22v20" stroke="' + P.yelD + '" stroke-width="3"/>';

  I.boots =
    g('M18 10h11v26l9 2v14H18z', P.brn).replace(P.clothD, P.brnD) +
    '<path d="M18 44h20" stroke="' + P.brnD + '" stroke-width="2.4"/>' +
    g('M36 10h10v26l8 2v14H36z', P.brn).replace(P.clothD, P.brnD);

  I.shoes =
    '<path d="M6 40V30c0-4 2-7 5-8l3 5 4-3 3 5 5-1c4 1 7 4 7 8v4z" fill="' + C +
    '" stroke="' + CD + '" stroke-width="2.2"/>' +
    '<rect x="5" y="40" width="30" height="6" rx="3" fill="#f3efe6" stroke="' + CD + '" stroke-width="1.8"/>' +
    '<path d="M30 56V46c0-4 2-7 5-8l3 5 4-3 3 5 5-1c4 1 7 4 7 8v4z" fill="' + C +
    '" stroke="' + CD + '" stroke-width="2.2"/>' +
    '<rect x="29" y="56" width="30" height="6" rx="3" fill="#f3efe6" stroke="' + CD + '" stroke-width="1.8"/>';

  I.hat =
    '<ellipse cx="32" cy="42" rx="26" ry="7" fill="' + CL + '" stroke="' + CD + '" stroke-width="2.4"/>' +
    '<path d="M14 42c0-12 8-20 18-20s18 8 18 20z" fill="' + C + '" stroke="' + CD + '" stroke-width="2.4"/>' +
    '<path d="M14 38h36" stroke="' + CD + '" stroke-width="3" opacity=".8"/>';

  I.socks =
    g('M20 10h10v22l10 8-6 8-16-12V10z') +
    '<path d="M20 18h10" stroke="' + CD + '" stroke-width="2.4"/>';

  I.hanger =
    '<path d="M32 16a5 5 0 1 1 5 5v4" fill="none" stroke="' + P.gryD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M32 25L10 42h44z" fill="none" stroke="' + P.gryD + '" stroke-width="3.4" stroke-linejoin="round"/>';

  /* ---------- weather: the sky ---------- */
  function cloud(y, fill) {
    return '<path d="M16 ' + y + 'a9 9 0 0 1 9-9 12 12 0 0 1 22 2 8 8 0 0 1-1 16H25a9 9 0 0 1-9-9z" fill="' +
      (fill || P.wht) + '" stroke="' + P.gryD + '" stroke-width="2.2"/>';
  }
  I.sunny =
    '<circle cx="32" cy="32" r="13" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="2.4"/>' +
    '<g stroke="' + P.yelD + '" stroke-width="3.4" stroke-linecap="round">' +
    '<path d="M32 6v7M32 51v7M6 32h7M51 32h7M14 14l5 5M45 45l5 5M50 14l-5 5M19 45l-5 5"/></g>';
  I.cloudy = cloud(34) + '<circle cx="47" cy="18" r="8" fill="' + P.yel + '" opacity=".75"/>';
  I.raining = cloud(28, '#c3cdd3') +
    '<g stroke="' + P.blu + '" stroke-width="3.2" stroke-linecap="round">' +
    '<path d="M22 44l-3 8M32 44l-3 8M42 44l-3 8"/></g>';
  I.snowing = cloud(28, '#e6edf2') +
    '<g stroke="' + P.bluD + '" stroke-width="2.4" stroke-linecap="round">' +
    '<path d="M20 48h6M23 45v6M30 54h6M33 51v6M40 46h6M43 43v6"/></g>';

  /* the thermometer pair: hot/warm are red, cool/cold are blue */
  function therm(level, col) {
    return '<rect x="27" y="8" width="10" height="36" rx="5" fill="' + P.wht +
      '" stroke="' + P.gryD + '" stroke-width="2.4"/>' +
      '<circle cx="32" cy="48" r="9" fill="' + col + '" stroke="' + P.gryD + '" stroke-width="2.4"/>' +
      '<rect x="30" y="' + (42 - level) + '" width="4" height="' + (level + 2) + '" rx="2" fill="' + col + '"/>' +
      '<g stroke="' + P.gryD + '" stroke-width="2" stroke-linecap="round">' +
      '<path d="M39 16h5M39 24h5M39 32h5"/></g>';
  }
  I.hot = therm(30, P.red);
  I.warm = therm(20, P.org);
  I.cool = therm(12, '#5b9bc4');
  I.cold = therm(5, P.bluD);

  /* ---------- the store ---------- */
  function sizetag(letter, fill) {
    return '<path d="M30 8h22a4 4 0 0 1 4 4v22a4 4 0 0 1-1 3L31 56a4 4 0 0 1-6 0L9 40a4 4 0 0 1 0-6L27 9z" ' +
      'fill="' + (fill || P.grnP) + '" stroke="' + P.grnD + '" stroke-width="2.4"/>' +
      '<circle cx="46" cy="18" r="3.4" fill="' + P.grnD + '"/>' +
      '<text x="27" y="42" font-family="Segoe UI,Arial" font-size="20" font-weight="800" ' +
      'fill="' + P.grnD + '" text-anchor="middle">' + letter + '</text>';
  }
  I.small = sizetag('S');
  I.medium = sizetag('M');
  I.large = sizetag('L');
  I.xlarge = sizetag('XL', P.bluP).replace(/font-size="20"/, 'font-size="15"');
  I.sizetag = sizetag('?', P.crm);

  I.price =
    '<path d="M30 8h22a4 4 0 0 1 4 4v22a4 4 0 0 1-1 3L31 56a4 4 0 0 1-6 0L9 40a4 4 0 0 1 0-6L27 9z" ' +
    'fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="2.4"/>' +
    '<circle cx="46" cy="18" r="3.4" fill="' + P.yelD + '"/>' +
    '<text x="27" y="44" font-family="Segoe UI,Arial" font-size="22" font-weight="800" ' +
    'fill="' + P.brnD + '" text-anchor="middle">$</text>';

  I.receipt =
    '<path d="M14 8h36v48l-6-4-6 4-6-4-6 4-6-4-6 4z" fill="' + P.wht +
    '" stroke="' + P.gryD + '" stroke-width="2.4"/>' +
    '<g stroke="' + P.gryD + '" stroke-width="2.4" stroke-linecap="round">' +
    '<path d="M21 20h22M21 28h22M21 36h14"/></g>' +
    '<path d="M21 45h22" stroke="' + P.ink + '" stroke-width="3"/>';

  I.store =
    '<path d="M8 22l6-12h36l6 12z" fill="' + P.red + '" stroke="' + P.redD + '" stroke-width="2.4"/>' +
    '<rect x="10" y="22" width="44" height="32" fill="' + P.crm + '" stroke="' + P.sknD + '" stroke-width="2.4"/>' +
    '<rect x="26" y="34" width="14" height="20" rx="2" fill="' + P.sknD + '"/>' +
    '<rect x="14" y="28" width="8" height="8" rx="2" fill="' + P.bluP + '"/>' +
    '<rect x="44" y="28" width="8" height="8" rx="2" fill="' + P.bluP + '"/>';

  I.closet =
    '<rect x="10" y="8" width="44" height="48" rx="4" fill="' + P.crm +
    '" stroke="' + P.brnD + '" stroke-width="2.6"/>' +
    '<path d="M32 8v48" stroke="' + P.brnD + '" stroke-width="2.6"/>' +
    '<circle cx="28" cy="32" r="2.4" fill="' + P.brnD + '"/><circle cx="36" cy="32" r="2.4" fill="' + P.brnD + '"/>';

  I.memo =
    '<rect x="8" y="10" width="48" height="44" rx="4" fill="' + P.brn +
    '" stroke="' + P.brnD + '" stroke-width="2.6"/>' +
    '<rect x="15" y="17" width="34" height="30" rx="2" fill="' + P.wht + '"/>' +
    '<circle cx="32" cy="17" r="3" fill="' + P.red + '"/>' +
    '<g stroke="' + P.gryD + '" stroke-width="2.4" stroke-linecap="round">' +
    '<path d="M21 27h20M21 34h20M21 41h12"/></g>';

  I.mirror =
    '<ellipse cx="32" cy="28" rx="18" ry="22" fill="' + P.bluP +
    '" stroke="' + P.gryD + '" stroke-width="3"/>' +
    '<path d="M22 16q6 4 6 14" fill="none" stroke="' + P.wht + '" stroke-width="4" stroke-linecap="round"/>' +
    '<rect x="28" y="50" width="8" height="8" rx="2" fill="' + P.gryD + '"/>';

  I.bag =
    '<path d="M14 22h36l-3 32H17z" fill="' + P.grnP + '" stroke="' + P.grnD + '" stroke-width="2.4"/>' +
    '<path d="M24 22v-5a8 8 0 0 1 16 0v5" fill="none" stroke="' + P.grnD + '" stroke-width="3"/>';

  I.calendar =
    '<rect x="9" y="14" width="46" height="40" rx="5" fill="' + P.wht +
    '" stroke="' + P.gryD + '" stroke-width="2.6"/>' +
    '<rect x="9" y="14" width="46" height="11" rx="5" fill="' + P.red + '"/>' +
    '<path d="M20 10v9M44 10v9" stroke="' + P.redD + '" stroke-width="4" stroke-linecap="round"/>' +
    '<g fill="' + P.gryD + '"><rect x="16" y="31" width="7" height="6" rx="1.6"/>' +
    '<rect x="28" y="31" width="7" height="6" rx="1.6"/><rect x="40" y="31" width="7" height="6" rx="1.6"/>' +
    '<rect x="16" y="42" width="7" height="6" rx="1.6"/></g>' +
    '<rect x="28" y="42" width="7" height="6" rx="1.6" fill="' + P.grnD + '"/>';

  I.graph =
    '<rect x="8" y="10" width="48" height="44" rx="4" fill="' + P.wht +
    '" stroke="' + P.gryD + '" stroke-width="2.4"/>' +
    '<path d="M16 46V18M16 46h34" stroke="' + P.ink + '" stroke-width="2.6" stroke-linecap="round"/>' +
    '<g fill="' + P.blu + '"><rect x="21" y="34" width="6" height="12"/>' +
    '<rect x="30" y="26" width="6" height="20"/><rect x="39" y="38" width="6" height="8"/></g>';

  I.ticket =
    '<path d="M8 20h48v8a6 6 0 0 0 0 12v8H8v-8a6 6 0 0 0 0-12z" fill="' + P.purD +
    '" stroke="#42264f" stroke-width="2.4"/>' +
    '<path d="M32 22v20" stroke="' + P.wht + '" stroke-width="2.4" stroke-dasharray="4 4"/>' +
    '<circle cx="20" cy="32" r="4" fill="' + P.wht + '"/>';

  I.check =
    '<circle cx="32" cy="32" r="22" fill="' + P.grnP + '" stroke="' + P.grnD + '" stroke-width="2.6"/>' +
    '<path d="M21 33l7 8 15-17" fill="none" stroke="' + P.grnD + '" stroke-width="5" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  I.no =
    '<circle cx="32" cy="32" r="22" fill="' + P.redP + '" stroke="' + P.redD + '" stroke-width="2.6"/>' +
    '<path d="M23 23l18 18M41 23L23 41" stroke="' + P.redD + '" stroke-width="5" stroke-linecap="round"/>';

  I.clock =
    '<circle cx="32" cy="32" r="22" fill="' + P.wht + '" stroke="' + P.ink + '" stroke-width="3"/>' +
    '<path d="M32 18v15l10 6" fill="none" stroke="' + P.ink + '" stroke-width="3.4" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>';

  I.person =
    '<circle cx="32" cy="22" r="10" fill="' + P.skn + '" stroke="' + P.sknD + '" stroke-width="2.2"/>' +
    '<path d="M14 56c0-11 8-18 18-18s18 7 18 18z" fill="' + C + '" stroke="' + CD + '" stroke-width="2.2"/>';

  I.question =
    '<circle cx="32" cy="32" r="22" fill="' + P.gry + '"/>' +
    '<path d="M25 25a7 7 0 1 1 9 7v4" fill="none" stroke="' + P.ink + '" stroke-width="4.4" ' +
    'stroke-linecap="round" stroke-linejoin="round"/>' +
    '<circle cx="34" cy="44" r="2.8" fill="' + P.ink + '"/>';

  /* ---------- singular / plural and spoken-form aliases ----------
     The keyword card looks words up exactly as the speaker said them,
     so both forms must resolve to a drawing. */
  var ALIAS = {
    tshirts: 'tshirt', 't-shirt': 'tshirt', 'T-shirt': 'tshirt', shirts: 'shirt',
    sweaters: 'sweater', jackets: 'jacket', coats: 'coat', dresses: 'dress',
    skirts: 'skirt', hats: 'hat', belts: 'belt', boot: 'boots', shoe: 'shoes',
    sneakers: 'shoes', sock: 'socks', clothes: 'hanger', clothing: 'hanger',
    wearing: 'hanger', wear: 'hanger', size: 'sizetag', sizes: 'sizetag',
    colors: 'palette', color: 'palette', colours: 'palette', colour: 'palette',
    favorite: 'palette',
    sun: 'sunny', clouds: 'cloudy', cloud: 'cloudy', rain: 'raining',
    snow: 'snowing', weather: 'cloudy', today: 'calendar', month: 'calendar',
    july: 'calendar', october: 'calendar', february: 'calendar', january: 'calendar',
    dollars: 'price', dollar: 'price', prices: 'price', total: 'receipt',
    tax: 'receipt', sale: 'price', store: 'store', shop: 'store',
    tickets: 'ticket', theater: 'ticket', theatre: 'ticket',
    yes: 'check', no: 'no', 'dress code': 'memo', code: 'memo', rule: 'memo',
    rules: 'memo', he: 'person', she: 'person', they: 'person', people: 'person'
  };
  Object.keys(ALIAS).forEach(function (k) { if (!I[k] && I[ALIAS[k]]) I[k] = I[ALIAS[k]]; });

  /* ---------- helpers ---------- */
  function svg(name, size, cls, label) {
    var body = I[name] || I.question;
    return '<svg class="ico ' + (cls || '') + '" viewBox="0 0 64 64" width="' + (size || 40) +
      '" height="' + (size || 40) + '" role="img" aria-label="' + (label || name) + '">' + body + '</svg>';
  }
  function has(name) { return Object.prototype.hasOwnProperty.call(I, name); }

  return { raw: I, svg: svg, has: has, palette: P, colors: COLOR };
})();
