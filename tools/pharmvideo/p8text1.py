# -*- coding: utf-8 -*-
"""Unit 8 · Text 1 — Since Tuesday."""
import pcommon as P

PAR = [
 P.para("counter", "On the way to the door", "في الطريق إلى الباب", [
  ("She had her bag in her hand and one foot pointed at the door.",
   "كانت حقيبتها في يدها وقدمها متجهة نحو الباب.",
   [{"at": "door", "icon": "door_open", "label": "one foot at the door", "tone": "neutral"}]),
  ("“This weather,” she said, scratching her arm. “Or the new washing powder.”",
   "قالت وهي تحكّ ذراعها: «هذا الطقس. أو مسحوق الغسيل الجديد».",
   [{"at": "scratching", "prop": "since_tuesday", "label": "mentioned as a joke", "tone": "warn", "big": True, "term": True}]),
  ("Grace asked one question. “When did it start?”",
   "سألت غرايس سؤالاً واحداً: «متى بدأ؟»",
   [{"at": "start", "prop": "since_tuesday", "label": "when did it start?", "tone": "key", "big": True}]),
  ("“Tuesday, I think.” She had collected a new medicine on the Monday.",
   "«الثلاثاء، على ما أظن». وكانت قد استلمت دواءً جديداً يوم الاثنين.",
   [{"at": "Monday", "prop": "no_date", "label": "the new medicine was Monday", "tone": "key", "big": True}])]),

 P.para("counter", "A box and an arm", "علبة وذراع", [
  ("A side effect is something a medicine does that nobody wanted it to do.",
   "العرَض الجانبي هو ما يفعله الدواء ولم يُرده أحد.",
   [{"at": "effect", "prop": "since_tuesday", "label": "a side effect", "tone": "key", "term": True}]),
  ("Patients very often do not report them, and the reason is not stubbornness.",
   "وكثيراً ما لا يبلّغ المرضى عنها، والسبب ليس العناد.",
   [{"at": "stubbornness", "icon": "question", "label": "not stubbornness", "tone": "neutral"}]),
  ("They have not connected the two things at all.",
   "فهم لم يربطوا بين الأمرين إطلاقاً.",
   [{"at": "connected", "prop": "two_readings", "label": "they have not connected them", "tone": "bad", "big": True}]),
  ("The medicine is a box in the kitchen. The rash is on an arm. Nothing joins them.",
   "الدواء علبة في المطبخ. والطفح على ذراع. ولا شيء يربطهما.",
   [{"at": "rash", "prop": "arm_cast", "label": "a box, and an arm", "tone": "warn", "big": True}])]),

 P.para("counter", "The question that cannot work", "السؤال الذي لا ينفع", [
  ("This is why the useful question is never “are you having any side effects?”",
   "لهذا فإن السؤال المفيد ليس أبداً: «هل تعانين من آثار جانبية؟»",
   [{"at": "never", "prop": "closed_question", "label": "never ask that", "tone": "bad", "big": True}]),
  ("That asks the patient to do the joining-up for you.",
   "فذلك يطلب من المريضة أن تقوم بالربط نيابةً عنك.",
   [{"at": "joining", "prop": "closed_question", "label": "it asks her to join it up", "tone": "bad"}]),
  ("If she could have done that, she would have said so at the start.",
   "ولو كانت تستطيع ذلك لقالته من البداية.",
   [{"at": "start", "icon": "variance", "label": "she would have said so", "tone": "neutral"}]),
  ("The question that works asks about time, not about cause.",
   "والسؤال الناجح يسأل عن الزمن لا عن السبب.",
   [{"at": "time", "prop": "since_tuesday", "label": "ask about time, not cause", "tone": "key", "big": True}])]),

 P.para("counter", "The word since", "كلمة «منذ»", [
  ("“Have you noticed anything different since you started them?” Anything. Different. Since.",
   "«هل لاحظتِ أيّ شيء مختلف منذ أن بدأتِ بها؟» أيّ شيء. مختلف. منذ.",
   [{"at": "since", "prop": "since_tuesday", "label": "anything · different · since", "tone": "good", "big": True}]),
  ("Since puts the medicine and the rash on the same line without claiming one caused the other.",
   "فـ«منذ» تضع الدواء والطفح على السطر نفسه دون ادّعاء أن أحدهما سبب الآخر.",
   [{"at": "claiming", "prop": "prescriber_only", "label": "not Grace's claim to make", "tone": "key", "big": True}]),
  ("Then: “When exactly did it start?” A date can be checked. “Recently” cannot.",
   "ثم: «متى بدأ بالضبط؟» فالتاريخ يمكن التحقق منه. أما «مؤخراً» فلا.",
   [{"at": "date", "prop": "no_date", "label": "a date can be checked", "tone": "good", "big": True}]),
  ("Grace did not say reaction, did not say stop, and did not guess. It took four minutes.",
   "لم تقل غرايس «تفاعل»، ولم تقل «توقّفي»، ولم تخمّن. استغرق الأمر أربع دقائق.",
   [{"at": "four", "prop": "four_minutes", "label": "four minutes", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p8text1", unit=P.UNIT8, number="Text 1",
 title="Since Tuesday", titleAr="منذ الثلاثاء",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A woman mentions a rash on her way out.", "ar": "امرأة تذكر طفحاً وهي تغادر.", "icon": "flag_alert"},
   {"en": "She blames her washing powder.", "ar": "وتُحمّل مسحوق الغسيل المسؤولية.", "icon": "variance"},
   {"en": "She started a new medicine on the Tuesday.", "ar": "وقد بدأت دواءً جديداً يوم الثلاثاء.", "icon": "calendar2"}],
  "teaser": {"en": "Have you noticed anything different since you started them?",
             "ar": "هل لاحظتِ أيّ شيء مختلف منذ أن بدأتِ بها؟"}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a side effect", "ipa": "", "def": "something a medicine does that nobody wanted",
    "ar": "عرَض جانبي", "arDef": "ما يفعله الدواء ولم يُرده أحد", "icon": "bottle_bad"},
   {"term": "to report", "ipa": "/rɪˈpɔːt/", "def": "to tell somebody about something that has happened",
    "ar": "يبلّغ", "arDef": "أن تخبر أحداً بما حدث", "icon": "alert_mail"},
   {"term": "a rash", "ipa": "/ræʃ/", "def": "red marks or spots on the skin",
    "ar": "طفح جلدي", "arDef": "علامات أو بقع حمراء على الجلد", "icon": "flag_alert"},
   {"term": "the cause", "ipa": "/kɔːz/", "def": "the thing that made something else happen",
    "ar": "السبب", "arDef": "ما جعل شيئاً آخر يحدث", "icon": "variance"},
   {"term": "since you started them", "ipa": "", "def": "time, not cause — and no claim in it",
    "ar": "منذ أن بدأتِ بها", "arDef": "زمن لا سبب — وبلا ادّعاء", "icon": "history_good"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Patients do not connect a box in the kitchen with an arm. Ask about time rather than cause — anything different since you started them — then ask for an exact date, and take it to the pharmacist.",
  "ar": "المرضى لا يربطون بين علبة في المطبخ وذراع. اسأل عن الزمن لا عن السبب — أيّ شيء مختلف منذ أن بدأت بها — ثم اطلب تاريخاً محدداً، واعرض الأمر على الصيدلاني.",
  "icon": "role_card"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "How did the rash come up, and what did she blame?", "ar": "كيف ذُكر الطفح، وبمَ ألقت اللوم؟"},
   {"en": "What two questions did Grace ask?", "ar": "ما السؤالان اللذان طرحتهما غرايس؟"},
   {"en": "Why do patients not report side effects?", "ar": "لماذا لا يبلّغ المرضى عن الأعراض الجانبية؟"},
   {"en": "Why is “are you having any side effects?” wrong?", "ar": "لماذا «هل تعانين من آثار جانبية؟» سؤال خاطئ؟"},
   {"en": "What work is the word “since” doing?", "ar": "ما الدور الذي تؤديه كلمة «منذ»؟"},
   {"en": "What did Grace not do?", "ar": "ما الذي لم تفعله غرايس؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Think of the last time a patient mentioned something at the door. What were they holding, and where were they looking? Write the one question your counter could ask thirty seconds earlier.",
  "ar": "تذكّر آخر مرة ذكر فيها مريض شيئاً عند الباب. ماذا كان يحمل، وإلى أين كان ينظر؟ اكتب السؤال الواحد الذي كان بوسع كاونترك طرحه قبل ثلاثين ثانية."},
), "p8text1")
