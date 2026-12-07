# -*- coding: utf-8 -*-
"""Unit 2 · Text 1 — Recently."""
import pcommon as P

PAR = [
 P.para("counter", "Fifty minutes on a bus", "خمسون دقيقة في الحافلة", [
  ("Mr Oyelaran put a paper prescription on the counter at twenty past nine.",
   "وضع السيد أويلاران وصفة ورقية على الكاونتر في التاسعة والثلث.",
   [{"at": "prescription", "prop": "prescription", "label": "a paper prescription", "tone": "key", "term": True}]),
  ("He had come across town by bus and it had taken him fifty minutes.",
   "كان قد عبر المدينة بالحافلة واستغرق ذلك خمسين دقيقة.",
   [{"at": "fifty", "prop": "clock", "label": "fifty minutes to get here", "tone": "neutral"}]),
  ("Rosa read it in order. There is a name. There is an address. There is one item — one medicine on the paper.",
   "قرأتها روزا بالترتيب. هناك اسم. وهناك عنوان. وهناك بند واحد — دواء واحد على الورقة.",
   [{"at": "item", "prop": "medicine_box", "label": "one item · one medicine", "tone": "key", "term": True}]),
  ("There is a signature, and there is a printed name under it. There is no date anywhere on it.",
   "وهناك توقيع، وتحته اسم مطبوع. ولا يوجد تاريخ في أي مكان عليها.",
   [{"at": "no", "prop": "no_date", "label": "no date anywhere on it", "tone": "bad", "big": True}])]),

 P.para("counter", "Recently is not a date", "«مؤخراً» ليست تاريخاً", [
  ("Rosa asked him when the doctor had written it. He said, “Recently.”",
   "سألته روزا متى كتبها الطبيب. فقال: «مؤخراً».",
   [{"at": "Recently", "prop": "no_date", "label": "“recently”", "tone": "warn", "big": True}]),
  ("He was not being difficult. He was being honest, and honest is the problem.",
   "لم يكن يتعمّد الصعوبة. كان صادقاً، والصدق هو المشكلة.",
   [{"at": "honest", "icon": "handshake", "label": "honest, and still no use", "tone": "key"}]),
  ("Recently means something different to a man who sees his doctor twice a year and to a man who sees her every month.",
   "فـ«مؤخراً» تعني شيئاً مختلفاً لرجل يزور طبيبته مرتين في السنة ولرجل يزورها كل شهر.",
   [{"at": "different", "icon": "two_clocks", "label": "one word, two meanings", "tone": "warn", "big": True}]),
  ("A date says how long the paper is still good for. Without it, nobody in the pharmacy can say whether it is good at all.",
   "والتاريخ يبيّن إلى متى تبقى الورقة صالحة. وبدونه لا يستطيع أحد في الصيدلية أن يقول إن كانت صالحة أصلاً.",
   [{"at": "good", "prop": "prescription_gap", "label": "is the paper still good?", "tone": "key", "big": True}])]),

 P.para("counter", "What is there, first", "ما هو موجود، أولاً", [
  ("Rosa said what was there before she said what was not.",
   "قالت روزا ما هو موجود قبل أن تقول ما هو غير موجود.",
   [{"at": "before", "icon": "agenda", "label": "what is there, first", "tone": "good", "big": True}]),
  ("“Everything is on this except one line. There is no date on it.”",
   "«كل شيء موجود على هذه إلا سطراً واحداً. ليس عليها تاريخ».",
   [{"at": "except", "prop": "one_line_missing", "label": "everything except one line", "tone": "key", "big": True, "term": True}]),
  ("That order matters. The person hears the first sentence loudest.",
   "هذا الترتيب مهمّ. فالشخص يسمع الجملة الأولى بأعلى صوت.",
   [{"at": "loudest", "icon": "broadcast", "label": "the first sentence is heard loudest", "tone": "key"}]),
  ("“There is no date” alone sounds like a refusal. “Everything except one line” sounds like a job that is nearly done.",
   "«ليس عليها تاريخ» وحدها تبدو رفضاً. أما «كل شيء إلا سطراً واحداً» فتبدو عملاً أوشك على الانتهاء.",
   [{"at": "refusal", "prop": "stop_hand", "label": "a refusal · or a job nearly done", "tone": "warn", "big": True}])]),

 P.para("dispensary", "I am going to telephone them", "سأتصل بهم", [
  ("Then she said what she was going to do about it.",
   "ثم قالت ما ستفعله حيال ذلك.",
   [{"at": "do", "prop": "handset", "label": "and here is what happens next", "tone": "good"}]),
  ("“I am going to telephone the surgery now. Would you like to wait while I ask?”",
   "«سأتصل بالعيادة الآن. هل تودّ الانتظار ريثما أسأل؟»",
   [{"at": "telephone", "prop": "handset", "label": "I am going to telephone now", "tone": "key", "big": True, "term": True}]),
  ("He waited. The surgery answered in six minutes.",
   "انتظر. وأجابت العيادة خلال ست دقائق.",
   [{"at": "six", "prop": "clock", "label": "six minutes", "tone": "good"}]),
  ("He was on a bus home before half past ten, having been told exactly one thing he did not know when he walked in.",
   "وكان في حافلة العودة قبل العاشرة والنصف، وقد عرف شيئاً واحداً بالضبط لم يكن يعرفه حين دخل.",
   [{"at": "one", "prop": "green_cross", "label": "one new thing, and his medicine", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p2text1", unit=P.UNIT2, number="Text 1",
 title="Recently", titleAr="مؤخراً",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A man hands over a prescription with one line missing.",
    "ar": "يسلّم رجل وصفة ينقصها سطر واحد.", "icon": "invoice"},
   {"en": "He is plainly telling you the truth.",
    "ar": "ومن الواضح أنه يقول الحقيقة.", "icon": "handshake"},
   {"en": "Listen for the order Rosa says things in.",
    "ar": "انتبه للترتيب الذي تقول به روزا الأشياء.", "icon": "question"}],
  "teaser": {"en": "Everything is on this except one line.",
             "ar": "كل شيء موجود على هذه إلا سطراً واحداً."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an item", "ipa": "/ˈaɪ.təm/",
    "def": "one medicine on a prescription",
    "ar": "بند", "arDef": "دواء واحد على الوصفة", "icon": "crate"},
   {"term": "a signature", "ipa": "/ˈsɪɡ.nə.tʃər/",
    "def": "the written mark that shows who wrote the paper",
    "ar": "توقيع", "arDef": "العلامة المكتوبة التي تبيّن من كتب الورقة", "icon": "stamp_ok"},
   {"term": "complete", "ipa": "/kəmˈpliːt/",
    "def": "having nothing missing",
    "ar": "مكتمل", "arDef": "لا ينقصه شيء", "icon": "approve"},
   {"term": "a query", "ipa": "/ˈkwɪə.ri/",
    "def": "a question sent to the surgery about something on a paper",
    "ar": "استفسار", "arDef": "سؤال يُرسل إلى العيادة عن شيء على الورقة", "icon": "question"},
   {"term": "Everything is on this except one line.", "ipa": "",
    "def": "what is there, said before what is missing",
    "ar": "كل شيء موجود على هذه إلا سطراً واحداً.",
    "arDef": "ما هو موجود، يُقال قبل ما هو ناقص", "icon": "role_card"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Say what is there before you say what is missing, then say what you are going to do about it. Mr Oyelaran lost fifty minutes on a bus and nothing else.",
  "ar": "قل ما هو موجود قبل أن تقول ما هو ناقص، ثم قل ما ستفعله حياله. خسر السيد أويلاران خمسين دقيقة في الحافلة ولا شيء غير ذلك.",
  "icon": "agenda"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Rosa read on the paper? Name four things.",
    "ar": "ماذا قرأت روزا على الورقة؟ اذكر أربعة أشياء."},
   {"en": "What was missing, and what did Mr Oyelaran say?",
    "ar": "ما الذي كان ناقصاً، وماذا قال السيد أويلاران؟"},
   {"en": "Why does the text say that honest is the problem?",
    "ar": "لماذا يقول النص إن الصدق هو المشكلة؟"},
   {"en": "What does a date on a prescription tell the pharmacy?",
    "ar": "ماذا يخبر التاريخُ الصيدليةَ عن الوصفة؟"},
   {"en": "Give Rosa's sentence about the missing line. Why that order?",
    "ar": "اذكر جملة روزا عن السطر الناقص. ولماذا هذا الترتيب؟"},
   {"en": "What did Rosa say she was going to do, and how did it end?",
    "ar": "ماذا قالت روزا إنها ستفعل، وكيف انتهى الأمر؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Mr Oyelaran lost fifty minutes for a line somebody forgot to write. Whose fifty minutes were they? Decide whether the pharmacy should say anything to the surgery, and if so, who should say it and in what words.",
  "ar": "خسر السيد أويلاران خمسين دقيقة بسبب سطر نسي أحدهم كتابته. لمن كانت تلك الخمسون دقيقة؟ قرّروا إن كان على الصيدلية أن تقول شيئاً للعيادة، وإن كان كذلك فمن يقوله وبأي كلمات."},
), "p2text1")
