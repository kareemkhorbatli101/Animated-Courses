# -*- coding: utf-8 -*-
"""Unit 4 · Text 1 — Ten years."""
import pcommon as P

PAR = [
 P.para("counter", "I have been coming here ten years", "أتردّد على هنا عشر سنوات", [
  ("Mr Oyelaran has collected his tablets at Millbrook for ten years. He knows Rosa's name and she knows his.",
   "يستلم السيد أويلاران أقراصه من ميلبروك منذ عشر سنوات. يعرف اسم روزا وهي تعرف اسمه.",
   [{"at": "ten", "prop": "ten_years", "label": "ten years at the same counter", "tone": "neutral", "term": True}]),
  ("On Thursday she asked him the three questions, and he put the bag down.",
   "يوم الخميس سألته الأسئلة الثلاثة، فوضع الكيس.",
   [{"at": "three", "prop": "three_questions", "label": "the three questions", "tone": "key", "big": True, "term": True}]),
  ("“Ten years,” he said. “Ten years, and you ask me as if I walked in off the street.”",
   "قال: «عشر سنوات. عشر سنوات، وتسألينني كأني دخلت من الشارع».",
   [{"at": "street", "icon": "flag_alert", "label": "as if I were a stranger", "tone": "bad", "big": True}]),
  ("He was not being difficult. He was saying something quite exact.",
   "لم يكن متعنّتاً. كان يقول شيئاً دقيقاً جداً.",
   [{"at": "exact", "icon": "inspect", "label": "he was being exact", "tone": "key"}])]),

 P.para("counter", "What ten years does give", "ما تمنحه عشر سنوات", [
  ("He meant: ten years means you know my record, so the questions are a waste of both our time.",
   "كان يعني: عشر سنوات تعني أنك تعرفين سجلّي، فالأسئلة إهدار لوقتنا كلينا.",
   [{"at": "record", "prop": "screen", "label": "ten years of record", "tone": "neutral"}]),
  ("Half of that is right. Ten years does mean she knows what he has been given.",
   "نصف ذلك صحيح. فعشر سنوات تعني أنها تعرف ما أُعطي له.",
   [{"at": "given", "prop": "ten_years", "label": "it tells you what he was given", "tone": "good"}]),
  ("It does not mean she knows what he swallowed this morning, or what his sister brought back from Lagos.",
   "لكنها لا تعني أنها تعرف ما تناوله هذا الصباح، أو ما أحضرته شقيقته من لاغوس.",
   [{"at": "swallowed", "prop": "neighbour_gift", "label": "what you took is not what you were given", "tone": "bad", "big": True, "term": True}]),
  ("A record is a list of what a pharmacy handed over. It is not a list of what went into a person.",
   "فالسجل قائمة بما سلّمته الصيدلية. وليس قائمة بما دخل في الإنسان.",
   [{"at": "handed", "icon": "ledger", "label": "handed over ≠ taken", "tone": "key", "big": True}])]),

 P.para("counter", "I ask everybody", "أسأل الجميع", [
  ("So Rosa did not defend the questions and she did not drop them.",
   "فلم تدافع روزا عن الأسئلة ولم تتركها.",
   [{"at": "not", "icon": "scale_fair", "label": "neither defended nor dropped", "tone": "key"}]),
  ("She said: “I ask everybody. I ask the ones I have known longest most carefully, because I am the one most likely to guess.”",
   "قالت: «أسأل الجميع. وأسأل من أعرفهم أطول مدة بأشدّ عناية، لأني الأقرب إلى التخمين».",
   [{"at": "everybody", "prop": "ask_everybody", "label": "I ask everybody", "tone": "key", "big": True, "term": True}]),
  ("That is the whole move. The reason is about her, not about him.",
   "هذه هي الحركة كلها. فالسبب يتعلق بها، لا به.",
   [{"at": "her", "prop": "ask_everybody", "label": "the reason is about me, not you", "tone": "key", "big": True}]),
  ("Nobody argues with a person taking care over their own weakness.",
   "ولا يجادل أحد شخصاً يحتاط من ضعفه هو.",
   [{"at": "weakness", "icon": "shield", "label": "no one argues with that", "tone": "good", "big": True}])]),

 P.para("counter", "The cough syrup", "شراب الكحة", [
  ("He picked the bag up again and answered all three.",
   "رفع الكيس من جديد وأجاب عن الثلاثة.",
   [{"at": "three", "prop": "three_questions", "label": "he answered all three", "tone": "good"}]),
  ("On the third one he stopped and said, “Well. There is a cough syrup my neighbour gave me.”",
   "وعند الثالث توقّف وقال: «حسناً. هناك شراب كحة أعطانيه جاري».",
   [{"at": "syrup", "prop": "neighbour_gift", "label": "a syrup from a neighbour", "tone": "bad", "big": True}]),
  ("It interacted with one of his tablets. She had handed him that bag for ten years and had never known.",
   "وكان يتفاعل مع أحد أقراصه. وقد سلّمته ذلك الكيس عشر سنوات ولم تعلم قط.",
   [{"at": "interacted", "icon": "flag_alert", "label": "it interacted with his tablets", "tone": "bad", "big": True}]),
  ("Ten years of record had not contained it, because records do not contain neighbours.",
   "عشر سنوات من السجل لم تحتوِه، لأن السجلات لا تحتوي الجيران.",
   [{"at": "neighbours", "prop": "ten_years", "label": "records do not contain neighbours", "tone": "key", "big": True}])]),
]

P.write(P.reading(
 id="p4text1", unit=P.UNIT4, number="Text 1",
 title="Ten years", titleAr="عشر سنوات",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient of ten years is asked the three questions.", "ar": "مريض من عشر سنوات يُسأل الأسئلة الثلاثة.", "icon": "users_group"},
   {"en": "He thinks they are a waste of time.", "ar": "ويرى أنها إهدار للوقت.", "icon": "clock_late"},
   {"en": "Listen for the reason Rosa gives.", "ar": "انتبه للسبب الذي تقدّمه روزا.", "icon": "question"}],
  "teaser": {"en": "Records do not contain neighbours.", "ar": "السجلات لا تحتوي الجيران."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "the three questions", "ipa": "",
    "def": "who is it for, have you had it before, are you taking anything else",
    "ar": "الأسئلة الثلاثة", "arDef": "لمن هو، وهل تناولته قبلاً، وهل تتناول شيئاً آخر", "icon": "log_list"},
   {"term": "to collect", "ipa": "/kəˈlekt/", "def": "to come and take your medicine away",
    "ar": "يستلم", "arDef": "أن يأتي ويأخذ دواءه", "icon": "delegate"},
   {"term": "to interact", "ipa": "/ˌɪn.tərˈækt/", "def": "when two medicines change each other's effect",
    "ar": "يتفاعل", "arDef": "أن يغيّر دواءان أثر كل منهما", "icon": "flag_alert"},
   {"term": "I ask everybody.", "ipa": "", "def": "making the rule the reason, not the person",
    "ar": "أسأل الجميع.", "arDef": "جعل القاعدة هي السبب، لا الشخص", "icon": "scale_fair"},
   {"term": "a record", "ipa": "/ˈrek.ɔːd/", "def": "a list of what the pharmacy handed over",
    "ar": "سجل", "arDef": "قائمة بما سلّمته الصيدلية", "icon": "ledger"}]},
 paragraphs=PAR,
 takeaway={
  "en": "A record lists what a pharmacy handed over, not what a person swallowed. Say “I ask everybody — and the ones I know best most carefully, because I am the one most likely to guess.”",
  "ar": "السجل يسرد ما سلّمته الصيدلية، لا ما تناوله الإنسان. قل: «أسأل الجميع — ومن أعرفهم أكثر بأشدّ عناية، لأني الأقرب إلى التخمين».",
  "icon": "scale_fair"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "How long has Mr Oyelaran come to Millbrook?", "ar": "منذ متى يتردّد السيد أويلاران على ميلبروك؟"},
   {"en": "What does he say when he puts the bag down?", "ar": "ماذا يقول عندما يضع الكيس؟"},
   {"en": "Which half of his complaint is right?", "ar": "أي نصف من شكواه صحيح؟"},
   {"en": "What does a record not contain?", "ar": "ما الذي لا يحتوي عليه السجل؟"},
   {"en": "Why does Rosa say she asks her oldest patients most carefully?", "ar": "لماذا تقول روزا إنها تسأل أقدم مرضاها بأشدّ عناية؟"},
   {"en": "What did the third question find?", "ar": "ماذا كشف السؤال الثالث؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Rosa claims she is more likely to guess with people she knows well. Is that true of you? Name one thing about one regular customer that you have assumed and never actually asked.",
  "ar": "تقول روزا إنها أقرب إلى التخمين مع من تعرفهم جيداً. هل ينطبق هذا عليك؟ اذكر أمراً واحداً عن عميل دائم افترضته ولم تسأل عنه فعلاً."},
), "p4text1")
