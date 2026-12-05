# -*- coding: utf-8 -*-
"""Unit 1 · Reading 7.3 — checking who the medicine is for."""
LESSON = {
 "id": "p1text3", "kind": "reading", "visual": "set",
 "unit": "Unit 1 · At the Counter", "number": "Text 3",
 "title": "Checking who the medicine is for", "titleAr": "التحقق من صاحب الدواء",
 "level": "CEFR A2.1",
 "course": "English for Pharmacists — At the Counter",
 "narrator": {"voice": "en-US-AvaNeural", "rate": "-6%", "look": "rana"},
 "accent": "teal", "speechScale": 0.8,

 "preview": {
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Four steps at the counter. The fourth one is the reason for the first three.",
    "ar": "أربع خطوات عند الكاونتر. والرابعة هي سبب الثلاث الأولى.", "icon": "queue"},
   {"en": "The person says the two things. You do not read them out and wait for a yes.",
    "ar": "المريض هو من يقول الشيئين. ولا تقرؤهما أنت وتنتظر «نعم».", "icon": "question"},
   {"en": "Look for how long the whole check takes.",
    "ar": "ابحث عن المدة التي يستغرقها التحقق كاملاً.", "icon": "clock_fast"}],
  "teaser": {"en": "It is the cheapest safety check in the pharmacy, and the one most often left out when the queue is long.",
             "ar": "هو أرخص تحقق أماني في الصيدلية، وأكثرها إهمالاً حين يطول الطابور."}},

 "vocab": {
  "headline": "Words to listen for", "headlineAr": "كلمات انتبه لها",
  "items": [
   {"term": "to hand over", "ipa": "/hænd ˈəʊ.vər/",
    "def": "to give the bag to the person who has come for it",
    "ar": "يُسلِّم", "arDef": "أن تعطي الكيس لمن جاء لأخذه", "icon": "handshake"},
   {"term": "an identifier", "ipa": "/aɪˈden.tɪ.faɪ.ər/",
    "def": "a fact that belongs to the patient and tells you who they are",
    "ar": "مُعرِّف", "arDef": "معلومة تخصّ المريض وتدلّ على هويته", "icon": "role_card"},
   {"term": "to compare", "ipa": "/kəmˈpeər/",
    "def": "to put two things side by side and see if they match",
    "ar": "يقارن", "arDef": "أن تضع شيئين جنباً إلى جنب وترى هل يتطابقان",
    "icon": "match_docs"},
   {"term": "to stop", "ipa": "/stɒp/",
    "def": "to go no further until the pharmacist has looked",
    "ar": "يتوقف", "arDef": "ألا تمضي أبعد حتى تنظر الصيدلانية في الأمر",
    "icon": "block_rule"},
   {"term": "the queue", "ipa": "/kjuː/",
    "def": "the line of people waiting; a long one is when checks get missed",
    "ar": "الطابور", "arDef": "صفّ المنتظرين؛ وعند طوله تُهمَل التحققات",
    "icon": "queue"}]},

 "paragraphs": [
  {"scene": "counter", "chapter": "Two things, and who says them", "chapterAr": "شيئان، ومن يقولهما",
   "lines": [
    {"en": "Guidance on handing over commonly asks for two things that belong to the patient and not to the visit. In most pharmacies these two things are the name and the date of birth.",
     "ar": "ترشدنا القواعد عند التسليم إلى طلب شيئين يخصّان المريض لا الزيارة. وفي معظم الصيدليات هما الاسم وتاريخ الميلاد.",
     "cues": [{"at": "two", "prop": "dob_card", "label": "two things that belong to the patient", "tone": "key", "big": True, "term": True}]},
    {"en": "The person says them. You do not read the bag out and wait for them to agree.",
     "ar": "المريض هو من يقولهما. ولا تقرأ أنت ما على الكيس وتنتظر موافقته.",
     "cues": [{"at": "says", "prop": "queue", "label": "the person says them", "tone": "good", "big": True}]},
    {"en": "A person who is in a hurry, or who does not hear well, will say yes to almost anything. Then the check has told you nothing at all.",
     "ar": "فالمستعجل، أو من لا يسمع جيداً، سيقول «نعم» لأي شيء تقريباً. وعندها لا يكون التحقق قد أفادك بشيء.",
     "cues": [{"at": "yes", "icon": "no_name", "label": "“yes” tells you nothing", "tone": "bad", "big": True}]}]},

  {"scene": "dispensary", "chapter": "Compare, and stop", "chapterAr": "قارِن، ثم توقّف",
   "lines": [
    {"en": "You compare the answer with the label in your hand. Not with your memory of the morning, and not with the face in front of you. Faces are not identifiers.",
     "ar": "تقارن الجواب بالبطاقة التي في يدك. لا بذاكرتك عن الصباح، ولا بالوجه أمامك. فالوجوه ليست مُعرِّفات.",
     "cues": [{"at": "compare", "prop": "bag_label", "label": "compare with the label in your hand", "tone": "key"},
              {"at": "Faces", "icon": "no_name", "label": "faces are not identifiers", "tone": "bad", "term": True}]},
    {"en": "If one of the two is different, you stop. You do not hand the bag over. You ask the pharmacist, and the pharmacist checks.",
     "ar": "إن اختلف أحد الشيئين، تتوقف. لا تسلّم الكيس. بل تسأل الصيدلانية، وهي تتحقق.",
     "cues": [{"at": "stop", "prop": "stop_hand", "label": "one is different — you stop", "tone": "bad", "big": True, "term": True}]},
    {"en": "Most of the time it is a small thing. Sometimes it is two patients with the same family name on the same shelf.",
     "ar": "في معظم الأحيان يكون أمراً بسيطاً. وأحياناً يكون مريضين يحملان اسم العائلة نفسه على الرف نفسه.",
     "cues": [{"at": "two", "prop": "two_people_same_name", "label": "two patients, one family name", "tone": "warn", "big": True}]}]},

  {"scene": "counter", "chapter": "Eight seconds", "chapterAr": "ثماني ثوانٍ",
   "lines": [
    {"en": "This takes about eight seconds. It is the cheapest safety check in the pharmacy, and it is the one most often left out when the queue is long.",
     "ar": "يستغرق هذا نحو ثماني ثوانٍ. وهو أرخص تحقق أماني في الصيدلية، وأكثرها إهمالاً حين يطول الطابور.",
     "cues": [{"at": "eight", "prop": "eight_seconds", "label": "about eight seconds", "tone": "good", "big": True, "term": True},
              {"at": "queue", "prop": "queue", "label": "left out when the queue is long", "tone": "bad"}]},
    {"en": "A person can collect for somebody else. Then the two things still belong to the patient, not to the person at the counter.",
     "ar": "قد يستلم شخصٌ لشخص آخر. وحينها يبقى الشيئان خاصّين بالمريض، لا بمن يقف عند الكاونتر.",
     "cues": [{"at": "belong", "prop": "waiting_bag", "label": "the patient's two things, not the collector's", "tone": "key"}]},
    {"en": "You ask for the patient's name and the patient's date of birth.",
     "ar": "تسأل عن اسم المريض وتاريخ ميلاده.",
     "cues": [{"at": "name", "prop": "dob_card", "label": "the patient's name and date of birth", "tone": "good"}]},
    {"en": "What must be checked, and how, is set by local law and by the pharmacy's own written rules. The two-item check above is common practice, not a rule for every country.",
     "ar": "ما يجب التحقق منه وكيفيته يحدده القانون المحلي والقواعد المكتوبة للصيدلية نفسها. والتحقق من شيئين أعلاه ممارسة شائعة، لا قاعدة في كل بلد.",
     "cues": [{"at": "law", "icon": "scale_fair", "label": "local law and your own written rules", "tone": "warn", "big": True}]}]}],

 "takeaway": {
  "en": "Let the patient say the two things, compare them with the label and not with your memory, and stop if either one is different. Eight seconds, every single handover.",
  "ar": "دع المريض يقول الشيئين، وقارنهما بالبطاقة لا بذاكرتك، وتوقّف إن اختلف أحدهما. ثماني ثوانٍ في كل عملية تسليم.",
  "icon": "shield"},

 "questions": {
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "Which two things are usually asked for at handover?",
    "ar": "ما الشيئان اللذان يُطلبان عادةً عند التسليم؟"},
   {"en": "Why must the patient say them instead of agreeing with you?",
    "ar": "لماذا يجب أن يقولهما المريض بدل أن يوافقك؟"},
   {"en": "What do you compare the answer with, and what must you not compare it with?",
    "ar": "بماذا تقارن الجواب، وبماذا يجب ألا تقارنه؟"},
   {"en": "What do you do if one of the two is different?",
    "ar": "ماذا تفعل إن اختلف أحد الشيئين؟"},
   {"en": "How long does the check take, and when is it most often skipped?",
    "ar": "كم يستغرق التحقق، ومتى يُهمَل في الغالب؟"},
   {"en": "Whose name and date of birth do you ask for when somebody collects for another person?",
    "ar": "اسم مَن وتاريخ ميلاد مَن تطلب حين يستلم شخصٌ لآخر؟"}]},

 "discussion": {
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Student A is at the counter collecting for a relative and is in a hurry. Student B does the check properly, in eight seconds, without being rude. Then run it again with the date of birth one year out, and stop.",
  "ar": "الطالب (أ) عند الكاونتر يستلم لأحد أقاربه وهو مستعجل. والطالب (ب) يُجري التحقق كما ينبغي في ثماني ثوانٍ دون فظاظة. ثم أعيدا التمثيل وتاريخ الميلاد مختلف بسنة واحدة، وتوقّفا."}}
