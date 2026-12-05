# -*- coding: utf-8 -*-
"""Unit 1 · Listening 5.3 — the surgery telephones the pharmacy."""
C = {"name": "Riverside Surgery", "role": "Receptionist", "roleAr": "موظفة الاستقبال",
     "place": "the surgery", "placeAr": "العيادة", "backdrop": "surgery",
     "side": "left", "look": "chen", "color": "#6aa9f5",
     "voice": "en-US-EmmaNeural", "rate": "-6%"}
G = {"name": "Grace", "role": "Counter assistant, Millbrook", "roleAr": "مساعدة الكاونتر، ميلبروك",
     "place": "the pharmacy", "placeAr": "الصيدلية", "backdrop": "phone_corner",
     "side": "right", "look": "rana", "color": "#2fb9a8",
     "voice": "en-US-AvaNeural", "rate": "-6%"}

D = [
 ("caller", "Hello, it is Riverside Surgery.", "مرحباً، معك عيادة ريفرسايد.", "neutral",
  [{"at": "Riverside", "prop": "handset", "label": "saying who is calling, first", "tone": "key", "big": True, "term": True}]),
 ("grace", "Good morning. Millbrook Pharmacy. Grace speaking.",
  "صباح الخير. صيدلية ميلبروك. معك غريس.", "warm",
  [{"at": "Grace", "prop": "pharmacist_badge", "label": "the place, then your name", "tone": "good", "term": True}]),
 ("caller", "Is the pharmacist free?", "هل الصيدلانية متفرغة؟", "neutral", []),
 ("grace", "She is with a patient. Can I take a message?",
  "هي مع مريض. هل آخذ رسالة؟", "warm",
  [{"at": "message", "prop": "notepad", "label": "can I take a message?", "tone": "key", "big": True, "term": True}]),
 ("caller", "Yes, please. It is about Mr Petrov.", "نعم من فضلك. بخصوص السيد بيتروف.", "neutral", []),
 ("grace", "Can you spell the family name?", "هل يمكنك تهجئة اسم العائلة؟", "neutral",
  [{"at": "spell", "prop": "spelling", "label": "can you spell it?", "tone": "key", "term": True}]),
 ("caller", "P-E-T-R-O-V. Viktor Petrov.", "ب-ي-ت-ر-و-ف. فيكتور بيتروف.", "neutral", []),
 ("grace", "Thank you. Go on.", "شكراً. تفضّلي.", "neutral", []),
 ("caller", "His prescription is coming over to you. It will be on your screen before twelve.",
  "وصفته في طريقها إليكم. وستكون على شاشتكم قبل الثانية عشرة.", "brisk",
  [{"at": "screen", "prop": "screen", "label": "on your screen before twelve", "tone": "good", "big": True}]),
 ("grace", "Before twelve. I have written that down.",
  "قبل الثانية عشرة. سجّلت ذلك.", "neutral",
  [{"at": "written", "prop": "notepad", "label": "repeating it, then writing it", "tone": "good"}]),
 ("caller", "He will come in this afternoon.", "سيأتي بعد الظهر.", "neutral", []),
 ("grace", "Shall we tell him anything?", "هل نخبره بشيء؟", "neutral", []),
 ("caller", "Yes. The doctor wants him to come back next week.",
  "نعم. الطبيب يريده أن يعود الأسبوع القادم.", "neutral", []),
 ("grace", "To the surgery, or to us?", "إلى العيادة أم إلينا؟", "brisk",
  [{"at": "surgery", "prop": "query_book", "label": "asking which, not guessing", "tone": "key", "big": True, "term": True}]),
 ("caller", "To the surgery. He can book at the desk.",
  "إلى العيادة. يمكنه الحجز عند المكتب.", "neutral", []),
 ("grace", "I will write that on the bag.", "سأكتب ذلك على الكيس.", "firm",
  [{"at": "bag", "prop": "waiting_bag", "label": "the message travels with the bag", "tone": "good", "big": True}]),
 ("caller", "Thank you. One more thing.", "شكراً. أمرٌ أخير.", "neutral", []),
 ("grace", "Yes?", "نعم؟", "neutral", []),
 ("caller", "Can you read the message back to me?",
  "هل يمكنك أن تقرئي الرسالة عليّ مرة أخرى؟", "neutral",
  [{"at": "read", "prop": "read_back", "label": "read it back", "tone": "key", "big": True, "term": True}]),
 ("grace", "Yes. Mr Petrov, prescription on the screen before twelve. He comes in this afternoon. The doctor wants him back at the surgery next week.",
  "نعم. السيد بيتروف، الوصفة على الشاشة قبل الثانية عشرة. سيأتي بعد الظهر. والطبيب يريده أن يعود إلى العيادة الأسبوع القادم.", "firm",
  [{"at": "Petrov", "prop": "notepad", "label": "name · time · what he must do", "tone": "good", "big": True}]),
 ("caller", "That is right. Thank you for reading it back.",
  "هذا صحيح. شكراً على إعادة القراءة.", "warm", []),
 ("grace", "We always do. It is quicker than being wrong.",
  "نفعل ذلك دائماً. فهو أسرع من أن نكون مخطئين.", "warm",
  [{"at": "quicker", "icon": "scale_fair", "label": "quicker than being wrong", "tone": "key", "big": True, "term": True}]),
 ("caller", "Then I will leave you to the morning.", "إذن سأترككم لصباحكم.", "warm", []),
 ("grace", "Thank you. He will have the message with his bag. Thank you for telephoning. Goodbye.",
  "شكراً. ستصله الرسالة مع كيسه. شكراً لاتصالك. مع السلامة.", "warm",
  [{"at": "bag", "prop": "bag_label", "label": "the message, with his bag", "tone": "good"}]),
 ("caller", "Goodbye.", "مع السلامة.", "warm", []),
]

LESSON = {
 "id": "p1conv3", "kind": "dialogue", "mode": "phone", "visual": "set",
 "arabicAudio": False, "speechScale": 0.8,
 "unit": "Unit 1 · At the Counter", "number": "Listening 3",
 "title": "The surgery telephones the pharmacy", "titleAr": "العيادة تتصل بالصيدلية",
 "level": "CEFR A2.1",
 "course": "English for Pharmacists — At the Counter",
 "setting": "by telephone · Riverside Surgery ↔ Millbrook Pharmacy · mid-morning",
 "settingAr": "عبر الهاتف · عيادة ريفرسايد ↔ صيدلية ميلبروك · منتصف الصباح",
 "accent": "teal",
 "narrator": {"voice": "en-US-BrianNeural", "rate": "-6%"},
 "speakers": {"caller": C, "grace": G},

 "preview": {
  "headline": "Before you listen", "headlineAr": "قبل الاستماع",
  "lines": [
   {"en": "The surgery telephones the counter. The pharmacist is with a patient.",
    "ar": "تتصل العيادة بالكاونتر. والصيدلانية مع مريض.", "icon": "phone_call"},
   {"en": "A message has to travel from one building to a bag on a shelf.",
    "ar": "على الرسالة أن تنتقل من مبنى إلى كيس على رفّ.", "icon": "email_doc"},
   {"en": "Listen for the question the caller asks at the very end.",
    "ar": "انتبه للسؤال الذي تطرحه المتصلة في النهاية تماماً.", "icon": "question"}],
  "teaser": {"en": "We always do. It is quicker than being wrong.",
             "ar": "نفعل ذلك دائماً. فهو أسرع من أن نكون مخطئين."}},

 "vocab": {
  "headline": "Useful phrases", "headlineAr": "عبارات مفيدة",
  "items": [
   {"term": "Grace speaking.", "def": "giving your own name when you answer",
    "ar": "معك غريس.", "arDef": "أن تذكر اسمك عند الردّ", "icon": "phone_call"},
   {"term": "Can I take a message?", "def": "offering to write it down for someone else",
    "ar": "هل آخذ رسالة؟", "arDef": "عرض كتابتها لشخص آخر", "icon": "email_doc"},
   {"term": "Can you spell the family name?", "def": "never guess a name you will write down",
    "ar": "هل يمكنك تهجئة اسم العائلة؟", "arDef": "لا تخمّن اسماً ستكتبه أبداً", "icon": "no_name"},
   {"term": "To the surgery, or to us?", "def": "asking which, instead of assuming",
    "ar": "إلى العيادة أم إلينا؟", "arDef": "أن تسأل أيّهما بدل الافتراض", "icon": "question"},
   {"term": "Can you read the message back?", "def": "the check that catches a wrong message",
    "ar": "هل يمكنك إعادة قراءة الرسالة؟", "arDef": "التحقق الذي يكشف الرسالة الخاطئة",
    "icon": "match_docs"}]},

 "dialogue": [{"sp": sp, "en": en, "ar": ar, "mood": mood, "cues": cues}
              for sp, en, ar, mood, cues in D],

 "takeaway": {
  "en": "Say where you are and who you are, get the name spelled, ask which when you are not sure, write it where it will be found — and read it back before you put the telephone down.",
  "ar": "قل أين أنت ومن أنت، واطلب تهجئة الاسم، واسأل «أيّهما» عند الشك، واكتبها حيث ستُوجَد — ثم أعد قراءتها قبل أن تُنهي المكالمة.",
  "icon": "phone_call"},

 "questions": {
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "Who is calling, and who answers?", "ar": "من المتصل، ومن يردّ؟"},
   {"en": "Why can the caller not speak to the pharmacist?",
    "ar": "لماذا لا تستطيع المتصلة التحدث إلى الصيدلانية؟"},
   {"en": "What does Grace ask about the family name, and why?",
    "ar": "ماذا تسأل غريس عن اسم العائلة، ولماذا؟"},
   {"en": "When will the prescription be on the screen?",
    "ar": "متى ستكون الوصفة على الشاشة؟"},
   {"en": "Where must Mr Petrov go next week, and where will the message be written?",
    "ar": "إلى أين يجب أن يذهب السيد بيتروف الأسبوع القادم، وأين ستُكتب الرسالة؟"},
   {"en": "What does the caller ask for at the end, and what does Grace say about it?",
    "ar": "ماذا تطلب المتصلة في النهاية، وماذا تقول غريس عن ذلك؟"}]},

 "discussion": {
  "headline": "Role-play", "headlineAr": "تمثيل الأدوار",
  "en": "Student A telephones with a message containing a name, a time and an instruction. Student B takes it, spells the name back, asks one clarifying question, and reads the whole message back. Then change one detail and see whether the read-back catches it.",
  "ar": "يتصل الطالب (أ) برسالة تحتوي على اسم ووقت وتعليمة. ويأخذها الطالب (ب)، ويعيد تهجئة الاسم، ويطرح سؤالاً توضيحياً واحداً، ثم يعيد قراءة الرسالة كاملة. بعد ذلك غيّرا تفصيلاً واحداً وانظرا هل تكشفه إعادة القراءة."}}
