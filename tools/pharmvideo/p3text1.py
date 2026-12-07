# -*- coding: utf-8 -*-
"""Unit 3 · Text 1 — The query nobody was holding."""
import pcommon as P

PAR = [
 P.para("counter", "A day of silence", "يوم من الصمت", [
  ("Mrs Demir came to the counter on Wednesday morning. Her paper had been in the pharmacy since Tuesday afternoon.",
   "جاءت السيدة دمير إلى الكاونتر صباح الأربعاء. وكانت ورقتها في الصيدلية منذ بعد ظهر الثلاثاء.",
   [{"at": "Tuesday", "prop": "clock", "label": "in the pharmacy since Tuesday", "tone": "neutral"}]),
  ("On Tuesday Grace had raised a query — a question sent to the surgery about something on a paper.",
   "يوم الثلاثاء رفعت غريس استفساراً — سؤالاً يُرسل إلى العيادة عن شيء على الورقة.",
   [{"at": "query", "prop": "query_book", "label": "a query", "tone": "key", "term": True}]),
  ("There was no date on the prescription. The query book said the surgery would telephone back the same day.",
   "لم يكن على الوصفة تاريخ. وقال دفتر الاستفسارات إن العيادة ستتصل في اليوم نفسه.",
   [{"at": "same", "prop": "query_book", "label": "they would ring back the same day", "tone": "neutral"}]),
  ("Nobody did. And nobody at Millbrook noticed, because Wednesday was Grace's day off.",
   "لم يتصل أحد. ولم يلاحظ أحد في ميلبروك، لأن الأربعاء كان يوم عطلة غريس.",
   [{"at": "noticed", "prop": "query_held", "label": "nobody noticed · nobody was holding it", "tone": "bad", "big": True}])]),

 P.para("dispensary", "She did everything right", "فعلت كل شيء صحيحاً", [
  ("That is the whole fault, and it is not Grace's.",
   "هذا هو الخلل كله، وهو ليس خلل غريس.",
   [{"at": "not", "icon": "shield", "label": "not her fault", "tone": "good", "big": True}]),
  ("She raised the query, she wrote it in the book, she put her name on it, and then she went home for two days.",
   "رفعت الاستفسار، وكتبته في الدفتر، ووضعت اسمها عليه، ثم ذهبت إلى بيتها ليومين.",
   [{"at": "name", "prop": "tick_vs_name", "label": "a name, written properly", "tone": "good"}]),
  ("An open query must be held by somebody who is in the building.",
   "والاستفسار المفتوح يجب أن يحمله شخص موجود في المبنى.",
   [{"at": "held", "prop": "query_held", "label": "held by somebody who is here", "tone": "key", "big": True, "term": True}]),
  ("When the person holding it goes off, it has to change hands out loud, the way a key changes hands.",
   "وحين ينصرف من يحمله، يجب أن ينتقل بصوت مسموع، كما ينتقل المفتاح.",
   [{"at": "hands", "prop": "promise_handover", "label": "it changes hands out loud", "tone": "key", "big": True}])]),

 P.para("counter", "Grace's name on a Wednesday", "اسم غريس يوم الأربعاء", [
  ("At Millbrook on Tuesday evening it did not change hands at all.",
   "في ميلبروك مساء الثلاثاء لم ينتقل إطلاقاً.",
   [{"at": "not", "prop": "query_held", "label": "it did not change hands", "tone": "bad", "big": True}]),
  ("It stayed in the book with Grace's name on it, and Grace's name on a Wednesday means nobody.",
   "بقي في الدفتر باسم غريس، واسم غريس يوم الأربعاء يعني لا أحد.",
   [{"at": "nobody", "prop": "query_held", "label": "her name on a Wednesday means nobody", "tone": "bad", "big": True}]),
  ("Mrs Demir had been told nothing for a day.",
   "ولم تُخبَر السيدة دمير بشيء طوال يوم.",
   [{"at": "nothing", "icon": "phone_off", "label": "a day, and no word", "tone": "warn", "big": True}]),
  ("That is the part she will remember, and it is separate from the missing date, which was never the pharmacy's doing.",
   "وهذا ما ستتذكّره، وهو منفصل عن التاريخ الناقص الذي لم يكن من صنع الصيدلية قط.",
   [{"at": "separate", "icon": "split", "label": "two different faults", "tone": "key"}])]),

 P.para("counter", "The silence first", "الصمت أولاً", [
  ("Rosa said two things to her, in this order.",
   "قالت لها روزا أمرين، بهذا الترتيب.",
   [{"at": "order", "icon": "agenda", "label": "in this order", "tone": "key"}]),
  ("“You should have heard from us yesterday. I am sorry.”",
   "«كان ينبغي أن تسمعي منا أمس. أنا آسفة».",
   [{"at": "sorry", "prop": "we_said", "label": "the silence, apologised for", "tone": "key", "big": True, "term": True}]),
  ("Then: “Here is where it stands now, and I am going to telephone them while you are standing here.”",
   "ثم: «وهذا هو الوضع الآن، وسأتصل بهم وأنت واقفة هنا».",
   [{"at": "telephone", "prop": "handset", "label": "and here is the plan", "tone": "good", "big": True}]),
  ("The silence first, because the silence is the thing the pharmacy did. A plan offered before an apology sounds like an excuse.",
   "الصمت أولاً، لأن الصمت هو ما فعلته الصيدلية. والخطة التي تُعرض قبل الاعتذار تبدو عذراً.",
   [{"at": "excuse", "icon": "clock_late", "label": "a plan before an apology is an excuse", "tone": "key", "big": True}])]),
]

P.write(P.reading(
 id="p3text1", unit=P.UNIT3, number="Text 1",
 title="The query nobody was holding", titleAr="الاستفسار الذي لم يحمله أحد",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A question was sent to the surgery yesterday.", "ar": "أُرسل سؤال إلى العيادة أمس.", "icon": "email_doc"},
   {"en": "No answer came back, and nobody noticed.", "ar": "ولم يأتِ جواب، ولم يلاحظ أحد.", "icon": "phone_off"},
   {"en": "Listen for whose fault the text says it is.", "ar": "انتبه لمن يقول النص إن الخطأ خطؤه.", "icon": "question"}],
  "teaser": {"en": "Grace's name on a Wednesday means nobody.", "ar": "اسم غريس يوم الأربعاء يعني لا أحد."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a query", "ipa": "/ˈkwɪə.ri/", "def": "a question sent to the surgery about something on a paper",
    "ar": "استفسار", "arDef": "سؤال يُرسل إلى العيادة عن شيء على الورقة", "icon": "question"},
   {"term": "the query book", "ipa": "", "def": "the book where open questions are written down",
    "ar": "دفتر الاستفسارات", "arDef": "الدفتر الذي تُكتب فيه الأسئلة المفتوحة", "icon": "ledger"},
   {"term": "open", "ipa": "/ˈəʊ.pən/", "def": "still waiting for an answer",
    "ar": "مفتوح", "arDef": "ما زال ينتظر جواباً", "icon": "hold_back"},
   {"term": "to hold a query", "ipa": "", "def": "to be the named person responsible for it today",
    "ar": "أن يحمل استفساراً", "arDef": "أن تكون الشخص المسمّى المسؤول عنه اليوم", "icon": "role_card"},
   {"term": "You should have heard from us yesterday.", "ipa": "",
    "def": "apologising for the silence, not for the gap",
    "ar": "كان ينبغي أن تسمعي منا أمس.",
    "arDef": "الاعتذار عن الصمت، لا عن النقص", "icon": "phone_call"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Grace followed the procedure exactly and a patient still heard nothing for a day. A query that is recorded but not held by anybody who is in the building is a query nobody is chasing.",
  "ar": "اتّبعت غريس الإجراء بدقة ومع ذلك لم تسمع المريضة شيئاً طوال يوم. فالاستفسار المدوَّن الذي لا يحمله أحد موجود في المبنى استفسار لا يلاحقه أحد.",
  "icon": "role_card"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "When was the query raised, and what did the book say?", "ar": "متى رُفع الاستفسار، وماذا قال الدفتر؟"},
   {"en": "Why did nobody notice that no answer had come?", "ar": "لماذا لم يلاحظ أحد أن الجواب لم يأتِ؟"},
   {"en": "Why does the text say the fault is not Grace's?", "ar": "لماذا يقول النص إن الخطأ ليس خطأ غريس؟"},
   {"en": "What must happen when the holder of a query goes off?", "ar": "ماذا يجب أن يحدث حين ينصرف حامل الاستفسار؟"},
   {"en": "Which two things did Rosa say, and in what order?", "ar": "ما الأمران اللذان قالتهما روزا، وبأي ترتيب؟"},
   {"en": "Why must the apology come before the plan?", "ar": "لماذا يجب أن يسبق الاعتذار الخطة؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Grace followed the procedure exactly and a patient still heard nothing for a day. What single line would you add to the procedure? Write it, then read it to the class and let them try to obey it wrongly.",
  "ar": "اتّبعت غريس الإجراء بدقة ومع ذلك لم تسمع المريضة شيئاً طوال يوم. أي سطر واحد تضيفه إلى الإجراء؟ اكتبه، ثم اقرأه على الصف ودعهم يحاولون تطبيقه بشكل خاطئ."},
), "p3text1")
