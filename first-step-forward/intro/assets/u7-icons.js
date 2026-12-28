/* ============================================================
   Unit 7 food icon set.
   One flat SVG per Unit 7 word.
   Every icon is a 0 0 64 64 inner-SVG string: no <svg> wrapper,
   so the same shape can be dropped into a scene, an answer
   option, a keyword card or a drag chip at any size.
   ============================================================ */
window.ICONS = (function () {
  var P = {
    red: '#d94f3d', redD: '#b03a2b',
    yel: '#e9b94f', yelD: '#c89429',
    grn: '#6ea04f', grnD: '#4d7c35', grnP: '#b7d59a',
    pur: '#8d69a7', purD: '#6b4d83',
    org: '#e8903a', orgD: '#c6701f',
    brn: '#a97444', brnD: '#7f5229',
    crm: '#f6e7c8', wht: '#fdfcf7',
    pnk: '#e3a098', pnkD: '#c4706a',
    blu: '#6fa3c4', bluD: '#4b7e9e',
    gry: '#cfd8d4', gryD: '#9aa8a3',
    ink: '#3a4a46'
  };

  var I = {};

  /* ---------- fruit ---------- */
  I.apple =
    '<path d="M32 15c-3-5-9-6-12-4 2 3 6 5 10 5z" fill="' + P.grn + '"/>' +
    '<path d="M32 14v-6" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M32 16c-5-4-14-3-17 4-3 8 2 22 8 26 3 2 6 1 9 0 3 1 6 2 9 0 6-4 11-18 8-26-3-7-12-8-17-4z" fill="' + P.red + '"/>' +
    '<path d="M24 24c-3 3-4 8-3 12" stroke="' + P.wht + '" stroke-width="3" stroke-linecap="round" opacity=".45" fill="none"/>';

  I.banana =
    '<path d="M14 20c0 16 10 28 26 28 6 0 10-2 12-5-10 2-20-3-26-11-4-6-6-12-6-16z" fill="' + P.yel + '"/>' +
    '<path d="M14 20c-2-3-5-3-6 0-1 4 1 12 5 19 7 12 19 18 29 15 4-1 6-4 6-6-2 2-6 3-10 3-11 0-21-9-24-21z" fill="' + P.yelD + '"/>' +
    '<path d="M52 43c3-1 5 0 4 2-1 2-4 3-6 3z" fill="' + P.brnD + '"/>';

  I.grapes =
    '<path d="M32 12v8" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M32 14c4-4 9-5 12-3-3 4-8 5-12 3z" fill="' + P.grn + '"/>' +
    '<g fill="' + P.pur + '">' +
    '<circle cx="24" cy="26" r="6"/><circle cx="40" cy="26" r="6"/><circle cx="32" cy="24" r="6"/>' +
    '<circle cx="20" cy="37" r="6"/><circle cx="32" cy="36" r="6"/><circle cx="44" cy="37" r="6"/>' +
    '<circle cx="26" cy="47" r="6"/><circle cx="38" cy="47" r="6"/></g>' +
    '<g fill="' + P.purD + '" opacity=".5">' +
    '<circle cx="32" cy="36" r="6"/><circle cx="26" cy="47" r="6"/></g>';

  I.orange =
    '<path d="M32 14v-5" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M33 12c4-4 9-4 11-2-2 4-7 5-11 2z" fill="' + P.grn + '"/>' +
    '<circle cx="32" cy="35" r="19" fill="' + P.org + '"/>' +
    '<path d="M24 22c-4 4-6 9-6 14" stroke="' + P.wht + '" stroke-width="3" stroke-linecap="round" opacity=".4" fill="none"/>' +
    '<circle cx="32" cy="35" r="19" fill="none" stroke="' + P.orgD + '" stroke-width="2"/>';

  I.fruit =
    '<path d="M10 40c0-9 6-15 13-15s13 6 13 15-6 14-13 14-13-5-13-14z" fill="' + P.red + '"/>' +
    '<path d="M23 25v-5" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<g fill="' + P.pur + '"><circle cx="45" cy="34" r="6"/><circle cx="55" cy="38" r="6"/><circle cx="46" cy="46" r="6"/><circle cx="56" cy="49" r="6"/></g>' +
    '<path d="M38 22c8 0 14 6 15 11-6-1-13-5-15-11z" fill="' + P.yel + '"/>';

  /* ---------- vegetables ---------- */
  I.broccoli =
    '<path d="M28 34h8v20h-8z" fill="' + P.grnP + '"/>' +
    '<g fill="' + P.grn + '">' +
    '<circle cx="22" cy="28" r="9"/><circle cx="42" cy="28" r="9"/><circle cx="32" cy="22" r="10"/>' +
    '<circle cx="26" cy="36" r="8"/><circle cx="39" cy="36" r="8"/></g>' +
    '<g fill="' + P.grnD + '" opacity=".45"><circle cx="39" cy="36" r="8"/><circle cx="42" cy="28" r="9"/></g>' +
    '<path d="M29 40v13M35 40v13" stroke="' + P.grnD + '" stroke-width="2" opacity=".5"/>';

  I.cabbage =
    '<circle cx="32" cy="34" r="21" fill="' + P.grnP + '"/>' +
    '<path d="M32 13c-11 0-20 9-20 21 0 5 2 10 5 13-2-12 4-24 15-28 8-3 16 0 19 6-3-7-11-12-19-12z" fill="' + P.grn + '"/>' +
    '<path d="M18 40c4-9 12-15 22-15M22 48c2-12 11-19 21-19" stroke="' + P.grnD + '" stroke-width="2.5" fill="none" stroke-linecap="round" opacity=".6"/>' +
    '<circle cx="32" cy="34" r="21" fill="none" stroke="' + P.grnD + '" stroke-width="2"/>';

  I.corn =
    '<path d="M20 20c8-10 16-10 24 0 6 8 2 30-12 34C18 50 14 28 20 20z" fill="' + P.yel + '"/>' +
    '<g stroke="' + P.yelD + '" stroke-width="2" opacity=".75">' +
    '<path d="M26 18v32M32 15v37M38 18v32"/><path d="M19 27h26M19 35h26M20 43h24"/></g>' +
    '<path d="M44 24c7-4 13-2 14 3-2 6-9 10-15 9z" fill="' + P.grn + '"/>' +
    '<path d="M20 24c-7-4-13-2-14 3 2 6 9 10 15 9z" fill="' + P.grnD + '"/>';

  I.vegetables =
    '<g fill="' + P.grn + '"><circle cx="20" cy="26" r="8"/><circle cx="31" cy="23" r="7"/><circle cx="25" cy="33" r="7"/></g>' +
    '<path d="M22 36h6v16h-6z" fill="' + P.grnP + '"/>' +
    '<circle cx="46" cy="40" r="12" fill="' + P.red + '"/>' +
    '<path d="M46 28v-4" stroke="' + P.grnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M40 52c6-12 14-16 20-14" stroke="' + P.org + '" stroke-width="6" stroke-linecap="round" fill="none"/>';

  /* ---------- grains ---------- */
  I.bread =
    '<path d="M10 30c0-8 7-13 22-13s22 5 22 13v18c0 3-2 5-5 5H15c-3 0-5-2-5-5z" fill="' + P.brn + '"/>' +
    '<path d="M10 30c0-8 7-13 22-13s22 5 22 13c0 3-3 5-7 4-3-1-4-4-8-4s-5 3-9 3-5-3-9-3-5 3-8 4c-4 1-3-1-3-4z" fill="' + P.crm + '"/>' +
    '<path d="M16 38v14M24 38v14M32 38v14M40 38v14M48 38v14" stroke="' + P.brnD + '" stroke-width="1.5" opacity=".35"/>';

  I.rice =
    '<path d="M8 32h48c0 12-11 20-24 20S8 44 8 32z" fill="' + P.brn + '"/>' +
    '<path d="M8 32h48c0 2-1 4-2 5H10c-1-1-2-3-2-5z" fill="' + P.brnD + '"/>' +
    '<path d="M12 31c2-10 10-15 20-15s18 5 20 15z" fill="' + P.wht + '"/>' +
    '<g fill="' + P.gry + '"><ellipse cx="24" cy="25" rx="4" ry="2.4" transform="rotate(-20 24 25)"/>' +
    '<ellipse cx="36" cy="22" rx="4" ry="2.4" transform="rotate(15 36 22)"/>' +
    '<ellipse cx="42" cy="28" rx="4" ry="2.4" transform="rotate(-10 42 28)"/>' +
    '<ellipse cx="18" cy="29" rx="4" ry="2.4" transform="rotate(25 18 29)"/></g>';

  I.cereal =
    '<path d="M16 14h26l6 5v32H16z" fill="' + P.org + '"/>' +
    '<path d="M42 14v5h6z" fill="' + P.orgD + '"/>' +
    '<rect x="21" y="25" width="22" height="15" rx="3" fill="' + P.crm + '"/>' +
    '<path d="M23 36c3-5 7-7 10-7s8 2 10 7z" fill="' + P.brn + '"/>' +
    '<g fill="' + P.yelD + '"><circle cx="28" cy="32" r="2"/><circle cx="35" cy="31" r="2"/><circle cx="32" cy="35" r="2"/></g>' +
    '<rect x="21" y="43" width="14" height="3" rx="1.5" fill="' + P.wht + '" opacity=".8"/>';

  I.grains =
    '<path d="M32 54V22" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<g fill="' + P.yel + '">' +
    '<ellipse cx="25" cy="24" rx="4" ry="7" transform="rotate(-30 25 24)"/>' +
    '<ellipse cx="39" cy="24" rx="4" ry="7" transform="rotate(30 39 24)"/>' +
    '<ellipse cx="25" cy="34" rx="4" ry="7" transform="rotate(-30 25 34)"/>' +
    '<ellipse cx="39" cy="34" rx="4" ry="7" transform="rotate(30 39 34)"/>' +
    '<ellipse cx="32" cy="18" rx="4" ry="8"/></g>' +
    '<path d="M14 54h36" stroke="' + P.brn + '" stroke-width="4" stroke-linecap="round"/>';

  /* ---------- dairy ---------- */
  I.milk =
    '<path d="M24 10h16v8l6 8v26c0 2-2 4-4 4H22c-2 0-4-2-4-4V26l6-8z" fill="' + P.wht + '"/>' +
    '<path d="M24 10h16v8H24z" fill="' + P.blu + '"/>' +
    '<path d="M18 30h28v16H18z" fill="' + P.blu + '" opacity=".22"/>' +
    '<path d="M24 10h16v8l6 8v26c0 2-2 4-4 4H22c-2 0-4-2-4-4V26l6-8z" fill="none" stroke="' + P.bluD + '" stroke-width="2.5"/>' +
    '<circle cx="32" cy="38" r="6" fill="' + P.wht + '" stroke="' + P.bluD + '" stroke-width="2"/>';

  I.cheese =
    '<path d="M8 38l34-18 14 8v16c0 2-1 3-3 3H11c-2 0-3-1-3-3z" fill="' + P.yel + '"/>' +
    '<path d="M8 38l34-18 14 8-34 18z" fill="' + P.crm + '"/>' +
    '<g fill="' + P.yelD + '"><circle cx="20" cy="42" r="3.5"/><circle cx="33" cy="46" r="3"/><circle cx="45" cy="41" r="3"/></g>' +
    '<path d="M8 38l34-18 14 8v16c0 2-1 3-3 3H11c-2 0-3-1-3-3z" fill="none" stroke="' + P.yelD + '" stroke-width="2"/>';

  I.eggs =
    '<ellipse cx="25" cy="34" rx="12" ry="15" fill="' + P.wht + '"/>' +
    '<ellipse cx="42" cy="38" rx="10" ry="13" fill="' + P.crm + '"/>' +
    '<ellipse cx="25" cy="34" rx="12" ry="15" fill="none" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<ellipse cx="42" cy="38" rx="10" ry="13" fill="none" stroke="' + P.gryD + '" stroke-width="2"/>' +
    '<path d="M19 28c0-4 2-7 4-8" stroke="' + P.wht + '" stroke-width="3" stroke-linecap="round" opacity=".9" fill="none"/>';

  I.dairy =
    '<path d="M14 18h12v6l4 6v24H10V30l4-6z" fill="' + P.wht + '" stroke="' + P.bluD + '" stroke-width="2.5"/>' +
    '<path d="M14 18h12v6H14z" fill="' + P.blu + '"/>' +
    '<path d="M32 40l16-10 8 5v12c0 1-1 2-2 2H34c-1 0-2-1-2-2z" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="2"/>' +
    '<g fill="' + P.yelD + '"><circle cx="40" cy="44" r="2.5"/><circle cx="50" cy="43" r="2"/></g>';

  /* ---------- meat ---------- */
  I.beef =
    '<path d="M12 32c0-10 9-18 22-18s20 7 20 16-8 20-21 20S12 42 12 32z" fill="' + P.pnk + '"/>' +
    '<path d="M22 28c4-6 12-8 18-6 5 2 8 6 7 11-1 6-7 10-14 10-8 0-14-8-11-15z" fill="' + P.pnkD + '"/>' +
    '<path d="M12 32c0-10 9-18 22-18s20 7 20 16" fill="none" stroke="' + P.crm + '" stroke-width="5" stroke-linecap="round"/>';

  I.lamb =
    '<path d="M32 16v-8" stroke="' + P.gryD + '" stroke-width="7" stroke-linecap="round"/>' +
    '<path d="M32 16v-8" stroke="#fdfcf7" stroke-width="4" stroke-linecap="round"/>' +
    '<path d="M14 42c0-15 8-26 18-26s18 11 18 26c0 7-5 12-12 12H26c-7 0-12-5-12-12z" fill="' + P.pnk + '"/>' +
    '<path d="M14 42c0-15 8-26 18-26s18 11 18 26c0 7-5 12-12 12H26c-7 0-12-5-12-12z" fill="none" stroke="' + P.pnkD + '" stroke-width="2.5"/>' +
    '<path d="M24 40c0-10 4-16 8-16s8 6 8 15c0 5-3 7-6 7h-4c-3 0-6-2-6-6z" fill="' + P.pnkD + '"/>';

  I.pork =
    '<path d="M14 40c0-13 8-22 20-22s18 9 18 20c0 7-5 12-11 12H24c-6 0-10-4-10-10z" fill="' + P.pnk + '"/>' +
    '<path d="M24 38c0-8 5-13 10-13s10 5 10 12c0 5-3 8-7 8h-7c-4 0-6-3-6-7z" fill="' + P.pnkD + '"/>' +
    '<path d="M14 40c0-13 8-22 20-22" fill="none" stroke="' + P.crm + '" stroke-width="5" stroke-linecap="round"/>';

  I.chicken =
    '<path d="M18 44c-5-5-5-14 1-20 7-7 18-7 25 0 6 6 6 15 1 20-6 6-21 6-27 0z" fill="' + P.brn + '"/>' +
    '<path d="M22 30c4-6 13-8 19-4" stroke="' + P.crm + '" stroke-width="4" stroke-linecap="round" fill="none"/>' +
    '<path d="M20 44l-8 8M44 44l8 8" stroke="' + P.crm + '" stroke-width="7" stroke-linecap="round"/>' +
    '<path d="M20 44l-8 8M44 44l8 8" stroke="' + P.gryD + '" stroke-width="2" stroke-linecap="round" opacity=".35"/>';

  I.meat =
    '<path d="M10 34c0-9 8-16 19-16s17 6 17 14-7 17-18 17-18-7-18-15z" fill="' + P.pnk + '"/>' +
    '<path d="M19 31c3-5 10-7 15-5 4 2 7 5 6 9-1 5-6 9-12 9-7 0-12-7-9-13z" fill="' + P.pnkD + '"/>' +
    '<path d="M44 46l8 8" stroke="' + P.crm + '" stroke-width="7" stroke-linecap="round"/>' +
    '<circle cx="46" cy="30" r="10" fill="' + P.brn + '"/>';

  /* ---------- containers & drinks ---------- */
  I.soup =
    '<rect x="18" y="14" width="28" height="38" rx="3" fill="' + P.red + '"/>' +
    '<ellipse cx="32" cy="14" rx="14" ry="4" fill="' + P.gry + '"/>' +
    '<rect x="18" y="24" width="28" height="18" fill="' + P.crm + '"/>' +
    '<path d="M24 36c2-5 5-7 8-7s6 2 8 7z" fill="' + P.org + '"/>' +
    '<circle cx="32" cy="31" r="3" fill="' + P.yelD + '"/>' +
    '<rect x="18" y="14" width="28" height="38" rx="3" fill="none" stroke="' + P.redD + '" stroke-width="2"/>';

  I.coffee =
    '<rect x="18" y="14" width="28" height="38" rx="3" fill="' + P.brnD + '"/>' +
    '<ellipse cx="32" cy="14" rx="14" ry="4" fill="' + P.gry + '"/>' +
    '<rect x="18" y="25" width="28" height="16" fill="' + P.crm + '"/>' +
    '<path d="M25 37c0-4 3-7 7-7s7 3 7 7z" fill="' + P.brn + '"/>' +
    '<path d="M30 28c-1-2 0-4 2-5M35 28c-1-2 0-4 2-5" stroke="' + P.brnD + '" stroke-width="2" stroke-linecap="round" fill="none"/>' +
    '<rect x="18" y="14" width="28" height="38" rx="3" fill="none" stroke="#5c3a1c" stroke-width="2"/>';

  I.juice =
    '<path d="M28 8h8v6l5 6v30c0 2-2 4-4 4H27c-2 0-4-2-4-4V20l5-6z" fill="' + P.org + '" opacity=".35"/>' +
    '<path d="M23 30h18v20c0 2-2 4-4 4H27c-2 0-4-2-4-4z" fill="' + P.org + '"/>' +
    '<rect x="27" y="6" width="10" height="6" rx="2" fill="' + P.orgD + '"/>' +
    '<path d="M28 8h8v6l5 6v30c0 2-2 4-4 4H27c-2 0-4-2-4-4V20l5-6z" fill="none" stroke="' + P.orgD + '" stroke-width="2.5"/>' +
    '<circle cx="32" cy="38" r="5" fill="' + P.yel + '"/>';

  I.water =
    '<path d="M28 8h8v6l5 6v30c0 2-2 4-4 4H27c-2 0-4-2-4-4V20l5-6z" fill="' + P.blu + '" opacity=".25"/>' +
    '<path d="M23 32h18v18c0 2-2 4-4 4H27c-2 0-4-2-4-4z" fill="' + P.blu + '" opacity=".6"/>' +
    '<rect x="27" y="6" width="10" height="6" rx="2" fill="' + P.bluD + '"/>' +
    '<path d="M28 8h8v6l5 6v30c0 2-2 4-4 4H27c-2 0-4-2-4-4V20l5-6z" fill="none" stroke="' + P.bluD + '" stroke-width="2.5"/>';

  I.tea =
    '<path d="M16 18h32v30a4 4 0 0 1-4 4H20a4 4 0 0 1-4-4z" fill="' + P.grnD + '"/>' +
    '<path d="M16 18h32v8H16z" fill="' + P.grn + '"/>' +
    '<rect x="22" y="30" width="20" height="14" rx="2" fill="' + P.crm + '"/>' +
    '<path d="M32 44v6" stroke="' + P.brnD + '" stroke-width="1.6"/>' +
    '<rect x="28" y="33" width="8" height="8" rx="1" fill="' + P.brn + '"/>' +
    '<path d="M16 18h32v30a4 4 0 0 1-4 4H20a4 4 0 0 1-4-4z" fill="none" stroke="#2f5a26" stroke-width="2"/>';

  I.candy =
    '<path d="M24 32c0-5 4-9 8-9s8 4 8 9-4 9-8 9-8-4-8-9z" fill="' + P.red + '"/>' +
    '<path d="M24 32l-12-7v14zM40 32l12-7v14z" fill="' + P.pnk + '"/>' +
    '<path d="M24 32l-12-7v14zM40 32l12-7v14z" fill="none" stroke="' + P.pnkD + '" stroke-width="2" stroke-linejoin="round"/>' +
    '<path d="M29 27c2 3 2 7 0 10" stroke="' + P.wht + '" stroke-width="2.5" stroke-linecap="round" opacity=".7" fill="none"/>';

  I.can =
    '<rect x="20" y="14" width="24" height="38" rx="3" fill="' + P.gry + '"/>' +
    '<ellipse cx="32" cy="14" rx="12" ry="4" fill="' + P.wht + '"/>' +
    '<rect x="20" y="26" width="24" height="14" fill="' + P.blu + '"/>' +
    '<rect x="20" y="14" width="24" height="38" rx="3" fill="none" stroke="' + P.gryD + '" stroke-width="2"/>';

  I.bottle =
    '<path d="M28 8h8v7l5 7v28a4 4 0 0 1-4 4H27a4 4 0 0 1-4-4V22l5-7z" fill="' + P.blu + '" opacity=".28"/>' +
    '<rect x="27" y="5" width="10" height="6" rx="2" fill="' + P.bluD + '"/>' +
    '<path d="M28 8h8v7l5 7v28a4 4 0 0 1-4 4H27a4 4 0 0 1-4-4V22l5-7z" fill="none" stroke="' + P.bluD + '" stroke-width="2.5"/>' +
    '<rect x="24" y="30" width="16" height="9" rx="2" fill="' + P.wht + '" opacity=".85"/>';

  I.box =
    '<path d="M18 16h22l6 5v31H18z" fill="' + P.brn + '"/>' +
    '<path d="M40 16v5h6z" fill="' + P.brnD + '"/>' +
    '<rect x="23" y="27" width="18" height="12" rx="2" fill="' + P.crm + '"/>' +
    '<path d="M18 16h22l6 5v31H18z" fill="none" stroke="' + P.brnD + '" stroke-width="2"/>';

  /* ---------- money & shopping ---------- */
  I.pound =
    '<path d="M10 22h30l14 12-14 12H10z" fill="' + P.crm + '"/>' +
    '<path d="M10 22h30l14 12-14 12H10z" fill="none" stroke="' + P.brnD + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<circle cx="44" cy="34" r="3" fill="' + P.brnD + '"/>' +
    '<text x="24" y="40" font-family="Segoe UI,Arial" font-size="17" font-weight="700" fill="' + P.ink + '" text-anchor="middle">lb</text>';

  I.dollar =
    '<circle cx="32" cy="34" r="20" fill="' + P.grn + '"/>' +
    '<circle cx="32" cy="34" r="16" fill="none" stroke="' + P.crm + '" stroke-width="2"/>' +
    '<text x="32" y="43" font-family="Segoe UI,Arial" font-size="24" font-weight="700" fill="' + P.crm + '" text-anchor="middle">$</text>';

  I.shopping =
    '<path d="M16 22h32l-3 30H19z" fill="' + P.crm + '"/>' +
    '<path d="M16 22h32l-3 30H19z" fill="none" stroke="' + P.brnD + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<path d="M25 22v-4a7 7 0 0 1 14 0v4" fill="none" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<circle cx="26" cy="34" r="4" fill="' + P.red + '"/><circle cx="37" cy="36" r="4" fill="' + P.grn + '"/>';

  I.list =
    '<rect x="14" y="10" width="36" height="46" rx="4" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.5"/>' +
    '<g stroke="' + P.ink + '" stroke-width="2.5" stroke-linecap="round" opacity=".55">' +
    '<path d="M28 22h14M28 32h14M28 42h10"/></g>' +
    '<g stroke="' + P.grn + '" stroke-width="3" stroke-linecap="round" fill="none">' +
    '<path d="M20 21l2 2 3-4M20 31l2 2 3-4"/></g>' +
    '<circle cx="22" cy="42" r="2.5" fill="none" stroke="' + P.gryD + '" stroke-width="2"/>';

  I.question =
    '<circle cx="32" cy="32" r="22" fill="' + P.crm + '"/>' +
    '<text x="32" y="43" font-family="Segoe UI,Arial" font-size="28" font-weight="700" fill="' + P.brnD + '" text-anchor="middle">?</text>';

  /* ---------- words the reading passages introduce ----------
     Each one is drawn, never left to the "?" fallback: a word in the
     word box with a question mark beside it teaches nothing, and the
     fallback is silent - the page looks finished either way. */
  I.farm =
    '<path d="M6 54h52" stroke="' + P.grnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M14 54V30l14-10 14 10v24z" fill="' + P.red + '"/>' +
    '<path d="M12 31L28 19l16 12" fill="none" stroke="' + P.redD + '" stroke-width="3" stroke-linejoin="round"/>' +
    '<rect x="23" y="39" width="10" height="15" fill="' + P.crm + '"/>' +
    '<path d="M28 39v15M23 46h10" stroke="' + P.brnD + '" stroke-width="2"/>' +
    '<g stroke="' + P.yelD + '" stroke-width="2.5" stroke-linecap="round">' +
    '<path d="M48 54v-9M44 48l4-4 4 4"/></g>' +
    '<circle cx="48" cy="40" r="4" fill="' + P.yel + '"/>';

  I.tree =
    '<path d="M30 56V34" stroke="' + P.brnD + '" stroke-width="6" stroke-linecap="round"/>' +
    '<path d="M30 44l-7-6M30 38l7-6" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<circle cx="30" cy="24" r="16" fill="' + P.grn + '"/>' +
    '<circle cx="19" cy="30" r="8" fill="' + P.grnD + '"/>' +
    '<circle cx="42" cy="29" r="8" fill="' + P.grnD + '"/>' +
    '<circle cx="24" cy="21" r="3" fill="' + P.red + '"/>' +
    '<circle cx="36" cy="26" r="3" fill="' + P.red + '"/>' +
    '<circle cx="33" cy="15" r="3" fill="' + P.red + '"/>';

  I.truck =
    '<rect x="4" y="22" width="32" height="22" rx="3" fill="' + P.blu + '"/>' +
    '<path d="M36 28h10l10 9v7H36z" fill="' + P.bluD + '"/>' +
    '<rect x="39" y="30" width="8" height="7" rx="1.5" fill="' + P.crm + '"/>' +
    '<path d="M4 44h52" stroke="' + P.ink + '" stroke-width="2.5" stroke-linecap="round"/>' +
    '<circle cx="17" cy="48" r="6" fill="' + P.ink + '"/>' +
    '<circle cx="17" cy="48" r="2.5" fill="' + P.gry + '"/>' +
    '<circle cx="45" cy="48" r="6" fill="' + P.ink + '"/>' +
    '<circle cx="45" cy="48" r="2.5" fill="' + P.gry + '"/>' +
    '<path d="M10 28h18M10 34h12" stroke="' + P.crm + '" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>';

  I.bag =
    '<path d="M14 24h36l-4 30H18z" fill="' + P.grn + '"/>' +
    '<path d="M14 24h36l-4 30H18z" fill="none" stroke="' + P.grnD + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<path d="M24 24v-5a8 8 0 0 1 16 0v5" fill="none" stroke="' + P.grnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<path d="M22 34h20" stroke="' + P.crm + '" stroke-width="2.5" stroke-linecap="round" opacity=".6"/>';

  I.plate =
    '<ellipse cx="32" cy="36" rx="23" ry="17" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.5"/>' +
    '<ellipse cx="32" cy="36" rx="15" ry="11" fill="none" stroke="' + P.gry + '" stroke-width="2"/>' +
    '<circle cx="27" cy="34" r="4.5" fill="' + P.grn + '"/>' +
    '<circle cx="37" cy="37" r="4.5" fill="' + P.red + '"/>' +
    '<path d="M6 22v12M6 34c0 3 2 5 4 5" stroke="' + P.gryD + '" stroke-width="2.5" stroke-linecap="round" fill="none"/>' +
    '<path d="M58 22v22" stroke="' + P.gryD + '" stroke-width="2.5" stroke-linecap="round"/>';

  I.cook =
    '<path d="M20 22c-5 0-8-4-8-8s4-7 8-6c1-4 5-6 9-6 5 0 8 3 9 6 4-1 8 2 8 6s-3 8-8 8z" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<path d="M20 22h26v6H20z" fill="' + P.wht + '" stroke="' + P.gryD + '" stroke-width="2.5"/>' +
    '<circle cx="33" cy="40" r="9" fill="' + P.crm + '" stroke="' + P.brnD + '" stroke-width="2"/>' +
    '<path d="M18 58c2-7 7-11 15-11s13 4 15 11z" fill="' + P.blu + '"/>';

  I.child =
    '<circle cx="32" cy="22" r="11" fill="' + P.crm + '" stroke="' + P.brnD + '" stroke-width="2"/>' +
    '<path d="M23 15c2-6 16-6 18 0" fill="none" stroke="' + P.brnD + '" stroke-width="3" stroke-linecap="round"/>' +
    '<circle cx="28" cy="23" r="1.8" fill="' + P.ink + '"/>' +
    '<circle cx="36" cy="23" r="1.8" fill="' + P.ink + '"/>' +
    '<path d="M28 28c2 2 6 2 8 0" fill="none" stroke="' + P.ink + '" stroke-width="2" stroke-linecap="round"/>' +
    '<path d="M19 57c0-9 6-14 13-14s13 5 13 14z" fill="' + P.pur + '"/>' +
    '<path d="M19 50h26" stroke="' + P.purD + '" stroke-width="2.5" opacity=".6"/>';

  I.seller =
    '<circle cx="32" cy="17" r="9" fill="' + P.crm + '" stroke="' + P.brnD + '" stroke-width="2"/>' +
    '<path d="M21 38c0-7 5-11 11-11s11 4 11 11z" fill="' + P.red + '"/>' +
    '<rect x="8" y="38" width="48" height="6" rx="2" fill="' + P.brn + '"/>' +
    '<path d="M12 44h40v12H12z" fill="' + P.crm + '" stroke="' + P.brnD + '" stroke-width="2"/>' +
    '<circle cx="21" cy="50" r="3.5" fill="' + P.grn + '"/>' +
    '<circle cx="32" cy="50" r="3.5" fill="' + P.org + '"/>' +
    '<circle cx="43" cy="50" r="3.5" fill="' + P.red + '"/>';

  I.price =
    '<path d="M34 8H14a6 6 0 0 0-6 6v20l24 24 22-22z" fill="' + P.yel + '"/>' +
    '<path d="M34 8H14a6 6 0 0 0-6 6v20l24 24 22-22z" fill="none" stroke="' + P.yelD + '" stroke-width="2.5" stroke-linejoin="round"/>' +
    '<circle cx="20" cy="20" r="4.5" fill="' + P.wht + '" stroke="' + P.yelD + '" stroke-width="2"/>' +
    '<text x="38" y="44" font-family="Segoe UI,Arial" font-size="20" font-weight="700" fill="' + P.ink + '" text-anchor="middle" transform="rotate(-45 38 44)">$</text>';

  /* ---------- singular / plural aliases ----------
     The keyword card looks words up exactly as the speaker said them,
     so both forms need to resolve to a drawing. */
  var ALIAS = {
    grape: 'grapes', apples: 'apple', oranges: 'orange', bananas: 'banana',
    egg: 'eggs', boxes: 'box', cans: 'can', bottles: 'bottle',
    pounds: 'pound', dollars: 'dollar', buy: 'shopping', list: 'list',
    farms: 'farm', trees: 'tree', trucks: 'truck', prices: 'price',
    /* Words the reading passages use that an existing drawing already
       says exactly. Aliased rather than redrawn, so the keyword card and
       the gloss box show the same picture for the same idea. */
    bags: 'bag', children: 'child',
    market: 'shopping', shopper: 'shopping', shoppers: 'shopping',
    container: 'box', containers: 'box',
    receipt: 'list', delivery: 'truck',
    meal: 'plate', dinner: 'plate', picnic: 'plate',
    group: 'fruit', groups: 'fruit',
    sweet: 'candy', bitter: 'broccoli'
  };
  Object.keys(ALIAS).forEach(function (k) { if (!I[k] && I[ALIAS[k]]) I[k] = I[ALIAS[k]]; });

  /* ---------- helpers ---------- */
  function svg(name, size, cls, label) {
    var body = I[name] || I.question;
    return '<svg class="ico ' + (cls || '') + '" viewBox="0 0 64 64" width="' + (size || 40) +
      '" height="' + (size || 40) + '" role="img" aria-label="' + (label || name) + '">' + body + '</svg>';
  }
  function has(name) { return Object.prototype.hasOwnProperty.call(I, name); }

  return { raw: I, svg: svg, has: has, palette: P };
})();
