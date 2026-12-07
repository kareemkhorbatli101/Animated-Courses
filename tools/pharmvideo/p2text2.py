# -*- coding: utf-8 -*-
"""Unit 2 · Text 2 — Close is not the same."""
import pcommon as P

PAR = [
 P.para("dispensary", "Two readings", "قراءتان", [
  ("Samir read the strength line one way. Grace read the same line the other way.",
   "قرأ سمير سطر الجرعة بطريقة. وقرأت غريس السطر نفسه بالطريقة الأخرى.",
   [{"at": "strength", "prop": "two_readings", "label": "one line, two readings", "tone": "warn", "big": True, "term": True}]),
  ("The writing was small and the two readings were close.",
   "كان الخط صغيراً والقراءتان متقاربتين.",
   [{"at": "close", "prop": "two_readings", "label": "close — and not the same", "tone": "warn"}]),
  ("Rosa looked at it and could see both. That is the detail that matters.",
   "نظرت روزا إليه فرأت الاثنتين. وهذه هي التفصيلة المهمّة.",
   [{"at": "both", "icon": "inspect", "label": "she could see both", "tone": "key", "big": True}]),
  ("Not that one of them was careless. The line really does support two readings.",
   "ليست المسألة أن أحدهما كان مهملاً. فالسطر يحتمل فعلاً قراءتين.",
   [{"at": "careless", "icon": "shield", "label": "nobody was careless", "tone": "good"}])]),

 P.para("dispensary", "A third reader cannot decide it", "القارئ الثالث لا يحسمها", [
  ("There is a habit of settling this with a third reader. Ask the most careful person on the team.",
   "هناك عادة بحسم هذا عبر قارئ ثالث. اسأل أكثر الفريق حرصاً.",
   [{"at": "third", "prop": "third_reader", "label": "ask the most careful person", "tone": "warn", "big": True}]),
  ("A third reader cannot decide it. Nor can a fourth.",
   "القارئ الثالث لا يستطيع حسمها. ولا الرابع.",
   [{"at": "cannot", "prop": "stop_hand", "label": "a third reader cannot decide", "tone": "bad", "big": True}]),
  ("The question is not what the line looks like. The question is what the person who wrote it meant.",
   "فالسؤال ليس كيف يبدو السطر. السؤال هو ماذا قصد من كتبه.",
   [{"at": "meant", "prop": "prescriber_only", "label": "what the writer meant", "tone": "key", "big": True, "term": True}]),
  ("No amount of looking at the paper will produce that.",
   "ولن ينتج ذلك مهما حدّقت في الورقة.",
   [{"at": "looking", "icon": "inspect", "label": "looking harder does not help", "tone": "warn"}])]),

 P.para("dispensary", "A query, and a busy line", "استفسار وخطّ مشغول", [
  ("The record can help and cannot settle it either. It shows what this patient has had before.",
   "والسجل قد يساعد لكنه لا يحسمها أيضاً. فهو يبيّن ما تناولته المريضة سابقاً.",
   [{"at": "record", "prop": "screen", "label": "what she has had before", "tone": "neutral"}]),
  ("It does not show what this paper says today, and today is the only thing being asked.",
   "ولا يبيّن ما تقوله هذه الورقة اليوم، واليوم هو كل ما يُسأل عنه.",
   [{"at": "today", "prop": "prescription", "label": "today is what is being asked", "tone": "key", "big": True}]),
  ("So it is a query — a question sent to the surgery about something on a paper.",
   "إذن فهو استفسار — سؤال يُرسل إلى العيادة عن شيء على الورقة.",
   [{"at": "query", "prop": "query_book", "label": "a query", "tone": "key", "term": True}]),
  ("And the surgery's telephone had been busy for twenty minutes.",
   "وكان هاتف العيادة مشغولاً منذ عشرين دقيقة.",
   [{"at": "busy", "prop": "handset", "label": "busy for twenty minutes", "tone": "bad", "big": True}])]),

 P.para("counter", "The patient by the window", "المريضة عند النافذة", [
  ("Meanwhile there was a patient by the window, and she could see three people looking at her paper.",
   "وفي تلك الأثناء كانت هناك مريضة عند النافذة، وكانت ترى ثلاثة أشخاص ينظرون إلى ورقتها.",
   [{"at": "three", "prop": "queue", "label": "she can see them looking", "tone": "warn", "big": True}]),
  ("Rosa went to her and said two things. “One line on this is being checked.”",
   "ذهبت إليها روزا وقالت أمرين: «يجري التحقق من سطر واحد فيها».",
   [{"at": "checked", "prop": "query_book", "label": "one line is being checked", "tone": "good"}]),
  ("And: “I cannot give you a time until it is.”",
   "و: «ولا أستطيع أن أعطيك موعداً حتى يتمّ ذلك».",
   [{"at": "cannot", "prop": "honest_time", "label": "no time until it is settled", "tone": "key", "big": True, "term": True}]),
  ("A pharmacy that says twenty minutes because it sounds reassuring has made an appointment to disappoint somebody.",
   "والصيدلية التي تقول عشرين دقيقة لأنها تبدو مطمئنة إنما حدّدت موعداً لخيبة أمل.",
   [{"at": "disappoint", "icon": "clock_late", "label": "a comforting guess is a broken promise", "tone": "bad", "big": True}])]),
]

P.write(P.reading(
 id="p2text2", unit=P.UNIT2, number="Text 2",
 title="Close is not the same", titleAr="المتقارب ليس المتطابق",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Two people you trust read the same line.", "ar": "شخصان تثق بهما يقرآن السطر نفسه.", "icon": "two_docs"},
   {"en": "They get two different answers.", "ar": "فيخرجان بجوابين مختلفين.", "icon": "variance"},
   {"en": "Listen for who is allowed to decide it.", "ar": "انتبه لمن يحقّ له الحسم.", "icon": "question"}],
  "teaser": {"en": "Close is not the same.", "ar": "المتقارب ليس المتطابق."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "the strength", "ipa": "/streŋθ/",
    "def": "how much medicine is in each dose",
    "ar": "الجرعة", "arDef": "كمية الدواء في كل جرعة", "icon": "price_tag"},
   {"term": "a query", "ipa": "/ˈkwɪə.ri/",
    "def": "a question sent to the surgery about something on a paper",
    "ar": "استفسار", "arDef": "سؤال يُرسل إلى العيادة عن شيء على الورقة", "icon": "question"},
   {"term": "the record", "ipa": "/ˈrek.ɔːd/",
    "def": "the written history of what a patient has had before",
    "ar": "السجل", "arDef": "التاريخ المكتوب لما تناوله المريض سابقاً", "icon": "ledger"},
   {"term": "the prescriber", "ipa": "/prɪˈskraɪ.bər/",
    "def": "the person who wrote the prescription",
    "ar": "الواصف", "arDef": "الشخص الذي كتب الوصفة", "icon": "handwritten"},
   {"term": "I cannot give you a time until it is.", "ipa": "",
    "def": "the honest answer, and the hard one",
    "ar": "لا أستطيع أن أعطيك موعداً حتى يتمّ ذلك.",
    "arDef": "الجواب الصادق، وهو الصعب", "icon": "clock_late"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Looking harder at a line cannot tell you what its writer meant. Only the writer can. Meanwhile, a time you invent to be kind is a promise you have already broken.",
  "ar": "التحديق في السطر لا يخبرك بما قصده كاتبه. الكاتب وحده يستطيع. وفي الأثناء، الموعد الذي تخترعه لطفاً وعدٌ نقضته سلفاً.",
  "icon": "scale_fair"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What was the disagreement about, and who disagreed?",
    "ar": "فيمَ كان الخلاف، ومن اختلف؟"},
   {"en": "Why is it important that Rosa could see both readings?",
    "ar": "لماذا يهمّ أن روزا رأت القراءتين؟"},
   {"en": "What is the habit the text rejects, and why?",
    "ar": "ما العادة التي يرفضها النص، ولماذا؟"},
   {"en": "What can the record show, and what can it not show?",
    "ar": "ماذا يبيّن السجل، وماذا لا يبيّن؟"},
   {"en": "Give the two sentences Rosa said to the patient.",
    "ar": "اذكر الجملتين اللتين قالتهما روزا للمريضة."},
   {"en": "Why is the second sentence the only honest one?",
    "ar": "لماذا الجملة الثانية هي الصادقة الوحيدة؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Rosa told the patient she could not give a time. Many counters would have said twenty minutes to keep the peace. List what the pharmacy gains and loses from each answer, then decide which one your own counter actually gives.",
  "ar": "قالت روزا للمريضة إنها لا تستطيع تحديد موعد. وكثير من الكاونترات كانت ستقول عشرين دقيقة حفاظاً على الهدوء. اذكروا ما تكسبه الصيدلية وما تخسره من كل جواب، ثم قرّروا أيهما يقوله كاونتركم فعلاً."},
), "p2text2")
