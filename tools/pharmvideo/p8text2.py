# -*- coding: utf-8 -*-
"""Unit 8 · Text 2 — Today, and I am not frightening you."""
import pcommon as P

PAR = [
 P.para("counter", "Two ways to get it wrong", "طريقتان للوقوع في الخطأ", [
  ("There is a narrow path between two ways of getting this wrong.",
   "هناك طريق ضيّق بين طريقتين للوقوع في الخطأ هنا.",
   [{"at": "narrow", "prop": "two_readings", "label": "too soft, or too hard", "tone": "key", "big": True}]),
  ("Too soft: “It might be worth popping in some time, if it carries on.” Nobody goes.",
   "أليَن مما ينبغي: «ربما يستحق المرور في وقت ما، إن استمرّ». لا أحد يذهب.",
   [{"at": "soft", "prop": "a_while", "label": "four hedges in one sentence", "tone": "bad", "big": True}]),
  ("Too hard: a serious face, a dropped voice, the word urgent, and no explanation.",
   "وأقسى مما ينبغي: وجه جادّ، وصوت منخفض، وكلمة «عاجل»، وبلا شرح.",
   [{"at": "urgent", "icon": "flag_alert", "label": "fright with no explanation", "tone": "bad", "big": True}]),
  ("Fright does not move people. It freezes them, and then they look it up on a telephone.",
   "والخوف لا يحرّك الناس. بل يجمّدهم، ثم يبحثون عن الأمر في هواتفهم.",
   [{"at": "freezes", "prop": "feel_cold", "label": "fright freezes people", "tone": "bad", "big": True}])]),

 P.para("counter", "The same shape every time", "الشكل نفسه في كل مرة", [
  ("To refer is to send somebody to another professional.",
   "الإحالة هي أن ترسل أحداً إلى مختصّ آخر.",
   [{"at": "refer", "prop": "as_practicable", "label": "to refer", "tone": "key", "term": True}]),
  ("What a counter may refer, and how fast, is set by guidance and by the written procedure.",
   "وما يجوز للكاونتر إحالته، وبأيّ سرعة، تحدده الإرشادات والإجراء المكتوب.",
   [{"at": "procedure", "prop": "procedure_doc", "label": "the procedure decides", "tone": "neutral"}]),
  ("But the sentence is the same shape every time, and it has four parts.",
   "لكن الجملة لها الشكل نفسه في كل مرة، ولها أربعة أجزاء.",
   [{"at": "four", "prop": "the_route", "label": "four parts, twenty-five seconds", "tone": "key", "big": True, "term": True}]),
  ("First the action, with a time in it: “I would like somebody to see you today.” Not soon. Today.",
   "أولاً الإجراء، وفيه وقت: «أودّ أن يراك أحد اليوم». ليس قريباً. اليوم.",
   [{"at": "today", "prop": "honest_time", "label": "today, not soon", "tone": "good", "big": True}])]),

 P.para("counter", "The part people leave out", "الجزء الذي يُهمله الناس", [
  ("Then the reason, short and honest, and without a diagnosis in it.",
   "ثم السبب، قصيراً وصادقاً، وبلا تشخيص فيه.",
   [{"at": "diagnosis", "prop": "prescriber_only", "label": "no diagnosis in it", "tone": "key", "term": True}]),
  ("“It is probably nothing, and it is worth checking quickly rather than slowly.”",
   "«على الأرجح ليس شيئاً، ويستحق فحصاً سريعاً لا بطيئاً».",
   [{"at": "quickly", "prop": "plain_words", "label": "quickly rather than slowly", "tone": "good"}]),
  ("Then the route — and this is the part people leave out.",
   "ثم الطريق — وهذا هو الجزء الذي يُهمله الناس.",
   [{"at": "route", "prop": "the_route", "label": "the route", "tone": "key", "big": True}]),
  ("Somebody who does not know how to get an appointment simply does not go.",
   "فمن لا يعرف كيف يحصل على موعد لا يذهب ببساطة.",
   [{"at": "appointment", "prop": "day_list", "label": "no route, no appointment", "tone": "bad", "big": True}])]),

 P.para("counter", "The safety net", "شبكة الأمان", [
  ("“The surgery keeps appointments for the same day; if you ring at two they will give you one.”",
   "«تحتفظ العيادة بمواعيد لليوم نفسه؛ إن اتصلت في الثانية أعطوك واحداً».",
   [{"at": "two", "prop": "honest_time", "label": "a time to ring at", "tone": "good", "big": True}]),
  ("Then the safety net: what would change the plan.",
   "ثم شبكة الأمان: ما الذي يغيّر الخطة.",
   [{"at": "safety", "prop": "safety_net", "label": "the safety net", "tone": "key", "big": True, "term": True}]),
  ("“If it spreads, or you feel short of breath, do not wait — go straight to the hospital.”",
   "«إن انتشر، أو شعرت بضيق في التنفس، فلا تنتظر — اذهب مباشرة إلى المستشفى».",
   [{"at": "straight", "prop": "safety_net", "label": "do not wait — go straight", "tone": "good", "big": True}]),
  ("Urgency belongs in the words — today, straight, do not wait — and never in the eyebrows.",
   "والإلحاح مكانه الكلمات — اليوم، مباشرة، لا تنتظر — لا الحاجبين أبداً.",
   [{"at": "eyebrows", "prop": "ceiling_talk", "label": "never in the face", "tone": "key", "big": True}])]),
]

P.write(P.reading(
 id="p8text2", unit=P.UNIT8, number="Text 2",
 title="Today, and I am not frightening you", titleAr="اليوم، ولستُ أخيفك",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Somebody has to be seen today.", "ar": "على أحدهم أن يُفحص اليوم.", "icon": "clock_fast"},
   {"en": "Say it too softly and they will not go.", "ar": "قلها بليونة زائدة فلن يذهب.", "icon": "hold_back"},
   {"en": "Say it too hard and they will be too frightened to.", "ar": "وقلها بقسوة زائدة فسيخاف من الذهاب.", "icon": "flag_alert"}],
  "teaser": {"en": "I am asking for one appointment, not for you to worry about it.",
             "ar": "أطلب موعداً واحداً، لا أن تقلق بشأنه."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "to refer", "ipa": "/rɪˈfɜː/", "def": "to send somebody to another professional",
    "ar": "يحيل", "arDef": "أن ترسل أحداً إلى مختصّ آخر", "icon": "delegate"},
   {"term": "a hedge", "ipa": "/hedʒ/", "def": "a word that makes a sentence weaker",
    "ar": "تحوّط لفظي", "arDef": "كلمة تُضعف الجملة", "icon": "variance"},
   {"term": "a safety net", "ipa": "", "def": "a plan for what to do if things get worse",
    "ar": "شبكة أمان", "arDef": "خطة لما يُفعل إن ساءت الأمور", "icon": "shield"},
   {"term": "a diagnosis", "ipa": "/ˌdaɪ.əɡˈnəʊ.sɪs/", "def": "naming the illness somebody has",
    "ar": "تشخيص", "arDef": "تسمية المرض الذي يعانيه الشخص", "icon": "inspect"},
   {"term": "I would like somebody to see you today.", "ipa": "", "def": "the action, with a time in it",
    "ar": "أودّ أن يراك أحد اليوم.", "arDef": "الإجراء وفيه وقت", "icon": "calendar2"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Four parts, twenty-five seconds: the action with a time in it, the reason with no diagnosis, the route to an appointment, and the safety net. Urgency lives in the words, never in the face.",
  "ar": "أربعة أجزاء في خمس وعشرين ثانية: الإجراء وفيه وقت، والسبب بلا تشخيص، والطريق إلى موعد، وشبكة الأمان. والإلحاح يسكن الكلمات لا الوجه.",
  "icon": "shield"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What are the two ways of getting this wrong?", "ar": "ما طريقتا الوقوع في الخطأ؟"},
   {"en": "Why does fright not work?", "ar": "لماذا لا ينفع الخوف؟"},
   {"en": "What does “to refer” mean, and who decides?", "ar": "ما معنى «يحيل»، ومن يقرّر؟"},
   {"en": "Name the four parts in order.", "ar": "اذكر الأجزاء الأربعة بالترتيب."},
   {"en": "Why does leaving out the route stop people going?", "ar": "لماذا يمنع إهمال الطريق الناس من الذهاب؟"},
   {"en": "Where does urgency belong, and where does it not?", "ar": "أين مكان الإلحاح، وأين ليس مكانه؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write out the softest referral sentence you have heard yourself say. Count the hedges. Rewrite it with the four parts and read both aloud — a partner says which they would act on.",
  "ar": "اكتب أليَن جملة إحالة سمعت نفسك تقولها. عُدّ التحوّطات فيها. ثم أعد كتابتها بالأجزاء الأربعة واقرأ الاثنتين بصوت عالٍ — ويقول زميل أيّهما سيتصرف بناءً عليها."},
), "p8text2")
