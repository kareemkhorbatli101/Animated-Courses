# -*- coding: utf-8 -*-
"""Unit 4 · Text 2 — A thing his neighbour gives him."""
import pcommon as P

PAR = [
 P.para("counter", "Nothing, no", "لا شيء، لا", [
  ("The third question is the one that fails most often, and it fails politely.",
   "السؤال الثالث هو الأكثر فشلاً، وهو يفشل بلطف.",
   [{"at": "fails", "prop": "three_questions", "label": "the third question fails most", "tone": "bad", "big": True}]),
  ("“Are you taking anything else?” “Nothing, no.”",
   "«هل تتناول شيئاً آخر؟» «لا شيء، لا».",
   [{"at": "Nothing", "icon": "no_name", "label": "nothing, no", "tone": "warn", "big": True}]),
  ("The patient is not lying. He is answering the question he heard.",
   "والمريض لا يكذب. إنه يجيب عن السؤال الذي سمعه.",
   [{"at": "heard", "prop": "two_readings", "label": "the question he heard", "tone": "key", "big": True}]),
  ("He heard: are you taking anything else that a doctor gave you on a paper?",
   "فقد سمع: هل تتناول شيئاً آخر أعطاه لك طبيب على ورقة؟",
   [{"at": "paper", "prop": "prescription", "label": "he heard: anything on a paper", "tone": "warn"}])]),

 P.para("shopfloor", "The four shelves", "الأرفف الأربعة", [
  ("Four kinds of thing go into people and never reach a record.",
   "أربعة أنواع تدخل في الناس ولا تصل إلى سجل أبداً.",
   [{"at": "Four", "icon": "log_list", "label": "four kinds, no record", "tone": "key", "big": True}]),
  ("Things bought off a shelf: painkillers, antacids, a cough bottle. Things that grew: a tea, a root, a powder.",
   "أشياء تُشترى من الرفّ: مسكنات، مضادات حموضة، قارورة كحة. وأشياء نبتت: شاي، جذر، مسحوق.",
   [{"at": "shelf", "prop": "medicine_box", "label": "bought off a shelf", "tone": "neutral"}]),
  ("Things somebody else was given: a neighbour's tablets, a sister's cream, half a course left in a cupboard.",
   "وأشياء أُعطيت لغيره: أقراص جار، كريم شقيقة، نصف جرعة باقية في خزانة.",
   [{"at": "neighbour", "prop": "neighbour_gift", "label": "a thing his neighbour gives him", "tone": "bad", "big": True, "term": True}]),
  ("And things he stopped: the tablet he decided last month was making him tired.",
   "وأشياء أوقفها: القرص الذي قرّر الشهر الماضي أنه يُتعبه.",
   [{"at": "stopped", "icon": "freeze", "label": "and the one he stopped", "tone": "bad", "big": True}])]),

 P.para("counter", "Name the shelf", "سمِّ الرفّ", [
  ("A general question gets a general answer, and the general answer is nothing.",
   "السؤال العام يجلب جواباً عاماً، والجواب العام هو «لا شيء».",
   [{"at": "general", "icon": "no_name", "label": "general question, general answer", "tone": "bad", "big": True}]),
  ("So Rosa asks four small questions instead of one large one.",
   "فتسأل روزا أربعة أسئلة صغيرة بدل سؤال كبير واحد.",
   [{"at": "four", "icon": "log_list", "label": "four small questions", "tone": "key", "big": True}]),
  ("“Anything you buy yourself? Anything herbal? Anything anybody has given you? Anything you have stopped?”",
   "«أي شيء تشتريه بنفسك؟ أي شيء عشبي؟ أي شيء أعطاك أحد؟ أي شيء أوقفته؟»",
   [{"at": "stopped", "prop": "ask_everybody", "label": "four shelves, named", "tone": "key", "big": True}]),
  ("Each one names a shelf, and a named shelf is one a person can look at.",
   "كل سؤال يسمّي رفاً، والرفّ المسمّى رفّ يستطيع المرء أن ينظر إليه.",
   [{"at": "named", "icon": "inspect", "label": "a named shelf can be looked at", "tone": "good", "big": True}])]),

 P.para("counter", "I would never have thought", "لم يكن ليخطر لي", [
  ("Mr Oyelaran answered no, no, and no, and then stopped at the fourth.",
   "أجاب السيد أويلاران: لا، لا، لا، ثم توقّف عند الرابع.",
   [{"at": "fourth", "prop": "three_questions", "label": "he stopped at the fourth", "tone": "warn"}]),
  ("“There is a cough syrup. My neighbour gave me it. But that is not medicine.”",
   "«هناك شراب كحة. أعطانيه جاري. لكنه ليس دواءً».",
   [{"at": "not", "prop": "neighbour_gift", "label": "but that is not medicine", "tone": "bad", "big": True}]),
  ("That last sentence is the whole unit. He did not conceal it. He classified it.",
   "هذه الجملة الأخيرة هي الوحدة كلها. لم يخفه. بل صنّفه.",
   [{"at": "classified", "icon": "scale_fair", "label": "he did not hide it — he classified it", "tone": "key", "big": True}]),
  ("Rosa's reply was five words: “Let me be the judge.”",
   "وكان ردّ روزا خمس كلمات: «دعني أنا أحكم».",
   [{"at": "judge", "prop": "prescriber_only", "label": "let me be the judge", "tone": "key", "big": True, "term": True}])]),
]

P.write(P.reading(
 id="p4text2", unit=P.UNIT4, number="Text 2",
 title="A thing his neighbour gives him", titleAr="شيء يعطيه له جاره",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "“Are you taking anything else?” “Nothing, no.”", "ar": "«هل تتناول شيئاً آخر؟» «لا شيء، لا».", "icon": "no_name"},
   {"en": "The answer is honest and it is wrong.", "ar": "والجواب صادق وخاطئ.", "icon": "flag_alert"},
   {"en": "Listen for the four shelves Rosa names.", "ar": "انتبه للأرفف الأربعة التي تسمّيها روزا.", "icon": "question"}],
  "teaser": {"en": "He did not conceal it. He classified it.", "ar": "لم يخفه. بل صنّفه."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "herbal", "ipa": "/ˈhɜː.bəl/", "def": "made from plants, bought without a prescription",
    "ar": "عشبي", "arDef": "مصنوع من النباتات، يُشترى بلا وصفة", "icon": "water"},
   {"term": "a course", "ipa": "/kɔːs/", "def": "all the doses of one medicine, start to finish",
    "ar": "جرعة علاجية", "arDef": "كل جرعات دواء واحد من البداية إلى النهاية", "icon": "calendar2"},
   {"term": "to conceal", "ipa": "/kənˈsiːl/", "def": "to hide on purpose",
    "ar": "يخفي", "arDef": "يُخفي عن قصد", "icon": "padlock"},
   {"term": "to classify", "ipa": "/ˈklæs.ɪ.faɪ/", "def": "to decide what kind of thing something is",
    "ar": "يصنّف", "arDef": "أن يقرّر نوع الشيء", "icon": "log_list"},
   {"term": "Let me be the judge.", "ipa": "", "def": "asking to be told even what seems irrelevant",
    "ar": "دعني أنا أحكم.", "arDef": "طلب أن يُخبَر حتى بما يبدو غير مهم", "icon": "scale_fair"}]},
 paragraphs=PAR,
 takeaway={
  "en": "A general question gets the answer “nothing”. Name the four shelves instead — bought, herbal, given, stopped — and finish with “let me be the judge”, because patients classify before they answer.",
  "ar": "السؤال العام يجلب جواب «لا شيء». سمِّ الأرفف الأربعة بدلاً من ذلك — مشترى، عشبي، معطى، موقوف — واختم بـ«دعني أنا أحكم»، لأن المرضى يصنّفون قبل أن يجيبوا.",
  "icon": "log_list"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "Which of the three questions fails most often?", "ar": "أي الأسئلة الثلاثة يفشل أكثر؟"},
   {"en": "What question does the patient think he heard?", "ar": "ما السؤال الذي يظن المريض أنه سمعه؟"},
   {"en": "Name the four shelves.", "ar": "سمِّ الأرفف الأربعة."},
   {"en": "Why are four small questions better than one large one?", "ar": "لماذا أربعة أسئلة صغيرة أفضل من سؤال كبير واحد؟"},
   {"en": "What did Mr Oyelaran say about the cough syrup?", "ar": "ماذا قال السيد أويلاران عن شراب الكحة؟"},
   {"en": "What is the difference between concealing and classifying?", "ar": "ما الفرق بين الإخفاء والتصنيف؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write a fifth shelf the text does not list, and the question that opens it. Then try all five on a partner who is playing someone who genuinely believes they take nothing.",
  "ar": "اكتب رفاً خامساً لا يذكره النص، والسؤال الذي يفتحه. ثم جرّب الخمسة على زميل يلعب دور شخص يعتقد بصدق أنه لا يتناول شيئاً."},
), "p4text2")
