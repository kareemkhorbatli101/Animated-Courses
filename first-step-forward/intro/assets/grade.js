/* ============================================================
   The grader. SHARED BY THE ENGINE AND THE BUILD GATE.

   This file exists because the two used to hold separate copies
   of normalize(). The gate checked that a line was gradable using
   its copy, the page graded the learner with the other one, and
   nothing could tell you they had drifted apart - a line could
   pass the gate and still be impossible to say correctly.

   One normaliser, loaded by both. If you change a rule here, the
   gate's probe cases in verify.js fail until you have thought
   about what the change does to a learner mid-sentence.
   ============================================================ */
window.GRADE = (function () {

  /* Contractions are expanded on BOTH sides, so a learner who says
     "do not" when the line reads "don't" is not marked down for it,
     and neither is a recogniser that writes it out. */
  var EXPAND = [
    [/\bdon't\b/g, 'do not'], [/\bdoesn't\b/g, 'does not'], [/\bdidn't\b/g, 'did not'],
    [/\bisn't\b/g, 'is not'], [/\baren't\b/g, 'are not'], [/\bcan't\b/g, 'can not'],
    [/\bi'm\b/g, 'i am'], [/\bi'll\b/g, 'i will'], [/\bi've\b/g, 'i have'], [/\bi'd\b/g, 'i would'],
    [/\bit's\b/g, 'it is'], [/\bthat's\b/g, 'that is'], [/\bhere's\b/g, 'here is'],
    [/\bwhere's\b/g, 'where is'], [/\bwhat's\b/g, 'what is'], [/\bwho's\b/g, 'who is'],
    [/\bthere's\b/g, 'there is'], [/\bthey're\b/g, 'they are'], [/\bwe're\b/g, 'we are'],
    [/\byou're\b/g, 'you are'], [/\blet's\b/g, 'let us'], [/\bwe'll\b/g, 'we will'],
    [/\bwon't\b/g, 'will not'], [/\bok\b/g, 'okay']
  ];

  /* Dotted abbreviations are collapsed BEFORE punctuation is stripped.
     Unit 8 says "The doctor is at 10 a.m." Strip the dots first and
     that becomes the three words "10", "a", "m" - and no recogniser
     on earth returns a bare "a" followed by a bare "m", so the line
     could never be scored full marks however clearly it was spoken.
     Measured: the learner lost 25% of a line for saying it correctly. */
  var ABBREV = [
    [/\ba\.\s?m\.?(?=\s|$)/g, ' am '],
    [/\bp\.\s?m\.?(?=\s|$)/g, ' pm '],
    [/\bmrs\./g, ' mrs '], [/\bmr\./g, ' mr '], [/\bdr\./g, ' dr '],
    [/\btsp\.?(?=\s|$)/g, ' teaspoon '],
    [/\btbs\.?(?=\s|$)/g, ' tablespoon '],
    /* "2 tbs." is read aloud as "two tablespoonS": the abbreviation
       carries no number, so number cannot be graded on these two words
       either way. Collapsing the plural is scoped to exactly them, so
       the unit's real plurals (eyes, feet, tablets) are still graded. */
    [/\bteaspoons\b/g, 'teaspoon'], [/\btablespoons\b/g, 'tablespoon']
  ];

  function normalize(s) {
    var t = String(s || '').toLowerCase()
      /* every apostrophe shape collapses to one before anything else is stripped */
      .replace(/[‘’ʼ´`]/g, "'");
    for (var k = 0; k < ABBREV.length; k++) t = t.replace(ABBREV[k][0], ABBREV[k][1]);
    t = t.replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim();
    for (var i = 0; i < EXPAND.length; i++) t = t.replace(EXPAND[i][0], EXPAND[i][1]);
    return t.replace(/\s+/g, ' ').trim();
  }

  function words(s) { var t = normalize(s); return t ? t.split(' ') : []; }

  /* Longest common subsequence, so a learner who gets the words right
     but adds or drops one is lined up against the reference rather
     than knocked out of step for the rest of the sentence. */
  function align(ref, hyp) {
    var n = ref.length, m = hyp.length, i, j, d = [];
    for (i = 0; i <= n; i++) { d.push([]); for (j = 0; j <= m; j++) d[i].push(0); }
    for (i = 1; i <= n; i++) for (j = 1; j <= m; j++) {
      d[i][j] = ref[i - 1] === hyp[j - 1] ? d[i - 1][j - 1] + 1 : Math.max(d[i - 1][j], d[i][j - 1]);
    }
    var out = [], extras = []; i = n; j = m;
    while (i > 0 && j > 0) {
      if (ref[i - 1] === hyp[j - 1]) { out.unshift({ w: ref[i - 1], s: 'hit' }); i--; j--; }
      else if (d[i - 1][j] >= d[i][j - 1]) { out.unshift({ w: ref[i - 1], s: 'miss' }); i--; }
      else { extras.unshift(hyp[j - 1]); j--; }
    }
    while (i > 0) { out.unshift({ w: ref[i - 1], s: 'miss' }); i--; }
    while (j > 0) { extras.unshift(hyp[j - 1]); j--; }
    return { ref: out, extras: extras, hits: d[n][m], score: n ? d[n][m] / n : 0 };
  }

  /* ONE sentence splitter for the whole project.

     The reading film shows one sentence at a time and authors one frame
     for each, and the gate counts the sentences to prove every one of
     them HAS a frame. Two copies of this regex is how the gate comes to
     count seventeen where the page plays eighteen - it would then wave
     through a passage whose last sentence animates nothing. Arabic
     terminators are included because the subtitle half is split with
     the same function. */
  function sentences(t) {
    return (String(t == null ? '' : t).match(/[^.?!؟]+[.?!؟]+/g) || [])
      .map(function (s) { return s.trim(); })
      .filter(function (s) { return s.length; });
  }

  return { normalize: normalize, words: words, align: align, sentences: sentences };
})();
