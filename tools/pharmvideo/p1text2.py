# -*- coding: utf-8 -*-
"""Unit 1 · Reading 7.2 — a waiting bag, line by line."""
LESSON = {
 "id": "p1text2", "kind": "reading", "visual": "set",
 "unit": "Unit 1 · At the Counter", "number": "Text 2",
 "title": "A waiting bag, line by line", "titleAr": "كيس الانتظار، سطراً بسطر",
 "level": "CEFR A2.1",
 "course": "English for Pharmacists — At the Counter",
 "narrator": {"voice": "en-US-AvaNeural", "rate": "-6%", "look": "rana"},
 "accent": "teal", "speechScale": 0.8,

 "preview": {
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Every bag waiting on the shelf has a label with four things on it.",
    "ar": "كل كيس ينتظر على الرف يحمل بطاقة عليها أربعة أشياء.", "icon": "role_card"},
   {"en": "Two of those lines are the ones people most often get wrong.",
    "ar": "سطران منها هما الأكثر وقوعاً في الخطأ.", "icon": "no_name"},
   {"en": "Look for why a name is better on the label than a tick.",
    "ar": "ابحث عن سبب تفضيل الاسم على علامة الصح في البطاقة.", "icon": "approve"}],
  "teaser": {"en": "A tick cannot be asked a question next week. A person can.",
             "ar": "علامة الصح لا يمكن سؤالها الأسبوع القادم. أما الشخص فيمكن."}},

 "vocab": {
  "headline": "Words to listen for", "headlineAr": "كلمات انتبه لها",
  "items": [
   {"term": "a label", "ipa": "/ˈleɪ.bəl/",
    "def": "the printed paper on the bag that says who it is for and what is inside",
    "ar": "بطاقة", "arDef": "الورقة المطبوعة على الكيس وتبيّن لمن هو وما بداخله",
    "icon": "role_card"},
   {"term": "the family name", "ipa": "/ˈfæm.əl.i neɪm/",
    "def": "the name you share with your family; the bag is filed under it",
    "ar": "اسم العائلة", "arDef": "الاسم الذي تشترك فيه مع عائلتك، ويُحفظ الكيس تحته",
    "icon": "no_name"},
   {"term": "an item", "ipa": "/ˈaɪ.təm/",
    "def": "one medicine; a bag can hold two or three items",
    "ar": "صنف", "arDef": "دواء واحد؛ وقد يحوي الكيس صنفين أو ثلاثة", "icon": "crate"},
   {"term": "to check", "ipa": "/tʃek/",
    "def": "to look at something carefully to be sure it is right",
    "ar": "يدقّق", "arDef": "أن تنظر في شيء بعناية للتأكد من صحته", "icon": "inspect"},
   {"term": "a shelf", "ipa": "/ʃelf/",
    "def": "where a finished bag waits, filed under the first letter of the family name",
    "ar": "رفّ", "arDef": "حيث ينتظر الكيس الجاهز مرتَّباً بأول حرف من اسم العائلة",
    "icon": "queue"}]},

 "paragraphs": [
  {"scene": "dispensary", "chapter": "What the label says", "chapterAr": "ماذا تقول البطاقة",
   "lines": [
    {"en": "Every bag that waits on the shelves has a label. The label says who the medicine is for, when it was made ready, what is inside, and who checked it.",
     "ar": "كل كيس ينتظر على الرفوف يحمل بطاقة. تبيّن البطاقة لمن الدواء، ومتى جُهِّز، وما بداخله، ومن دقّقه.",
     "cues": [{"at": "label", "prop": "bag_label", "label": "the four lines on the label", "tone": "key", "big": True, "term": True}]},
    {"en": "The family name and the given name go in different places. Ayse is the given name. Demir is the family name.",
     "ar": "اسم العائلة والاسم الأول يُكتبان في موضعين مختلفين. «آيشه» هو الاسم الأول، و«دمير» اسم العائلة.",
     "cues": [{"at": "family", "prop": "waiting_bag", "label": "DEMIR, Ayse", "tone": "key"}]},
    {"en": "The bag goes on the shelf under D, for Demir. If you write the names in the wrong order, the next person cannot find the bag.",
     "ar": "يوضع الكيس على الرف تحت حرف الدال، نسبةً إلى «دمير». وإن كتبت الاسمين بترتيب خاطئ، فلن يجد الشخص التالي الكيس.",
     "cues": [{"at": "shelf", "prop": "bag_shelf", "label": "filed under D, for Demir", "tone": "good", "big": True},
              {"at": "wrong", "icon": "no_name", "label": "wrong order, lost bag", "tone": "bad"}]}]},

  {"scene": "dispensary", "chapter": "The date, and the count", "chapterAr": "التاريخ والعدد",
   "lines": [
    {"en": "The date of birth is written in full: the second of May, nineteen fifty-eight.",
     "ar": "يُكتب تاريخ الميلاد كاملاً: الثاني من أيار، تسعة عشر ثمانية وخمسين.",
     "cues": [{"at": "full", "prop": "dob_card", "label": "written in full", "tone": "good", "term": True}]},
    {"en": "We do not write two slash five, because in some countries that means the fifth of February. A date in full is the same in every country.",
     "ar": "لا نكتب «٢/٥»، لأن ذلك يعني في بعض البلدان الخامس من شباط. أما التاريخ الكامل فهو نفسه في كل بلد.",
     "cues": [{"at": "countries", "kind": "compare", "term": True,
               "a": {"label": "2/5", "value": "two dates", "tone": "bad"},
               "b": {"label": "2 May 1958", "value": "one date", "tone": "good"},
               "note": "a date in full is the same everywhere"}]},
    {"en": "The label also says how many items are inside. Two items means two medicines in one bag. When you hand it over, you say that: there are two in here.",
     "ar": "وتبيّن البطاقة أيضاً كم صنفاً بالداخل. «صنفان» يعني دواءين في كيس واحد. وعند التسليم تقول ذلك: يوجد اثنان هنا.",
     "cues": [{"at": "items", "prop": "medicine_box", "label": "two items, one bag", "tone": "key"}]}]},

  {"scene": "dispensary", "chapter": "A name, not a tick", "chapterAr": "اسم لا علامة",
   "lines": [
    {"en": "Last comes the name of the person who checked the bag. A name, not a tick.",
     "ar": "وأخيراً يأتي اسم الشخص الذي دقّق الكيس. اسمٌ لا علامة صح.",
     "cues": [{"at": "tick", "prop": "tick_vs_name", "label": "a name, not a tick", "tone": "key", "big": True, "term": True}]},
    {"en": "A tick cannot be asked a question next week. A person can.",
     "ar": "علامة الصح لا يمكن سؤالها الأسبوع القادم. أما الشخص فيمكن.",
     "cues": [{"at": "person", "prop": "pharmacist_badge", "label": "a person can be asked", "tone": "good", "big": True}]},
    {"en": "Write the label when you close the bag, not at the end of the day. You will not remember the morning bags in the evening, and the label is the only thing that will.",
     "ar": "اكتب البطاقة حين تُغلق الكيس، لا في آخر اليوم. فلن تتذكر أكياس الصباح في المساء، والبطاقة وحدها هي التي ستتذكر.",
     "cues": [{"at": "close", "prop": "clock", "label": "write it when you close the bag", "tone": "good"},
              {"at": "remember", "icon": "no_edit", "label": "the label remembers; you will not", "tone": "warn"}]}]},

  {"scene": "counter", "chapter": "Write what is true", "chapterAr": "اكتب ما هو صحيح",
   "lines": [
    {"en": "One more rule. Write what is true, not what you hope.",
     "ar": "قاعدة أخيرة. اكتب ما هو صحيح، لا ما ترجوه.",
     "cues": [{"at": "true", "icon": "scale_fair", "label": "what is true, not what you hope", "tone": "key", "big": True, "term": True}]},
    {"en": "Ready on Friday is a line you can only write when Friday is sure.",
     "ar": "«جاهز يوم الجمعة» سطر لا تكتبه إلا حين تكون الجمعة مؤكَّدة.",
     "cues": [{"at": "Friday", "prop": "notepad", "label": "only when Friday is sure", "tone": "warn", "big": True}]}]}],

 "takeaway": {
  "en": "The label is the only part of the bag that can speak when you are not there. Write it while the bag is in your hand, in full, with your name on it.",
  "ar": "البطاقة هي الجزء الوحيد من الكيس الذي يتكلم حين لا تكون موجوداً. اكتبها والكيس في يدك، كاملةً، وعليها اسمك.",
  "icon": "role_card"},

 "questions": {
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What four things does a bag label say?", "ar": "ما الأشياء الأربعة التي تذكرها بطاقة الكيس؟"},
   {"en": "Which shelf does Ayse Demir's bag go on, and why?",
    "ar": "على أي رف يوضع كيس آيشه دمير، ولماذا؟"},
   {"en": "Why is the date of birth written in full?", "ar": "لماذا يُكتب تاريخ الميلاد كاملاً؟"},
   {"en": "What does 'two items' mean, and what do you say at the handover?",
    "ar": "ماذا يعني «صنفان»، وماذا تقول عند التسليم؟"},
   {"en": "Why is a name better than a tick?", "ar": "لماذا الاسم أفضل من علامة الصح؟"},
   {"en": "When should the label be written, and why not later?",
    "ar": "متى ينبغي كتابة البطاقة، ولماذا ليس لاحقاً؟"}]},

 "discussion": {
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Student A reads out a bag label with one thing wrong in it. Student B says which line is wrong, why it matters, and how to write it correctly. Then swap, with a different mistake.",
  "ar": "يقرأ الطالب (أ) بطاقة كيس فيها خطأ واحد. ويقول الطالب (ب) أي سطر خاطئ، ولماذا يهم، وكيف يُكتب بشكل صحيح. ثم تبادلا الأدوار بخطأ مختلف."}}
