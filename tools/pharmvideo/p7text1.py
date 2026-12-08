# -*- coding: utf-8 -*-
"""Unit 7 · Text 1 — Which kind of nothing."""
import pcommon as P

PAR = [
 P.para("counter", "Two sentences that sound the same", "جملتان تبدوان متشابهتين", [
  ("There are two sentences that sound the same at a counter and are not the same at all.",
   "هناك جملتان تبدوان متشابهتين على الكاونتر وهما ليستا كذلك إطلاقاً.",
   [{"at": "two", "prop": "which_nothing", "label": "two kinds of nothing", "tone": "key", "big": True, "term": True}]),
  ("“We have none.” And: “There is none.”",
   "«ليس لدينا منها». و«لا توجد منها».",
   [{"at": "none", "prop": "which_nothing", "label": "we have none · there is none", "tone": "key", "big": True}]),
  ("The first is about this pharmacy, this drawer, this afternoon.",
   "الأولى عن هذه الصيدلية، وهذا الدرج، وهذا المساء.",
   [{"at": "drawer", "prop": "bag_shelf", "label": "this drawer, this afternoon", "tone": "neutral"}]),
  ("The second is about the whole country, and it is a much bigger claim.",
   "والثانية عن البلد كله، وهي ادّعاء أكبر بكثير.",
   [{"at": "country", "icon": "globe_scan", "label": "a much bigger claim", "tone": "warn", "big": True}])]),

 P.para("counter", "Four pharmacies in an afternoon", "أربع صيدليات في مساء واحد", [
  ("An out-of-stock is a medicine the pharmacy has run out of and can order.",
   "النفاد هو دواء نفد من الصيدلية ويمكن طلبه.",
   [{"at": "order", "prop": "van", "label": "an out-of-stock can be ordered", "tone": "good", "term": True}]),
  ("A shortage is a medicine the manufacturer is not supplying, so nobody can order it.",
   "والنقص هو دواء لا تورّده الشركة المصنّعة، فلا يستطيع أحد طلبه.",
   [{"at": "shortage", "prop": "which_nothing", "label": "a shortage: nobody can order it", "tone": "bad", "term": True}]),
  ("Mrs Sowande was told “we cannot get it”. She heard the second sentence.",
   "قيل للسيدة سواندي «لا نستطيع الحصول عليها». فسمعت الجملة الثانية.",
   [{"at": "heard", "prop": "two_readings", "label": "she heard the bigger claim", "tone": "bad", "big": True}]),
  ("Four pharmacies in an afternoon, with a bad hip, for something Millbrook could have ordered by Thursday.",
   "أربع صيدليات في مساء واحد، وبورك متعب، من أجل شيء كان بوسع ميلبروك طلبه بحلول الخميس.",
   [{"at": "Four", "icon": "shop", "label": "four pharmacies, one afternoon", "tone": "bad", "big": True}])]),

 P.para("dispensary", "Look, do not feel", "انظر ولا تخمّن", [
  ("The fix is one question asked before the sentence is said: which kind of nothing is this?",
   "والعلاج سؤال واحد يُطرح قبل أن تُقال الجملة: أيّ نوع من العدم هذا؟",
   [{"at": "which", "prop": "which_nothing", "label": "which kind of nothing?", "tone": "key", "big": True}]),
  ("You find out by looking, not by feeling. The wholesaler screen says whether it can be ordered.",
   "تعرف ذلك بالنظر لا بالإحساس. فشاشة المورّد تقول هل يمكن طلبه.",
   [{"at": "screen", "prop": "screen", "label": "the wholesaler screen", "tone": "good"}]),
  ("The shortage list says whether anybody has it. Thirty seconds, before a word is said.",
   "وقائمة النواقص تقول هل لدى أحد منه. ثلاثون ثانية، قبل أن تُقال كلمة.",
   [{"at": "Thirty", "prop": "eight_seconds", "label": "thirty seconds at a screen", "tone": "good", "big": True}]),
  ("Then the sentence is easy, because it is true.",
   "عندها تصبح الجملة سهلة، لأنها صحيحة.",
   [{"at": "true", "icon": "approve", "label": "easy, because it is true", "tone": "good"}])]),

 P.para("counter", "Give them something to do", "أعطهم ما يفعلونه", [
  ("“We have none today, and I can have it here Thursday morning.”",
   "«ليس لدينا منها اليوم، ويمكنني إحضارها صباح الخميس».",
   [{"at": "Thursday", "prop": "honest_time", "label": "none today, here Thursday", "tone": "good", "big": True}]),
  ("Or: “Nobody can get this one at the moment. That is not Millbrook, that is everywhere.”",
   "أو: «لا أحد يستطيع الحصول عليها الآن. وهذا ليس ميلبروك، بل في كل مكان».",
   [{"at": "everywhere", "prop": "which_nothing", "label": "that is everywhere, not us", "tone": "key", "big": True}]),
  ("Then the half that matters: so walking to the next pharmacy will not help you, and here is what will.",
   "ثم الشطر المهم: فالمشي إلى الصيدلية التالية لن يفيدك، وإليك ما سيفيد.",
   [{"at": "walking", "prop": "what_i_can_do", "label": "and here is what will help", "tone": "good", "big": True}]),
  ("A person who is given nothing to do walks. Mrs Sowande said the walking was the worst part of the week.",
   "ومن لا يُعطى ما يفعله يمشي. قالت السيدة سواندي إن المشي كان أسوأ ما في الأسبوع.",
   [{"at": "worst", "icon": "clock_late", "label": "the not knowing where to stop", "tone": "bad", "big": True}])]),
]

P.write(P.reading(
 id="p7text1", unit=P.UNIT7, number="Text 1",
 title="Which kind of nothing", titleAr="أيّ نوع من العدم",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient is told the medicine is unavailable.", "ar": "يُقال لمريضة إن الدواء غير متوفر.", "icon": "empty_account"},
   {"en": "She goes to four pharmacies in one afternoon.", "ar": "فتذهب إلى أربع صيدليات في مساء واحد.", "icon": "shop"},
   {"en": "Only one word was wrong.", "ar": "وكلمة واحدة فقط كانت خاطئة.", "icon": "question"}],
  "teaser": {"en": "There is plenty. There is none in this drawer, which is a different thing.",
             "ar": "يوجد الكثير منها. ولا يوجد منها في هذا الدرج، وهذا أمر مختلف."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an out-of-stock", "ipa": "", "def": "a medicine the pharmacy has run out of and can order",
    "ar": "نفاد مخزون", "arDef": "دواء نفد من الصيدلية ويمكن طلبه", "icon": "crate"},
   {"term": "a shortage", "ipa": "/ˈʃɔː.tɪdʒ/", "def": "a medicine nobody can order because it is not supplied",
    "ar": "نقص", "arDef": "دواء لا يستطيع أحد طلبه لأنه غير مورَّد", "icon": "empty_account"},
   {"term": "the wholesaler", "ipa": "/ˈhəʊlˌseɪ.lər/", "def": "the company the pharmacy buys its stock from",
    "ar": "المورّد", "arDef": "الشركة التي تشتري منها الصيدلية مخزونها", "icon": "lorry"},
   {"term": "a claim", "ipa": "/kleɪm/", "def": "something you say is true",
    "ar": "ادّعاء", "arDef": "ما تقول إنه صحيح", "icon": "handwritten"},
   {"term": "We have none today.", "ipa": "", "def": "about this pharmacy, not the country",
    "ar": "ليس لدينا منها اليوم.", "arDef": "عن هذه الصيدلية لا عن البلد", "icon": "shop"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Find out which kind of nothing you have before you speak — thirty seconds at a screen. Then say whether it is this drawer or the whole country, and always give the person something to do.",
  "ar": "اعرف أيّ نوع من العدم لديك قبل أن تتكلم — ثلاثون ثانية أمام الشاشة. ثم قل هل هو هذا الدرج أم البلد كله، وأعطِ الشخص دائماً ما يفعله.",
  "icon": "role_card"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "Write the two sentences and say what each is about.", "ar": "اكتب الجملتين وقل عمّ تتحدث كلٌّ منهما."},
   {"en": "What is the difference between an out-of-stock and a shortage?", "ar": "ما الفرق بين نفاد المخزون والنقص؟"},
   {"en": "What did Mrs Sowande hear, and what did she do?", "ar": "ماذا سمعت السيدة سواندي، وماذا فعلت؟"},
   {"en": "How do you find out which kind it is?", "ar": "كيف تعرف أيّ نوع هو؟"},
   {"en": "Why is “nobody can get it” not enough on its own?", "ar": "لماذا لا تكفي «لا أحد يستطيع الحصول عليها» وحدها؟"},
   {"en": "What did she say was the worst part of the week?", "ar": "ما الذي قالت إنه أسوأ ما في الأسبوع؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write the two sentences your pharmacy would use for the two kinds of nothing, and decide who is allowed to say the second one.",
  "ar": "اكتب الجملتين اللتين ستستعملهما صيدليتك لنوعَي العدم، وقرّر مَن يُسمح له بقول الثانية."},
), "p7text1")
