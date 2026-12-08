# -*- coding: utf-8 -*-
"""Unit 8 · Listening 2 — I would like somebody to see you today."""
import pcommon as P

PE = {"name": "Petra", "role": "Counter assistant", "roleAr": "مساعدة الكاونتر",
      "place": "the counter", "placeAr": "الكاونتر", "backdrop": "counter",
      "side": "left", "look": "lina", "color": "#d9a03a",
      "voice": "en-US-EmmaNeural", "rate": "-6%"}
M = {"name": "Mr Devereux", "role": "Patient", "roleAr": "مريض",
     "place": "the counter", "placeAr": "الكاونتر", "backdrop": "shopfloor",
     "side": "right", "look": "omar", "color": "#6aa9f5",
     "voice": "en-US-ChristopherNeural", "rate": "-8%"}

D = [
 ("petra", "Mr Devereux, thank you for waiting. Rosa has looked at what you told me.",
  "سيد ديفيرو، شكراً لانتظارك. لقد نظرت روزا في ما أخبرتني به.", "warm", []),
 ("mr", "And?", "و؟", "neutral", []),
 ("petra", "She would like somebody to see you today.",
  "تريد أن يراك أحد اليوم.", "firm",
  [{"at": "today", "prop": "honest_time", "label": "the action, with a time", "tone": "key", "big": True, "term": True}]),
 ("mr", "Today? Is it serious?", "اليوم؟ هل الأمر خطير؟", "worried", []),
 ("petra", "I do not know what it is. That is exactly why we are not leaving it until Monday.",
  "لا أعرف ما هو. ولهذا بالضبط لن نتركه إلى الاثنين.", "firm",
  [{"at": "know", "prop": "suspected_card", "label": "no diagnosis, and a reason", "tone": "key", "big": True}]),
 ("mr", "You are frightening me now.", "أنت تخيفينني الآن.", "worried", []),
 ("petra", "I am not trying to. Two things have changed in ten days, and nobody has looked at you since.",
  "لا أقصد ذلك. فقد تغيّر شيئان في عشرة أيام، ولم ينظر فيك أحد منذ ذلك الحين.", "warm",
  [{"at": "changed", "prop": "since_tuesday", "label": "what changed, and when", "tone": "warn", "big": True}]),
 ("mr", "The surgery will not give me anything today. They never do.",
  "العيادة لن تعطيني موعداً اليوم. لا يفعلون ذلك أبداً.", "neutral", []),
 ("petra", "Then I will tell you exactly where to go. Ring the surgery at two, and say the words on-the-day appointment.",
  "إذن سأخبرك بالضبط إلى أين تذهب. اتصل بالعيادة في الثانية، وقل عبارة «موعد في اليوم نفسه».", "firm",
  [{"at": "where", "prop": "the_route", "label": "the route, said out loud", "tone": "good", "big": True, "term": True}]),
 ("mr", "And if they say no?", "وإن قالوا لا؟", "neutral", []),
 ("petra", "Then you come back here, or you ring the out-of-hours number. I will write both down.",
  "فتعود إلى هنا، أو تتصل برقم الخارج عن ساعات العمل. سأكتب الاثنين.", "warm",
  [{"at": "both", "prop": "safety_net", "label": "the safety net", "tone": "good", "big": True, "term": True}]),
 ("mr", "You have written a lot there.", "لقد كتبتِ الكثير هناك.", "neutral", []),
 ("petra", "Three lines. What to say, who to ring, and what to do if that fails.",
  "ثلاثة أسطر. ما تقوله، ومن تتصل به، وما تفعله إن فشل ذلك.", "warm",
  [{"at": "Three", "prop": "name_number_action", "label": "three lines, nothing else", "tone": "key", "big": True}]),
 ("mr", "Should I stop taking the tablets in the meantime?",
  "هل أتوقف عن تناول الأقراص في الوقت نفسه؟", "worried", []),
 ("petra", "Rosa will tell you that herself before you leave. I am not going to answer it.",
  "ستخبرك روزا بذلك بنفسها قبل أن تذهب. لن أجيب عليه أنا.", "firm",
  [{"at": "herself", "prop": "prescriber_only", "label": "hand the question over", "tone": "key", "big": True}]),
 ("mr", "Fair enough.", "عدل.", "warm", []),
 ("petra", "And if anything gets worse before two o'clock, you do not wait for two o'clock.",
  "وإن ساء أيّ شيء قبل الثانية، فلا تنتظر الثانية.", "firm",
  [{"at": "worse", "prop": "safety_net", "label": "what would make it urgent", "tone": "good", "big": True}]),
 ("mr", "Understood. Thank you.", "فهمت. شكراً لك.", "warm", []),
]

P.write(P.dialogue(
 id="p8conv2", unit=P.UNIT8, number="Listening 2",
 title="I would like somebody to see you today", titleAr="أريد أن يراك أحد اليوم",
 setting="face to face · Millbrook Pharmacy · Rosa has asked Petra to pass it on",
 settingAr="وجهاً لوجه · صيدلية ميلبروك · طلبت روزا من بيترا أن تنقل الرسالة",
 speakers={"petra": PE, "mr": M},
 preview={
  "headline": "Before you listen", "headlineAr": "قبل الاستماع",
  "lines": [
   {"en": "He must be sent somewhere today.", "ar": "يجب إرساله إلى مكان اليوم.", "icon": "countdown"},
   {"en": "Petra must not name an illness.", "ar": "ولا يجوز لبيترا أن تسمّي مرضاً.", "icon": "no_stamp"},
   {"en": "Listen for the four parts.", "ar": "انتبه للأجزاء الأربعة.", "icon": "question"}],
  "teaser": {"en": "I do not know what it is. That is exactly why we are not leaving it until Monday.",
             "ar": "لا أعرف ما هو. ولهذا بالضبط لن نتركه إلى الاثنين."}},
 vocab={
  "headline": "Useful phrases", "headlineAr": "عبارات مفيدة",
  "items": [
   {"term": "I would like somebody to see you today.",
    "def": "the action, with a time in it",
    "ar": "أريد أن يراك أحد اليوم.", "arDef": "الإجراء، وفيه وقت", "icon": "due_date"},
   {"term": "I do not know what it is — that is exactly why.",
    "def": "turning the missing diagnosis into the reason",
    "ar": "لا أعرف ما هو — ولهذا بالضبط.", "arDef": "تحويل غياب التشخيص إلى السبب", "icon": "question"},
   {"term": "an on-the-day appointment",
    "def": "the words that get you seen today",
    "ar": "موعد في اليوم نفسه", "arDef": "العبارة التي تجعلهم يرونك اليوم", "icon": "calendar2"},
   {"term": "the out-of-hours number",
    "def": "who to ring when the surgery is shut",
    "ar": "رقم الخارج عن ساعات العمل", "arDef": "بمن تتصل عندما تُغلق العيادة", "icon": "phone_call"},
   {"term": "If anything gets worse, you do not wait.",
    "def": "the safety net, in one sentence",
    "ar": "إن ساء شيء، فلا تنتظر.", "arDef": "شبكة الأمان في جملة واحدة", "icon": "flag_alert"}]},
 dialogue=P.turns(D),
 takeaway={
  "en": "A referral has four parts: an action with a time in it, a reason with no diagnosis in it, the route said out loud and written down, and a safety net. Petra gives all four and answers nothing that belongs to Rosa.",
  "ar": "للإحالة أربعة أجزاء: إجراء فيه وقت، وسبب بلا تشخيص، وطريق يُقال ويُكتب، وشبكة أمان. تعطي بيترا الأربعة كلها، ولا تجيب عن شيء من اختصاص روزا.",
  "icon": "agenda"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What exactly does Petra ask him to do?", "ar": "ماذا تطلب منه بيترا بالتحديد؟"},
   {"en": "How does she answer “is it serious?”", "ar": "كيف تردّ على «هل الأمر خطير؟»"},
   {"en": "What reason does she give, and what is not in it?", "ar": "ما السبب الذي تعطيه، وما الذي ليس فيه؟"},
   {"en": "What are the three lines she writes down?", "ar": "ما الأسطر الثلاثة التي تكتبها؟"},
   {"en": "Why does she refuse the question about stopping?", "ar": "لماذا ترفض السؤال عن التوقف؟"},
   {"en": "What is the last thing she tells him?", "ar": "ما آخر ما تخبره به؟"}]},
 discussion={
  "headline": "Role-play", "headlineAr": "تمثيل الأدوار",
  "en": "Student B must send Student A to be seen today. Student B may not name any illness, must say what to do if the surgery says no, and must get all four parts in before Student A leaves.",
  "ar": "على الطالب (ب) أن يرسل (أ) ليراه أحد اليوم. ولا يجوز له تسمية أيّ مرض، وعليه أن يقول ما يُفعل إن رفضت العيادة، وأن يذكر الأجزاء الأربعة كلها قبل أن يذهب (أ)."},
), "p8conv2")
