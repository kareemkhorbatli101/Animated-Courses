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

  return {
    ico: ico, person: person, patient: patient, figure: figure,
    sky: sky, tag: tag,
    crate: crate, txt: txt, card: card, bubble: bubble, tick: tick,
    SKIN: SKIN, SHIRT: SHIRT, HAIRC: HAIRC
  };
})();
