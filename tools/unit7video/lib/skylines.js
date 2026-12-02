/* City / site silhouettes used behind the characters, shared by the lesson
   renderer and the people-focused renderer. */
(function (global) {
/* one server rack for the data-centre backdrop */
function RACK(x, top) {
  var y = 276 - top, w = 84, out = '<rect x="' + x + '" y="' + y + '" width="' + w +
    '" height="' + top + '"/>';
  for (var i = y + 12; i < 270; i += 18) {
    out += '<rect x="' + (x + 10) + '" y="' + i + '" width="' + (w - 20) +
           '" height="7" opacity=".45"/>';
  }
  return out;
}

/* ------------------------------------------------------------- skylines */
var SKY = {
  damascus:
    '<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax meet">' +
    '<g fill="currentColor">' +
    '<rect x="0" y="210" width="1200" height="90"/>' +
    '<rect x="40" y="170" width="120" height="60"/><rect x="70" y="150" width="20" height="24"/>' +
    '<path d="M200 190a56 56 0 0 1 112 0v40H200z"/><rect x="196" y="186" width="120" height="14"/>' +
    '<rect x="180" y="110" width="20" height="120" rx="8"/><circle cx="190" cy="104" r="12"/>' +
    '<rect x="312" y="110" width="20" height="120" rx="8"/><circle cx="322" cy="104" r="12"/>' +
    '<rect x="360" y="160" width="90" height="70"/><rect x="470" y="130" width="70" height="100"/>' +
    '<path d="M560 200a44 44 0 0 1 88 0v30h-88z"/><rect x="556" y="196" width="96" height="12"/>' +
    '<rect x="670" y="150" width="110" height="80"/><rect x="700" y="120" width="16" height="34"/>' +
    '<rect x="800" y="175" width="80" height="55"/>' +
    '<rect x="900" y="100" width="18" height="130" rx="7"/><circle cx="909" cy="94" r="11"/>' +
    '<path d="M930 195a40 40 0 0 1 80 0v35h-80z"/>' +
    '<rect x="1030" y="160" width="100" height="70"/><rect x="1140" y="185" width="60" height="45"/>' +
    '</g></svg>',
  shanghai:
    '<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax meet">' +
    '<g fill="currentColor">' +
    '<rect x="0" y="220" width="1200" height="80"/>' +
    '<rect x="40" y="150" width="70" height="80"/><rect x="130" y="120" width="56" height="110"/>' +
    '<rect x="300" y="60" width="54" height="170"/><path d="M300 60l27-34 27 34z"/>' +
    '<rect x="318" y="8" width="18" height="24"/>' +
    '<circle cx="430" cy="92" r="34"/><circle cx="430" cy="172" r="22"/>' +
    '<rect x="422" y="40" width="16" height="190"/><rect x="424" y="4" width="12" height="40"/>' +
    '<path d="M520 230V86l34-28 34 28v144z"/><rect x="546" y="34" width="14" height="30"/>' +
    '<rect x="630" y="110" width="60" height="120"/><path d="M630 110l30-30 30 30z"/>' +
    '<path d="M730 230V70c0-10 40-10 40 0v160z"/><rect x="742" y="40" width="14" height="34"/>' +
    '<rect x="820" y="140" width="76" height="90"/><rect x="930" y="96" width="46" height="134"/>' +
    '<path d="M930 96l23-26 23 26z"/>' +
    '<rect x="1010" y="160" width="80" height="70"/><rect x="1120" y="130" width="60" height="100"/>' +
    '</g></svg>',
  datacenter:
    '<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax meet">' +
    '<g fill="currentColor">' +
    '<rect x="0" y="276" width="1200" height="24"/>' +
    RACK(40, 96) + RACK(150, 60) + RACK(258, 130) + RACK(366, 80) +
    RACK(474, 110) + RACK(582, 52) + RACK(690, 124) + RACK(798, 74) +
    RACK(906, 104) + RACK(1014, 64) + RACK(1108, 92) +
    '</g></svg>',
  port:
    '<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax meet">' +
    '<g fill="currentColor">' +
    '<rect x="0" y="262" width="1200" height="38"/>' +
    /* gantry cranes */
    '<path d="M70 262V96h190v166h-18V114H88v148z"/><rect x="60" y="86" width="210" height="14"/>' +
    '<rect x="150" y="100" width="12" height="70"/><rect x="128" y="166" width="56" height="30"/>' +
    '<path d="M430 262V76h190v186h-18V94H448v168z"/><rect x="420" y="66" width="210" height="14"/>' +
    '<rect x="510" y="80" width="12" height="86"/><rect x="488" y="162" width="56" height="30"/>' +
    /* stacked containers */
    '<rect x="700" y="214" width="86" height="24"/><rect x="700" y="240" width="86" height="24"/>' +
    '<rect x="794" y="240" width="86" height="24"/><rect x="888" y="214" width="86" height="24"/>' +
    '<rect x="888" y="240" width="86" height="24"/><rect x="982" y="240" width="86" height="24"/>' +
    '<rect x="1076" y="214" width="86" height="50"/>' +
    '</g></svg>',
  plant:
    '<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax meet">' +
    '<g fill="currentColor">' +
    '<rect x="0" y="266" width="1200" height="34"/>' +
    '<path d="M60 266V150l70 44V150l70 44V96h120v170z"/>' +
    '<rect x="196" y="60" width="26" height="40"/><rect x="246" y="60" width="26" height="40"/>' +
    '<path d="M360 266V176h150v90z"/><rect x="396" y="130" width="22" height="48"/>' +
    '<circle cx="620" cy="190" r="56"/><rect x="564" y="190" width="112" height="76"/>' +
    '<path d="M740 266V140h110v126z"/><rect x="770" y="104" width="20" height="38"/>' +
    '<path d="M900 266V170l64 38v-38l64 38v58z"/>' +
    '<rect x="1060" y="196" width="110" height="70"/>' +
    '</g></svg>',
  bank:
    '<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax meet">' +
    '<g fill="currentColor">' +
    '<rect x="0" y="268" width="1200" height="32"/>' +
    '<path d="M300 268V120h600v148z" opacity=".55"/>' +
    '<path d="M280 120L600 30l320 90z"/><rect x="280" y="120" width="640" height="18"/>' +
    '<rect x="350" y="150" width="34" height="112"/><rect x="440" y="150" width="34" height="112"/>' +
    '<rect x="530" y="150" width="34" height="112"/><rect x="620" y="150" width="34" height="112"/>' +
    '<rect x="710" y="150" width="34" height="112"/><rect x="800" y="150" width="34" height="112"/>' +
    '<rect x="270" y="262" width="660" height="14"/>' +
    '<rect x="80" y="200" width="120" height="68"/><rect x="1000" y="190" width="130" height="78"/>' +
    '</g></svg>',
  boardroom:
    '<svg viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax meet">' +
    '<g fill="currentColor">' +
    '<rect x="0" y="282" width="1200" height="18"/>' +
    '<rect x="500" y="40" width="200" height="120" rx="8"/>' +
    '<rect x="540" y="160" width="120" height="10"/>' +
    '<ellipse cx="600" cy="236" rx="420" ry="28"/>' +
    '<rect x="180" y="236" width="840" height="34"/>' +
    '<rect x="150" y="196" width="46" height="74" rx="10"/>' +
    '<rect x="320" y="188" width="46" height="60" rx="10"/>' +
    '<rect x="470" y="184" width="46" height="54" rx="10"/>' +
    '<rect x="684" y="184" width="46" height="54" rx="10"/>' +
    '<rect x="834" y="188" width="46" height="60" rx="10"/>' +
    '<rect x="1004" y="196" width="46" height="74" rx="10"/>' +
    '</g></svg>'
};

/* -------------------------------------------------------------- handset */

  global.SKYLINES = SKY;
})(window);
