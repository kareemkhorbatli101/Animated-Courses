/* ============================================================
   Shared scene parts. One rig, every unit.

   This file exists because the alternative - a copy of the
   person drawing inside each unit's scenes.js - guarantees that
   a fix to the face, the headscarf or the mouth lands in one
   unit and not the other.

   Nothing here knows what a unit is about. Unit-specific
   drawings live in unitN/scenes.js and call these.
   ============================================================ */
window.FIG = (function () {
  var P = window.ICONS.palette;

  /* An icon from the unit's own icon set, placed and scaled. */
  function ico(name, x, y, size) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + (size / 64) + ')">' +
      (window.ICONS.raw[name] || window.ICONS.raw.question) + '</g>';
  }

  var SKIN = ['#c98f63', '#a9754d', '#e0ab7d', '#8d5f3c', '#d59b72'];
  var SHIRT = ['#3f7d6b', '#8e5b7d', '#4b6f99', '#b4713f', '#5d7a4a', '#9c4b48'];
  var HAIRC = ['#2d2420', '#4a3328', '#1f1a17', '#53382a'];

  /* A person. opts: {name, g:'m'|'f', skin, shirt, hair, scarf,
                      faceAdd, bodyAdd}

     STRUCTURE MATTERS HERE, and it is not decoration:

       <g class="pr" transform="translate(x,y) scale(s)">   <- placement
         <rect class="pr-ring">                             <- speaking frame
         ...body, neck...                      (bodyAdd goes here)
         <g class="pr-head"> head, face, mouth </g>         <- the nod
       </g>

     The placement lives in a transform ATTRIBUTE. A CSS `transform`
     declaration does not add to that attribute, it REPLACES it - so a
     rule as small as `.speaking{transform:translateY(-4px)}` threw the
     placement away and redrew the speaker at the picture's origin at
     scale 1, in the top-left corner, mostly clipped. Measured: a figure
     at 470,1024 35x63 became 31,855 49x87 the moment she spoke.
     Nothing in this file or in engine.css may put a CSS transform on
     .pr. The movement goes on .pr-head, which has no attribute to lose,
     and the frame is drawn here rather than animated into existence.

     The head is its own group for a second reason: the scenes draw
     props NEXT to people in canvas coordinates - the doctor's coat, the
     clerk's headset, the phones - and those cannot follow a moving
     body. A head that nods leaves every one of them aligned. */
  /* skin / shirt / hair, from the palette index or from an explicit
     colour. A clothes unit needs to say "a BLUE dress", not "shirt 2",
     so every garment colour can be given outright. */
  function skinOf(o) { return o.skinColor || SKIN[(o.skin || 0) % SKIN.length]; }
  function shirtOf(o) { return o.shirtColor || SHIRT[(o.shirt || 0) % SHIRT.length]; }
  function hairOf(o) { return o.hairColor || HAIRC[(o.hair || 0) % HAIRC.length]; }

  /* The head, face and mouth: ONE drawing, used by every rig below.
     Returns the inside of .pr-head, not the group itself. */
  function headOf(o) {
    var skin = skinOf(o), hair = hairOf(o), scarf = o.scarf || null;
    var head = '';
    if (scarf) {
      // headscarf: drawn UNDER the face, never over it
      head =
        '<path d="M-30 4c0-22 13-36 30-36s30 14 30 36c0 10-3 20-8 26l6 30H-28l6-30c-5-6-8-16-8-26z" fill="' + scarf + '"/>' +
        '<circle cx="0" cy="0" r="21" fill="' + skin + '"/>' +
        '<path d="M-22 -4c0-16 10-26 22-26s22 10 22 26c0 4-1 7-2 9-3-12-10-19-20-19s-17 7-20 19c-1-2-2-5-2-9z" fill="' + scarf + '"/>';
    } else {
      head =
        '<circle cx="0" cy="0" r="22" fill="' + skin + '"/>' +
        (o.g === 'f'
          /* Long hair in THREE pieces - a fringe and two side locks -
             because the single closed path this replaces ran its inner
             edge through y=4, which is BELOW the eyes at y=2. It filled
             the whole face. At scene size the eyes became 2px dots on
             dark brown and every woman in both units looked faceless,
             while the men were fine; it took a figure blown up to 1.6
             to see it. The fringe must stop at y=-8, above the eyes. */
          ? '<path d="M-24 1A24 26 0 0 1 24 1C18-12 10-8 0-8S-18-12-24 1z" fill="' + hair + '"/>' +
            '<path d="M-24 1c-1 11 1 21 3 27l-3 10h9l2-15c-5-6-9-14-11-22z" fill="' + hair + '"/>' +
            '<path d="M24 1c1 11-1 21-3 27l3 10h-9l-2-15c5-6 9-14 11-22z" fill="' + hair + '"/>'
          : '<path d="M-23 -2c0-16 10-26 23-26s23 10 23 26c0 2 0 4-1 6-4-10-11-15-22-15s-18 5-22 15c-1-2-1-4-1-6z" fill="' + hair + '"/>');
    }
    return head +
      '<circle cx="-7" cy="2" r="2.6" fill="#22313a"/><circle cx="8" cy="2" r="2.6" fill="#22313a"/>' +
      '<path d="M-6 11q7 5 13 0" fill="none" stroke="#8a4f3d" stroke-width="2.4" stroke-linecap="round"/>' +
      '<g class="pr-mouth"><ellipse cx="0.5" cy="12" rx="5" ry="3.4" fill="#7d3f33" opacity="0"/></g>' +
      (o.faceAdd || '');
  }

  /* The frame that marks the speaker. Always drawn, shown by CSS. */
  var RING = '<rect class="pr-ring" x="-30" y="-32" width="60" height="62" rx="13" fill="none" ' +
    'stroke="#2f7d5f" stroke-width="2.4" vector-effect="non-scaling-stroke"/>';

  function open(x, y, s, o) {
    return '<g class="pr" data-speaker="' + (o.name || '') + '" transform="translate(' + x + ',' + y +
      ') scale(' + s + ')">' + RING;
  }

  function person(x, y, s, o) {
    o = o || {};
    var skin = skinOf(o);
    var shirt = shirtOf(o);
    return open(x, y, s, o) +
      // body
      '<path d="M-34 96c0-34 12-52 34-52s34 18 34 52z" fill="' + shirt + '"/>' +
      '<path d="M-34 96c0-34 12-52 34-52s34 18 34 52z" fill="#000" opacity=".08"/>' +
      '<path d="M-34 96c0-34 12-52 34-52s34 18 34 52z" fill="' + shirt + '"/>' +
      // neck
      '<path d="M-9 14h18v18h-18z" fill="' + skin + '"/>' +
      '<path d="M-9 20q9 8 18 0v12h-18z" fill="#000" opacity=".12"/>' +
      (o.bodyAdd || '') +
      '<g class="pr-head">' + headOf(o) + '</g>' +
      /* topAdd is drawn last, over everything, but still inside the
         placement group: a sore-spot glow on a forehead has to sit ON
         the head, not under it. */
      (o.topAdd || '') +
      '</g>';
  }

  /* ===== the standing figure, head to shoes =====
     person() above is a bust: it stops at y=96 and has no legs, which
     is right for a counter or a desk and useless for a unit about
     clothes - half the words name things you wear below the waist.
     This one is the same head, face and mouth on a full body, so a
     scene can say "a red T-shirt, white shorts and a blue hat" and
     draw exactly that.

     Local coordinates, head centred on 0,0:
       neck 14..34   torso 34..104   hips 104   legs ..186   shoes ..200
     opts, all optional:
       top     colour of the shirt/T-shirt/sweater on the torso
       bottom  colour of the pants/shorts/skirt
       wear    'pants' | 'shorts' | 'skirt' | 'dress' | 'none'
       shoes   colour of the shoes; 'boots' draws them tall
       hat     colour of a cap, or null
       jacket  colour of an open jacket or coat over the top
       belt    colour of a belt at the waist
       sleeve  'long' | 'short'  (default short)
     Everything else is as person(). */
  function figure(x, y, s, o) {
    o = o || {};
    var skin = skinOf(o);
    var top = o.top || shirtOf(o);
    var wear = o.wear || 'pants';
    var bottom = o.bottom || '#4a5560';
    var sh = o.shoes || '#3a3a3a';
    var long = o.sleeve === 'long';
    /* Every garment carries a faint dark edge. Without it a WHITE shirt
       on a pale wall has no outline at all - and white is one of the
       nine colour words this unit teaches, so the one garment the
       learner must be able to see would be the one that vanishes. */
    var EDGE = ' stroke="#00000026" stroke-width="2" stroke-linejoin="round"';
    var g = '';

    /* legs and shoes first: everything else is drawn over them */
    if (wear !== 'dress' && wear !== 'skirt') {
      g += '<path d="M-17 100h12v86h-12zM5 100h12v86H5z" fill="' + skin + '"/>';
    }
    var tall = o.shoes === 'boots' || o.boots;
    var bootC = o.bootColor || sh;
    if (tall) {
      g += '<path d="M-19 150h16v46h-16zM3 150h16v46H3z" fill="' + bootC + '"/>' +
        '<path d="M-21 190h20v10h-20zM1 190h20v10H1z" fill="' + bootC + '"/>';
    } else {
      g += '<ellipse cx="-11" cy="194" rx="11" ry="6" fill="' + sh + '"/>' +
        '<ellipse cx="11" cy="194" rx="11" ry="6" fill="' + sh + '"/>';
    }

    /* what is worn below the waist */
    if (wear === 'pants') {
      g += '<path d="M-20 100h40v16l-5 62h-13l-2-44-2 44h-13l-5-62z" fill="' + bottom + '"' + EDGE + '/>';
    } else if (wear === 'shorts') {
      g += '<path d="M-20 100h40v12l-4 30h-13l-3-20-3 20h-13l-4-30z" fill="' + bottom + '"' + EDGE + '/>';
    } else if (wear === 'skirt') {
      g += '<path d="M-20 100h40l12 48h-64z" fill="' + bottom + '"' + EDGE + '/>' +
        '<path d="M-14 148h10v38h-10zM4 148h10v38H4z" fill="' + skin + '"/>';
    }

    /* the torso: a T-shirt, a sweater or the top half of a dress */
    if (wear === 'dress') {
      g += '<path d="M-24 36q24-10 48 0l4 24-8 2 14 86H-30l14-86-8-2z" fill="' + top + '"' + EDGE + '/>' +
        '<path d="M-14 146h10v40h-10zM4 146h10v40H4z" fill="' + skin + '"/>';
    } else {
      g += '<path d="M-24 36q24-10 48 0l5 26-9 3v41h-40V65l-9-3z" fill="' + top + '"' + EDGE + '/>';
    }
    /* arms: bare below the sleeve */
    if (long) {
      g += '<path d="M-29 40l-7 52h12l9-46zM29 40l7 52H24l-9-46z" fill="' + top + '"/>' +
        '<circle cx="-31" cy="96" r="6" fill="' + skin + '"/><circle cx="31" cy="96" r="6" fill="' + skin + '"/>';
    } else {
      g += '<path d="M-29 40l-5 26h11l6-22zM29 40l5 26H23l-6-22z" fill="' + top + '"/>' +
        '<path d="M-33 64h9l-3 30h-8zM33 64h-9l3 30h8z" fill="' + skin + '"/>';
    }
    if (o.belt) {
      g += '<rect x="-21" y="98" width="42" height="9" rx="2" fill="' + o.belt + '"/>' +
        '<rect x="-5" y="97" width="11" height="11" rx="2" fill="#e9c22f"/>';
    }
    if (o.jacket) {
      g += '<path d="M-26 36q10-6 12-2l-6 30 4 44h-16l-4-44z" fill="' + o.jacket + '"/>' +
        '<path d="M26 36q-10-6-12-2l6 30-4 44h16l4-44z" fill="' + o.jacket + '"/>';
    }
    /* neck */
    g += '<path d="M-9 14h18v24h-18z" fill="' + skin + '"/>' +
      '<path d="M-9 22q9 8 18 0v16h-18z" fill="#000" opacity=".12"/>';

    return open(x, y, s, o) + g + (o.bodyAdd || '') +
      '<g class="pr-head">' + headOf(o) +
      (o.hat
        ? '<path d="M-23-14q23-24 46 0z" fill="' + o.hat + '"/>' +
          '<rect x="-28" y="-16" width="56" height="7" rx="3.5" fill="' + o.hat + '"/>' +
          '<rect x="-28" y="-16" width="56" height="7" rx="3.5" fill="#000" opacity=".12"/>'
        : '') +
      '</g>' + (o.topAdd || '') + '</g>';
  }

  /* The same person, but unwell: the face carries the symptom so the
     picture - not only the caption - says what is wrong. Added for
     Unit 8, where every scene is about how somebody feels.
     sym: 'pain' | 'sad' | 'hot' | 'cough' | 'ok'  (default 'ok')
     spot: optional {x,y} - a red glow over the sore part, in the
     person's own coordinates (head is 0,0; the body runs down to 96). */
  function patient(x, y, s, o) {
    o = o || {};
    var sym = o.sym || 'ok';
    var add = '';
    if (sym === 'pain' || sym === 'sad') {
      /* brows down, mouth turned down */
      add += '<path d="M-13 -6l10 3M13 -6l-10 3" stroke="#3a2a22" stroke-width="2.6" stroke-linecap="round"/>' +
        '<path d="M-6 15q7 -6 13 0" fill="none" stroke="#8a4f3d" stroke-width="2.6" stroke-linecap="round"/>';
    }
    if (sym === 'hot') {
      /* flushed cheeks + sweat */
      add += '<circle cx="-14" cy="7" r="5" fill="#d9584a" opacity=".45"/>' +
        '<circle cx="15" cy="7" r="5" fill="#d9584a" opacity=".45"/>' +
        '<path d="M-20 -14q-4 6 0 9q4-3 0-9z" fill="#7fb8dd"/>' +
        '<path d="M-6 15q7 -5 13 0" fill="none" stroke="#8a4f3d" stroke-width="2.6" stroke-linecap="round"/>';
    }
    if (sym === 'cough') {
      /* eyes squeezed shut, open mouth, a puff of air */
      add += '<path d="M-11 1q4 -4 8 0M3 1q4 -4 8 0" stroke="#22313a" stroke-width="2.6" fill="none" stroke-linecap="round"/>' +
        '<ellipse cx="0.5" cy="13" rx="6" ry="4.6" fill="#7d3f33"/>' +
        '<g opacity=".6" fill="#bcd6e0"><circle cx="16" cy="15" r="4"/><circle cx="25" cy="12" r="3"/><circle cx="32" cy="16" r="2.4"/></g>';
    }
    /* A sore spot can be anywhere - Kara holds her stomach, Paula's is on
       her forehead - so it goes on top of the whole figure, not inside
       the head group and not under it. */
    var spot = '';
    if (o.spot) {
      spot = '<g transform="translate(' + o.spot.x + ',' + o.spot.y + ')">' +
        '<circle r="13" fill="#e35d4b" opacity=".28"/><circle r="7" fill="#e35d4b" opacity=".45"/></g>';
    }
    /* The extras are HANDED to person() for the right group rather than
       spliced into its output string. The splice they replace cut the
       closing tag by a hard-coded length that was wrong by two, which
       malformed the SVG: three of four people silently vanished from the
       waiting room and the picture still looked like a picture. A
       parameter cannot be off by two. */
    var oo = {};
    for (var k in o) { if (Object.prototype.hasOwnProperty.call(o, k)) oo[k] = o[k]; }
    oo.faceAdd = (o.faceAdd || '') + add;
    oo.topAdd = (o.topAdd || '') + spot;
    return person(x, y, s, oo);
  }

  function sky(a, b) {
    return '<rect width="800" height="380" fill="' + a + '"/>' +
      '<rect y="300" width="800" height="80" fill="' + b + '"/>';
  }

  /* Labels are sized for the SVG scaled into a ~570px column, not for
     the 800px canvas: anything under ~15px here is unreadable there. */
  function tag(x, y, w, text, fill, color) {
    return '<g transform="translate(' + x + ',' + y + ')">' +
      '<rect width="' + w + '" height="28" rx="14" fill="' + (fill || '#fffdf2') + '" stroke="#b9c6bf" stroke-width="1.5"/>' +
      '<text x="' + (w / 2) + '" y="19" font-family="Segoe UI,Arial" font-size="15" font-weight="700" ' +
      'fill="' + (color || P.ink) + '" text-anchor="middle">' + text + '</text></g>';
  }

  function crate(x, y, w, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="5" fill="' + P.brn + '"/>' +
      '<rect x="' + (x + 4) + '" y="' + (y + 4) + '" width="' + (w - 8) + '" height="' + (h - 8) + '" rx="3" fill="' + P.crm + '"/>';
  }

  /* Plain left-aligned text. Unit 8's scenes carry forms, labels and
     calendars, which are mostly rows of words rather than produce. */
  function txt(x, y, text, size, weight, color, anchor) {
    return '<text x="' + x + '" y="' + y + '" font-family="Segoe UI,Arial" font-size="' + (size || 16) +
      '" font-weight="' + (weight || 600) + '" fill="' + (color || P.ink) + '"' +
      (anchor ? ' text-anchor="' + anchor + '"' : '') + '>' + text + '</text>';
  }

  /* A sheet of paper or a card: the background for a form, a label,
     a note or a page of a book. */
  function card(x, y, w, h, fill, stroke) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="8" fill="' +
      (fill || '#fffdf4') + '" stroke="' + (stroke || '#c3b89c') + '" stroke-width="3"/>';
  }

  /* A speech bubble with a tail pointing down-left, for the scenes
     where what somebody SAYS is the evidence a question asks about. */
  function bubble(x, y, w, h, text, size) {
    return '<g transform="translate(' + x + ',' + y + ')">' +
      '<rect width="' + w + '" height="' + h + '" rx="12" fill="#ffffff" stroke="#8aa29b" stroke-width="2.5"/>' +
      '<path d="M18 ' + h + 'l6 16 16-16z" fill="#ffffff" stroke="#8aa29b" stroke-width="2.5"/>' +
      '<path d="M19 ' + h + 'h20" stroke="#ffffff" stroke-width="4"/>' +
      '<text x="' + (w / 2) + '" y="' + (h / 2 + 6) + '" font-family="Segoe UI,Arial" font-size="' + (size || 16) +
      '" font-weight="700" fill="' + P.ink + '" text-anchor="middle">' + text + '</text></g>';
  }

  /* A check mark, used by the calendar and the medicine-label scenes. */
  function tick(x, y, s, color) {
    return '<path transform="translate(' + x + ',' + y + ') scale(' + (s || 1) + ')" ' +
      'd="M0 8l6 7 13-16" fill="none" stroke="' + (color || '#2f8f5b') + '" stroke-width="4" ' +
      'stroke-linecap="round" stroke-linejoin="round"/>';
  }

  /* ============================================================
     CUE GLYPHS - the picture that stands IN PLACE OF the line
     ============================================================

     Cue mode shows the learner a picture instead of their words, and
     it has to carry the WHOLE line: not the nouns in it. "Is 2:00 OK?"
     is a clock reading two o'clock, a tick and a question mark - the
     time, the thing being asked about it, and the fact that it is a
     question. A noun icon on its own cannot tell "Is 2:00 OK?" from
     "It's at 2:00", and those are different turns in one conversation.

     So a cue is a SEQUENCE, written as a string of tokens:

         'yes . money:1 per lb:1'     Yes, I do. They're one dollar a pound.
         'me not like cabbage'        I don't like cabbage.
         'head:Mina like eggs ask'    Does Mina like eggs?

     Four kinds of token:

       an act glyph   need, have, like, ask, yes, no, where, hello ...
                      the grammar and the speech act, drawn once here
                      and shared by every unit
       an icon        any name in the unit's own icon set - the nouns
       a measure      n:2  money:4  lb:1  time:200  dow:3
                      a numeral with its unit: a count, a price, a
                      weight, a clock reading two o'clock, a weekday
       a face         face:Sara - the character's own face, cloned by
                      the engine out of the scene the learner has been
                      watching. NOT a generic girl: within one mission
                      the cast is visually distinct, and the face the
                      cue shows is literally the face that was talking.
                      It was spelled head:Sara until Unit 8, whose icon
                      set has a `head` - the body part the unit teaches.
                      One spelling could not mean both, and the one that
                      would have won silently is the icon: the name would
                      have been dropped and a head drawn in its place.

     Two tokens are modifiers rather than pictures:

       not    draws a red bar across the NEXT glyph, so one drawing
              serves "like" and "doesn't like", "need" and "don't
              need". That is why there is no `dislike` glyph.
       .      a sentence break, drawn as a thin divider

     NOTHING HERE MAY RENDER A WORD of the line. A glyph may carry a
     numeral, a ?, a + or an = - those are symbols a learner reads in
     any language - but the moment a cue falls back to printing the
     English, cue mode has quietly become actual-line mode and no
     count can tell which lines were really authored. There is no
     fallback: an unknown token is an error the gate fails on.

     This file builds STRINGS and knows nothing about the DOM. A head
     is emitted as an empty placeholder carrying data-head, and the
     engine fills it from the live scene - that way the gate can check
     a cue without a browser.  */

  /* A cue glyph is SHARED: the same drawing in every unit. Anything it
     takes from the unit's palette it takes on trust, and a palette is
     per unit - unit8's has no `brn` at all. `fill="undefined"` is not a
     paint value, so the browser drops the declaration and paints the
     shape BLACK, which is a drawing that renders, looks deliberate and
     is wrong. Four glyphs did exactly that in Unit 8 (bring, in,
     school, snack), and Unit 8 ships `in` in two cues.
     The wood pair is therefore declared HERE, at Unit 7's values - the
     unit these four were drawn for, so Unit 7 is unchanged - and a
     glyph below reaches for P only where every unit's palette has the
     key (ink, red, yel, crm, gry, grnP have all been checked). */
  var CUEC = {
    ink: P.ink, good: '#2f8f5b', bad: P.redD, warm: P.orgD,
    skin: '#d59b72', cloth: '#4b6f99', line: '#7f9199',
    wood: '#a97444', woodD: '#7f5229'
  };

  /* a question mark, an equals, a plus: symbols, not words */
  function sym(ch, size, color) {
    return '<text x="32" y="' + (32 + (size || 40) * 0.35) + '" text-anchor="middle" ' +
      'font-family="Segoe UI,Arial" font-weight="800" font-size="' + (size || 40) +
      '" fill="' + (color || CUEC.ink) + '">' + ch + '</text>';
  }
  /* a numeral inside a glyph */
  function numText(n, x, y, size, color) {
    return '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Segoe UI,Arial" ' +
      'font-weight="800" font-size="' + size + '" fill="' + (color || CUEC.ink) + '">' + n + '</text>';
  }
  /* a plain standing body, used by the pronoun glyphs */
  function body(cx, color, small) {
    var hr = small ? 7 : 9, ty = small ? 26 : 24;
    return '<circle cx="' + cx + '" cy="' + (small ? 20 : 18) + '" r="' + hr + '" fill="' + CUEC.skin + '"/>' +
      '<path d="M' + (cx - 13) + ' 52c0-14 6-' + (small ? 20 : 22) + ' 13-' + (small ? 20 : 22) +
      's13 ' + (small ? 6 : 8) + ' 13 ' + (small ? 20 : 22) + 'z" fill="' + color + '"/>' +
      '<rect x="' + (cx - 3) + '" y="' + ty + '" width="6" height="6" fill="' + CUEC.skin + '"/>';
  }
  function arrow(d, color) {
    return '<path d="' + d + '" fill="none" stroke="' + (color || CUEC.ink) +
      '" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>';
  }

  var G = {};

  /* ---- the speech act ---- */
  G.ask    = sym('?', 46, CUEC.warm);
  G.what   = '<rect x="12" y="14" width="40" height="36" rx="6" fill="none" stroke="' + CUEC.line +
             '" stroke-width="4" stroke-dasharray="6 5"/>' + sym('?', 28, CUEC.warm);
  G.yes    = '<circle cx="32" cy="32" r="22" fill="#e4f1e9"/>' +
             '<path d="M21 33l8 9 15-19" fill="none" stroke="' + CUEC.good +
             '" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>';
  G.no     = '<circle cx="32" cy="32" r="22" fill="#fdeae6"/>' +
             '<path d="M23 23l18 18M41 23L23 41" fill="none" stroke="' + CUEC.bad +
             '" stroke-width="6" stroke-linecap="round"/>';
  G.ok     = '<circle cx="32" cy="32" r="21" fill="none" stroke="' + CUEC.good + '" stroke-width="5"/>' +
             '<path d="M22 33l7 8 14-17" fill="none" stroke="' + CUEC.good +
             '" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>';
  G.good   = '<path d="M18 30h8v22h-8z" fill="' + CUEC.cloth + '"/>' +
             '<path d="M26 30c5 0 7-5 8-10 1-5 3-7 6-6s4 5 2 11h9c4 0 6 3 5 6l-4 15c-1 3-3 4-6 4H26z" ' +
             'fill="' + CUEC.skin + '" stroke="' + CUEC.ink + '" stroke-width="2" stroke-linejoin="round"/>';
  G.like   = '<path d="M32 50C14 38 10 29 14 22c4-7 13-6 18 1 5-7 14-8 18-1 4 7 0 16-18 28z" ' +
             'fill="' + P.red + '"/>';
  G.hello  = '<path d="M26 52c-8-5-12-14-10-22l3-12c1-4 6-3 6 1l-1 9 2-16c1-4 6-4 6 0l-1 14 2-15c1-4 6-4 6 0' +
             'l-1 15 3-10c1-4 6-3 5 1l-3 18c-2 9-9 17-17 17z" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2" stroke-linejoin="round"/>' +
             arrow('M50 14q6 4 0 10', CUEC.warm);
  G.thanks = '<circle cx="32" cy="30" r="19" fill="#fdf0d8" stroke="' + CUEC.warm + '" stroke-width="3"/>' +
             '<circle cx="25" cy="26" r="2.6" fill="' + CUEC.ink + '"/>' +
             '<circle cx="39" cy="26" r="2.6" fill="' + CUEC.ink + '"/>' +
             '<path d="M23 36q9 9 18 0" fill="none" stroke="' + CUEC.ink +
             '" stroke-width="3.4" stroke-linecap="round"/>';
  G.sorry  = '<circle cx="32" cy="30" r="19" fill="#eef2f0" stroke="' + CUEC.line + '" stroke-width="3"/>' +
             '<circle cx="25" cy="26" r="2.6" fill="' + CUEC.ink + '"/>' +
             '<circle cx="39" cy="26" r="2.6" fill="' + CUEC.ink + '"/>' +
             '<path d="M23 42q9-9 18 0" fill="none" stroke="' + CUEC.ink +
             '" stroke-width="3.4" stroke-linecap="round"/>';
  /* Two palms pressed together, and this is the THIRD drawing of it.
     A rounded tub with a line down it read as a basket; narrow paths
     from x=24 to x=40 read as a feather. At 54 screen pixels a glyph
     has to use the whole square, so each palm is a wide rounded shape
     filling its half, they meet on the centre line, and a wrist band
     closes the bottom. Detail finer than about three pixels is not
     there at chip size, whatever it looks like in the file. */
  G.please = '<path d="M30 56H18c-3 0-5-2-5-5V28c0-4 2-7 5-8 4-1 7 1 8 5l4 13z" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2.6" stroke-linejoin="round"/>' +
             '<path d="M34 56h12c3 0 5-2 5-5V28c0-4-2-7-5-8-4-1-7 1-8 5l-4 13z" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2.6" stroke-linejoin="round"/>' +
             '<path d="M32 20v36" stroke="' + CUEC.ink + '" stroke-width="2.6" stroke-linecap="round"/>' +
             '<rect x="11" y="44" width="42" height="7" rx="3.5" fill="' + CUEC.cloth + '"/>' +
             '<path d="M8 16q-4 5 0 10M56 16q4 5 0 10" fill="none" stroke="' + CUEC.warm +
             '" stroke-width="3.6" stroke-linecap="round"/>';

  /* ---- what the speaker does ---- */
  G.need   = '<path d="M14 40h36c3 0 5 2 5 5s-2 5-5 5H14c-3 0-5-2-5-5s2-5 5-5z" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             arrow('M32 8v22M24 22l8 8 8-8', CUEC.good);
  G.have   = '<path d="M12 34c0 12 9 20 20 20s20-8 20-20z" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2.4" stroke-linejoin="round"/>' +
             '<circle cx="32" cy="22" r="10" fill="' + P.grnP + '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>';
  G.want   = '<path d="M12 16h40c3 0 5 2 5 5v16c0 3-2 5-5 5H28l-10 9v-9h-6c-3 0-5-2-5-5V21c0-3 2-5 5-5z" ' +
             'fill="#fff" stroke="' + CUEC.line + '" stroke-width="3" stroke-linejoin="round"/>' +
             '<path d="M32 38c-9-6-11-11-9-15 3-4 7-3 9 1 2-4 6-5 9-1 2 4 0 9-9 15z" fill="' + P.red + '"/>';
  G.see    = '<path d="M6 32c8-12 18-18 26-18s18 6 26 18c-8 12-18 18-26 18S14 44 6 32z" fill="#fff" ' +
             'stroke="' + CUEC.ink + '" stroke-width="3" stroke-linejoin="round"/>' +
             '<circle cx="32" cy="32" r="9" fill="' + CUEC.cloth + '"/>' +
             '<circle cx="32" cy="32" r="3.4" fill="' + CUEC.ink + '"/>';
  G.give   = '<path d="M8 30h26c3 0 5 2 5 5s-2 5-5 5H8c-3 0-5-2-5-5s2-5 5-5z" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             arrow('M40 35h18M50 27l8 8-8 8', CUEC.good);
  G.bring  = '<rect x="30" y="24" width="24" height="22" rx="4" fill="' + CUEC.wood +
             '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             arrow('M24 35H6M14 27l-8 8 8 8', CUEC.good);
  G.buy    = '<circle cx="42" cy="22" r="12" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="3"/>' +
             numText('$', 42, 28, 16, P.yelD) +
             '<path d="M6 38h26c3 0 5 2 5 5s-2 5-5 5H6c-3 0-5-2-5-5s2-5 5-5z" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>';
  G.go     = arrow('M10 32h38M36 20l12 12-12 12', CUEC.good) +
             '<circle cx="8" cy="46" r="3.4" fill="' + CUEC.line + '"/>' +
             '<circle cx="18" cy="50" r="3.4" fill="' + CUEC.line + '"/>';

  /* ---- who ---- */
  /* `me` was a person with a thin RED diagonal line across them, which
     is the negation motif almost exactly - at chip size it read as
     "not a person" rather than "I". The pointer is green, it ends in a
     real arrowhead, and it comes up from below the shoulder so it never
     crosses the figure. Nothing red may lie diagonally across a glyph
     except NOTBAR. */
  G.me     = body(32, CUEC.cloth) +
             '<path d="M56 50c-6 2-11-1-14-6" fill="none" stroke="' + CUEC.good +
             '" stroke-width="5" stroke-linecap="round"/>' +
             '<path d="M44 38l-3 11 11-2z" fill="' + CUEC.good + '"/>';
  G.you    = body(32, '#8e5b7d') +
             '<path d="M4 46c7 2 12-1 15-6" fill="none" stroke="' + CUEC.warm +
             '" stroke-width="5" stroke-linecap="round"/>' +
             '<path d="M20 36l3 11-11-2z" fill="' + CUEC.warm + '"/>';
  G.we     = body(20, CUEC.cloth, true) + body(44, '#8e5b7d', true);
  G.he     = body(32, CUEC.cloth) +
             '<path d="M23 11c0-6 4-9 9-9s9 3 9 9c0 1 0 2-1 2-1-4-4-6-8-6s-7 2-8 6c-1 0-1-1-1-2z" fill="#2d2420"/>';
  G.she    = body(32, '#8e5b7d') +
             '<path d="M22 20a10 11 0 0 1 20 0c-2-6-5-4-10-4s-8-2-10 4z" fill="#2d2420"/>' +
             '<path d="M22 20c0 5 1 9 2 12l-2 4h4l1-7c-2-2-4-6-5-9z" fill="#2d2420"/>' +
             '<path d="M42 20c0 5-1 9-2 12l2 4h-4l-1-7c2-2 4-6 5-9z" fill="#2d2420"/>';
  G.brother = body(32, '#5d7a4a', true) +
             '<path d="M24 14c0-5 4-8 8-8s8 3 8 8c0 1 0 2-1 2-1-3-3-5-7-5s-6 2-7 5c-1 0-1-1-1-2z" fill="#4a3328"/>';
  G.mother = body(32, '#9c4b48') +
             '<path d="M20 20c0-10 5-16 12-16s12 6 12 16c0 4-1 8-3 11l2 9H21l2-9c-2-3-3-7-3-11z" fill="#9c6f9a"/>' +
             '<circle cx="32" cy="18" r="9" fill="' + CUEC.skin + '"/>';
  /* A `?` placed somewhere other than the middle. sym() centres on 32,
     and reaching for its output with .replace() to move it was a string
     match on a coordinate this file computes - it broke the moment the
     font size changed. Position is a parameter. */
  function symAt(ch, x, y, size, color) {
    return '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Segoe UI,Arial" ' +
      'font-weight="800" font-size="' + size + '" fill="' + (color || CUEC.ink) + '">' + ch + '</text>';
  }
  G.whose  = body(24, CUEC.cloth) + symAt('?', 50, 32, 32, CUEC.warm);

  /* ---- logic and measure ---- */
  G.and    = sym('+', 46, CUEC.line);
  G.is     = sym('=', 46, CUEC.line);
  G.per    = sym('/', 46, CUEC.line);
  G.too    = '<rect x="10" y="20" width="26" height="26" rx="5" fill="none" stroke="' + CUEC.line +
             '" stroke-width="4"/>' +
             '<rect x="26" y="12" width="26" height="26" rx="5" fill="#fff" stroke="' + CUEC.good +
             '" stroke-width="4"/>';
  G.either = G.too + '<path d="M8 54L56 8" stroke="' + CUEC.bad + '" stroke-width="6" stroke-linecap="round"/>';

  /* ---- place and time ---- */
  G.here   = '<path d="M32 56c-10-14-16-21-16-28a16 16 0 0 1 32 0c0 7-6 14-16 28z" fill="' + P.red +
             '" stroke="' + CUEC.ink + '" stroke-width="2.4" stroke-linejoin="round"/>' +
             '<circle cx="32" cy="27" r="6" fill="#fff"/>';
  G.where  = G.here + symAt('?', 50, 28, 30, CUEC.warm);
  G["in"]  = '<path d="M12 28h40v26H12z" fill="' + CUEC.wood + '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             '<path d="M12 28l8-8h32l-8 8z" fill="' + P.crm + '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             arrow('M32 2v18M26 13l6 7 6-7', CUEC.good);
  G.today  = '<rect x="8" y="14" width="48" height="42" rx="5" fill="#fff" stroke="' + CUEC.ink + '" stroke-width="3"/>' +
             '<rect x="8" y="14" width="48" height="11" rx="5" fill="' + CUEC.cloth + '"/>' +
             '<rect x="18" y="31" width="11" height="10" rx="2" fill="' + P.grnP + '"/>' +
             '<rect x="35" y="31" width="11" height="10" rx="2" fill="' + CUEC.good + '"/>' +
             '<rect x="18" y="45" width="11" height="8" rx="2" fill="' + P.gry + '"/>';
  G.day    = '<circle cx="32" cy="32" r="13" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="3"/>' +
             arrow('M32 6v8M32 50v8M6 32h8M50 32h8M14 14l6 6M44 44l6 6M50 14l-6 6M20 44l-6 6', P.yelD);
  G.school = '<path d="M32 6l24 12H8z" fill="' + P.red + '" stroke="' + CUEC.ink + '" stroke-width="2.4" stroke-linejoin="round"/>' +
             '<rect x="12" y="18" width="40" height="34" fill="' + P.crm + '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             '<rect x="27" y="34" width="10" height="18" fill="' + CUEC.wood + '"/>' +
             '<rect x="17" y="24" width="8" height="8" fill="' + CUEC.cloth + '"/>' +
             '<rect x="39" y="24" width="8" height="8" fill="' + CUEC.cloth + '"/>';
  /* A paper lunch bag with its top folded over and an apple above the
     fold. The first try was narrow and tapered the wrong way, so it read
     as a takeaway coffee cup - the fold band looked like a cup sleeve.
     A bag widens towards the bottom; a cup narrows. */
  G.snack  = '<circle cx="32" cy="18" r="9" fill="' + P.red + '"/>' +
             '<path d="M32 10v-4" stroke="' + CUEC.woodD + '" stroke-width="2.6" stroke-linecap="round"/>' +
             '<path d="M12 28h40l3 28c0 3-2 5-5 5H14c-3 0-5-2-5-5z" fill="' + P.crm +
             '" stroke="' + CUEC.ink + '" stroke-width="2.6" stroke-linejoin="round"/>' +
             '<path d="M12 28h40v8H12z" fill="' + CUEC.wood + '" stroke="' + CUEC.ink + '" stroke-width="2.6"/>' +
             '<path d="M24 40v18M40 40v18" stroke="' + CUEC.woodD + '" stroke-width="2" opacity=".45"/>';

  /* ---- Unit 8: the clinic ----
     Unit 7 could lean on its nouns: a cue for "Where are the grapes?"
     has grapes in it. Unit 8 asks WHEN, HOW MUCH and HOW OFTEN, and
     those have no noun to point at, so the work is done here. */

  /* A clock face with hands that really read the time. The owner's own
     example for cue mode was "Is 2:00 OK?" -> a clock showing 2:00, a
     tick and a question mark, so the hands have to be placed from the
     hour and minute rather than drawn once and reused. */
  function clock(h, m, cx, cy, r) {
    function hand(deg, len, w, col) {
      var t = (deg - 90) * Math.PI / 180;
      return '<path d="M' + cx + ' ' + cy + 'L' + (cx + Math.cos(t) * len).toFixed(1) +
        ' ' + (cy + Math.sin(t) * len).toFixed(1) + '" stroke="' + col +
        '" stroke-width="' + w + '" stroke-linecap="round"/>';
    }
    var marks = '';
    [[0, -1], [1, 0], [0, 1], [-1, 0]].forEach(function (d) {
      marks += '<circle cx="' + (cx + d[0] * (r - 4)) + '" cy="' + (cy + d[1] * (r - 4)) +
        '" r="1.8" fill="' + CUEC.line + '"/>';
    });
    return '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="#ffffff" stroke="' +
      CUEC.ink + '" stroke-width="3"/>' + marks +
      hand(((h % 12) + m / 60) * 30, r * 0.50, 4.6, CUEC.ink) +
      hand(m * 6, r * 0.76, 3.2, CUEC.bad) +
      '<circle cx="' + cx + '" cy="' + cy + '" r="2.6" fill="' + CUEC.ink + '"/>';
  }

  G.when   = clock(3, 0, 28, 30, 18) + symAt('?', 52, 30, 28, CUEC.warm);
  /* three rising bars: an amount, whatever is being counted or poured */
  G.many   = '<rect x="12" y="38" width="11" height="16" rx="2.5" fill="' + CUEC.line + '"/>' +
             '<rect x="26" y="28" width="11" height="26" rx="2.5" fill="' + CUEC.cloth + '"/>' +
             '<rect x="40" y="16" width="11" height="38" rx="2.5" fill="' + CUEC.good + '"/>';
  /* the ? sits over the SHORT bar: at top right it landed on the tall
     one and the two shapes merged into one blob at chip size */
  G.howmany = G.many + symAt('?', 17, 28, 26, CUEC.warm);
  G.again  = '<path d="M32 12a20 20 0 1 1-14 6" fill="none" stroke="' + CUEC.good +
             '" stroke-width="5.4" stroke-linecap="round"/>' +
             '<path d="M29 3l13 9-13 9z" fill="' + CUEC.good + '"/>';
  G.howoften = G.again + symAt('?', 32, 42, 26, CUEC.warm);
  /* a clock inside the repeat arrow: not "again" but "again every N".
     At r=10 the face was a dark smudge at 54px and `every` read as a
     slightly dirty `again`; r=13 is the smallest that still shows two
     hands at chip size. */
  G.every  = G.again + clock(3, 0, 32, 35, 13);
  G.take   = '<circle cx="32" cy="38" r="19" fill="#fdf0d8" stroke="' + CUEC.warm + '" stroke-width="3"/>' +
             '<circle cx="25" cy="34" r="2.4" fill="' + CUEC.ink + '"/>' +
             '<circle cx="39" cy="34" r="2.4" fill="' + CUEC.ink + '"/>' +
             '<ellipse cx="32" cy="47" rx="7" ry="5.4" fill="' + CUEC.ink + '"/>' +
             '<circle cx="32" cy="10" r="7" fill="#ffffff" stroke="' + CUEC.bad + '" stroke-width="2.6"/>' +
             '<path d="M25.6 10h12.8" stroke="' + CUEC.bad + '" stroke-width="2.2"/>' +
             '<path d="M32 18v6" stroke="' + CUEC.good + '" stroke-width="4" stroke-linecap="round"/>';
  G.point  = '<rect x="10" y="26" width="26" height="24" rx="8" fill="' + CUEC.skin +
             '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             '<path d="M34 32h20c3 0 3 7 0 7H34z" fill="' + CUEC.skin + '" stroke="' + CUEC.ink +
             '" stroke-width="2.4" stroke-linejoin="round"/>' +
             '<rect x="11" y="44" width="24" height="8" rx="4" fill="' + CUEC.cloth + '"/>';
  /* an arrow INTO a place marker. `go` is an arrow away from one, and
     the pin is what keeps the two from reading as the same picture. */
  G.come   = '<path d="M50 57c-8-11-13-17-13-23a13 13 0 0 1 26 0c0 6-5 12-13 23z" fill="' + P.red +
             '" stroke="' + CUEC.ink + '" stroke-width="2.2" stroke-linejoin="round"/>' +
             '<circle cx="50" cy="33" r="4.6" fill="#ffffff"/>' +
             arrow('M4 30h22M18 22l8 8-8 8', CUEC.good);
  G.people = body(15, CUEC.cloth, true) + body(32, '#8e5b7d', true) + body(49, '#5d7a4a', true);
  /* a glass filled to a brim line: a week with no room left in it */
  G.full   = '<path d="M15 16h34v33c0 4-3 7-7 7H22c-4 0-7-3-7-7z" fill="#ffffff" stroke="' +
             CUEC.ink + '" stroke-width="2.8" stroke-linejoin="round"/>' +
             '<path d="M17 25h30v24c0 3-2 5-5 5H22c-3 0-5-2-5-5z" fill="' + CUEC.good + '"/>' +
             '<path d="M10 21h44" stroke="' + CUEC.bad + '" stroke-width="3.4" stroke-linecap="round"/>';
  /* `day` is a whole sun. Morning is half a sun ON a horizon, coming up. */
  G.morning = '<path d="M18 44a14 14 0 0 1 28 0z" fill="' + P.yel + '" stroke="' + P.yelD +
             '" stroke-width="2.6" stroke-linejoin="round"/>' +
             arrow('M32 8v10M13 23l6 6M51 23l-6 6', P.yelD) +
             '<path d="M5 44h54" stroke="' + CUEC.ink + '" stroke-width="3.4" stroke-linecap="round"/>';
  /* `>` is a symbol a learner reads in any language, like ? and + */
  G.bigger = '<circle cx="16" cy="34" r="14" fill="' + P.grnP + '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             '<circle cx="51" cy="38" r="8" fill="' + P.crm + '" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             symAt('&gt;', 34, 44, 26, CUEC.warm);
  G.son    = body(32, '#3f6f8e', true) +
             '<path d="M24 15c0-5 4-8 8-8s8 3 8 8c0 1 0 2-1 2-1-3-3-5-7-5s-6 2-7 5c-1 0-1-1-1-2z" fill="#4a3328"/>';
  G.daughter = body(32, '#b06a8f', true) +
             '<path d="M23 20a9 10 0 0 1 18 0c-2-5-4-4-9-4s-7-1-9 4z" fill="#4a3328"/>' +
             '<path d="M23 20c0 4 1 7 2 9l-2 3h4l1-6c-2-2-4-4-5-6z" fill="#4a3328"/>' +
             '<path d="M41 20c0 4-1 7-2 9l2 3h-4l-1-6c2-2 4-4 5-6z" fill="#4a3328"/>';

  /* ---- Unit 9: clothes, colour and the sky ----
     Unit 9's lines are about what a person has ON and what the sky is
     doing. Its icon set draws the garments, but a garment is not the
     whole line: `hanger` is a coat in a shop and "Wear a coat" is a
     coat on a person, and the unit says both in the same conversation.
     Added HERE rather than to unit9/icons.js because each of these is
     a speech act or a question shape - the same work `ask`, `when` and
     `howmany` do - and a later unit that asks a price inherits it. */

  /* A garment ON a body. The head is deliberately plain: this is
     "someone is wearing this", not a particular person - face:Name is
     the token for that. */
  G.wear   = '<circle cx="32" cy="13" r="8" fill="' + CUEC.skin + '"/>' +
             '<path d="M13 35l7-8c3-3 7-4 12-4s9 1 12 4l7 8-8 7-3-3v19H24V39l-3 3z" fill="' +
             CUEC.cloth + '" stroke="' + CUEC.ink + '" stroke-width="2.6" stroke-linejoin="round"/>';

  /* Looking FOR something, not looking AT it. `see` is an open eye;
     this is a lens with a question inside, which is the difference
     between "I see a jacket" and "I'm looking for a jacket". */
  G.lookfor = '<circle cx="27" cy="26" r="16" fill="#ffffff" stroke="' + CUEC.ink + '" stroke-width="4"/>' +
             '<path d="M38 37l15 15" stroke="' + CUEC.ink + '" stroke-width="6.5" stroke-linecap="round"/>' +
             symAt('?', 27, 35, 24, CUEC.warm);

  /* How MUCH, not how many. `howmany` counts things and puts its ? over
     three bars; a price is one coin and one question. */
  G.howmuch = '<circle cx="25" cy="34" r="19" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="3.4"/>' +
             numText('$', 25, 44, 26, CUEC.woodD) +
             symAt('?', 52, 28, 28, CUEC.warm);

  G.umbrella = '<path d="M5 35a27 27 0 0 1 54 0z" fill="' + P.red + '" stroke="' + CUEC.ink +
             '" stroke-width="2.6" stroke-linejoin="round"/>' +
             '<path d="M32 9V35" stroke="' + CUEC.ink + '" stroke-width="2.4"/>' +
             '<path d="M32 35v16c0 4-3 7-7 7s-7-3-7-7" fill="none" stroke="' + CUEC.ink +
             '" stroke-width="3.6" stroke-linecap="round"/>';

  /* Four points and two small sparks. A single star read as a prize or
     a rating at chip size; the sparks are what make it "new". */
  G["new"] = '<path d="M30 6l5 15 15 5-15 5-5 15-5-15-15-5 15-5z" fill="' + P.yel +
             '" stroke="' + P.yelD + '" stroke-width="2.4" stroke-linejoin="round"/>' +
             '<path d="M50 38l2 6 6 2-6 2-2 6-2-6-6-2 6-2z" fill="' + P.yel +
             '" stroke="' + P.yelD + '" stroke-width="1.8" stroke-linejoin="round"/>' +
             '<circle cx="14" cy="50" r="3.4" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="1.6"/>';

  /* The sky as a SUBJECT - "What's the weather?" - where the unit's own
     sunny / cloudy / raining icons are each one answer to it. Sun and
     cloud together belong to neither answer, which is the point. */
  G.weather = '<circle cx="42" cy="21" r="11" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="2.6"/>' +
             '<path d="M42 3v6M59 21h-6M54 9l-4 4M54 33l-4-4" stroke="' + P.yelD +
             '" stroke-width="3" stroke-linecap="round"/>' +
             '<path d="M17 52a11 11 0 0 1 2-21 14 14 0 0 1 25 4 9 9 0 0 1-3 17z" fill="#ffffff" ' +
             'stroke="' + CUEC.line + '" stroke-width="3" stroke-linejoin="round"/>';

  /* A door standing open, with the way in beside it. `go` is an arrow
     away from a place and `come` an arrow into one; this is the door
     itself, which is what opens at eight o'clock. */
  G.open   = '<rect x="9" y="7" width="25" height="49" rx="2.5" fill="' + P.crm + '" stroke="' +
             CUEC.ink + '" stroke-width="2.6"/>' +
             '<path d="M34 7l8 5v39l-8 5z" fill="' + CUEC.wood + '" stroke="' + CUEC.ink +
             '" stroke-width="2.4" stroke-linejoin="round"/>' +
             '<circle cx="30" cy="32" r="2.6" fill="' + CUEC.ink + '"/>' +
             arrow('M46 32h12M52 26l6 6-6 6', CUEC.good);

  /* ---- measures: a numeral with its unit ---- */
  function measure(n, kind) {
    if (kind === 'time') {
      var hh = parseInt(n.slice(0, -2), 10), mm = parseInt(n.slice(-2), 10);
      return clock(hh, mm, 32, 23, 17) +
        numText(hh + ':' + (mm < 10 ? '0' + mm : mm), 32, 58, 18, CUEC.ink);
    }
    if (kind === 'dow') {
      /* Seven cells, the Nth filled: "the third day of the week". No
         letter and no word - M T W would be English, and the learner has
         just heard the day said aloud, so this is a reminder, not a
         dictionary entry. */
      var i = parseInt(n, 10), cells = '';
      for (var k = 0; k < 7; k++) {
        cells += '<rect x="' + (9 + k * 7) + '" y="32" width="5.4" height="15" rx="1.6" fill="' +
          (k === i - 1 ? CUEC.good : '#dfe6e3') + '"/>';
      }
      return '<path d="M20 10v8M44 10v8" stroke="' + CUEC.line + '" stroke-width="3" stroke-linecap="round"/>' +
        '<rect x="6" y="16" width="52" height="38" rx="5" fill="#ffffff" stroke="' + CUEC.ink +
        '" stroke-width="2.6"/>' +
        '<rect x="6" y="16" width="52" height="10" rx="5" fill="' + CUEC.cloth + '"/>' + cells;
    }
    if (kind === 'money') {
      return '<circle cx="32" cy="32" r="22" fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="3.4"/>' +
        numText(n, 26, 42, 28, CUEC.woodD) + numText('$', 45, 30, 20, CUEC.woodD);
    }
    if (kind === 'lb') {
      return '<path d="M14 22h36l4 32H10z" fill="' + P.gry +
        '" stroke="' + CUEC.ink + '" stroke-width="2.4" stroke-linejoin="round"/>' +
        '<path d="M26 22c0-6 3-9 6-9s6 3 6 9" fill="none" stroke="' + CUEC.ink + '" stroke-width="3.4"/>' +
        numText(n, 32, 46, 24, CUEC.ink);
    }
    return '<circle cx="32" cy="32" r="21" fill="#fff" stroke="' + CUEC.cloth + '" stroke-width="4"/>' +
      numText(n, 32, 42, 30, CUEC.cloth);
  }

  /* What a measure token accepts. Declared ONCE: src/verify.js asks for
     this list rather than keeping its own copy, because a second copy of
     a list like this goes stale the first time a measure is added and
     then passes every cue that uses the new one without checking it. */
  var MEASURE = {
    n:     function (a) { return /^\d+$/.test(a); },
    money: function (a) { return /^\d+$/.test(a); },
    lb:    function (a) { return /^\d+$/.test(a); },
    /* hhmm, so 200 is two o'clock and 1030 is half past ten */
    time:  function (a) {
      if (!/^\d{3,4}$/.test(a)) return false;
      var h = +a.slice(0, -2), m = +a.slice(-2);
      return h >= 1 && h <= 12 && m >= 0 && m <= 59;
    },
    dow:   function (a) { return /^[1-7]$/.test(a); }
  };

  /* The modifier. Drawn OVER the glyph it negates, never beside it:
     "I don't like cabbage" is one idea, not two. */
  var NOTBAR = '<path d="M7 57L57 7" stroke="#ffffff" stroke-width="11" stroke-linecap="round"/>' +
    '<path d="M7 57L57 7" stroke="' + CUEC.bad + '" stroke-width="6.5" stroke-linecap="round"/>';

  /* ------------------------------------------------------------
     Reading a cue string into parts. Pure data: no DOM, no HTML,
     so src/verify.js can check every cue in the unit without a
     browser, and so an unknown token is a hard error rather than
     a silently empty chip.
     ------------------------------------------------------------ */
  function cueParts(spec) {
    var out = [], negate = false;
    String(spec || '').trim().split(/\s+/).forEach(function (tok) {
      if (!tok) return;
      if (tok === '.') {
        /* A `not` still waiting at a sentence break negates nothing and
           used to be dropped here without a sound - "no . he not . he
           like bread" rendered as though the `not` had never been
           written. A modifier that finds nothing to modify is an error,
           and it has to be RECORDED, not reset, or the only check that
           could see it is reading the author's mind. */
        if (negate) out.push({ kind: 'unknown', token: 'not (negates nothing)' });
        out.push({ kind: 'sep', token: tok }); negate = false; return;
      }
      if (tok === 'not') {
        if (negate) out.push({ kind: 'unknown', token: 'not not' });
        negate = true; return;
      }
      var bits = tok.split(':'), base = bits[0];
      /* null means "no colon was written", which is NOT the same as a
         colon with nothing after it: face: must fail, face must fail. */
      var arg = bits.length > 1 ? bits.slice(1).join(':') : null;
      var part = { token: tok, base: base, arg: arg || '', negate: negate };
      negate = false;
      if (base === 'face') {
        part.kind = arg ? 'head' : 'unknown';
      } else if (Object.prototype.hasOwnProperty.call(MEASURE, base)) {
        part.kind = (arg !== null && MEASURE[base](arg)) ? 'measure' : 'unknown';
      } else if (arg !== null) {
        /* A colon on anything else. This is where head:Sara lands now
           that the face token was renamed, and where a typo lands. It
           must NOT fall through to the icon lookup: `head` IS an icon in
           Unit 8, so head:Sara would have drawn a body part and thrown
           the name away without a word. */
        part.kind = 'unknown';
      } else if (Object.prototype.hasOwnProperty.call(G, base)) {
        part.kind = 'glyph';
      } else if (window.ICONS && window.ICONS.has(base)) {
        part.kind = 'icon';
      } else {
        part.kind = 'unknown';
      }
      out.push(part);
    });
    return out;
  }

  /* A cue that ends on `not` has a modifier with nothing to negate -
     the author meant to negate something and the glyph it belonged to
     is missing. That is a content error, not a rendering one. */
  function cueErrors(spec) {
    var text = String(spec || '').trim();
    var bad = cueParts(text).filter(function (p) { return p.kind === 'unknown'; })
      .map(function (p) { return p.token; });
    var toks = text ? text.split(/\s+/) : [];
    if (toks.length && toks[toks.length - 1] === 'not') bad.push('not (negates nothing)');
    if (!text) bad.push('(empty cue)');
    /* A cue of nothing but separators and modifiers draws no picture at
       all, and an empty strip looks like a slow page rather than a
       missing cue. */
    if (text && !cueParts(text).some(function (p) {
      return p.kind === 'glyph' || p.kind === 'icon' ||
             p.kind === 'measure' || p.kind === 'head';
    })) bad.push('(cue draws nothing)');
    return bad;
  }

  function cueHTML(spec) {
    return cueParts(spec).map(function (p) {
      if (p.kind === 'sep') return '<span class="cue-sep" aria-hidden="true"></span>';
      var inner;
      if (p.kind === 'head') {
        /* filled by the engine from the scene the learner is watching */
        return '<span class="cue-chip cue-head" data-head="' + p.arg + '"></span>';
      }
      if (p.kind === 'measure') inner = measure(p.arg, p.base);
      else if (p.kind === 'glyph') inner = G[p.base];
      else if (p.kind === 'icon') inner = window.ICONS.raw[p.base];
      else inner = sym('!', 40, CUEC.bad);
      return '<span class="cue-chip' + (p.kind === 'unknown' ? ' cue-bad' : '') + '">' +
        '<svg viewBox="0 0 64 64" aria-hidden="true">' + inner +
        (p.negate ? NOTBAR : '') + '</svg></span>';
    }).join('');
  }

  return {
    ico: ico, person: person, patient: patient, figure: figure,
    sky: sky, tag: tag,
    crate: crate, txt: txt, card: card, bubble: bubble, tick: tick,
    SKIN: SKIN, SHIRT: SHIRT, HAIRC: HAIRC,
    CUE: {
      html: cueHTML, parts: cueParts, errors: cueErrors, glyphs: G,
      /* the gate reads these instead of hard-coding its own copies */
      measures: Object.keys(MEASURE), faceToken: 'face'
    }
  };
})();
