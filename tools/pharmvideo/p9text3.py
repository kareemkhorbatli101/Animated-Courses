# -*- coding: utf-8 -*-
"""Unit 9 · Text 3 — Eleven items, and nobody has stopped anything since 2021."""
import pcommon as P

PAR = [
 P.para("dispensary", "A list that only grows", "قائمة لا تنمو إلّا", [
  ("Mr Oyelaran's prescription has eleven items on it. He is seventy-nine.",
   "وصفة السيد أويلاران تحتوي أحد عشر صنفاً. وهو في التاسعة والسبعين.",
   [{"at": "eleven", "prop": "eleven_items", "label": "eleven items", "tone": "bad", "big": True}]),
  ("Rosa looked back through the records. In 2018 there were five.",
   "عادت روزا إلى السجلات. في 2018 كانت خمسة.",
   [{"at": "five", "prop": "count_220", "label": "five, in 2018", "tone": "neutral", "big": True}]),
  ("Every one of the six new ones was added by somebody doing the right thing.",
   "وكل واحد من الستة الجديدة أضافه شخص يفعل الصواب.",
   [{"at": "right", "icon": "approve", "label": "each one was correct", "tone": "neutral"}]),
  ("Nobody has taken anything off the list since 2021.",
   "ولم يحذف أحد شيئاً من القائمة منذ 2021.",
   [{"at": "off", "prop": "deprescribe", "label": "nothing removed since 2021", "tone": "bad", "big": True}])]),

 P.para("dispensary", "Why nothing comes off", "لماذا لا يُحذف شيء", [
  ("Polypharmacy means taking many medicines at the same time.",
   "تعدّد الأدوية يعني تناول أدوية كثيرة في الوقت نفسه.",
   [{"at": "Polypharmacy", "prop": "eleven_items", "label": "polypharmacy", "tone": "key", "big": True, "term": True}]),
  ("Adding one is a decision somebody makes in ten minutes with a patient in front of them.",
   "وإضافة واحد قرار يتخذه أحد في عشر دقائق والمريض أمامه.",
   [{"at": "Adding", "prop": "honest_time", "label": "adding takes ten minutes", "tone": "neutral"}]),
  ("Taking one off is a decision nobody is in the room for.",
   "وحذف واحد قرار لا يحضره أحد.",
   [{"at": "nobody", "prop": "not_in_room", "label": "nobody is in the room for it", "tone": "bad", "big": True}]),
  ("So it does not get made. Not because anyone is careless — because it is nobody's ten minutes.",
   "فلا يُتخذ. ليس لأن أحداً مهمل — بل لأنه ليس عشر دقائق أحد.",
   [{"at": "nobody's", "prop": "the_gap", "label": "nobody's ten minutes", "tone": "key", "big": True}])]),

 P.para("counter", "What the pharmacy can see", "ما تستطيع الصيدلية رؤيته", [
  ("The pharmacy sees one thing the surgery does not: what is actually collected.",
   "الصيدلية ترى أمراً لا تراه العيادة: ما يُستلَم فعلاً.",
   [{"at": "collected", "prop": "on_the_shelf", "label": "what is actually collected", "tone": "key", "big": True}]),
  ("Mr Oyelaran had not collected two of the eleven for over a year.",
   "ولم يكن السيد أويلاران قد استلم اثنين من الأحد عشر لأكثر من سنة.",
   [{"at": "two", "prop": "drawer_84", "label": "two, not collected for a year", "tone": "bad", "big": True}]),
  ("That is not a suspicion. That is a record, with dates in it.",
   "وهذا ليس شكّاً. بل سجلّ، وفيه تواريخ.",
   [{"at": "record", "prop": "wall_page", "label": "a record, with dates", "tone": "good", "big": True}]),
  ("A record with dates is the only thing that gets a prescriber to look again.",
   "والسجل بتواريخ هو الشيء الوحيد الذي يدفع واصف الدواء إلى النظر مرة أخرى.",
   [{"at": "look", "prop": "deprescribe", "label": "dates get a second look", "tone": "good", "big": True}])]),

 P.para("dispensary", "Deprescribing is not refusing", "إنقاص الوصف ليس رفضاً", [
  ("Deprescribing means stopping a medicine on purpose, with a plan.",
   "إنقاص الوصف يعني إيقاف دواء عن قصد، وبخطة.",
   [{"at": "purpose", "prop": "deprescribe", "label": "stopping on purpose, with a plan", "tone": "key", "big": True, "term": True}]),
  ("It is not the pharmacy deciding. It is the pharmacy asking, with evidence.",
   "وليس قرار الصيدلية. بل سؤال الصيدلية، بدليل.",
   [{"at": "asking", "prop": "prescriber_only", "label": "asking, not deciding", "tone": "key", "big": True}]),
  ("Rosa wrote four lines: the two items, the last collection dates, and one question.",
   "كتبت روزا أربعة أسطر: الصنفان، وتاريخا آخر استلام، وسؤال واحد.",
   [{"at": "four", "prop": "name_number_action", "label": "four lines, one question", "tone": "good", "big": True}]),
  ("Nine items came back on the next prescription. He noticed, and said thank you.",
   "فعادت الوصفة التالية بتسعة أصناف. ولاحظ ذلك، وقال شكراً.",
   [{"at": "Nine", "prop": "count_220", "label": "nine, not eleven", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p9text3", unit=P.UNIT9, number="Text 3",
 title="Eleven items, and nobody has stopped anything since 2021",
 titleAr="أحد عشر صنفاً، ولم يُوقف أحد شيئاً منذ 2021",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Five items became eleven.", "ar": "خمسة أصناف صارت أحد عشر.", "icon": "three_docs"},
   {"en": "Every addition was correct.", "ar": "وكل إضافة كانت صحيحة.", "icon": "approve"},
   {"en": "Listen for what the pharmacy can see.", "ar": "انتبه لما تستطيع الصيدلية رؤيته.", "icon": "question"}],
  "teaser": {"en": "Adding one takes ten minutes. Taking one off is nobody's ten minutes.",
             "ar": "إضافة واحد تستغرق عشر دقائق. وحذف واحد ليس عشر دقائق أحد."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "polypharmacy", "ipa": "/ˌpɒl.iˈfɑː.mə.si/", "def": "taking many medicines at the same time",
    "ar": "تعدّد الأدوية", "arDef": "تناول أدوية كثيرة في وقت واحد", "icon": "three_docs"},
   {"term": "deprescribing", "ipa": "", "def": "stopping a medicine on purpose, with a plan",
    "ar": "إنقاص الوصف", "arDef": "إيقاف دواء عن قصد وبخطة", "icon": "scissors"},
   {"term": "a record", "ipa": "/ˈrek.ɔːd/", "def": "what was collected, with dates",
    "ar": "سجلّ", "arDef": "ما استُلم، مع التواريخ", "icon": "living_doc"},
   {"term": "a suspicion", "ipa": "/səˈspɪʃ.ən/", "def": "a feeling with no dates in it",
    "ar": "شكّ", "arDef": "إحساس بلا تواريخ فيه", "icon": "variance"},
   {"term": "to add to a list", "ipa": "", "def": "the easy half of the decision",
    "ar": "يضيف إلى قائمة", "arDef": "النصف السهل من القرار", "icon": "growth_arrow"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Lists grow because adding is somebody's ten minutes and stopping is nobody's. The pharmacy can see what was actually collected, and a record with dates in it is what gets a prescriber to look again.",
  "ar": "تنمو القوائم لأن الإضافة عشر دقائق لأحد، والإيقاف ليس عشر دقائق لأحد. والصيدلية ترى ما استُلم فعلاً، والسجل بتواريخ هو ما يدفع واصف الدواء إلى النظر مجدداً.",
  "icon": "scissors"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "How many items in 2018, and how many now?", "ar": "كم صنفاً في 2018، وكم الآن؟"},
   {"en": "What is polypharmacy?", "ar": "ما تعدّد الأدوية؟"},
   {"en": "Why does nothing come off the list?", "ar": "لماذا لا يُحذف شيء من القائمة؟"},
   {"en": "What can the pharmacy see that the surgery cannot?", "ar": "ما الذي تراه الصيدلية ولا تراه العيادة؟"},
   {"en": "What is the difference between a suspicion and a record?", "ar": "ما الفرق بين الشكّ والسجل؟"},
   {"en": "What did Rosa write, and what happened?", "ar": "ماذا كتبت روزا، وما الذي حدث؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write Rosa's four lines for a patient on nine items who has not collected two of them since March. Use dates. End with one question a prescriber can answer in a minute.",
  "ar": "اكتب أسطر روزا الأربعة لمريض على تسعة أصناف لم يستلم اثنين منها منذ مارس. استخدم التواريخ. واختم بسؤال واحد يستطيع واصف الدواء أن يجيبه في دقيقة."},
), "p9text3")
