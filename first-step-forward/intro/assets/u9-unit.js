/* ============================================================
   Unit 9 scene illustrations.
   Rule for this file: the picture must carry the evidence the
   questions ask about. If you can delete the scene and still
   answer every question, the scene is wrong.
   Each builder returns the inner SVG of a 0 0 800 380 canvas.
   People carry data-speaker so the player can light up whoever
   is talking.

   A clothes unit draws people head to shoes: FIG.figure, not
   FIG.person. The bust rig stops at the waist, and half of this
   unit's words name things you wear below it.

   Garment colours are given outright, never by palette index,
   because the questions ask "What colour is her dress?" - the
   answer has to be in the drawing, in that exact colour.
   ============================================================ */
window.SCENES = (function () {
  var P = window.ICONS.palette;
  var C = window.ICONS.colors;        /* the nine colour words */
  var F = window.FIG;
  var ico = F.ico, person = F.person, figure = F.figure, sky = F.sky;
  var tag = F.tag, txt = F.txt, card = F.card, bubble = F.bubble, tick = F.tick;

  /* the nine colours by name, so a scene says what the learner says */
  function col(name) { return C[name] ? C[name][0] : '#9fb6c6'; }

  function room(wall, floor) {
    return '<rect width="800" height="380" fill="' + wall + '"/>' +
      '<rect y="300" width="800" height="80" fill="' + floor + '"/>' +
      '<rect y="292" width="800" height="10" fill="#000" opacity=".10"/>';
  }

  var S = {};

  /* ===== 01 the shoe rack =====
     The picture is nine shoes in nine colours on a rack. The picture IS the
     colour vocabulary, so every colour question can be answered from
     it as well as from the text. */
  S.shoerack = function () {
    var order = ['black', 'white', 'red', 'blue', 'yellow', 'green', 'brown', 'orange', 'purple'];
    var g = '';
    order.forEach(function (name, i) {
      var cx = 44 + (i % 3) * 190, cy = 50 + Math.floor(i / 3) * 92;
      g += '<rect x="' + (cx - 14) + '" y="' + (cy + 54) + '" width="146" height="9" rx="4" fill="#c7b89a"/>' +
        ico(name, cx, cy, 74) +
        '<circle cx="' + (cx + 94) + '" cy="' + (cy + 20) + '" r="13" fill="' + P.red + '"/>' +
        txt(cx + 94, cy + 25, String(i + 1), 15, 800, '#ffffff', 'middle') +
        txt(cx + 94, cy + 52, name, 14, 700, P.ink, 'middle');
    });
    /* The two speakers stand beside the rack. Without them the player
       has nobody to light up when a line is spoken, and the scene
       would be the one picture in the unit with no people in it. */
    return room('#eef2f5', '#d9cdb6') +
      g +
      figure(652, 44, 0.70, { name: 'Jody', g: 'f', skin: 2, hair: 1,
        top: col('green'), wear: 'skirt', bottom: col('black'), shoes: col('black') }) +
      figure(750, 44, 0.70, { name: 'Bob', g: 'm', skin: 1, hair: 0,
        top: col('blue'), wear: 'pants', bottom: col('brown'), shoes: col('brown') }) +
      tag(612, 196, 80, 'Jody', '#fff3d6') +
      tag(712, 196, 76, 'Bob', '#fff3d6') +
      card(600, 234, 192, 92, '#fffdf4', '#c9bda2') +
      txt(696, 266, 'What color is it?', 15, 800, P.bluD, 'middle') +
      txt(696, 298, "It's red.", 17, 800, P.redD, 'middle');
  };

  /* ===== 02 three months =====
     The picture: the same person in July, October and February. The month,
     the weather and the clothes all change together, which is the
     whole point of the lesson. */
  S.months = function () {
    /* The three panels used to be 236 wide and filled the canvas, which
       left Ben - who asks half this conversation - drawn nowhere, so the
       ring that marks the speaker had nothing to land on for four lines.
       They are 214 now: still wider than the 206-wide tag inside each
       one, which is the real floor. tag() draws a fixed-width pill and
       does NOT clip or shrink its text, so narrowing past the tag would
       have pushed "a red T-shirt, white shorts" out past its own pill. */
    var W = 214;
    function panel(x, month, weather, body) {
      return card(x, 24, W, 310, '#fffdf4', '#c9bda2') +
        '<rect x="' + x + '" y="24" width="' + W + '" height="34" rx="8" fill="' + P.bluD + '"/>' +
        txt(x + W / 2, 47, month, 17, 800, '#ffffff', 'middle') +
        ico(weather, x + W - 60, 66, 52) +
        body;
    }
    /* the figure stands in the middle of its own panel */
    function x9(x) { return x + W / 2; }
    return room('#eaf1f4', '#cfd6cf') +
      panel(16, 'JULY', 'hot',
        figure(x9(16), 110, 0.84, { name: 'Justine', g: 'f', skin: 2, hair: 1,
          top: col('red'), wear: 'shorts', bottom: col('white'),
          hat: col('blue'), shoes: col('white') }) +
        tag(20, 296, 206, 'a red T-shirt, white shorts', '#fde8e4', P.redD)) +
      panel(234, 'OCTOBER', 'cool',
        figure(x9(234), 110, 0.84, { name: 'Justine', g: 'f', skin: 2, hair: 1,
          top: col('white'), wear: 'skirt', bottom: col('blue'),
          jacket: col('purple'), sleeve: 'long', shoes: col('blue') }) +
        tag(238, 296, 206, 'a purple jacket, a blue skirt', '#efe6f4', P.purD)) +
      panel(452, 'FEBRUARY', 'cold',
        figure(x9(452), 110, 0.84, { name: 'Justine', g: 'f', skin: 2, hair: 1,
          top: col('red'), wear: 'pants', bottom: col('black'),
          jacket: col('yellow'), sleeve: 'long', boots: true, bootColor: col('brown') }) +
        tag(456, 296, 206, 'a yellow coat, brown boots', '#fff3d6', P.yelD)) +
      /* Ben, outside the panels, in the blue jacket he says he is
         wearing - so his own line can be answered from the picture. */
      figure(730, 110, 0.84, { name: 'Ben', g: 'm', skin: 1, hair: 0,
        top: col('white'), wear: 'pants', bottom: col('black'),
        jacket: col('blue'), sleeve: 'long', shoes: col('brown') }) +
      tag(676, 296, 112, 'Ben', '#e7eef6', P.bluD);
  };

  /* ===== 03 the dress code =====
     The picture: the memo on the wall and two salespeople, one following it
     and one not. The ticks are the answer key for the challenge. */
  S.dresscode = function () {
    return room('#edeff2', '#c9bda4') +
      ico('memo', 24, 20, 40) +
      card(22, 24, 330, 268, '#fffdf4', '#c3b89c') +
      '<rect x="22" y="24" width="330" height="40" rx="8" fill="' + P.redD + '"/>' +
      txt(42, 51, 'DRESS CODE FOR SALESPEOPLE', 16, 800, '#ffffff') +
      txt(42, 92, 'WEAR', 15, 800, P.grnD) +
      txt(42, 120, '&#10003;  a white shirt and black pants', 16, 700) +
      txt(42, 148, '&#10003;  black shoes', 16, 700) +
      txt(42, 176, '&#10003;  a black jacket and belt', 16, 700) +
      '<path d="M38 194h298" stroke="#ddd3bb" stroke-width="2"/>' +
      txt(42, 222, "DON'T WEAR", 15, 800, P.redD) +
      txt(42, 250, '&#10007;  T-shirts &#183; shorts', 16, 700, P.redD) +
      txt(42, 276, '&#10007;  hats &#183; sweaters', 16, 700, P.redD) +
      /* Kevin follows the code; John does not. Both are drawn in the
         clothes the memo names, so the picture decides the question. */
      figure(452, 92, 0.84, { name: 'Kevin', g: 'm', skin: 1, hair: 0,
        top: col('white'), wear: 'pants', bottom: col('black'),
        jacket: col('black'), sleeve: 'long', shoes: col('black') }) +
      tag(400, 300, 104, 'Kevin', '#fff3d6') +
      ico('check', 506, 96, 44) +
      figure(660, 92, 0.84, { name: 'John', g: 'm', skin: 3, hair: 2,
        top: col('orange'), wear: 'shorts', bottom: col('blue'),
        hat: col('green'), shoes: col('white') }) +
      tag(612, 300, 100, 'John', '#fff3d6') +
      ico('no', 712, 96, 44) +
      /* Nancy speaks four of these eight lines and was drawn nowhere.
         She goes in the gap between the memo and Kevin (x 352..423),
         NOT between the two salespeople: the tick belongs to Kevin and
         the cross to John, and standing her in the middle put the tick
         beside her instead - the picture would have been marking the
         manager as the one who follows the code she is quoting. Her
         name tag sits below theirs so it clears Kevin's. */
      figure(388, 92, 0.84, { name: 'Nancy', g: 'f', skin: 2, hair: 1,
        top: col('white'), wear: 'skirt', bottom: col('black'),
        jacket: col('black'), sleeve: 'long', shoes: col('black') }) +
      tag(340, 332, 96, 'Nancy', '#fff3d6');
  };

  /* ===== 04 what are they wearing =====
     The picture: one picture per person of the present-continuous chart -
     I'm wearing / She's wearing / They're wearing. */
  S.classroom = function () {
    return room('#eef3ee', '#ccd8cf') +
      card(22, 20, 256, 110, '#fffdf4', '#b7c7bd') +
      txt(42, 50, 'THE PRESENT CONTINUOUS', 15, 800, P.grnD) +
      txt(42, 78, "I am  &#183;  you are", 16, 700) +
      txt(42, 104, 'he / she is  &#183;  they are', 16, 700) +
      txt(42, 124, '+ wearing', 15, 800, P.bluD) +
      bubble(22, 150, 240, 42, "I&#8217;m wearing black pants.", 15) +
      figure(140, 214, 0.74, { name: 'Hector', g: 'm', skin: 1, hair: 0,
        top: col('yellow'), wear: 'pants', bottom: col('black'), shoes: col('black') }) +
      tag(96, 356, 92, 'Hector', '#fff3d6') +
      bubble(300, 40, 216, 42, "She&#8217;s wearing a blue dress.", 15) +
      figure(400, 150, 0.8, { name: 'Mona', g: 'f', skin: 3, hair: 1,
        top: col('blue'), wear: 'dress', shoes: col('black') }) +
      tag(362, 356, 84, 'Mona', '#fff3d6') +
      bubble(566, 40, 222, 42, "They&#8217;re wearing shorts.", 15) +
      figure(620, 160, 0.68, { name: 'Al', g: 'm', skin: 2, hair: 2,
        top: col('green'), wear: 'shorts', bottom: col('brown'), shoes: col('white') }) +
      figure(718, 160, 0.68, { name: 'David', g: 'm', skin: 0, hair: 1,
        top: col('purple'), wear: 'shorts', bottom: col('brown'), shoes: col('white') }) +
      tag(588, 356, 76, 'Al', '#fff3d6') +
      tag(684, 356, 94, 'David', '#fff3d6');
  };

  /* ===== 05 the park =====
     The picture: Kip on his mat in the sun, Irene and Malia walking, Nancy
     and Fred in the rain. Every yes/no question in the lesson is
     answerable from this one picture. */
  S.park = function () {
    return '<rect width="800" height="380" fill="#dbeaf0"/>' +
      '<rect y="250" width="800" height="130" fill="#b9d2a8"/>' +
      '<rect y="244" width="800" height="8" fill="#000" opacity=".08"/>' +
      ico('sunny', 20, 16, 64) +
      /* Kip, on his mat in the sun */
      '<path d="M96 268h150v12H96z" fill="#9d7049"/>' +
      '<path d="M104 268l14-40h120l-10 40z" fill="#e8903a"/>' +
      figure(176, 150, 0.56, { name: 'Kip', g: 'm', skin: 1, hair: 0,
        top: col('orange'), wear: 'shorts', bottom: col('blue'),
        hat: col('black'), shoes: col('white') }) +
      tag(126, 290, 80, 'Kip', '#fff3d6') +
      bubble(96, 30, 182, 38, 'Is Kip wearing shorts?', 14) +
      /* Irene and Malia, walking */
      figure(372, 110, 0.76, { name: 'Irene', g: 'f', skin: 2, scarf: '#5d3579',
        top: col('green'), wear: 'skirt', bottom: col('green'),
        sleeve: 'long', shoes: col('black') }) +
      figure(470, 110, 0.76, { name: 'Malia', g: 'f', skin: 3, hair: 1,
        top: col('purple'), wear: 'dress', shoes: col('black') }) +
      tag(330, 290, 92, 'Irene', '#fff3d6') +
      tag(432, 290, 92, 'Malia', '#fff3d6') +
      tag(346, 326, 196, 'They are walking.', '#e7f3e8', P.grnD) +
      /* Nancy and Fred, in the rain with umbrellas */
      ico('raining', 712, 14, 62) +
      figure(620, 120, 0.72, { name: 'Nancy', g: 'f', skin: 0, hair: 1,
        top: col('black'), wear: 'pants', bottom: col('black'),
        jacket: col('black'), sleeve: 'long', boots: true, bootColor: col('red') }) +
      '<path d="M580 104a40 26 0 0 1 80 0z" fill="' + col('red') + '" stroke="#9e2a20" stroke-width="2.4"/>' +
      '<path d="M620 104v34" stroke="#36454f" stroke-width="3"/>' +
      figure(726, 120, 0.72, { name: 'Fred', g: 'm', skin: 1, hair: 2,
        top: col('brown'), wear: 'pants', bottom: col('white'),
        jacket: col('brown'), sleeve: 'long', shoes: col('brown') }) +
      '<path d="M688 104a38 24 0 0 1 76 0z" fill="#2f3b44"/>' +
      '<path d="M726 104v34" stroke="#36454f" stroke-width="3"/>' +
      tag(578, 290, 92, 'Nancy', '#fff3d6') +
      tag(690, 290, 84, 'Fred', '#fff3d6');
  };

  /* ===== 06 The Clothes Spot =====
     The picture: four sizes on the table, the sale sign, and the receipt
     the challenge adds up. */
  S.clothesspot = function () {
    /* the four sizes are drawn as the SAME shirt at four widths: a row
       of equal boxes would label the sizes without showing them */
    function stack(xc, s, label) {
      /* the icon's artwork leaves a margin inside its box: without the
         0.88 the shirts float above the table instead of resting on it */
      return ico('tshirt', xc - s / 2, 224 - s * 0.88, s) +
        card(xc - 47, 96, 94, 30, '#fffdf4', '#c9bda2') +
        txt(xc, 117, label, 14, 800, P.bluD, 'middle');
    }
    return room('#f1eee6', '#c9bda4') +
      card(22, 20, 440, 64, '#2f6fb5', '#1f4e82') +
      txt(42, 64, 'THE CLOTHES SPOT', 28, 800, '#ffffff') +
      '<g transform="translate(486,14) rotate(-8)">' +
      '<path d="M0 0h190l-8 22 10 20-24 6 2 20-26-8-14 18-16-14-18 14-14-18-26 8 2-20-24-6 10-20z" ' +
      'fill="' + P.yel + '" stroke="' + P.yelD + '" stroke-width="2.4"/>' +
      txt(96, 34, 'T-SHIRTS 20% OFF', 16, 800, P.redD, 'middle') +
      txt(96, 56, 'TODAY!', 15, 800, P.redD, 'middle') + '</g>' +
      '<rect x="20" y="224" width="472" height="14" rx="5" fill="#9d7049"/>' +
      stack(70, 64, 'Small') +
      stack(170, 80, 'Medium') +
      stack(285, 96, 'Large') +
      stack(410, 112, 'Extra-Large') +
      /* the receipt the maths challenge reads */
      card(26, 244, 300, 126, '#fffdf4', '#c9bda2') +
      txt(46, 268, 'RECEIPT', 13, 800, P.gryD) +
      txt(46, 294, 'dress', 15, 700) + txt(306, 294, '$24', 15, 800, P.ink, 'end') +
      txt(46, 316, 'jacket', 15, 700) + txt(306, 316, '$30', 15, 800, P.ink, 'end') +
      txt(46, 338, 'T-shirt', 15, 700) + txt(306, 338, '$12', 15, 800, P.ink, 'end') +
      '<path d="M40 348h272" stroke="#ddd3bb" stroke-width="2"/>' +
      txt(46, 366, 'Total', 16, 800, P.redD) + txt(306, 366, '$66', 16, 800, P.redD, 'end') +
      /* the clerk and the shopper, head to shoes: this is a clothes
         unit, so a bust would cut off half of what the lesson names */
      figure(600, 140, 0.84, { name: 'Clerk', g: 'f', skin: 1, hair: 1,
        top: col('blue'), wear: 'skirt', bottom: col('black'),
        sleeve: 'long', shoes: col('black') }) +
      figure(716, 140, 0.84, { name: 'Hector', g: 'm', skin: 3, hair: 0,
        top: col('yellow'), wear: 'pants', bottom: col('black'), shoes: col('black') }) +
      tag(556, 320, 92, 'Clerk', '#fff3d6') +
      tag(664, 320, 104, 'Hector', '#fff3d6');
  };

  /* ===== 07 the weather site =====
     The picture: five cities, five skies. The table IS the reading, so the
     questions about which city is raining are in the picture. */
  S.weathersite = function () {
    var cities = [
      ['Miami', 'sunny', 'hot'],
      ['Phoenix', 'sunny', 'warm'],
      ['Denver', 'cloudy', 'cool'],
      ['Chicago', 'raining', 'cool'],
      ['Madison', 'snowing', 'cold']
    ];
    var g = '';
    cities.forEach(function (c, i) {
      var x = 24 + i * 118;
      g += card(x, 96, 106, 210, '#ffffff', '#b9c9d3') +
        '<rect x="' + x + '" y="96" width="106" height="34" rx="6" fill="' + P.bluD + '"/>' +
        txt(x + 53, 119, c[0], 15, 800, '#ffffff', 'middle') +
        ico(c[1], x + 23, 142, 60) +
        txt(x + 53, 240, c[1], 15, 700, P.ink, 'middle') +
        txt(x + 53, 266, 'and ' + c[2], 15, 800, P.redD, 'middle');
    });
    /* Nancy and Fred read the site together: a scene with no people in
       it gives the player nobody to light up when a line is spoken. */
    return room('#e9eff3', '#cfd6cf') +
      card(20, 18, 596, 62, '#dfe7ec', '#b9c9d3') +
      '<rect x="112" y="32" width="384" height="32" rx="16" fill="#ffffff" stroke="#b9c9d3" stroke-width="2"/>' +
      txt(130, 54, 'www.weatherthisweek.us', 15, 700, P.gryD) +
      '<circle cx="46" cy="48" r="7" fill="#e06b5c"/><circle cx="68" cy="48" r="7" fill="#e9c22f"/>' +
      '<circle cx="90" cy="48" r="7" fill="#5aa06f"/>' +
      g +
      figure(672, 112, 0.74, { name: 'Nancy', g: 'f', skin: 0, hair: 1,
        top: col('green'), wear: 'pants', bottom: col('black'),
        sleeve: 'long', shoes: col('black') }) +
      figure(754, 112, 0.74, { name: 'Fred', g: 'm', skin: 1, hair: 2,
        top: col('brown'), wear: 'pants', bottom: col('white'), shoes: col('brown') }) +
      tag(630, 272, 88, 'Nancy', '#fff3d6') +
      tag(720, 272, 74, 'Fred', '#fff3d6') +
      tag(24, 326, 286, 'October 17 &#183; five cities', '#e7f3e8', P.grnD) +
      tag(330, 326, 286, "It's raining in Chicago.", '#d2e6f3', P.bluD);
  };

  /* ===== 08 the theatre queue =====
     The picture: six named people outside the theatre, each wearing
     something the review asks about. */
  S.theatre = function () {
    return '<rect width="800" height="380" fill="#3b2f3f"/>' +
      '<rect y="40" width="800" height="252" fill="#c9a98a"/>' +
      '<rect y="286" width="800" height="94" fill="#8d7a66"/>' +
      /* the theatre front: ticket window, poster, doors */
      card(250, 58, 120, 86, '#f6ecd8', '#9d7049') +
      txt(310, 92, 'TICKETS', 16, 800, P.ink, 'middle') +
      '<rect x="266" y="100" width="88" height="34" rx="4" fill="#2f3b44"/>' +
      card(392, 58, 116, 130, '#7f4fa0', '#5d3579') +
      txt(450, 108, 'BEST', 18, 800, '#ffffff', 'middle') +
      txt(450, 132, 'OF JAZZ', 18, 800, '#ffffff', 'middle') +
      '<rect x="530" y="58" width="150" height="150" rx="6" fill="#cfe0e6" stroke="#9d7049" stroke-width="3"/>' +
      '<path d="M605 58v150" stroke="#9d7049" stroke-width="3"/>' +
      /* the sign sits in the gap between two people: a label a figure
         stands in front of is a label the learner cannot read */
      tag(326, 212, 180, 'DOORS OPEN AT 8:00', '#fff3d6') +
      /* the six people the questions name */
      figure(60, 150, 0.68, { name: 'David', g: 'm', skin: 1, hair: 0,
        top: col('blue'), wear: 'pants', bottom: col('black'),
        sleeve: 'long', shoes: col('brown') }) +
      tag(20, 322, 92, 'David', '#fff3d6') +
      figure(154, 152, 0.68, { name: 'Jody', g: 'f', skin: 2, hair: 1,
        top: col('green'), wear: 'dress', shoes: col('white') }) +
      tag(120, 322, 80, 'Jody', '#fff3d6') +
      figure(236, 156, 0.66, { name: 'Bob', g: 'm', skin: 3, hair: 2,
        top: col('blue'), wear: 'pants', bottom: col('brown'),
        sleeve: 'long', shoes: col('black') }) +
      tag(206, 322, 76, 'Bob', '#fff3d6') +
      figure(560, 152, 0.66, { name: 'Mary', g: 'f', skin: 0, hair: 1,
        top: col('white'), wear: 'skirt', bottom: col('black'),
        hat: col('red'), shoes: col('white') }) +
      tag(524, 322, 84, 'Mary', '#fff3d6') +
      figure(676, 150, 0.68, { name: 'Al', g: 'm', skin: 1, hair: 0,
        top: col('white'), wear: 'pants', bottom: col('brown'),
        sleeve: 'long', shoes: col('black') }) +
      tag(638, 322, 68, 'Al', '#fff3d6') +
      figure(752, 152, 0.68, { name: 'Mona', g: 'f', skin: 3, hair: 1,
        top: col('yellow'), wear: 'dress', shoes: col('black') }) +
      /* the last tag on a row is the one that runs off the canvas:
         712 + 86 = 798, inside the 800-wide viewBox */
      tag(712, 322, 86, 'Mona', '#fff3d6');
  };

  function build(a) {
    var fn = S[a.scene] || S.shoerack;
    return '<svg class="scene-svg" viewBox="0 0 800 380" role="img" aria-label="' +
      (a.tag || 'scene') + ': illustrated scene showing the clues for this mission">' +
      fn(a) + '</svg>';
  }

  return { build: build, names: Object.keys(S) };
})();

/* ============================================================
   Unit 9 "What Size?"
   Augmentation content. Single source of truth.

   Grammar and vocabulary targets for this unit:
     - nine colours: black, white, red, blue, yellow, green,
       brown, orange, purple                                  (L1)
     - What color is this sweater? - It's red.                (L1)
     - clothes: hat, T-shirt, shorts, jacket, dress, coat,
       belt, boots (+ shirt, pants, sweater, shoes)           (L2)
     - weather words: hot, warm, cool, cold                   (L2)
     - writing: It's July. It's hot today. I'm wearing a red
       T-shirt, white shorts, and a blue hat.                 (L2)
     - commas in a list of three                              (L2, Writer's Note)
     - a workplace dress code: wear / don't wear              (L2 At Work)
     - the present continuous: I am / you are / he is /
       they are + wearing, and the contractions               (L3)
     - yes/no questions: Is he wearing a yellow hat?
       Yes, he is. / No, she's not. / No, they're not.        (L3)
     - sizes and prices: small, medium, large, extra-large,
       I'm looking for..., What size?, It's $12.              (L4)
     - pronunciation: the contraction I'm                     (L4)
     - weather: sunny, cloudy, raining, snowing               (L5)
     - review: who is wearing what                            (review)

   Every Arabic line is checked against the speaker's gender in
   CAST below: the same table drives voice choice and morphology.
   Arabic addressed to the LEARNER (not to a character) never
   guesses a gender - it uses verbal nouns, not gendered verbs.
   ============================================================ */
window.UNIT = {
  unitNumber: 9,
  unitTitle: 'What Size?',
  unitTitleAr: 'ما المقاس؟',

  slug: 'u9',
  label: 'Unit 9',
  heroIcons: ['tshirt', 'dress', 'boots', 'sunny', 'price'],
  voiceTest: "What color is this T-shirt? It's blue.",

  cast: {
    Jody:    { g: 'f', ar: 'جودي' },
    Bob:     { g: 'm', ar: 'بوب' },
    Justine: { g: 'f', ar: 'جوستين' },
    Ben:     { g: 'm', ar: 'بِن' },
    Nancy:   { g: 'f', ar: 'نانسي' },
    Kevin:   { g: 'm', ar: 'كيفن' },
    John:    { g: 'm', ar: 'جون' },
    Hector:  { g: 'm', ar: 'هكتور' },
    Mona:    { g: 'f', ar: 'منى' },
    Kip:     { g: 'm', ar: 'كيب' },
    Irene:   { g: 'f', ar: 'إيرين' },
    Malia:   { g: 'f', ar: 'ماليا' },
    Clerk:   { g: 'f', ar: 'البائعة' },
    Fred:    { g: 'm', ar: 'فريد' },
    David:   { g: 'm', ar: 'ديفيد' },
    Al:      { g: 'm', ar: 'آل' },
    Mary:    { g: 'f', ar: 'ماري' }
  },

  /* --- "Practice your pronunciation" ---
     The contraction I'm against the bare I: the whole unit's
     writing model starts "I'm wearing...". */
  pronunciation: {
    title: "The contraction I'm",
    titleAr: "النطق المختصر I'm",
    note: 'Say each one. The two words are pushed into one.',
    noteAr: "انطق كل عبارة. الكلمتان تُدمجان في كلمة واحدة في I'm.",
    groups: [
      { label: "I'm", hint: 'one word: the I and the am run together',
        words: ["I'm wearing", "I'm looking", "I'm cold", "I'm ready"] },
      { label: 'I', hint: 'one short sound, then the next word',
        words: ['I wear', 'I look', 'I like', 'I see'] }
    ]
  },

  keywords: {
    black: ['black', 'أسود'], white: ['white', 'أبيض'], red: ['red', 'أحمر'],
    blue: ['blue', 'أزرق'], yellow: ['yellow', 'أصفر'], green: ['green', 'أخضر'],
    brown: ['brown', 'بُنّي'], orange: ['orange', 'برتقالي'], purple: ['purple', 'بنفسجي'],
    hat: ['hat', 'قُبّعة'], tshirt: ['T-shirt', 'قميص قصير'], shirt: ['shirt', 'قميص'],
    sweater: ['sweater', 'كنزة'], jacket: ['jacket', 'سُترة'], coat: ['coat', 'معطف'],
    dress: ['dress', 'فستان'], skirt: ['skirt', 'تنّورة'], pants: ['pants', 'بنطال'],
    shorts: ['shorts', 'شورت'], belt: ['belt', 'حزام'], boots: ['boots', 'حذاء طويل'],
    shoes: ['shoes', 'حذاء'], socks: ['socks', 'جوارب'], hanger: ['clothes', 'ملابس'],
    sunny: ['sunny', 'مشمس'], cloudy: ['cloudy', 'غائم'], raining: ['raining', 'تمطر'],
    snowing: ['snowing', 'تُثلج'], hot: ['hot', 'حارّ'], warm: ['warm', 'دافئ'],
    cool: ['cool', 'بارد قليلًا'], cold: ['cold', 'بارد'],
    small: ['small', 'صغير'], medium: ['medium', 'متوسط'], large: ['large', 'كبير'],
    xlarge: ['extra-large', 'كبير جدًا'], sizetag: ['size', 'مقاس'],
    price: ['price', 'سعر'], receipt: ['total', 'المجموع'], store: ['store', 'متجر'],
    memo: ['dress code', 'قواعد اللباس'], calendar: ['month', 'شهر'],
    ticket: ['ticket', 'تذكرة'], clock: ['time', 'الوقت'], palette: ['color', 'لون']
  },

  activities: [

    /* ========================= 01 ========================= */
    {
      id: '01-shoe-rack',
      number: '01',
      title: 'Nine Shoes, Nine Colors',
      titleAr: 'تسعة أحذية بتسعة ألوان',
      tag: 'The shoe rack',
      tagAr: 'رفّ الأحذية',
      icon: 'palette',
      scene: 'shoerack',
      objective: "What color is this? — It's red.",
      objectiveAr: 'السؤال عن اللون والإجابة عنه',
 bookRef: 'Lesson 1',
      intro: 'Nine shoes are on the rack, each one a different color. Read the rack, listen to Jody and Bob, and learn the nine color words.',
      introAr: 'تسعة أحذية على الرفّ، لكل واحد لون مختلف. اقرأ الرفّ، واستمع إلى جودي وبوب، وتعلّم أسماء الألوان التسعة.',

      readingTitle: 'The rack, one to nine',
      readingTitleAr: 'الرفّ من واحد إلى تسعة',
      reading: [
        { t: 'The shoe rack today', head: true },
        { t: 'black', icon: 'black', price: 'number one' },
        { t: 'white', icon: 'white', price: 'number two' },
        { t: 'red', icon: 'red', price: 'number three' },
        { t: 'blue', icon: 'blue', price: 'number four' },
        { t: 'yellow', icon: 'yellow', price: 'number five' },
        { t: 'green', icon: 'green', price: 'number six' },
        { t: 'brown', icon: 'brown', price: 'number seven' },
        { t: 'orange', icon: 'orange', price: 'number eight' },
        { t: 'purple', icon: 'purple', price: 'number nine' },
        { t: 'We ask: What color is this shoe? We answer: It\u2019s red.', note: true }
      ],
      readingAr: 'رفّ الأحذية اليوم: الأول أسود، والثاني أبيض، والثالث أحمر، والرابع أزرق، والخامس أصفر، والسادس أخضر، والسابع بُنّي، والثامن برتقالي، والتاسع بنفسجي. نسأل: ما لون هذا الحذاء؟ ونجيب: إنه أحمر.',

      listenTitle: 'Jody and Bob at the rack',
      listenTitleAr: 'جودي وبوب عند الرفّ',
      lines: [
        ['Jody', 'What color is this shoe?',              'ما لون هذا الحذاء؟',
          { cue: 'what palette shoes',
            p: 'Ask what colour the shoe is.',
            pAr: 'السؤال عن لون الحذاء.' }],
        ['Bob',  "It's black. Number one is black.",      'إنه أسود. رقم واحد أسود.',
          { cue: 'blackswatch . n:1 is blackswatch',
            p: 'Name the colour, then say which number it is.',
            pAr: 'ذكر اللون ثم رقم الحذاء.' }],
        ['Jody', 'And number three? What color is it?',   'ورقم ثلاثة؟ ما لونه؟',
          { cue: 'and n:3 . what palette',
            p: 'Move on to the next shoe and ask its colour.',
            pAr: 'الانتقال إلى الحذاء التالي والسؤال عن لونه.' }],
        ['Bob',  "It's red. Number three is red.",        'إنه أحمر. رقم ثلاثة أحمر.',
          { cue: 'redswatch . n:3 is redswatch',
            p: 'Name that colour and repeat the number.',
            pAr: 'ذكر اللون وتكرار الرقم.' }],
        ['Jody', 'Is number nine blue?',                  'هل رقم تسعة أزرق؟',
          { cue: 'n:9 blueswatch ask',
            p: 'Ask whether the ninth shoe is blue.',
            pAr: 'السؤال إن كان الحذاء التاسع أزرق.' }],
        ['Bob',  "No, it's not. It's purple.",            'لا، ليس أزرق. إنه بنفسجي.',
          { cue: 'no . not blueswatch . purpleswatch',
            p: 'Answer no, then give the real colour.',
            pAr: 'الإجابة بلا ثم ذكر اللون الحقيقي.' }],
        ['Jody', "What's your favorite color, Bob?",      'ما لونك المفضّل يا بوب؟',
          { cue: 'face:Bob you like palette what',
            p: 'Ask Bob which colour he likes best.',
            pAr: 'سؤال بوب عن لونه المفضّل.' }],
        ['Bob',  'My favorite color is green.',           'لوني المفضّل هو الأخضر.',
          { cue: 'me like palette is greenswatch',
            p: 'Say which colour you like best.',
            pAr: 'ذكر اللون المفضّل.' }]
      ],

      preview: [
        { q: 'Which number is the white shoe?',
          qAr: 'ما رقم الحذاء الأبيض؟',
          opts: [{ t: 'number two', icon: 'white' }, { t: 'number four', icon: 'blue' }, { t: 'number seven', icon: 'brown' }],
          correct: 0,
          fb: 'The rack says: white — number two.',
          fbAr: 'يقول الرفّ: الأبيض هو رقم اثنين.' },
        { q: 'What color is number seven?',
          qAr: 'ما لون رقم سبعة؟',
          opts: [{ t: 'purple', icon: 'purple' }, { t: 'orange', icon: 'orange' }, { t: 'brown', icon: 'brown' }],
          correct: 2,
          fb: 'Number seven is brown. Orange is number eight.',
          fbAr: 'رقم سبعة بُنّي، أما البرتقالي فهو رقم ثمانية.' }
      ],
      followup: [
        { q: 'What color is number one?',
          qAr: 'ما لون رقم واحد؟',
          opts: [{ t: 'red', icon: 'red' }, { t: 'black', icon: 'black' }, { t: 'blue', icon: 'blue' }],
          correct: 1,
          fb: 'Bob says: "It\u2019s black. Number one is black."',
          fbAr: 'يقول بوب: إنه أسود، رقم واحد أسود.' },
        { q: 'Is number nine blue?',
          qAr: 'هل رقم تسعة أزرق؟',
          opts: [{ t: 'Yes, it is.' }, { t: "No, it's not. It's purple." }, { t: "It's green." }],
          correct: 1,
          fb: 'Bob answers: "No, it\u2019s not. It\u2019s purple."',
          fbAr: 'يجيب بوب: لا، إنه بنفسجي.' },
        { q: "What is Bob's favorite color?",
          qAr: 'ما اللون المفضّل عند بوب؟',
          opts: [{ t: 'green', icon: 'green' }, { t: 'red', icon: 'red' }, { t: 'black', icon: 'black' }],
          correct: 0,
          fb: 'He says: "My favorite color is green."',
          fbAr: 'يقول: لوني المفضّل هو الأخضر.' }
      ],

      challenge: {
        type: 'matchgrid',
        title: 'Which shoe is which color?',
        titleAr: 'أي حذاء بأي لون؟',
        prompt: 'Tap a box to change it. Use ✓ for the right color and ✗ for a wrong one.',
        promptAr: 'اضغط المربع لتغييره: ✓ للون الصحيح، ✗ للون الخطأ.',
        okLine: 'Correct. Every shoe has its own color.',
        rows: [{ id: 's1', label: 'Shoe 1' }, { id: 's3', label: 'Shoe 3' }, { id: 's6', label: 'Shoe 6' }],
        cols: [{ id: 'black', label: 'black' }, { id: 'red', label: 'red' },
               { id: 'green', label: 'green' }, { id: 'blue', label: 'blue' }],
        key: { 's1:black': 1, 's1:red': 0, 's1:green': 0, 's1:blue': 0,
               's3:black': 0, 's3:red': 1, 's3:green': 0, 's3:blue': 0,
               's6:black': 0, 's6:red': 0, 's6:green': 1, 's6:blue': 0 },
        legend: 'Each shoe has exactly one ✓. No shoe on the rack is blue.',
        legendAr: 'لكل حذاء علامة ✓ واحدة فقط، ولا يوجد حذاء أزرق على الرفّ.'
      },

      speaking: {
        focus: 'Asking what color something is',
        focusAr: 'السؤال عن اللون',
        tip: 'Two moves: "What color is this?" and "It\u2019s ____." The colour word goes last.'
      }
    },

    /* ========================= 02 ========================= */
    {
      id: '02-three-months',
      number: '02',
      title: "Justine's Three Months",
      titleAr: 'ثلاثة شهور في حياة جوستين',
      tag: 'July, October, February',
      tagAr: 'تموز وتشرين الأول وشباط',
      icon: 'calendar',
      scene: 'months',
      objective: "It's July. It's hot. I'm wearing a red T-shirt.",
      objectiveAr: 'وصف الطقس والملابس في كل شهر',
 bookRef: 'Lesson 2',
      intro: 'The same person in three months of the year. Read what she wears, listen to Justine and Ben, then write your own month.',
      introAr: 'الشخص نفسه في ثلاثة شهور من السنة. اقرأ ماذا ترتدي، واستمع إلى جوستين وبِن، ثم اكتب عن شهرك.',

      readingTitle: "Justine's year",
      readingTitleAr: 'سنة جوستين',
      reading: [
        { t: "It's July. It's hot.", head: true },
        { t: 'a red T-shirt', icon: 'tshirt', price: 'hot' },
        { t: 'white shorts and a blue hat', icon: 'shorts', price: 'hot' },
        { t: "It's October. It's cool.", head: true },
        { t: 'a purple jacket', icon: 'jacket', price: 'cool' },
        { t: 'a blue skirt', icon: 'skirt', price: 'cool' },
        { t: "It's February. It's cold.", head: true },
        { t: 'a yellow coat and a sweater', icon: 'coat', price: 'cold' },
        { t: 'brown boots', icon: 'boots', price: 'cold' },
        { t: 'In a list of three, use commas: a blue shirt, black pants, and brown shoes.', note: true }
      ],
      readingAr: 'في تموز الجوّ حارّ: ترتدي جوستين قميصًا أحمر قصيرًا وشورتًا أبيض وقبّعة زرقاء. في تشرين الأول الجوّ بارد قليلًا: ترتدي سُترة بنفسجية وتنّورة زرقاء. في شباط الجوّ بارد: ترتدي معطفًا أصفر وكنزة وحذاءً بُنّيًا طويلًا. وفي أي قائمة من ثلاثة عناصر نستعمل الفواصل.',

      listenTitle: 'Justine and Ben talk about clothes',
      listenTitleAr: 'جوستين وبِن يتحدثان عن الملابس',
      lines: [
        ['Justine', "It's July. It's hot today.",                   'إنه تموز. الجوّ حارّ اليوم.',
          { cue: 'calendar . hot today',
            p: 'Name the month, then say how warm it is.',
            pAr: 'ذكر الشهر ثم وصف حرارة الجوّ.' }],
        ['Ben',     'What are you wearing?',                        'ماذا ترتدين؟',
          { cue: 'face:Justine you wear what',
            p: 'Ask Justine about her clothes.',
            pAr: 'سؤال جوستين عن ملابسها.' }],
        ['Justine', "I'm wearing a red T-shirt and white shorts.",  'أرتدي قميصًا أحمر قصيرًا وشورتًا أبيض.',
          { cue: 'me wear redswatch tshirt and whiteswatch shorts',
            p: 'Name two hot-month clothes with their colours.',
            pAr: 'ذكر قطعتين صيفيتين مع لونيهما.' }],
        ['Ben',     'Is it cold in February?',                      'هل الجوّ بارد في شباط؟',
          { cue: 'calendar cold ask',
            p: 'Ask about the weather in the winter month.',
            pAr: 'السؤال عن الجوّ في شهر الشتاء.' }],
        ['Justine', "Yes, it is. I'm wearing a yellow coat.",       'نعم، بارد. أرتدي معطفًا أصفر.',
          { cue: 'yes . me wear yellowswatch coat',
            p: 'Answer yes, then name the warm clothing.',
            pAr: 'الإجابة بنعم ثم ذكر الملابس الدافئة.' }],
        ['Ben',     "I'm wearing a blue jacket today.",             'أنا أرتدي سُترة زرقاء اليوم.',
          { cue: 'me wear blueswatch jacket today',
            p: 'Say what is on you right now, and its colour.',
            pAr: 'ذكر ما يُلبس اليوم مع لونه.' }],
        ['Justine', "It's cool in October. I'm wearing a jacket.",  'الجوّ بارد قليلًا في تشرين الأول. أرتدي سُترة.',
          { cue: 'calendar cool . me wear jacket',
            p: 'Name the third month, then what it needs.',
            pAr: 'ذكر الشهر الثالث وما يُلبس فيه.' }],
        ['Ben',     'Brown boots are good in February.',            'الحذاء البُنّي الطويل مناسب في شباط.',
          { cue: 'brownswatch boots good . calendar',
            p: 'Say which footwear suits the cold month.',
            pAr: 'ذكر الحذاء المناسب للشهر البارد.' }]
      ],

      preview: [
        { q: 'What is Justine wearing in July?',
          qAr: 'ماذا ترتدي جوستين في تموز؟',
          opts: [{ t: 'a yellow coat', icon: 'coat' },
                 { t: 'a red T-shirt and white shorts', icon: 'tshirt' },
                 { t: 'a purple jacket', icon: 'jacket' }],
          correct: 1,
          fb: 'July is hot: a red T-shirt, white shorts, and a blue hat.',
          fbAr: 'في تموز الجوّ حارّ: قميص أحمر قصير وشورت أبيض وقبّعة زرقاء.' },
        { q: 'Which month is cold?',
          qAr: 'أي شهر بارد؟',
          opts: [{ t: 'February', icon: 'cold' }, { t: 'July', icon: 'hot' }, { t: 'October', icon: 'cool' }],
          correct: 0,
          fb: 'February is cold. July is hot and October is cool.',
          fbAr: 'شباط بارد، وتموز حارّ، وتشرين الأول بارد قليلًا.' }
      ],
      followup: [
        { q: 'Complete: "It\u2019s July. It\u2019s ____ today."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'cold' }, { t: 'hot' }, { t: 'snowing' }],
          correct: 1,
          fb: 'Justine says: "It\u2019s July. It\u2019s hot today."',
          fbAr: 'تقول جوستين: إنه تموز والجوّ حارّ اليوم.' },
        { q: 'What is Justine wearing in February?',
          qAr: 'ماذا ترتدي جوستين في شباط؟',
          opts: [{ t: 'a yellow coat', icon: 'coat' }, { t: 'white shorts', icon: 'shorts' }, { t: 'a blue hat', icon: 'hat' }],
          correct: 0,
          fb: 'In February she is wearing a yellow coat and brown boots.',
          fbAr: 'في شباط ترتدي معطفًا أصفر وحذاءً بُنّيًا طويلًا.' },
        { q: 'What is Ben wearing today?',
          qAr: 'ماذا يرتدي بِن اليوم؟',
          opts: [{ t: 'brown boots', icon: 'boots' }, { t: 'a red T-shirt', icon: 'tshirt' }, { t: 'a blue jacket', icon: 'jacket' }],
          correct: 2,
          fb: 'Ben says: "I\u2019m wearing a blue jacket today."',
          fbAr: 'يقول بِن: أرتدي سُترة زرقاء اليوم.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'clothes',
        title: 'Hot, cool or cold?',
        titleAr: 'حارّ أم بارد قليلًا أم بارد؟',
        prompt: 'Put each piece of clothing under the right weather.',
        promptAr: 'ضع كل قطعة ملابس تحت الطقس المناسب لها.',
        bins: [{ id: 'hot', label: 'hot', labelAr: 'حارّ' },
               { id: 'cool', label: 'cool', labelAr: 'بارد قليلًا' },
               { id: 'cold', label: 'cold', labelAr: 'بارد' }],
        items: [
          { icon: 'shorts', label: 'shorts', bin: 'hot' },
          { icon: 'tshirt', label: 'T-shirt', bin: 'hot' },
          { icon: 'hat', label: 'hat', bin: 'hot' },
          { icon: 'jacket', label: 'jacket', bin: 'cool' },
          { icon: 'skirt', label: 'skirt', bin: 'cool' },
          { icon: 'shirt', label: 'shirt', bin: 'cool' },
          { icon: 'coat', label: 'coat', bin: 'cold' },
          { icon: 'boots', label: 'boots', bin: 'cold' },
          { icon: 'sweater', label: 'sweater', bin: 'cold' }
        ]
      },

      speaking: {
        focus: 'Saying what you are wearing today',
        focusAr: 'التعبير عما ترتديه اليوم',
        tip: 'Three sentences do it: the month, the weather, then "I\u2019m wearing…".'
      }
    },

    /* ========================= 03 ========================= */
    {
      id: '03-dress-code',
      number: '03',
      title: 'The Dress Code on the Wall',
      titleAr: 'قواعد اللباس على الحائط',
      tag: 'At work',
      tagAr: 'في العمل',
      icon: 'memo',
      scene: 'dresscode',
      objective: "wear / don't wear at work",
      objectiveAr: 'ما يُلبس وما لا يُلبس في العمل',
 bookRef: 'Lesson 2, At Work',
      intro: 'A store has a dress code on the wall. Read the memo, listen to the manager, and find out who is following it.',
      introAr: 'في المتجر قواعد لباس معلّقة على الحائط. اقرأ المذكّرة، واستمع إلى المديرة، واعرف من يلتزم بها.',

      readingTitle: 'Dress code for salespeople',
      readingTitleAr: 'قواعد اللباس للبائعين',
      reading: [
        { t: 'Wear', head: true },
        { t: 'a white shirt and black pants', icon: 'shirt', price: 'wear' },
        { t: 'black shoes', icon: 'shoes', price: 'wear' },
        { t: 'a black jacket and a black belt', icon: 'belt', price: 'wear' },
        { t: "Don't wear", head: true },
        { t: 'T-shirts and shorts', icon: 'tshirt', price: "don't wear", warn: true },
        { t: 'hats and sweaters', icon: 'hat', price: "don't wear", warn: true },
        { t: 'Kevin is following the dress code. John is not.', note: true }
      ],
      readingAr: 'قواعد اللباس للبائعين: يُلبس قميص أبيض وبنطال أسود وحذاء أسود وسُترة سوداء وحزام أسود. ولا تُلبس القمصان القصيرة ولا الشورتات ولا القبّعات ولا الكنزات. كيفن ملتزم بالقواعد، وجون غير ملتزم.',

      listenTitle: 'The manager checks the floor',
      listenTitleAr: 'المديرة تتفقّد المتجر',
      lines: [
        ['Nancy', 'Good morning, Kevin. Read the dress code, please.',  'صباح الخير يا كيفن. اقرأ قواعد اللباس من فضلك.',
          { cue: 'hello morning . face:Kevin memo please',
            p: 'Greet him, then send him to the rules on the wall.',
            pAr: 'إلقاء التحية ثم توجيهه إلى قواعد اللباس.' }],
        ['Kevin', "I'm wearing a white shirt and black pants.",         'أرتدي قميصًا أبيض وبنطالًا أسود.',
          { cue: 'me wear whiteswatch shirt and blackswatch pants',
            p: 'Name your two work clothes with their colours.',
            pAr: 'ذكر قطعتَي ملابس العمل مع لونيهما.' }],
        ['Nancy', 'Good. Are you wearing black shoes?',                 'جيد. هل ترتدي حذاءً أسود؟',
          { cue: 'ok . you wear blackswatch shoes ask',
            p: 'Approve, then ask about his footwear.',
            pAr: 'الموافقة ثم السؤال عن حذائه.' }],
        ['Kevin', 'Yes, I am. And a black jacket.',                     'نعم، أرتديه. وسُترة سوداء أيضًا.',
          { cue: 'yes . and blackswatch jacket',
            p: 'Answer yes, then add one more piece.',
            pAr: 'الإجابة بنعم ثم إضافة قطعة أخرى.' }],
        ['Nancy', 'Is John wearing a hat today?',                       'هل يرتدي جون قبّعة اليوم؟',
          { cue: 'face:John wear hat today ask',
            p: 'Ask about what John has on his head.',
            pAr: 'السؤال عمّا يضعه جون على رأسه.' }],
        ['Kevin', "Yes, he is. He's wearing an orange T-shirt.",        'نعم، يرتديها. ويرتدي قميصًا برتقاليًا قصيرًا.',
          { cue: 'yes . he wear orangeswatch tshirt',
            p: 'Answer yes, then name his top and its colour.',
            pAr: 'الإجابة بنعم ثم ذكر قميصه ولونه.' }],
        ['Nancy', "Please tell John: don't wear a hat.",                'من فضلك أخبر جون ألّا يرتدي قبّعة.',
          { cue: 'please . face:John not hat',
            p: 'Send John a polite message about the rule he broke.',
            pAr: 'إبلاغ جون بلطف بالقاعدة التي خالفها.' }],
        ['Kevin', 'OK. The dress code is on the wall.',                 'حسنًا. قواعد اللباس معلّقة على الحائط.',
          { cue: 'ok . memo here',
            p: 'Agree, then say where the rules are.',
            pAr: 'الموافقة ثم ذكر مكان القواعد.' }]
      ],

      preview: [
        { q: 'What do salespeople wear?',
          qAr: 'ماذا يرتدي البائعون؟',
          opts: [{ t: 'a T-shirt and shorts', icon: 'tshirt' },
                 { t: 'a white shirt and black pants', icon: 'shirt' },
                 { t: 'a green sweater', icon: 'sweater' }],
          correct: 1,
          fb: 'The memo says: a white shirt and black pants.',
          fbAr: 'تقول المذكّرة: قميص أبيض وبنطال أسود.' },
        { q: 'Which one is on the "don\u2019t wear" list?',
          qAr: 'أي شيء في قائمة الممنوع؟',
          opts: [{ t: 'black shoes', icon: 'shoes' }, { t: 'a black jacket', icon: 'jacket' }, { t: 'hats', icon: 'hat' }],
          correct: 2,
          fb: "Hats and sweaters are on the don't wear list.",
          fbAr: 'القبّعات والكنزات في قائمة الممنوع.' }
      ],
      followup: [
        { q: 'Is Kevin wearing black shoes?',
          qAr: 'هل يرتدي كيفن حذاءً أسود؟',
          opts: [{ t: 'Yes, he is.' }, { t: "No, he's not." }, { t: "He's wearing boots." }],
          correct: 0,
          fb: 'Kevin answers: "Yes, I am. And a black jacket."',
          fbAr: 'يجيب كيفن: نعم، وأرتدي سُترة سوداء أيضًا.' },
        { q: 'Who is NOT following the dress code?',
          qAr: 'من لا يلتزم بقواعد اللباس؟',
          opts: [{ t: 'Kevin' }, { t: 'John' }, { t: 'Nancy' }],
          correct: 1,
          fb: 'John is wearing a hat and an orange T-shirt.',
          fbAr: 'جون يرتدي قبّعة وقميصًا برتقاليًا قصيرًا.' },
        { q: 'Complete: "____ wear a hat at work."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: "Don't" }, { t: 'Not' }, { t: 'No' }],
          correct: 0,
          fb: 'A rule for people says Don\u2019t: "Don\u2019t wear a hat."',
          fbAr: 'في النهي نستعمل Don\u2019t.' }
      ],

      challenge: {
        type: 'truefalse',
        title: 'Does the memo say so?',
        titleAr: 'هل تقول المذكّرة ذلك؟',
        prompt: 'True or false? Read the dress code again if you are not sure.',
        promptAr: 'صح أم خطأ؟ اقرأ قواعد اللباس مرة أخرى إذا لم تكن متأكدًا.',
        items: [
          { t: 'Salespeople wear a white shirt.', a: true,
            fb: 'The first line of the memo says a white shirt and black pants.' },
          { t: 'Salespeople wear shorts.', a: false,
            fb: "Shorts are on the don't wear list." },
          { t: 'Black shoes are OK.', a: true,
            fb: 'Black shoes are the second line of the memo.' },
          { t: 'A hat is OK at work.', a: false,
            fb: "Hats are on the don't wear list, and Nancy tells John so." },
          { t: 'Kevin is following the dress code.', a: true,
            fb: 'He is wearing a white shirt, black pants and black shoes.' }
        ]
      },

      speaking: {
        focus: 'Talking about what to wear at work',
        focusAr: 'الحديث عن لباس العمل',
        tip: 'Two lists and two phrases: "Wear…" and "Don\u2019t wear…".'
      }
    },

    /* ========================= 04 ========================= */
    {
      id: '04-present-continuous',
      number: '04',
      title: 'I\u2019m Wearing, She\u2019s Wearing',
      titleAr: 'أنا أرتدي وهي ترتدي',
      tag: 'The chart',
      tagAr: 'جدول القواعد',
      icon: 'hanger',
      scene: 'classroom',
      objective: "I'm wearing · he's / she's wearing · they're wearing",
      objectiveAr: 'المضارع المستمر مع wearing',
 bookRef: 'Lesson 3',
      intro: 'One chart turns four subjects into one sentence. Read it, listen to Hector and Mona, then say what you are wearing.',
      introAr: 'جدول واحد يجمع أربعة ضمائر في جملة واحدة. اقرأه، واستمع إلى هكتور ومنى، ثم قل ماذا ترتدي أنت.',

      readingTitle: 'The present continuous',
      readingTitleAr: 'المضارع المستمر',
      reading: [
        { t: 'subject + be + wearing', head: true },
        { t: 'I', icon: 'person', price: 'am wearing' },
        { t: 'you', icon: 'person', price: 'are wearing' },
        { t: 'he / she', icon: 'person', price: 'is wearing' },
        { t: 'we / they', icon: 'person', price: 'are wearing' },
        { t: "Contractions: I'm, you're, he's, she's, they're.", note: true },
        { t: "I'm wearing black pants.", icon: 'pants' },
        { t: "She's wearing a blue dress.", icon: 'dress' },
        { t: "They're wearing shorts.", icon: 'shorts' }
      ],
      readingAr: 'المضارع المستمر: ضمير + فعل الكون + wearing. مع I نقول am، ومع you و we و they نقول are، ومع he و she نقول is. ونستعمل الاختصارات I\u2019m و he\u2019s و they\u2019re.',

      listenTitle: 'Hector and Mona in the classroom',
      listenTitleAr: 'هكتور ومنى في الصف',
      lines: [
        ['Hector', "I'm wearing black pants today.",        'أرتدي بنطالًا أسود اليوم.',
          { cue: 'me wear blackswatch pants today',
            p: 'Say what is on your legs, with its colour.',
            pAr: 'ذكر ما يُلبس أسفل الجسم مع لونه.' }],
        ['Mona',   "I'm wearing a blue dress.",             'أنا أرتدي فستانًا أزرق.',
          { cue: 'me wear blueswatch dress',
            p: 'Answer with your own clothing and its colour.',
            pAr: 'الردّ بذكر الملبس ولونه.' }],
        ['Hector', 'Look at Al and David.',                 'انظري إلى آل وديفيد.',
          { cue: 'see face:Al and face:David',
            p: 'Turn her attention to the two men.',
            pAr: 'لفت انتباهها إلى الرجلين.' }],
        ['Mona',   "They're wearing shorts.",               'إنهما يرتديان شورتًا.',
          { cue: 'people wear shorts',
            p: 'Say what the two of them have on.',
            pAr: 'ذكر ما يرتديه الاثنان.' }],
        ['Hector', 'What is David wearing?',                'ماذا يرتدي ديفيد؟',
          { cue: 'face:David wear what',
            p: 'Ask about one of them by name.',
            pAr: 'السؤال عن ملابس أحدهما بالاسم.' }],
        ['Mona',   "He's wearing a purple shirt.",          'يرتدي قميصًا بنفسجيًا.',
          { cue: 'he wear purpleswatch shirt',
            p: 'Answer for him: the garment and the colour.',
            pAr: 'الإجابة عنه بذكر القطعة واللون.' }],
        ['Hector', 'Is Al wearing a green shirt?',          'هل يرتدي آل قميصًا أخضر؟',
          { cue: 'face:Al wear greenswatch shirt ask',
            p: 'Check a colour on the other man.',
            pAr: 'التحقّق من لون قميص الرجل الآخر.' }],
        ['Mona',   "Yes, he is. They're wearing brown shorts.", 'نعم، يرتديه. وهما يرتديان شورتًا بُنّيًا.',
          { cue: 'yes . people wear brownswatch shorts',
            p: 'Confirm, then add what both of them have on.',
            pAr: 'التأكيد ثم ذكر ما يرتديه كلاهما.' }]
      ],

      preview: [
        { q: 'Complete: "I ____ wearing black pants."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'is' }, { t: 'am' }, { t: 'are' }],
          correct: 1,
          fb: 'The chart pairs I with am.',
          fbAr: 'في الجدول: I تأتي مع am.' },
        { q: 'Complete: "They ____ wearing shorts."',
          qAr: 'أكمل الجملة.',
          opts: [{ t: 'are' }, { t: 'is' }, { t: 'am' }],
          correct: 0,
          fb: 'The chart pairs we and they with are.',
          fbAr: 'في الجدول: we و they تأتيان مع are.' }
      ],
      followup: [
        { q: 'What is Mona wearing?',
          qAr: 'ماذا ترتدي منى؟',
          opts: [{ t: 'a blue dress', icon: 'dress' }, { t: 'black pants', icon: 'pants' }, { t: 'brown shorts', icon: 'shorts' }],
          correct: 0,
          fb: 'Mona says: "I\u2019m wearing a blue dress."',
          fbAr: 'تقول منى: أرتدي فستانًا أزرق.' },
        { q: 'What is David wearing?',
          qAr: 'ماذا يرتدي ديفيد؟',
          opts: [{ t: 'a green shirt', icon: 'shirt' }, { t: 'a purple shirt', icon: 'shirt' }, { t: 'a yellow hat', icon: 'hat' }],
          correct: 1,
          fb: 'Mona says: "He\u2019s wearing a purple shirt."',
          fbAr: 'تقول منى: يرتدي قميصًا بنفسجيًا.' },
        { q: 'Is Al wearing a green shirt?',
          qAr: 'هل يرتدي آل قميصًا أخضر؟',
          opts: [{ t: "No, he's not." }, { t: "He's wearing a dress." }, { t: 'Yes, he is.' }],
          correct: 2,
          fb: 'Mona answers: "Yes, he is."',
          fbAr: 'تجيب منى: نعم، يرتديه.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'subjects',
        title: 'am, is or are?',
        titleAr: 'am أم is أم are؟',
        prompt: 'Put each subject under the right word.',
        promptAr: 'ضع كل ضمير تحت الفعل الصحيح.',
        bins: [{ id: 'am', label: 'am', labelAr: 'مع am' },
               { id: 'is', label: 'is', labelAr: 'مع is' },
               { id: 'are', label: 'are', labelAr: 'مع are' }],
        items: [
          { icon: 'person', label: 'I', bin: 'am' },
          { icon: 'person', label: 'he', bin: 'is' },
          { icon: 'person', label: 'she', bin: 'is' },
          { icon: 'person', label: 'Mona', bin: 'is' },
          { icon: 'person', label: 'you', bin: 'are' },
          { icon: 'person', label: 'we', bin: 'are' },
          { icon: 'person', label: 'they', bin: 'are' },
          { icon: 'person', label: 'Al and David', bin: 'are' }
        ]
      },

      speaking: {
        focus: 'Saying what people are wearing',
        focusAr: 'وصف ملابس الآخرين',
        tip: 'Choose the little word first: I am, he is, they are. Then add wearing.'
      }
    },

    /* ========================= 05 ========================= */
    {
      id: '05-in-the-park',
      number: '05',
      title: 'Is Kip Wearing Shorts?',
      titleAr: 'هل يرتدي كيب شورتًا؟',
      tag: 'In the park',
      tagAr: 'في الحديقة',
      icon: 'question',
      scene: 'park',
      objective: "Is he wearing…? Yes, he is. / No, she's not.",
      objectiveAr: 'أسئلة نعم/لا في المضارع المستمر',
 bookRef: 'Lesson 3',
      intro: 'Five people are in the park and the weather is not the same everywhere. Read who is wearing what, listen, then ask your own questions.',
      introAr: 'خمسة أشخاص في الحديقة والطقس ليس واحدًا في كل مكان. اقرأ من يرتدي ماذا، واستمع، ثم اسأل أنت.',

      readingTitle: 'In the park today',
      readingTitleAr: 'في الحديقة اليوم',
      reading: [
        { t: 'Kip', icon: 'shorts', price: 'an orange T-shirt and blue shorts' },
        { t: 'Irene', icon: 'skirt', price: 'a green shirt and a green skirt' },
        { t: 'Malia', icon: 'dress', price: 'a purple dress' },
        { t: 'Nancy', icon: 'boots', price: 'a black coat and red boots' },
        { t: 'Fred', icon: 'jacket', price: 'a brown jacket and white pants' },
        { t: "We answer: Yes, he is. / No, she's not.", note: true }
      ],
      readingAr: 'في الحديقة اليوم: كيب يرتدي قميصًا برتقاليًا قصيرًا وشورتًا أزرق، وإيرين ترتدي قميصًا أخضر وتنّورة خضراء، وماليا ترتدي فستانًا بنفسجيًا، ونانسي ترتدي معطفًا أسود وحذاءً أحمر طويلًا، وفريد يرتدي سُترة بُنّية وبنطالًا أبيض.',

      listenTitle: 'Irene asks Kip about everyone',
      listenTitleAr: 'إيرين تسأل كيب عن الجميع',
      lines: [
        ['Irene', 'Hi, Kip. Are you wearing shorts?',            'مرحبًا يا كيب. هل ترتدي شورتًا؟',
          { cue: 'hello face:Kip . you wear shorts ask',
            p: 'Greet him, then ask about his legs.',
            pAr: 'إلقاء التحية ثم السؤال عمّا يرتديه أسفل الجسم.' }],
        ['Kip',   "Yes, I am. It's sunny and hot.",              'نعم، أرتديه. الجوّ مشمس وحارّ.',
          { cue: 'yes . sunny and hot',
            p: 'Answer yes, then give the reason in the sky.',
            pAr: 'الإجابة بنعم ثم ذكر حال الجوّ.' }],
        ['Irene', 'Is Malia wearing a purple dress?',            'هل ترتدي ماليا فستانًا بنفسجيًا؟',
          { cue: 'face:Malia wear purpleswatch dress ask',
            p: 'Check a colour on one of the women.',
            pAr: 'التحقّق من لون فستان إحدى النساء.' }],
        ['Kip',   "Yes, she is. It's new.",                      'نعم، ترتديه. وهو جديد.',
          { cue: 'yes . dress new',
            p: 'Confirm, then say the dress is not an old one.',
            pAr: 'التأكيد ثم الإشارة إلى أن الفستان ليس قديمًا.' }],
        ['Irene', 'Is Nancy wearing white pants?',               'هل ترتدي نانسي بنطالًا أبيض؟',
          { cue: 'face:Nancy wear whiteswatch pants ask',
            p: 'Ask the same question about another person.',
            pAr: 'طرح السؤال نفسه عن شخص آخر.' }],
        ['Kip',   "No, she's not. Fred is wearing white pants.", 'لا، لا ترتديه. فريد يرتدي بنطالًا أبيض.',
          { cue: 'no . she not wear whiteswatch pants . face:Fred wear whiteswatch pants',
            p: 'Answer no, then point at the person who really has them.',
            pAr: 'الإجابة بلا ثم ذكر من يرتديه فعلًا.' }],
        ['Irene', 'Is it raining over there?',                   'هل تمطر هناك؟',
          { cue: 'raining here ask',
            p: 'Ask about the sky at the far side of the park.',
            pAr: 'السؤال عن الجوّ في الجهة الأخرى.' }],
        ['Kip',   "Yes, it is. Nancy is wearing a coat.",        'نعم، تمطر. ونانسي ترتدي معطفًا.',
          { cue: 'yes . face:Nancy wear coat',
            p: 'Confirm, then give the proof: what she put on.',
            pAr: 'التأكيد ثم ذكر ما ارتدته دليلًا على ذلك.' }]
      ],

      preview: [
        { q: 'What is Kip wearing?',
          qAr: 'ماذا يرتدي كيب؟',
          opts: [{ t: 'a purple dress', icon: 'dress' },
                 { t: 'an orange T-shirt and blue shorts', icon: 'shorts' },
                 { t: 'a brown jacket', icon: 'jacket' }],
          correct: 1,
          fb: 'The list says Kip: an orange T-shirt and blue shorts.',
          fbAr: 'تقول القائمة: كيب يرتدي قميصًا برتقاليًا قصيرًا وشورتًا أزرق.' },
        { q: 'Who is wearing red boots?',
          qAr: 'من يرتدي حذاءً أحمر طويلًا؟',
          opts: [{ t: 'Nancy', icon: 'boots' }, { t: 'Malia', icon: 'dress' }, { t: 'Irene', icon: 'skirt' }],
          correct: 0,
          fb: 'Nancy is wearing a black coat and red boots.',
          fbAr: 'نانسي ترتدي معطفًا أسود وحذاءً أحمر طويلًا.' }
      ],
      followup: [
        { q: 'Is Malia wearing a purple dress?',
          qAr: 'هل ترتدي ماليا فستانًا بنفسجيًا؟',
          opts: [{ t: "No, she's not." }, { t: 'Yes, she is.' }, { t: "She's wearing shorts." }],
          correct: 1,
          fb: 'Kip answers: "Yes, she is. It\u2019s new."',
          fbAr: 'يجيب كيب: نعم، ترتديه وهو جديد.' },
        { q: 'Is Nancy wearing white pants?',
          qAr: 'هل ترتدي نانسي بنطالًا أبيض؟',
          opts: [{ t: 'Yes, she is.' }, { t: "She's wearing shorts." }, { t: "No, she's not. Fred is." }],
          correct: 2,
          fb: 'Kip answers: "No, she\u2019s not. Fred is wearing white pants."',
          fbAr: 'يجيب كيب: لا، بل فريد هو من يرتدي بنطالًا أبيض.' },
        { q: 'Kip answers "Are you wearing shorts?" with:',
          qAr: 'بماذا يجيب كيب عن سؤال: هل ترتدي شورتًا؟',
          opts: [{ t: 'Yes, I am.' }, { t: 'Yes, he is.' }, { t: "No, I'm not." }],
          correct: 0,
          fb: 'A question with "Are you…?" takes "Yes, I am."',
          fbAr: 'السؤال بـ Are you يأخذ الجواب Yes, I am.' }
      ],

      challenge: {
        type: 'matchgrid',
        title: 'Who is wearing what?',
        titleAr: 'من يرتدي ماذا؟',
        prompt: 'Tap a box to change it. Use ✓ for "is wearing it" and ✗ for "is not".',
        promptAr: 'اضغط المربع لتغييره: ✓ يرتديه، ✗ لا يرتديه.',
        okLine: 'Correct. The park picture says exactly this.',
        rows: [{ id: 'kip', label: 'Kip' }, { id: 'malia', label: 'Malia' }, { id: 'nancy', label: 'Nancy' }],
        cols: [{ id: 'shorts', label: 'shorts' }, { id: 'dress', label: 'a dress' },
               { id: 'boots', label: 'boots' }, { id: 'hat', label: 'a hat' }],
        key: { 'kip:shorts': 1, 'kip:dress': 0, 'kip:boots': 0, 'kip:hat': 0,
               'malia:shorts': 0, 'malia:dress': 1, 'malia:boots': 0, 'malia:hat': 0,
               'nancy:shorts': 0, 'nancy:dress': 0, 'nancy:boots': 1, 'nancy:hat': 0 },
        legend: 'Each person has exactly one ✓. Nobody in the park is wearing a hat.',
        legendAr: 'لكل شخص علامة ✓ واحدة فقط، ولا أحد في الحديقة يرتدي قبّعة.'
      },

      speaking: {
        focus: 'Asking yes/no questions about clothes',
        focusAr: 'طرح أسئلة نعم/لا عن الملابس',
        tip: 'Start with Is or Are, and answer with the same little word: "Is he…? Yes, he is."'
      }
    },

    /* ========================= 06 ========================= */
    {
      id: '06-clothes-spot',
      number: '06',
      title: 'What Size at The Clothes Spot?',
      titleAr: 'ما المقاس في متجر الملابس؟',
      tag: 'Sizes and prices',
      tagAr: 'المقاسات والأسعار',
      icon: 'store',
      scene: 'clothesspot',
      objective: "I'm looking for… · What size? · It's $12.",
      objectiveAr: 'الشراء: المقاس والسعر',
 bookRef: 'Lesson 4',
      intro: 'T-shirts come in four sizes and everything has a price. Read the rack, listen to Hector and the clerk, then buy something yourself.',
      introAr: 'القمصان القصيرة بأربعة مقاسات ولكل قطعة سعر. اقرأ الرفّ، واستمع إلى هكتور والبائعة، ثم اشترِ أنت.',

      readingTitle: 'The Clothes Spot today',
      readingTitleAr: 'متجر الملابس اليوم',
      reading: [
        { t: 'T-shirt', icon: 'small', price: 'small — $12' },
        { t: 'dress', icon: 'medium', price: 'medium — $24' },
        { t: 'jacket', icon: 'large', price: 'large — $30' },
        { t: 'coat', icon: 'xlarge', price: 'extra-large — $40' },
        { t: 'The four sizes: small, medium, large, extra-large.', note: true },
        { t: 'tax', icon: 'receipt', price: '5%' },
        { t: 'The total is the price of everything together.', note: true }
      ],
      readingAr: 'متجر الملابس اليوم: قميص قصير مقاس صغير بـ12 دولارًا، وفستان مقاس متوسط بـ24 دولارًا، وسُترة مقاس كبير بـ30 دولارًا، ومعطف مقاس كبير جدًا بـ40 دولارًا. والضريبة 5%، والمجموع هو سعر كل شيء معًا.',

      listenTitle: 'Hector buys a T-shirt',
      listenTitleAr: 'هكتور يشتري قميصًا قصيرًا',
      lines: [
        ['Hector', "Excuse me. I'm looking for an orange T-shirt.", 'عفوًا. أبحث عن قميص قصير برتقالي.',
          { cue: 'hello face:Clerk . me lookfor orangeswatch tshirt',
            p: 'Get the clerk\u2019s attention, then say what you came for.',
            pAr: 'استئذان البائعة ثم ذكر القطعة المطلوبة ولونها.' }],
        ['Clerk',  'What size?',                                    'ما المقاس؟',
          { cue: 'sizetag what',
            p: 'Ask him for the one thing you still need to know.',
            pAr: 'سؤاله عن المقاس.' }],
        ['Hector', 'Small, please.',                                'صغير، من فضلك.',
          { cue: 'small please',
            p: 'Give the smallest size, politely.',
            pAr: 'ذكر المقاس الصغير بأدب.' }],
        ['Clerk',  "Here's a small. It's twelve dollars.",          'تفضّل، مقاس صغير بـ12 دولارًا.',
          { cue: 'give small . money:12',
            p: 'Hand it over and say what it costs.',
            pAr: 'تقديم القطعة وذكر سعرها.' }],
        ['Hector', "I'm looking for a jacket, too.",                'وأبحث عن سُترة أيضًا.',
          { cue: 'me lookfor jacket too',
            p: 'Add a second garment to the search.',
            pAr: 'إضافة قطعة ثانية إلى الطلب.' }],
        ['Clerk',  'This large jacket is thirty dollars.',          'هذه السُترة مقاس كبير بـ30 دولارًا.',
          { cue: 'large jacket is money:30',
            p: 'Offer one in the big size and price it.',
            pAr: 'عرض قطعة بالمقاس الكبير وذكر سعرها.' }],
        ['Hector', 'Thanks. How much is the dress?',                'شكرًا. كم سعر الفستان؟',
          { cue: 'thanks . howmuch dress',
            p: 'Thank her, then ask the price of one more thing.',
            pAr: 'الشكر ثم السؤال عن سعر قطعة أخرى.' }],
        ['Clerk',  'The dress is twenty-four dollars.',             'الفستان بـ24 دولارًا.',
          { cue: 'dress is money:24',
            p: 'Answer with the figure on its tag.',
            pAr: 'الإجابة بذكر السعر.' }]
      ],

      preview: [
        { q: 'How much is the T-shirt?',
          qAr: 'كم سعر القميص القصير؟',
          opts: [{ t: '$24', icon: 'price' }, { t: '$12', icon: 'price' }, { t: '$30', icon: 'price' }],
          correct: 1,
          fb: 'The rack says: T-shirt, small — $12.',
          fbAr: 'يقول الرفّ: قميص قصير مقاس صغير بـ12 دولارًا.' },
        { q: 'Which size is the jacket?',
          qAr: 'ما مقاس السُترة؟',
          opts: [{ t: 'large', icon: 'large' }, { t: 'small', icon: 'small' }, { t: 'extra-large', icon: 'xlarge' }],
          correct: 0,
          fb: 'The jacket is large, at $30.',
          fbAr: 'السُترة مقاس كبير وسعرها 30 دولارًا.' }
      ],
      followup: [
        { q: 'What does Hector ask for first?',
          qAr: 'عن أي شيء يسأل هكتور أولًا؟',
          opts: [{ t: 'an orange T-shirt', icon: 'tshirt' }, { t: 'a jacket', icon: 'jacket' }, { t: 'a dress', icon: 'dress' }],
          correct: 0,
          fb: 'His first line is "I\u2019m looking for an orange T-shirt."',
          fbAr: 'جملته الأولى: أبحث عن قميص قصير برتقالي.' },
        { q: 'What does the clerk ask?',
          qAr: 'ماذا تسأل البائعة؟',
          opts: [{ t: 'What color?' }, { t: 'What size?' }, { t: 'How much?' }],
          correct: 1,
          fb: 'The clerk asks "What size?" and Hector answers "Small."',
          fbAr: 'تسأل البائعة: ما المقاس؟ فيجيب هكتور: صغير.' },
        { q: 'How much is the dress?',
          qAr: 'كم سعر الفستان؟',
          opts: [{ t: '$12', icon: 'price' }, { t: '$30', icon: 'price' }, { t: '$24', icon: 'price' }],
          correct: 2,
          fb: 'The clerk says "The dress is $24."',
          fbAr: 'تقول البائعة: الفستان بـ24 دولارًا.' }
      ],

      challenge: {
        type: 'mathrows',
        title: 'What is the total?',
        titleAr: 'كم المجموع؟',
        prompt: 'Each line is a price and how many. Type the total for that line.',
        promptAr: 'في كل سطر سعر وعدد. اكتب المجموع لذلك السطر.',
        pre: '$',
        post: 'in all',
        okLine: 'That is what the receipt says.',
        hintLine: 'Count again: the price of one, times how many.',
        rows: [
          { label: 'T-shirts: $12 each, 2 of them', icon: 'tshirt', unit: 12, qty: 2, answer: 24 },
          { label: 'Dresses: $24 each, 2 of them', icon: 'dress', unit: 24, qty: 2, answer: 48 },
          { label: 'Jackets: $30 each, 1 of them', icon: 'jacket', unit: 30, qty: 1, answer: 30 }
        ]
      },

      speaking: {
        focus: 'Shopping for clothes',
        focusAr: 'شراء الملابس',
        tip: 'Four moves: "I\u2019m looking for…", the size, the price, then thanks.'
      }
    },

    /* ========================= 07 ========================= */
    {
      id: '07-weather-this-week',
      number: '07',
      title: 'The Weather in Five Cities',
      titleAr: 'الطقس في خمس مدن',
      tag: 'Weather website',
      tagAr: 'موقع الطقس',
      icon: 'cloudy',
      scene: 'weathersite',
      objective: "It's sunny and hot. · It's raining and cool.",
      objectiveAr: 'وصف حالة الطقس',
 bookRef: 'Lesson 5',
      intro: 'One website, five cities, five different skies. Read the table, listen to Nancy and Fred, then say what the weather is where you are.',
      introAr: 'موقع واحد وخمس مدن وخمس حالات طقس. اقرأ الجدول، واستمع إلى نانسي وفريد، ثم صِف الطقس عندك.',

      readingTitle: 'www.weatherthisweek.us — October 17',
      readingTitleAr: 'موقع الطقس — 17 تشرين الأول',
      reading: [
        { t: 'Miami', icon: 'sunny', price: 'sunny and hot' },
        { t: 'Phoenix', icon: 'sunny', price: 'sunny and warm' },
        { t: 'Denver', icon: 'cloudy', price: 'cloudy and cool' },
        { t: 'Chicago', icon: 'raining', price: 'raining and cool' },
        { t: 'Madison', icon: 'snowing', price: 'snowing and cold' },
        { t: 'The sky word comes first, then the temperature word.', note: true }
      ],
      readingAr: 'موقع الطقس في 17 تشرين الأول: ميامي مشمسة وحارّة، وفينيكس مشمسة ودافئة، ودنفر غائمة وباردة قليلًا، وشيكاغو تمطر والجوّ بارد قليلًا، وماديسون تُثلج والجوّ بارد.',

      listenTitle: 'Nancy and Fred read the website',
      listenTitleAr: 'نانسي وفريد يقرآن الموقع',
      lines: [
        ['Nancy', "It's October 17. What's the weather?",      'إنه 17 تشرين الأول. كيف الطقس؟',
          { cue: 'calendar . what weather',
            p: 'Give the date, then ask him to read the map.',
            pAr: 'ذكر التاريخ ثم السؤال عن حال الطقس.' }],
        ['Fred',  "It's sunny and hot in Miami.",              'الجوّ مشمس وحارّ في ميامي.',
          { cue: 'sunny and hot here',
            p: 'Report the sky and the temperature for the first city.',
            pAr: 'ذكر حال السماء ودرجة الحرارة في المدينة الأولى.' }],
        ['Nancy', 'Is it raining in Denver?',                  'هل تمطر في دنفر؟',
          { cue: 'raining here ask',
            p: 'Ask about rain in the second city.',
            pAr: 'السؤال عن المطر في المدينة الثانية.' }],
        ['Fred',  "No, it's not. It's cloudy and cool.",       'لا، لا تمطر. الجوّ غائم وبارد قليلًا.',
          { cue: 'no . not raining . cloudy and cool',
            p: 'Answer no, then give the two words that do fit.',
            pAr: 'الإجابة بلا ثم ذكر الوصفين الصحيحين.' }],
        ['Nancy', "It's snowing in Madison today.",            'الثلج يتساقط في ماديسون اليوم.',
          { cue: 'snowing here today',
            p: 'Read out the coldest city on the map.',
            pAr: 'ذكر المدينة الأبرد على الخريطة.' }],
        ['Fred',  "Yes. It's cold. Wear a coat and boots.",    'نعم، الجوّ بارد. ارتدي معطفًا وحذاءً طويلًا.',
          { cue: 'yes . cold . wear coat and boots',
            p: 'Agree, then name the two things that city needs.',
            pAr: 'الموافقة ثم ذكر القطعتين المناسبتين لتلك المدينة.' }],
        ['Nancy', "I'm wearing a sweater today.",              'أنا أرتدي كنزة اليوم.',
          { cue: 'me wear sweater today',
            p: 'Say what you put on this morning.',
            pAr: 'ذكر ما ارتُدي هذا الصباح.' }],
        ['Fred',  "It's raining in Chicago. Take an umbrella.", 'تمطر في شيكاغو. خذي مظلّة.',
          /* NOT `take umbrella`. The shared `take` glyph is a face with an
             open mouth and a tablet above it - Unit 8's "take a dose" - so
             at chip size the cue read "swallow an umbrella". A glyph that
             exists is not a glyph that fits. */
          { cue: 'raining here . you need umbrella',
            p: 'Name the last city, then what the rain calls for.',
            pAr: 'ذكر المدينة الأخيرة وما يلزم للمطر.' }]
      ],

      preview: [
        { q: 'What is the weather in Madison?',
          qAr: 'كيف الطقس في ماديسون؟',
          opts: [{ t: 'snowing and cold', icon: 'snowing' }, { t: 'sunny and hot', icon: 'sunny' }, { t: 'raining and cool', icon: 'raining' }],
          correct: 0,
          fb: 'The table says Madison: snowing and cold.',
          fbAr: 'يقول الجدول: ماديسون تُثلج والجوّ بارد.' },
        { q: 'Which city is raining?',
          qAr: 'في أي مدينة تمطر؟',
          opts: [{ t: 'Miami', icon: 'sunny' }, { t: 'Chicago', icon: 'raining' }, { t: 'Phoenix', icon: 'sunny' }],
          correct: 1,
          fb: 'Chicago is raining and cool.',
          fbAr: 'شيكاغو تمطر والجوّ بارد قليلًا.' }
      ],
      followup: [
        { q: 'Is it raining in Denver?',
          qAr: 'هل تمطر في دنفر؟',
          opts: [{ t: 'Yes, it is.' }, { t: "No, it's not. It's cloudy and cool." }, { t: "It's snowing." }],
          correct: 1,
          fb: 'Fred answers: "No, it\u2019s not. It\u2019s cloudy and cool."',
          fbAr: 'يجيب فريد: لا، الجوّ غائم وبارد قليلًا.' },
        { q: 'What does Fred say to wear in Madison?',
          qAr: 'ماذا يقترح فريد أن تلبس في ماديسون؟',
          opts: [{ t: 'shorts and a T-shirt', icon: 'shorts' }, { t: 'a dress', icon: 'dress' }, { t: 'a coat and boots', icon: 'coat' }],
          correct: 2,
          fb: 'He says: "It\u2019s cold. Wear a coat and boots."',
          fbAr: 'يقول: الجوّ بارد، ارتدِ معطفًا وحذاءً طويلًا.' },
        { q: 'What is Nancy wearing today?',
          qAr: 'ماذا ترتدي نانسي اليوم؟',
          opts: [{ t: 'a sweater', icon: 'sweater' }, { t: 'a coat', icon: 'coat' }, { t: 'a hat', icon: 'hat' }],
          correct: 0,
          fb: 'Nancy says: "I\u2019m wearing a sweater today."',
          fbAr: 'تقول نانسي: أرتدي كنزة اليوم.' }
      ],

      challenge: {
        type: 'truefalse',
        title: 'Does the website say so?',
        titleAr: 'هل يقول الموقع ذلك؟',
        prompt: 'True or false? Read the table again if you are not sure.',
        promptAr: 'صح أم خطأ؟ اقرأ الجدول مرة أخرى إذا لم تكن متأكدًا.',
        items: [
          { t: "It's sunny and hot in Miami.", a: true,
            fb: 'Miami is the first city on the table: sunny and hot.' },
          { t: "It's snowing in Phoenix.", a: false,
            fb: 'Phoenix is sunny and warm. Madison is the snowing one.' },
          { t: "It's cloudy and cool in Denver.", a: true,
            fb: 'Denver is cloudy and cool, and Fred says so too.' },
          { t: "It's raining in Chicago.", a: true,
            fb: 'Chicago is raining and cool.' },
          { t: "It's warm in Madison.", a: false,
            fb: 'Madison is snowing and cold, so Fred says wear a coat.' }
        ]
      },

      speaking: {
        focus: 'Talking about the weather',
        focusAr: 'الحديث عن الطقس',
        tip: 'Two words answer it: the sky (sunny, raining) and the air (hot, cold).'
      }
    },

    /* ========================= 08 ========================= */
    {
      id: '08-theatre-night',
      number: '08',
      title: 'A Night at the Theater',
      titleAr: 'أمسية في المسرح',
      tag: 'Unit review',
      tagAr: 'مراجعة الوحدة',
      icon: 'ticket',
      scene: 'theatre',
      objective: 'Review: colors, clothes and Is … wearing …?',
      objectiveAr: 'مراجعة: الألوان والملابس وأسئلة نعم/لا',
 bookRef: 'Teamwork & Language Review',
      intro: 'Six people are waiting for the doors to open. Read who is wearing what, listen to David and Jody, then ask about everyone.',
      introAr: 'ستة أشخاص ينتظرون فتح الأبواب. اقرأ من يرتدي ماذا، واستمع إلى ديفيد وجودي، ثم اسأل عن الجميع.',

      readingTitle: 'Outside the theater',
      readingTitleAr: 'أمام المسرح',
      reading: [
        { t: 'David', icon: 'shirt', price: 'a blue shirt and black pants' },
        { t: 'Jody', icon: 'dress', price: 'a green dress' },
        { t: 'Bob', icon: 'pants', price: 'a blue shirt and brown pants' },
        { t: 'Mary', icon: 'hat', price: 'a red hat and a white T-shirt' },
        { t: 'Al', icon: 'shirt', price: 'a white shirt and brown pants' },
        { t: 'Mona', icon: 'dress', price: 'a yellow dress' },
        { t: 'The doors open at 8:00.', note: true }
      ],
      readingAr: 'أمام المسرح: ديفيد يرتدي قميصًا أزرق وبنطالًا أسود، وجودي ترتدي فستانًا أخضر، وبوب يرتدي قميصًا أزرق وبنطالًا بُنّيًا، وماري ترتدي قبّعة حمراء وقميصًا أبيض قصيرًا، وآل يرتدي قميصًا أبيض وبنطالًا بُنّيًا، ومنى ترتدي فستانًا أصفر. تُفتح الأبواب الساعة الثامنة.',

      listenTitle: 'David and Jody in the line',
      listenTitleAr: 'ديفيد وجودي في الطابور',
      lines: [
        ['David', 'Is Mona wearing a green dress?',        'هل ترتدي منى فستانًا أخضر؟',
          { cue: 'face:Mona wear greenswatch dress ask',
            p: 'Check a colour on one of the women in the foyer.',
            pAr: 'التحقّق من لون فستان إحدى الحاضرات.' }],
        ['Jody',  "No, she's not. She's wearing yellow.",  'لا، لا ترتديه. إنها ترتدي الأصفر.',
          { cue: 'no . not greenswatch . she wear yellowswatch',
            p: 'Correct him with the colour she really has on.',
            pAr: 'تصحيح اللون بذكر اللون الحقيقي.' }],
        ['David', 'Is Al wearing a white shirt?',          'هل يرتدي آل قميصًا أبيض؟',
          { cue: 'face:Al wear whiteswatch shirt ask',
            p: 'Ask the same kind of question about one of the men.',
            pAr: 'طرح السؤال نفسه عن أحد الرجال.' }],
        ['Jody',  'Yes, he is. Bob is wearing blue.',      'نعم، يرتديه. وبوب يرتدي الأزرق.',
          { cue: 'yes . face:Bob wear blueswatch',
            p: 'Confirm, then add a second man and his colour.',
            pAr: 'التأكيد ثم ذكر رجل آخر ولونه.' }],
        ['David', "Mary's hat is red. I like it.",         'قبّعة ماري حمراء. تعجبني.',
          { cue: 'face:Mary hat is redswatch . me like',
            p: 'Say whose hat it is, its colour, and that it pleases you.',
            pAr: 'ذكر صاحبة القبّعة ولونها وإبداء الإعجاب.' }],
        ['Jody',  'Yes! The doors open at 8:00.',          'نعم! تُفتح الأبواب الساعة الثامنة.',
          { cue: 'yes . open time:800',
            p: 'Agree, then say when the show lets people in.',
            pAr: 'الموافقة ثم ذكر موعد فتح الأبواب.' }],
        ['David', "I'm wearing a blue shirt, too.",        'وأنا أرتدي قميصًا أزرق أيضًا.',
          { cue: 'me wear blueswatch shirt too',
            p: 'Point out that you match one of them.',
            pAr: 'الإشارة إلى تشابه اللون مع أحدهم.' }],
        ['Jody',  "We're ready. Let's go in now.",         'نحن جاهزان. لندخل الآن.',
          { cue: 'we ok . go in',
            p: 'Say the two of you are set, then move inside.',
            pAr: 'إعلان الجاهزية ثم الدخول.' }]
      ],

      preview: [
        { q: 'What is Jody wearing?',
          qAr: 'ماذا ترتدي جودي؟',
          opts: [{ t: 'a yellow dress', icon: 'dress' }, { t: 'a green dress', icon: 'dress' }, { t: 'a red hat', icon: 'hat' }],
          correct: 1,
          fb: 'The list says Jody: a green dress. The yellow dress is Mona.',
          fbAr: 'تقول القائمة: جودي ترتدي فستانًا أخضر، والفستان الأصفر لمنى.' },
        { q: 'Who is wearing a red hat?',
          qAr: 'من ترتدي قبّعة حمراء؟',
          opts: [{ t: 'Mary', icon: 'hat' }, { t: 'Mona', icon: 'dress' }, { t: 'Jody', icon: 'dress' }],
          correct: 0,
          fb: 'Mary is wearing a red hat and a white T-shirt.',
          fbAr: 'ماري ترتدي قبّعة حمراء وقميصًا أبيض قصيرًا.' }
      ],
      followup: [
        { q: 'Is Mona wearing a green dress?',
          qAr: 'هل ترتدي منى فستانًا أخضر؟',
          opts: [{ t: 'Yes, she is.' }, { t: "No, she's not. She's wearing yellow." }, { t: "She's wearing a hat." }],
          correct: 1,
          fb: 'Jody answers: "No, she\u2019s not. She\u2019s wearing yellow."',
          fbAr: 'تجيب جودي: لا، إنها ترتدي الأصفر.' },
        { q: 'Is Al wearing a white shirt?',
          qAr: 'هل يرتدي آل قميصًا أبيض؟',
          opts: [{ t: "No, he's not." }, { t: "He's wearing a dress." }, { t: 'Yes, he is.' }],
          correct: 2,
          fb: 'Jody answers: "Yes, he is."',
          fbAr: 'تجيب جودي: نعم، يرتديه.' },
        { q: 'What time do the doors open?',
          qAr: 'متى تُفتح الأبواب؟',
          opts: [{ t: '8:00', icon: 'clock' }, { t: '7:00', icon: 'clock' }, { t: '9:00', icon: 'clock' }],
          correct: 0,
          fb: 'The sign and Jody both say 8:00.',
          fbAr: 'اللافتة وجودي تقولان الساعة الثامنة.' }
      ],

      challenge: {
        type: 'sorter',
        itemWord: 'words',
        title: 'Colors, clothes or other?',
        titleAr: 'ألوان أم ملابس أم غير ذلك؟',
        prompt: 'Put each word in the right column, as on the review chart.',
        promptAr: 'ضع كل كلمة في عمودها الصحيح كما في جدول المراجعة.',
        bins: [{ id: 'colors', label: 'Colors', labelAr: 'ألوان' },
               { id: 'clothes', label: 'Clothes', labelAr: 'ملابس' },
               { id: 'other', label: 'Other', labelAr: 'غير ذلك' }],
        items: [
          { icon: 'red', label: 'red', bin: 'colors' },
          { icon: 'blue', label: 'blue', bin: 'colors' },
          { icon: 'yellow', label: 'yellow', bin: 'colors' },
          { icon: 'dress', label: 'dress', bin: 'clothes' },
          { icon: 'shirt', label: 'shirt', bin: 'clothes' },
          { icon: 'hat', label: 'hat', bin: 'clothes' },
          { icon: 'pants', label: 'pants', bin: 'clothes' },
          { icon: 'ticket', label: 'ticket', bin: 'other' },
          { icon: 'clock', label: '8:00', bin: 'other' }
        ]
      },

      speaking: {
        focus: 'Asking about what people are wearing',
        focusAr: 'السؤال عن ملابس الآخرين',
        tip: 'Ask, then answer with the same words: "Is she wearing…? No, she\u2019s not."'
      }
    }
  ],

  /* ============================================================
     READING PAGES
     ============================================================
     Six pages, not four. Unit 9's eight missions do not fall into four
     natural pairs: colour, the dress code and the shop each stand on
     their own, and forcing the shop in with the park would have given
     one of them a text about the other. Unit 8 was re-cut the same way
     and for the same reason.

     Every passage is FACTS about the topic, in the present simple, in
     sentences of eight words or fewer, and never a word of advice: a
     page about clothes describes what a tag, a season or a dress code
     does. The film replays the same text one sentence at a time, so a
     frame belongs to a sentence by POSITION - add a sentence and the
     frame after it must move too.
     ============================================================ */
  readings: [

    /* ========================= R1 ========================= */
    {
      id: 'r1-the-nine-colors',
      number: 'R1',
      title: 'The Nine Colors',
      titleAr: 'الألوان التسعة',
      tag: 'Light, dark and favorite',
      tagAr: 'فاتح وغامق ومفضّل',
      icon: 'palette',
      covers: ['01-shoe-rack'],
      primary: '01-shoe-rack',
      objective: 'the nine colors · What color is it?',
      objectiveAr: 'الألوان التسعة والسؤال عن اللون',
      bookRef: 'Goes with Lesson 1',
      intro: 'Nine colors, one shoe rack. Read the text, then go back to the rack and name them.',
      introAr: 'تسعة ألوان ورفّ أحذية واحد. اقرأ النص ثم عد إلى الرفّ وسمِّ الألوان.',

      passage: [
        { t: 'A store keeps shoes in nine colors. Every pair has a number. Black and brown shoes are in every store. White shoes are clean and light.',
          ar: 'يحفظ المتجر الأحذية بتسعة ألوان. لكل زوج رقم. والأحذية السوداء والبُنّية موجودة في كل متجر. والأحذية البيضاء نظيفة وخفيفة.' },
        { t: 'Black is the most common color for shoes. Red shoes are new in this store. A store puts a number on the shoes. The number and the color go together.',
          ar: 'الأسود أكثر الألوان شيوعًا للأحذية. والأحذية الحمراء جديدة في هذا المتجر. ويضع المتجر رقمًا على الأحذية. والرقم واللون يسيران معًا.' },
        { t: 'Some colors are light and some are dark. Black and brown are dark colors. White and yellow are light colors. A light color is easy to see.',
          ar: 'بعض الألوان فاتحة وبعضها غامق. الأسود والبُنّي لونان غامقان. والأبيض والأصفر لونان فاتحان. واللون الفاتح سهل الرؤية.' },
        { t: 'Every person has a favorite color. Some people like blue and some like green. Other people like purple or orange. A favorite color is different for every person.',
          ar: 'لكل شخص لون مفضّل. بعض الناس يحبّون الأزرق وبعضهم الأخضر. وآخرون يحبّون البنفسجي أو البرتقالي. واللون المفضّل يختلف من شخص لآخر.' }
      ],

      gloss: [
        { w: 'a pair', ar: 'زوج', icon: 'shoes' },
        /* No icon: "common" is how OFTEN a thing appears, not a thing,
           so the film plays the word itself at size. */
        { w: 'common', ar: 'شائع' },
        { w: 'dark', ar: 'غامق', icon: 'blackswatch' },
        { w: 'favorite', ar: 'مفضّل', icon: 'palette' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'يحفظ المتجر الأحذية بتسعة ألوان.', ico: ['store', 'shoes', 'palette'], move: 'pop' },
        { ar: 'لكل زوج رقم.', ico: ['shoes', 'shoes'], move: 'count' },
        { ar: 'الأحذية السوداء والبُنّية في كل متجر.', ico: ['black', 'brown', 'store'], move: 'count' },
        { ar: 'الأحذية البيضاء نظيفة وخفيفة.', ico: ['white'], move: 'glow' },
        /* paragraph 2 */
        { ar: 'الأسود أكثر الألوان شيوعًا للأحذية.', ico: ['black', 'palette', 'shoes'], move: 'pop' },
        { ar: 'الأحذية الحمراء جديدة في هذا المتجر.', ico: ['red', 'store'], move: 'rise' },
        { ar: 'يضع المتجر رقمًا على الأحذية.', ico: ['store', 'shoes'], move: 'count' },
        { ar: 'الرقم واللون يسيران معًا.', ico: ['shoes', 'palette'], move: 'glow' },
        /* paragraph 3 - the two families, side by side */
        { ar: 'بعض الألوان فاتحة وبعضها غامق.', ico: ['whiteswatch', 'blackswatch'], move: 'count' },
        { ar: 'الأسود والبُنّي لونان غامقان.', ico: ['blackswatch', 'brownswatch'], move: 'pop' },
        { ar: 'الأبيض والأصفر لونان فاتحان.', ico: ['whiteswatch', 'yellowswatch'], move: 'pop' },
        { ar: 'اللون الفاتح سهل الرؤية.', ico: ['whiteswatch'], move: 'glow' },
        /* paragraph 4 */
        { ar: 'لكل شخص لون مفضّل.', ico: ['person', 'palette'], move: 'pop' },
        { ar: 'بعض الناس يحبّون الأزرق وبعضهم الأخضر.', ico: ['blueswatch', 'greenswatch', 'person'], move: 'count' },
        { ar: 'وآخرون يحبّون البنفسجي أو البرتقالي.', ico: ['purpleswatch', 'orangeswatch'], move: 'count' },
        { ar: 'اللون المفضّل يختلف من شخص لآخر.', ico: ['palette', 'person'], move: 'glow' }
      ],

      preview: [
        { q: 'How many colors does the store keep?',
          qAr: 'كم لونًا يحفظه المتجر؟',
          opts: [{ t: 'One' }, { t: 'Nine' }, { t: 'Ten' }],
          correct: 1,
          fb: 'The text says: "A store keeps shoes in nine colors."',
          fbAr: 'يقول النص: يحفظ المتجر الأحذية بتسعة ألوان.' }
      ],
      followup: [
        { q: 'What color is most common for shoes?',
          qAr: 'ما أكثر الألوان شيوعًا للأحذية؟',
          opts: [{ t: 'Black', icon: 'black' }, { t: 'Red', icon: 'red' }, { t: 'White', icon: 'white' }],
          correct: 0,
          fb: 'The text says: "Black is the most common color for shoes."',
          fbAr: 'يقول النص: الأسود أكثر الألوان شيوعًا للأحذية.' },
        { q: 'Which two colors are dark?',
          qAr: 'أيّ لونين غامقان؟',
          opts: [{ t: 'White and yellow' }, { t: 'Black and brown' }, { t: 'Red and orange' }],
          correct: 1,
          fb: 'The text says: "Black and brown are dark colors."',
          fbAr: 'يقول النص: الأسود والبُنّي لونان غامقان.' },
        { q: 'What is different for every person?',
          qAr: 'ما الذي يختلف من شخص لآخر؟',
          opts: [{ t: 'A number' }, { t: 'A store', icon: 'store' }, { t: 'A favorite color', icon: 'palette' }],
          correct: 2,
          fb: 'The text says: "A favorite color is different for every person."',
          fbAr: 'يقول النص: اللون المفضّل يختلف من شخص لآخر.' }
      ],

      discuss: [
        { q: 'What is your favorite color?',
          qAr: 'اللون المفضّل',
          model: 'My favorite color is blue.',
          modelAr: 'لوني المفضّل هو الأزرق.' },
        { q: 'What color are your shoes today?',
          qAr: 'لون الحذاء اليوم',
          model: 'My shoes are black and brown.',
          modelAr: 'حذائي أسود وبُنّي.' },
        { q: 'Do people in your city wear dark colors or light colors?',
          qAr: 'الألوان الغامقة والفاتحة في المدينة',
          model: 'People here wear dark colors in winter.',
          modelAr: 'الناس هنا يرتدون ألوانًا غامقة في الشتاء.' }
      ]
    },

    /* ========================= R2 ========================= */
    {
      id: 'r2-clothes-and-the-seasons',
      number: 'R2',
      title: 'Clothes and the Seasons',
      titleAr: 'الملابس والفصول',
      tag: 'Hot months, cold months',
      tagAr: 'شهور حارّة وشهور باردة',
      icon: 'calendar',
      covers: ['02-three-months', '07-weather-this-week'],
      primary: '02-three-months',
      objective: 'hot, warm, cool, cold · clothes for the weather',
      objectiveAr: 'حارّ ودافئ وبارد: ملابس كل جوّ',
      bookRef: 'Goes with Lesson 2 and Lesson 5',
      intro: 'Four seasons, four sets of clothes. Read the text, then go back to Justine and the three months.',
      introAr: 'أربعة فصول وأربع مجموعات من الملابس. اقرأ النص ثم عد إلى جوستين والشهور الثلاثة.',

      passage: [
        { t: 'A year has four seasons. Summer is hot and dry. People wear thin clothes in summer. A thin shirt is good in hot weather.',
          ar: 'في السنة أربعة فصول. الصيف حارّ وجافّ. يرتدي الناس ملابس رقيقة في الصيف. والقميص الرقيق مناسب في الجوّ الحارّ.' },
        { t: 'Winter is cold in many places. People wear thick coats and boots. A sweater keeps a person warm. Two thin shirts are warm too.',
          ar: 'الشتاء بارد في أماكن كثيرة. يرتدي الناس معاطف سميكة وأحذية طويلة. والكنزة تُبقي الشخص دافئًا. وقميصان رقيقان يدفئان أيضًا.' },
        { t: 'The sky helps people every morning. A cloudy sky is cool and quiet. A sunny sky is hot and light. It is raining in some places today.',
          ar: 'السماء تساعد الناس كل صباح. السماء الغائمة باردة قليلًا وهادئة. والسماء المشمسة حارّة ومضيئة. وتمطر في بعض الأماكن اليوم.' },
        { t: 'Clothes keep a person dry and warm. A coat is good in cool weather. Boots are good when it is raining. A hat helps in hot weather too.',
          ar: 'الملابس تُبقي الشخص جافًّا ودافئًا. المعطف مناسب في الجوّ البارد قليلًا. والحذاء الطويل مناسب عندما تمطر. والقبّعة تساعد في الجوّ الحارّ أيضًا.' }
      ],

      gloss: [
        { w: 'thin', ar: 'رقيق', icon: 'tshirt' },
        { w: 'thick', ar: 'سميك', icon: 'coat' },
        { w: 'the sky', ar: 'السماء', icon: 'cloudy' },
        { w: 'dry', ar: 'جافّ', icon: 'sunny' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'في السنة أربعة فصول.', ico: ['calendar'], move: 'pop' },
        { ar: 'الصيف حارّ وجافّ.', ico: ['sunny', 'hot'], move: 'rise' },
        { ar: 'يرتدي الناس ملابس رقيقة في الصيف.', ico: ['tshirt', 'shorts'], move: 'count' },
        { ar: 'القميص الرقيق مناسب في الجوّ الحارّ.', ico: ['shirt', 'hot'], move: 'glow' },
        /* paragraph 2 */
        { ar: 'الشتاء بارد في أماكن كثيرة.', ico: ['snowing', 'cold'], move: 'drop' },
        { ar: 'يرتدي الناس معاطف سميكة وأحذية طويلة.', ico: ['coat', 'boots'], move: 'count' },
        { ar: 'الكنزة تُبقي الشخص دافئًا.', ico: ['sweater', 'warm'], move: 'glow' },
        { ar: 'قميصان رقيقان يدفئان أيضًا.', ico: ['shirt', 'shirt'], move: 'count' },
        /* paragraph 3 - the sky, one state at a time */
        { ar: 'السماء تساعد الناس كل صباح.', ico: ['cloudy', 'person'], move: 'pop' },
        { ar: 'السماء الغائمة باردة قليلًا وهادئة.', ico: ['cloudy', 'cool'], move: 'cross' },
        { ar: 'السماء المشمسة حارّة ومضيئة.', ico: ['sunny', 'hot'], move: 'glow' },
        { ar: 'تمطر في بعض الأماكن اليوم.', ico: ['raining', 'calendar'], move: 'drop' },
        /* paragraph 4 */
        { ar: 'الملابس تُبقي الشخص جافًّا ودافئًا.', ico: ['hanger', 'warm'], move: 'pop' },
        { ar: 'المعطف مناسب في الجوّ البارد قليلًا.', ico: ['coat', 'cool'], move: 'glow' },
        { ar: 'الحذاء الطويل مناسب عندما تمطر.', ico: ['boots', 'raining'], move: 'drop' },
        { ar: 'القبّعة تساعد في الجوّ الحارّ أيضًا.', ico: ['hat', 'sunny'], move: 'rise' }
      ],

      preview: [
        { q: 'Which season is hot?',
          qAr: 'أيّ فصل حارّ؟',
          opts: [{ t: 'Winter', icon: 'snowing' }, { t: 'Summer', icon: 'sunny' }, { t: 'Fall', icon: 'cloudy' }],
          correct: 1,
          fb: 'The text says: "Summer is hot and dry."',
          fbAr: 'يقول النص: الصيف حارّ وجافّ.' }
      ],
      followup: [
        { q: 'What do people wear in summer?',
          qAr: 'ماذا يرتدي الناس في الصيف؟',
          opts: [{ t: 'Thin clothes', icon: 'tshirt' }, { t: 'Thick coats', icon: 'coat' }, { t: 'Boots', icon: 'boots' }],
          correct: 0,
          fb: 'The text says: "People wear thin clothes in summer."',
          fbAr: 'يقول النص: يرتدي الناس ملابس رقيقة في الصيف.' },
        { q: 'What keeps a person warm?',
          qAr: 'ما الذي يُبقي الشخص دافئًا؟',
          opts: [{ t: 'A sweater', icon: 'sweater' }, { t: 'Shorts', icon: 'shorts' }, { t: 'A hat', icon: 'hat' }],
          correct: 0,
          fb: 'The text says: "A sweater keeps a person warm."',
          fbAr: 'يقول النص: الكنزة تُبقي الشخص دافئًا.' },
        { q: 'When are boots good?',
          qAr: 'متى يكون الحذاء الطويل مناسبًا؟',
          opts: [{ t: 'When it is hot', icon: 'hot' }, { t: 'When it is sunny', icon: 'sunny' },
                 { t: 'When it is raining', icon: 'raining' }],
          correct: 2,
          fb: 'The text says: "Boots are good when it is raining."',
          fbAr: 'يقول النص: الحذاء الطويل مناسب عندما تمطر.' }
      ],

      discuss: [
        { q: 'What is the weather today?',
          qAr: 'حال الطقس اليوم',
          model: 'It is sunny and warm today.',
          modelAr: 'الجوّ مشمس ودافئ اليوم.' },
        { q: 'What clothes do people wear in the cold season?',
          qAr: 'ملابس الفصل البارد',
          model: 'People wear a thick coat and boots.',
          modelAr: 'يرتدي الناس معطفًا سميكًا وحذاءً طويلًا.' },
        { q: 'Which season do you like?',
          qAr: 'الفصل المفضّل',
          model: 'I like the summer. It is hot.',
          modelAr: 'أحبّ الصيف لأن الجوّ حارّ.' }
      ]
    },

    /* ========================= R3 ========================= */
    {
      id: 'r3-clothes-for-work',
      number: 'R3',
      title: 'Clothes for Work',
      titleAr: 'ملابس العمل',
      tag: 'The rules on the wall',
      tagAr: 'القواعد على الحائط',
      icon: 'memo',
      covers: ['03-dress-code'],
      primary: '03-dress-code',
      objective: 'a dress code · what to wear at work',
      objectiveAr: 'قواعد اللباس وما يُلبس في العمل',
      bookRef: 'Goes with Lesson 2, At Work',
      intro: 'Many places of work say what to wear. Read the text, then go back to Nancy and the dress code.',
      introAr: 'كثير من أماكن العمل تحدّد الملابس. اقرأ النص ثم عد إلى نانسي وقواعد اللباس.',

      passage: [
        { t: 'Many places of work have a dress code. A dress code is a list of rules. Every rule is short and clear. The rules are the same for everybody.',
          ar: 'لأماكن عمل كثيرة قواعد لباس. وقواعد اللباس قائمة من القواعد. كل قاعدة قصيرة وواضحة. والقواعد نفسها للجميع.' },
        { t: 'Some places of work give a uniform. A uniform is the same for everybody. A store gives everybody the same shirt. The clothes say the name of the store.',
          ar: 'بعض أماكن العمل تعطي زيًّا موحّدًا. والزيّ الموحّد نفسه للجميع. يعطي المتجر الجميع القميص نفسه. والملابس تحمل اسم المتجر.' },
        { t: 'Some rules keep people safe. Boots are safe in a big store. A belt keeps the pants ready. Shorts are not good in cold places.',
          ar: 'بعض القواعد تحمي الناس. الحذاء الطويل آمن في المتجر الكبير. والحزام يُبقي البنطال مرتّبًا. والشورت غير مناسب في الأماكن الباردة.' },
        { t: 'A dress code helps the customer too. A customer knows the store from the clothes. Clean clothes are important at work. Every dress code asks for clean clothes.',
          ar: 'قواعد اللباس تساعد الزبون أيضًا. فالزبون يعرف المتجر من الملابس. والملابس النظيفة مهمّة في العمل. وكل قواعد لباس تطلب ملابس نظيفة.' }
      ],

      gloss: [
        { w: 'a rule', ar: 'قاعدة', icon: 'memo' },
        { w: 'a uniform', ar: 'زيّ موحّد', icon: 'shirt' },
        { w: 'safe', ar: 'آمن', icon: 'check' },
        { w: 'a customer', ar: 'زبون', icon: 'person' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'لأماكن عمل كثيرة قواعد لباس.', ico: ['store', 'memo'], move: 'pop' },
        { ar: 'قواعد اللباس قائمة من القواعد.', ico: ['memo'], move: 'rise' },
        { ar: 'كل قاعدة قصيرة وواضحة.', ico: ['memo', 'check'], move: 'pop' },
        { ar: 'القواعد نفسها للجميع.', ico: ['memo', 'person'], move: 'count' },
        /* paragraph 2 */
        { ar: 'بعض أماكن العمل تعطي زيًّا موحّدًا.', ico: ['store', 'shirt'], move: 'pop' },
        { ar: 'الزيّ الموحّد نفسه للجميع.', ico: ['shirt', 'shirt'], move: 'count' },
        { ar: 'يعطي المتجر الجميع القميص نفسه.', ico: ['store', 'shirt'], move: 'cross' },
        { ar: 'الملابس تحمل اسم المتجر.', ico: ['hanger', 'store'], move: 'glow' },
        /* paragraph 3 */
        { ar: 'بعض القواعد تحمي الناس.', ico: ['memo', 'check'], move: 'pop' },
        { ar: 'الحذاء الطويل آمن في المتجر الكبير.', ico: ['boots', 'store'], move: 'rise' },
        { ar: 'الحزام يُبقي البنطال مرتّبًا.', ico: ['belt', 'pants'], move: 'count' },
        { ar: 'الشورت غير مناسب في الأماكن الباردة.', ico: ['shorts', 'cold'], move: 'shake' },
        /* paragraph 4 */
        { ar: 'قواعد اللباس تساعد الزبون أيضًا.', ico: ['memo', 'person'], move: 'pop' },
        { ar: 'الزبون يعرف المتجر من الملابس.', ico: ['person', 'hanger', 'store'], move: 'cross' },
        { ar: 'الملابس النظيفة مهمّة في العمل.', ico: ['shirt', 'check'], move: 'glow' },
        { ar: 'كل قواعد لباس تطلب ملابس نظيفة.', ico: ['memo', 'hanger'], move: 'glow' }
      ],

      preview: [
        { q: 'What is a dress code?',
          qAr: 'ما قواعد اللباس؟',
          opts: [{ t: 'A store', icon: 'store' }, { t: 'A list of rules', icon: 'memo' },
                 { t: 'A color', icon: 'palette' }],
          correct: 1,
          fb: 'The text says: "A dress code is a list of rules."',
          fbAr: 'يقول النص: قواعد اللباس قائمة من القواعد.' }
      ],
      followup: [
        { q: 'What do some places of work give?',
          qAr: 'ماذا تعطي بعض أماكن العمل؟',
          opts: [{ t: 'A uniform', icon: 'shirt' }, { t: 'A ticket', icon: 'ticket' },
                 { t: 'A receipt', icon: 'receipt' }],
          correct: 0,
          fb: 'The text says: "Some places of work give a uniform."',
          fbAr: 'يقول النص: بعض أماكن العمل تعطي زيًّا موحّدًا.' },
        { q: 'What keeps the pants ready?',
          qAr: 'ما الذي يُبقي البنطال مرتّبًا؟',
          opts: [{ t: 'A hat', icon: 'hat' }, { t: 'A belt', icon: 'belt' }, { t: 'A coat', icon: 'coat' }],
          correct: 1,
          fb: 'The text says: "A belt keeps the pants ready."',
          fbAr: 'يقول النص: الحزام يُبقي البنطال مرتّبًا.' },
        { q: 'Who does a dress code help?',
          qAr: 'من تساعده قواعد اللباس؟',
          opts: [{ t: 'The customer', icon: 'person' }, { t: 'The weather', icon: 'cloudy' },
                 { t: 'The color', icon: 'palette' }],
          correct: 0,
          fb: 'The text says: "A dress code helps the customer too."',
          fbAr: 'يقول النص: قواعد اللباس تساعد الزبون أيضًا.' }
      ],

      discuss: [
        { q: 'Does your work have a dress code?',
          qAr: 'قواعد اللباس في العمل',
          model: 'Yes. We wear a white shirt at work.',
          modelAr: 'نعم، نرتدي قميصًا أبيض في العمل.' },
        { q: 'What clothes are safe at work?',
          qAr: 'الملابس الآمنة في العمل',
          model: 'Boots and long pants are safe at work.',
          modelAr: 'الحذاء الطويل والبنطال الطويل آمنان في العمل.' },
        { q: 'Is a uniform a good thing?',
          qAr: 'فائدة الزيّ الموحّد',
          model: 'Yes. A uniform is clean and easy.',
          modelAr: 'نعم، الزيّ الموحّد نظيف وسهل.' }
      ]
    },

    /* ========================= R4 ========================= */
    {
      id: 'r4-what-people-are-wearing',
      number: 'R4',
      title: 'What People Are Wearing',
      titleAr: 'ماذا يرتدي الناس',
      tag: 'Ask, point, answer',
      tagAr: 'اسأل وأشِر وأجِب',
      icon: 'hanger',
      covers: ['04-present-continuous', '05-in-the-park'],
      primary: '04-present-continuous',
      objective: 'is wearing / are wearing · Is he wearing …?',
      objectiveAr: 'المضارع المستمر مع الملابس',
      bookRef: 'Goes with Lesson 3',
      intro: 'One question, three answers: he, she and they. Read the text, then go back to the classroom.',
      introAr: 'سؤال واحد وثلاث إجابات: هو وهي وهم. اقرأ النص ثم عد إلى الصف.',

      passage: [
        { t: 'Many people walk in a park today. One person is wearing shorts and a T-shirt. Another person is wearing a dress. The clothes show the weather.',
          ar: 'كثير من الناس يمشون في الحديقة اليوم. شخص يرتدي شورتًا وقميصًا قصيرًا. وشخص آخر يرتدي فستانًا. والملابس تدلّ على حال الطقس.' },
        { t: 'A group is wearing the same shirt. The group is from one place of work. One person is wearing a red hat. The hat is easy to see.',
          ar: 'مجموعة ترتدي القميص نفسه. المجموعة من مكان عمل واحد. وأحد أفرادها يرتدي قبّعة حمراء. والقبّعة سهلة الرؤية.' },
        { t: 'A question about clothes is easy. People point and ask about a color. Is he wearing a green shirt? The answer is short and clear.',
          ar: 'السؤال عن الملابس سهل. يشير الناس ويسألون عن اللون. هل يرتدي قميصًا أخضر؟ والجواب قصير وواضح.' },
        { t: 'A picture helps people with the words. Every picture shows one person and one color. People look and say the words together. A picture is better than a list.',
          ar: 'الصورة تساعد الناس على الكلمات. كل صورة تُظهر شخصًا واحدًا ولونًا واحدًا. ينظر الناس ويقولون الكلمات معًا. والصورة أفضل من القائمة.' }
      ],

      gloss: [
        { w: 'a park', ar: 'حديقة' },
        { w: 'a group', ar: 'مجموعة', icon: 'person' },
        { w: 'to point', ar: 'يُشير' },
        { w: 'a picture', ar: 'صورة', icon: 'mirror' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'كثير من الناس يمشون في الحديقة اليوم.', ico: ['person', 'sunny'], move: 'cross' },
        { ar: 'شخص يرتدي شورتًا وقميصًا قصيرًا.', ico: ['shorts', 'tshirt'], move: 'pop' },
        { ar: 'وشخص آخر يرتدي فستانًا.', ico: ['dress'], move: 'pop' },
        { ar: 'الملابس تدلّ على حال الطقس.', ico: ['hanger', 'sunny'], move: 'glow' },
        /* paragraph 2 */
        { ar: 'مجموعة ترتدي القميص نفسه.', ico: ['person', 'shirt'], move: 'count' },
        { ar: 'المجموعة من مكان عمل واحد.', ico: ['person', 'store'], move: 'cross' },
        { ar: 'أحد أفرادها يرتدي قبّعة حمراء.', ico: ['hat', 'redswatch'], move: 'pop' },
        { ar: 'القبّعة سهلة الرؤية.', ico: ['hat'], move: 'glow' },
        /* paragraph 3 - the question, then the answer */
        { ar: 'السؤال عن الملابس سهل.', ico: ['question', 'hanger'], move: 'pop' },
        { ar: 'يشير الناس ويسألون عن اللون.', ico: ['person', 'palette'], move: 'count' },
        { ar: 'هل يرتدي قميصًا أخضر؟', ico: ['shirt', 'greenswatch', 'question'], move: 'shake' },
        { ar: 'الجواب قصير وواضح.', ico: ['check'], move: 'glow' },
        /* paragraph 4 */
        { ar: 'الصورة تساعد الناس على الكلمات.', ico: ['mirror', 'person'], move: 'pop' },
        { ar: 'كل صورة تُظهر شخصًا ولونًا.', ico: ['person', 'palette'], move: 'count' },
        { ar: 'ينظر الناس ويقولون الكلمات معًا.', ico: ['person', 'person'], move: 'cross' },
        { ar: 'الصورة أفضل من القائمة.', ico: ['mirror', 'memo'], move: 'glow' }
      ],

      preview: [
        { q: 'Where are the people?',
          qAr: 'أين الناس؟',
          opts: [{ t: 'In a store', icon: 'store' }, { t: 'In a park', icon: 'sunny' },
                 { t: 'At the theater', icon: 'ticket' }],
          correct: 1,
          fb: 'The text says: "Many people walk in a park today."',
          fbAr: 'يقول النص: كثير من الناس يمشون في الحديقة اليوم.' }
      ],
      followup: [
        { q: 'What is the group wearing?',
          qAr: 'ماذا ترتدي المجموعة؟',
          opts: [{ t: 'The same shirt', icon: 'shirt' }, { t: 'A dress', icon: 'dress' },
                 { t: 'Boots', icon: 'boots' }],
          correct: 0,
          fb: 'The text says: "A group is wearing the same shirt."',
          fbAr: 'يقول النص: مجموعة ترتدي القميص نفسه.' },
        { q: 'What do the clothes show?',
          qAr: 'على ماذا تدلّ الملابس؟',
          opts: [{ t: 'The weather', icon: 'cloudy' }, { t: 'The price', icon: 'price' },
                 { t: 'The size', icon: 'sizetag' }],
          correct: 0,
          fb: 'The text says: "The clothes show the weather."',
          fbAr: 'يقول النص: الملابس تدلّ على حال الطقس.' },
        { q: 'What is better than a list?',
          qAr: 'ما الأفضل من القائمة؟',
          opts: [{ t: 'A question', icon: 'question' }, { t: 'A color', icon: 'palette' },
                 { t: 'A picture', icon: 'mirror' }],
          correct: 2,
          fb: 'The text says: "A picture is better than a list."',
          fbAr: 'يقول النص: الصورة أفضل من القائمة.' }
      ],

      discuss: [
        { q: 'What are you wearing today?',
          qAr: 'ملابس اليوم',
          model: 'I am wearing a blue shirt and black pants.',
          modelAr: 'أرتدي قميصًا أزرق وبنطالًا أسود.' },
        { q: 'What is the person beside you wearing?',
          qAr: 'ملابس الشخص المجاور',
          model: 'He is wearing a green sweater.',
          modelAr: 'يرتدي كنزة خضراء.' },
        { q: 'Do people in a park wear the same clothes?',
          qAr: 'تشابه الملابس في الحديقة',
          model: 'No. Every person wears different clothes.',
          modelAr: 'لا، كل شخص يرتدي ملابس مختلفة.' }
      ]
    },

    /* ========================= R5 ========================= */
    {
      id: 'r5-sizes-and-prices',
      number: 'R5',
      title: 'Sizes and Prices',
      titleAr: 'المقاسات والأسعار',
      tag: 'Letters, numbers and tags',
      tagAr: 'حروف وأرقام وبطاقات',
      icon: 'sizetag',
      covers: ['06-clothes-spot'],
      primary: '06-clothes-spot',
      objective: 'What size? · the price on the tag',
      objectiveAr: 'المقاس والسعر على البطاقة',
      bookRef: 'Goes with Lesson 4',
      intro: 'Every tag carries two numbers: a size and a price. Read the text, then go back to the Clothes Spot.',
      introAr: 'كل بطاقة تحمل رقمين: المقاس والسعر. اقرأ النص ثم عد إلى متجر الملابس.',

      passage: [
        { t: 'Every shirt has a tag. The tag says the size and the price. A small tag is easy to read. The tag stays on the shirt.',
          ar: 'لكل قميص بطاقة. البطاقة تذكر المقاس والسعر. والبطاقة الصغيرة سهلة القراءة. وتبقى البطاقة على القميص.' },
        { t: 'Shirts use letters for the size. Small, medium and large are three sizes. Extra large is bigger than large. A letter on a tag is clear.',
          ar: 'تستعمل القمصان الحروف للمقاس. صغير ومتوسط وكبير: ثلاثة مقاسات. وكبير جدًا أكبر من كبير. والحرف على البطاقة واضح.' },
        { t: 'Shoes use numbers for the size. A number fits one person and not another. A shirt fits many people. People try the clothes in the store.',
          ar: 'تستعمل الأحذية الأرقام للمقاس. الرقم يناسب شخصًا ولا يناسب آخر. والقميص يناسب أشخاصًا كثيرين. ويجرّب الناس الملابس في المتجر.' },
        { t: 'A price is on every tag. A sale makes the price small. People save money in a sale. The total is on the receipt.',
          ar: 'السعر على كل بطاقة. والتخفيض يجعل السعر صغيرًا. ويوفّر الناس المال في التخفيضات. والمجموع مكتوب على الفاتورة.' }
      ],

      gloss: [
        { w: 'a tag', ar: 'بطاقة', icon: 'sizetag' },
        { w: 'a letter', ar: 'حرف', icon: 'memo' },
        { w: 'to fit', ar: 'يناسب' },
        { w: 'a sale', ar: 'تخفيضات', icon: 'price' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'لكل قميص بطاقة.', ico: ['shirt', 'sizetag'], move: 'pop' },
        { ar: 'البطاقة تذكر المقاس والسعر.', ico: ['sizetag', 'price'], move: 'count' },
        { ar: 'البطاقة الصغيرة سهلة القراءة.', ico: ['sizetag', 'small'], move: 'glow' },
        { ar: 'تبقى البطاقة على القميص.', ico: ['sizetag', 'shirt'], move: 'rise' },
        /* paragraph 2 - the four sizes, in order */
        { ar: 'تستعمل القمصان الحروف للمقاس.', ico: ['shirt', 'sizetag'], move: 'pop' },
        { ar: 'صغير ومتوسط وكبير: ثلاثة مقاسات.', ico: ['small', 'medium', 'large'], move: 'count' },
        { ar: 'كبير جدًا أكبر من كبير.', ico: ['xlarge', 'large'], move: 'grow' },
        { ar: 'الحرف على البطاقة واضح.', ico: ['sizetag', 'memo'], move: 'glow' },
        /* paragraph 3 */
        { ar: 'تستعمل الأحذية الأرقام للمقاس.', ico: ['shoes', 'sizetag'], move: 'pop' },
        { ar: 'الرقم يناسب شخصًا ولا يناسب آخر.', ico: ['sizetag', 'person'], move: 'count' },
        { ar: 'القميص يناسب أشخاصًا كثيرين.', ico: ['shirt', 'person'], move: 'grow' },
        { ar: 'يجرّب الناس الملابس في المتجر.', ico: ['person', 'hanger', 'store'], move: 'cross' },
        /* paragraph 4 */
        { ar: 'السعر على كل بطاقة.', ico: ['price', 'sizetag'], move: 'pop' },
        { ar: 'التخفيض يجعل السعر صغيرًا.', ico: ['price', 'small'], move: 'shake' },
        { ar: 'يوفّر الناس المال في التخفيضات.', ico: ['person', 'price'], move: 'glow' },
        { ar: 'المجموع مكتوب على الفاتورة.', ico: ['receipt'], move: 'rise' }
      ],

      preview: [
        { q: 'What is on a tag?',
          qAr: 'ماذا على البطاقة؟',
          opts: [{ t: 'The size and the price', icon: 'sizetag' }, { t: 'A color', icon: 'palette' },
                 { t: 'The weather', icon: 'cloudy' }],
          correct: 0,
          fb: 'The text says: "The tag says the size and the price."',
          fbAr: 'يقول النص: البطاقة تذكر المقاس والسعر.' }
      ],
      followup: [
        { q: 'What do shirts use for the size?',
          qAr: 'ماذا تستعمل القمصان للمقاس؟',
          opts: [{ t: 'Numbers' }, { t: 'Letters', icon: 'memo' }, { t: 'Colors', icon: 'palette' }],
          correct: 1,
          fb: 'The text says: "Shirts use letters for the size."',
          fbAr: 'يقول النص: تستعمل القمصان الحروف للمقاس.' },
        { q: 'What do shoes use for the size?',
          qAr: 'ماذا تستعمل الأحذية للمقاس؟',
          opts: [{ t: 'Numbers' }, { t: 'Letters', icon: 'memo' }, { t: 'Words' }],
          correct: 0,
          fb: 'The text says: "Shoes use numbers for the size."',
          fbAr: 'يقول النص: تستعمل الأحذية الأرقام للمقاس.' },
        { q: 'What makes the price small?',
          qAr: 'ما الذي يجعل السعر صغيرًا؟',
          opts: [{ t: 'A tag', icon: 'sizetag' }, { t: 'A store', icon: 'store' },
                 { t: 'A sale', icon: 'price' }],
          correct: 2,
          fb: 'The text says: "A sale makes the price small."',
          fbAr: 'يقول النص: التخفيض يجعل السعر صغيرًا.' }
      ],

      discuss: [
        { q: 'What size shirt do you wear?',
          qAr: 'مقاس القميص',
          model: 'I wear a medium shirt.',
          modelAr: 'أرتدي قميصًا مقاس متوسط.' },
        { q: 'How much is a new shirt in your city?',
          qAr: 'سعر القميص الجديد في المدينة',
          model: 'A new shirt is about ten dollars.',
          modelAr: 'القميص الجديد بنحو عشرة دولارات.' },
        { q: 'Do people wait for a sale?',
          qAr: 'انتظار التخفيضات',
          model: 'Yes. People wait for a sale every year.',
          modelAr: 'نعم، ينتظر الناس التخفيضات كل سنة.' }
      ]
    },

    /* ========================= R6 ========================= */
    {
      id: 'r6-a-night-at-the-theater',
      number: 'R6',
      title: 'A Night at the Theater',
      titleAr: 'ليلة في المسرح',
      tag: 'Tickets, seats and coats',
      tagAr: 'تذاكر ومقاعد ومعاطف',
      icon: 'ticket',
      covers: ['08-theatre-night'],
      primary: '08-theatre-night',
      objective: 'review: colors, clothes and is wearing',
      objectiveAr: 'مراجعة: الألوان والملابس والمضارع المستمر',
      bookRef: 'Goes with Teamwork & Language Review',
      intro: 'A line outside, a seat inside, and everybody in good clothes. Read the text, then go back to theater night.',
      introAr: 'طابور في الخارج ومقعد في الداخل والجميع بملابس أنيقة. اقرأ النص ثم عد إلى ليلة المسرح.',

      passage: [
        { t: 'A theater is a room with many seats. People go to a theater in the evening. The theater opens before the show. Every person has a ticket.',
          ar: 'المسرح قاعة فيها مقاعد كثيرة. يذهب الناس إلى المسرح مساءً. ويفتح المسرح قبل العرض. ولكل شخص تذكرة.' },
        { t: 'People wait in a line outside. The line is quiet on a cold night. People in the line are wearing coats. A warm coat is important at night.',
          ar: 'ينتظر الناس في طابور بالخارج. والطابور هادئ في ليلة باردة. والناس في الطابور يرتدون معاطف. والمعطف الدافئ مهمّ في الليل.' },
        { t: 'Every ticket has a number for a seat. The number shows the right seat. People look for the seat together. The show begins at eight.',
          ar: 'لكل تذكرة رقم مقعد. والرقم يدلّ على المقعد الصحيح. ويبحث الناس عن المقعد معًا. ويبدأ العرض في الثامنة.' },
        { t: 'People wear good clothes for a show. Some people are wearing a dress. Other people are wearing a shirt and pants. A show is a good night for everybody.',
          ar: 'يرتدي الناس ملابس أنيقة للعرض. بعض الناس يرتدون فساتين. وآخرون يرتدون قميصًا وبنطالًا. والعرض ليلة جميلة للجميع.' }
      ],

      gloss: [
        { w: 'a theater', ar: 'مسرح', icon: 'ticket' },
        { w: 'a line', ar: 'طابور' },
        { w: 'a seat', ar: 'مقعد' },
        { w: 'a show', ar: 'عرض' }
      ],

      film: [
        /* paragraph 1 */
        { ar: 'المسرح قاعة فيها مقاعد كثيرة.', ico: ['ticket', 'person'], move: 'pop' },
        { ar: 'يذهب الناس إلى المسرح مساءً.', ico: ['person', 'ticket'], move: 'cross' },
        { ar: 'يفتح المسرح قبل العرض.', ico: ['ticket', 'clock'], move: 'rise' },
        { ar: 'لكل شخص تذكرة.', ico: ['person', 'ticket'], move: 'count' },
        /* paragraph 2 */
        { ar: 'ينتظر الناس في طابور بالخارج.', ico: ['person', 'person'], move: 'count' },
        { ar: 'الطابور هادئ في ليلة باردة.', ico: ['person', 'cold'], move: 'drop' },
        { ar: 'الناس في الطابور يرتدون معاطف.', ico: ['coat', 'person'], move: 'pop' },
        { ar: 'المعطف الدافئ مهمّ في الليل.', ico: ['coat', 'warm'], move: 'glow' },
        /* paragraph 3 */
        { ar: 'لكل تذكرة رقم مقعد.', ico: ['ticket'], move: 'pop' },
        { ar: 'الرقم يدلّ على المقعد الصحيح.', ico: ['ticket', 'check'], move: 'glow' },
        { ar: 'يبحث الناس عن المقعد معًا.', ico: ['person', 'person'], move: 'cross' },
        { ar: 'يبدأ العرض في الثامنة.', ico: ['clock'], move: 'shake' },
        /* paragraph 4 */
        { ar: 'يرتدي الناس ملابس أنيقة للعرض.', ico: ['hanger', 'ticket'], move: 'pop' },
        { ar: 'بعض الناس يرتدون فساتين.', ico: ['dress'], move: 'pop' },
        { ar: 'وآخرون يرتدون قميصًا وبنطالًا.', ico: ['shirt', 'pants'], move: 'count' },
        { ar: 'العرض ليلة جميلة للجميع.', ico: ['ticket', 'person'], move: 'glow' }
      ],

      preview: [
        { q: 'When do people go to the theater?',
          qAr: 'متى يذهب الناس إلى المسرح؟',
          opts: [{ t: 'In the morning' }, { t: 'In the evening', icon: 'clock' }, { t: 'At noon' }],
          correct: 1,
          fb: 'The text says: "People go to a theater in the evening."',
          fbAr: 'يقول النص: يذهب الناس إلى المسرح مساءً.' }
      ],
      followup: [
        { q: 'What are the people in the line wearing?',
          qAr: 'ماذا يرتدي الناس في الطابور؟',
          opts: [{ t: 'Coats', icon: 'coat' }, { t: 'Shorts', icon: 'shorts' }, { t: 'Hats', icon: 'hat' }],
          correct: 0,
          fb: 'The text says: "People in the line are wearing coats."',
          fbAr: 'يقول النص: الناس في الطابور يرتدون معاطف.' },
        { q: 'What does the ticket number show?',
          qAr: 'على ماذا يدلّ رقم التذكرة؟',
          opts: [{ t: 'The price', icon: 'price' }, { t: 'The right seat' },
                 { t: 'The color', icon: 'palette' }],
          correct: 1,
          fb: 'The text says: "The number shows the right seat."',
          fbAr: 'يقول النص: الرقم يدلّ على المقعد الصحيح.' },
        { q: 'When does the show begin?',
          qAr: 'متى يبدأ العرض؟',
          opts: [{ t: 'At six' }, { t: 'At seven' }, { t: 'At eight', icon: 'clock' }],
          correct: 2,
          fb: 'The text says: "The show begins at eight."',
          fbAr: 'يقول النص: يبدأ العرض في الثامنة.' }
      ],

      discuss: [
        { q: 'What clothes do people wear for a show in your city?',
          qAr: 'ملابس العرض في المدينة',
          model: 'People wear a clean shirt and good shoes.',
          modelAr: 'يرتدي الناس قميصًا نظيفًا وحذاءً أنيقًا.' },
        { q: 'Do you like a show in the evening?',
          qAr: 'العروض المسائية',
          model: 'Yes. I like a show at eight.',
          modelAr: 'نعم، أحبّ عرضًا في الثامنة.' },
        { q: 'What color clothes do people wear at night?',
          qAr: 'ألوان الملابس في الليل',
          model: 'People wear dark colors at night.',
          modelAr: 'يرتدي الناس ألوانًا غامقة في الليل.' }
      ]
    }
  ]
};
