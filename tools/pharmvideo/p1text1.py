# -*- coding: utf-8 -*-
"""Unit 1 · Reading 7.1 — the notice in the pharmacy window."""
LESSON = {
 "id": "p1text1", "kind": "reading", "visual": "set",
 "unit": "Unit 1 · At the Counter", "number": "Text 1",
 "title": "The notice in the window", "titleAr": "اللافتة في النافذة",
 "level": "CEFR A2.1",
 "course": "English for Pharmacists — At the Counter",
 "narrator": {"voice": "en-US-AvaNeural", "rate": "-6%", "look": "rana"},
 "accent": "teal", "speechScale": 0.8,

 "preview": {
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "This is the notice a patient reads before they come in.",
    "ar": "هذه هي اللافتة التي يقرأها المريض قبل أن يدخل.", "icon": "shop"},
   {"en": "It says the hours, the waiting time, and what to bring.",
    "ar": "تذكر ساعات العمل، ومدة الانتظار، وما ينبغي إحضاره.", "icon": "schedule"},
   {"en": "Look for the reason the counter asks your name every single visit.",
    "ar": "ابحث عن سبب سؤال الكاونتر عن اسمك في كل زيارة.", "icon": "question"}],
  "teaser": {"en": "We ask every patient, every visit. It is not because we have forgotten you.",
             "ar": "نسأل كل مريض في كل زيارة. وليس ذلك لأننا نسيناك."}},

 "vocab": {
  "headline": "Words to listen for", "headlineAr": "كلمات انتبه لها",
  "items": [
   {"term": "a prescription", "ipa": "/prɪˈskrɪp.ʃən/",
    "def": "the paper from the doctor that says which medicine you may have",
    "ar": "وصفة طبية", "arDef": "الورقة من الطبيب تحدد الدواء المسموح لك به",
    "icon": "invoice"},
   {"term": "to collect", "ipa": "/kəˈlekt/",
    "def": "to come and take a medicine that is waiting for you",
    "ar": "يستلم", "arDef": "أن تأتي وتأخذ دواءً ينتظرك", "icon": "crate"},
   {"term": "the date of birth", "ipa": "/deɪt əv bɜːθ/",
    "def": "the day, month and year you were born, used to check who you are",
    "ar": "تاريخ الميلاد", "arDef": "اليوم والشهر والسنة، تُستخدم للتحقق من هويتك",
    "icon": "calendar2"},
   {"term": "the counter", "ipa": "/ˈkaʊn.tər/",
    "def": "the place in the pharmacy where you speak to the staff",
    "ar": "الكاونتر", "arDef": "المكان في الصيدلية حيث تتحدث إلى الموظفين",
    "icon": "shop"},
   {"term": "ready", "ipa": "/ˈred.i/",
    "def": "finished, checked, and waiting for you to take it away",
    "ar": "جاهز", "arDef": "مُنجَز ومُدقَّق وينتظر أن تأخذه", "icon": "approve"}]},

 "paragraphs": [
  {"scene": "shopfloor", "chapter": "Open, and how long", "chapterAr": "مواعيد العمل ومدة الانتظار",
   "lines": [
    {"en": "Welcome to Millbrook Pharmacy. We are open from nine until six, Monday to Saturday. We are closed on Sunday.",
     "ar": "أهلاً بكم في صيدلية ميلبروك. نفتح من التاسعة حتى السادسة، من الاثنين إلى السبت. ونغلق يوم الأحد.",
     "cues": [{"at": "Welcome", "prop": "notice", "label": "the notice in the window", "tone": "key", "big": True},
              {"at": "nine", "prop": "clock", "label": "nine until six · closed Sunday", "tone": "good"}]},
    {"en": "When you bring a prescription, it is usually ready in about twenty minutes. You can wait, or you can come back later the same day.",
     "ar": "عندما تُحضر وصفة طبية، تكون جاهزة عادةً خلال عشرين دقيقة تقريباً. يمكنك الانتظار، أو العودة لاحقاً في اليوم نفسه.",
     "cues": [{"at": "prescription", "prop": "prescription", "label": "a prescription", "tone": "key", "term": True},
              {"at": "twenty", "icon": "clock_fast", "label": "about twenty minutes", "tone": "good"}]},
    {"en": "If we cannot make it ready that day, we will say so, and we will say when it will be ready.",
     "ar": "وإن لم نستطع تجهيزها في ذلك اليوم، سنقول ذلك، وسنحدد متى ستكون جاهزة.",
     "cues": [{"at": "cannot", "icon": "due_date", "label": "we say so, and we say when", "tone": "warn"}]}]},

  {"scene": "counter", "chapter": "Why we ask every time", "chapterAr": "لماذا نسأل في كل مرة",
   "lines": [
    {"en": "When you arrive, please tell the person at the counter your name and your date of birth.",
     "ar": "عند وصولك، من فضلك أخبر الموظف عند الكاونتر باسمك وتاريخ ميلادك.",
     "cues": [{"at": "name", "prop": "dob_card", "label": "your name and your date of birth", "tone": "key", "big": True, "term": True}]},
    {"en": "We ask every patient, every visit. We ask because two people can have the same name. It is not because we have forgotten you.",
     "ar": "نسأل كل مريض في كل زيارة. نسأل لأن شخصين قد يحملان الاسم نفسه. وليس ذلك لأننا نسيناك.",
     "cues": [{"at": "two", "prop": "two_people_same_name", "label": "two people, one name", "tone": "warn", "big": True}]},
    {"en": "You can collect a medicine for somebody else. Please bring their name and their date of birth. We will ask you for both at the counter.",
     "ar": "يمكنك استلام دواء لشخص آخر. من فضلك أحضر اسمه وتاريخ ميلاده. وسنسألك عنهما معاً عند الكاونتر.",
     "cues": [{"at": "collect", "prop": "waiting_bag", "label": "collecting for somebody else", "tone": "key"},
              {"at": "both", "icon": "match_docs", "label": "their name, their date of birth", "tone": "good"}]}]},

  {"scene": "shopfloor", "chapter": "A quiet corner", "chapterAr": "ركن هادئ",
   "lines": [
    {"en": "Some questions need the pharmacist, not the counter. The pharmacist is here all day.",
     "ar": "بعض الأسئلة تحتاج إلى الصيدلانية لا إلى الكاونتر. والصيدلانية موجودة طوال اليوم.",
     "cues": [{"at": "pharmacist", "prop": "pharmacist_badge", "label": "the pharmacist is here all day", "tone": "good", "big": True}]},
    {"en": "If you want to talk where other people cannot hear, say so. There is a quiet corner for that.",
     "ar": "وإن أردت التحدث في مكان لا يسمعك فيه الآخرون، فقل ذلك. هناك ركن هادئ لهذا الغرض.",
     "cues": [{"at": "quiet", "prop": "chair", "label": "a quiet corner", "tone": "good"}]},
    {"en": "If you need a medicine and the pharmacy is closed, the notice on the door says which pharmacy is open late this week.",
     "ar": "وإن احتجت دواءً والصيدلية مغلقة، فاللافتة على الباب تذكر أي صيدلية تفتح متأخراً هذا الأسبوع.",
     "cues": [{"at": "closed", "prop": "doors_open", "label": "the notice on the door", "tone": "warn"}]}]},

  {"scene": "counter", "chapter": "When it is not ready", "chapterAr": "حين لا يكون جاهزاً",
   "lines": [
    {"en": "If your medicine is not ready when we said, please tell the counter.",
     "ar": "إن لم يكن دواؤك جاهزاً في الموعد الذي قلناه، فمن فضلك أخبر الكاونتر.",
     "cues": [{"at": "ready", "icon": "clock_late", "label": "not ready when we said", "tone": "bad"}]},
    {"en": "We will say what happened, and we will give you a new time with a number in it.",
     "ar": "سنقول ما الذي حدث، وسنعطيك موعداً جديداً يحتوي على رقم.",
     "cues": [{"at": "number", "prop": "clock", "label": "a new time, with a number in it", "tone": "good", "big": True, "term": True}]},
    {"en": "Thank you for your help. It keeps the counter moving, and it keeps your medicines safe.",
     "ar": "شكراً لمساعدتك. فهي تُبقي العمل في الكاونتر متحركاً، وتُبقي أدويتك آمنة.",
     "cues": [{"at": "safe", "prop": "green_cross", "label": "the counter moving, the medicines safe", "tone": "good", "big": True}]}]}],

 "takeaway": {
  "en": "A good notice answers the questions before they are asked: when we open, how long it takes, what to bring, and what we will do when something is late.",
  "ar": "اللافتة الجيدة تجيب عن الأسئلة قبل طرحها: متى نفتح، وكم يستغرق الأمر، وما الذي تُحضره، وماذا سنفعل إن تأخر شيء.",
  "icon": "agenda"},

 "questions": {
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What time does the pharmacy open, and which day is it closed?",
    "ar": "في أي ساعة تفتح الصيدلية، وفي أي يوم تُغلق؟"},
   {"en": "How long is a prescription usually?", "ar": "كم تستغرق الوصفة عادةً؟"},
   {"en": "What two things do you say at the counter?", "ar": "ما الشيئان اللذان تقولهما عند الكاونتر؟"},
   {"en": "Why does the counter ask for the date of birth every visit?",
    "ar": "لماذا يسأل الكاونتر عن تاريخ الميلاد في كل زيارة؟"},
   {"en": "What do you bring when you collect for somebody else?",
    "ar": "ما الذي تُحضره حين تستلم لشخص آخر؟"},
   {"en": "What does the pharmacy give you if your medicine is late?",
    "ar": "ماذا تعطيك الصيدلية إن تأخر دواؤك؟"}]},

 "discussion": {
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write the notice for your own pharmacy window in six lines. Student A reads it aloud; Student B is a patient who does not understand one line and asks about it. Then change the line so the question does not have to be asked.",
  "ar": "اكتب لافتة نافذة صيدليتك في ستة أسطر. يقرؤها الطالب (أ) بصوت عالٍ، والطالب (ب) مريض لا يفهم سطراً واحداً فيسأل عنه. ثم غيّر ذلك السطر حتى لا يُضطر أحد إلى السؤال."}}
