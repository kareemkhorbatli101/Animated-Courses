# -*- coding: utf-8 -*-
"""Unit 7 · Text 3 — Never send anybody anywhere you have not telephoned."""
import pcommon as P

PAR = [
 P.para("counter", "The most natural sentence in the trade", "أكثر الجمل تلقائية في المهنة", [
  ("It is the most natural sentence in the trade and it is close to useless: “You could try the one by the station.”",
   "إنها أكثر الجمل تلقائية في المهنة وهي شبه عديمة النفع: «يمكنك أن تجرّب التي عند المحطة».",
   [{"at": "useless", "prop": "ring_first", "label": "“try the one by the station”", "tone": "bad", "big": True, "term": True}]),
  ("It sounds helpful. It costs the person who says it nothing at all.",
   "تبدو مفيدة. ولا تكلّف قائلها شيئاً إطلاقاً.",
   [{"at": "nothing", "icon": "cash_tight", "label": "it costs the speaker nothing", "tone": "warn"}]),
  ("It costs the person who hears it twenty minutes, a parking space, and often the same answer.",
   "لكنها تكلّف سامعها عشرين دقيقة، وموقف سيارة، وغالباً الجواب نفسه.",
   [{"at": "twenty", "prop": "taxi_meter", "label": "twenty minutes and a parking space", "tone": "bad", "big": True}]),
  ("A man came in on a Friday evening with a child in the car. Grace said try the station.",
   "جاء رجل مساء جمعة وطفله في السيارة. فقالت غرايس: جرّب المحطة.",
   [{"at": "child", "icon": "clock_late", "label": "a child in the car", "tone": "warn"}])]),

 P.para("counter", "They sent him back", "أعادوه من حيث أتى", [
  ("They did not have it either. They told him to try Millbrook.",
   "لم تكن لديهم هي الأخرى. فقالوا له: جرّب ميلبروك.",
   [{"at": "Millbrook", "icon": "restart", "label": "they sent him back to us", "tone": "bad", "big": True}]),
  ("The rule is one line long: never send anybody anywhere you have not telephoned.",
   "القاعدة سطر واحد: لا ترسل أحداً إلى مكان لم تتصل به.",
   [{"at": "never", "prop": "ring_first", "label": "never send where you have not rung", "tone": "key", "big": True}]),
  ("Ringing takes ninety seconds. You ask one question — have you got this, in this strength, now.",
   "الاتصال يستغرق تسعين ثانية. تسأل سؤالاً واحداً: هل لديكم هذه، بهذه القوة، الآن.",
   [{"at": "ninety", "prop": "ninety_seconds", "label": "ninety seconds, one question", "tone": "good", "big": True}]),
  ("You get one of two answers, and both are worth more than a guess.",
   "وتحصل على أحد جوابين، وكلاهما أثمن من تخمين.",
   [{"at": "guess", "icon": "scale_fair", "label": "both beat a guess", "tone": "good"}])]),

 P.para("phone_corner", "A name, a number, an action, a deadline", "اسم ورقم وإجراء وموعد", [
  ("If the answer is yes, you do not say “they have it”.",
   "إن كان الجواب نعم، فلا تقل «لديهم منها».",
   [{"at": "have", "prop": "name_number_action", "label": "do not say “they have it”", "tone": "warn", "big": True, "term": True}]),
  ("You say: I have spoken to Ayesha at the station branch, she has two boxes.",
   "بل تقول: تحدثت إلى عائشة في فرع المحطة، لديها علبتان.",
   [{"at": "Ayesha", "prop": "name_number_action", "label": "a name and a number", "tone": "good", "big": True}]),
  ("She is putting one behind the counter in your name, and she closes at seven.",
   "وهي تضع واحدة خلف الكاونتر باسمك، وتغلق في السابعة.",
   [{"at": "closes", "prop": "honest_time", "label": "an action and a deadline", "tone": "good", "big": True}]),
  ("Now the journey is a certainty rather than a hope.",
   "الآن صارت الرحلة يقيناً لا أملاً.",
   [{"at": "certainty", "prop": "on_the_shelf", "label": "a certainty, not a hope", "tone": "key", "big": True, "term": True}])]),

 P.para("phone_corner", "A medicine, not a patient", "دواء، لا مريض", [
  ("There is one thing you must not do on that call, and it is easy to do by accident.",
   "وهناك أمر واحد يجب ألا تفعله في تلك المكالمة، ومن السهل فعله سهواً.",
   [{"at": "accident", "icon": "flag_alert", "label": "easy to do by accident", "tone": "warn"}]),
  ("You are asking about a medicine, not about a patient.",
   "أنت تسأل عن دواء، لا عن مريض.",
   [{"at": "medicine", "prop": "channel_surgery", "label": "a medicine, not a patient", "tone": "key", "big": True}]),
  ("The other pharmacy does not need his name, or what it is for, or anything else about him.",
   "الصيدلية الأخرى لا تحتاج اسمه، ولا الغرض منه، ولا أيّ شيء آخر عنه.",
   [{"at": "name", "prop": "blank_name", "label": "no name, nothing about him", "tone": "key", "big": True}]),
  ("Grace rang two branches. The father drove once, to the right place, and was home before bedtime.",
   "اتصلت غرايس بفرعين. فقاد الأب مرة واحدة إلى المكان الصحيح، وعاد قبل موعد نوم الطفل.",
   [{"at": "once", "icon": "approve", "label": "one journey, the right place", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p7text3", unit=P.UNIT7, number="Text 3",
 title="Never send anybody anywhere you have not telephoned", titleAr="لا ترسل أحداً إلى مكان لم تتصل به",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A father has a child in the car.", "ar": "أب وطفله في السيارة.", "icon": "lorry"},
   {"en": "He is told to try the pharmacy by the station.", "ar": "يُقال له: جرّب الصيدلية عند المحطة.", "icon": "shop"},
   {"en": "Nobody rings the pharmacy by the station.", "ar": "ولا أحد يتصل بالصيدلية عند المحطة.", "icon": "phone_off"}],
  "teaser": {"en": "I have spoken to Ayesha. She has two boxes, and she closes at seven.",
             "ar": "تحدثت إلى عائشة. لديها علبتان، وتغلق في السابعة."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a branch", "ipa": "/brɑːntʃ/", "def": "another shop of the same pharmacy",
    "ar": "فرع", "arDef": "متجر آخر للصيدلية نفسها", "icon": "shop"},
   {"term": "a deadline", "ipa": "/ˈded.laɪn/", "def": "a fixed time by which something must happen",
    "ar": "موعد نهائي", "arDef": "وقت محدد يجب أن يحدث الأمر قبله", "icon": "due_date"},
   {"term": "sharing", "ipa": "/ˈʃeə.rɪŋ/", "def": "saying something about a patient to somebody else",
    "ar": "إفشاء", "arDef": "قول شيء عن مريض لشخص آخر", "icon": "no_name"},
   {"term": "a certainty", "ipa": "/ˈsɜː.tən.ti/", "def": "a thing that is certain rather than hoped for",
    "ar": "يقين", "arDef": "أمر مؤكد لا مأمول", "icon": "approve"},
   {"term": "Have you got this, now?", "ipa": "", "def": "the one question the call is for",
    "ar": "هل لديكم هذه الآن؟", "arDef": "السؤال الوحيد الذي من أجله المكالمة", "icon": "phone_call"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Never send anybody anywhere you have not telephoned. Ninety seconds buys a name, a number, an action and a deadline — and the call is about a medicine, never about the patient.",
  "ar": "لا ترسل أحداً إلى مكان لم تتصل به. تسعون ثانية تشتري اسماً ورقماً وإجراءً وموعداً — والمكالمة عن دواء، لا عن المريض أبداً.",
  "icon": "phone_call"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "Why is “try the one by the station” close to useless?", "ar": "لماذا «جرّب التي عند المحطة» شبه عديمة النفع؟"},
   {"en": "What happened to the father?", "ar": "ماذا حدث للأب؟"},
   {"en": "State the rule and say how long it takes.", "ar": "اذكر القاعدة وكم تستغرق."},
   {"en": "What four things must the sentence contain?", "ar": "ما الأمور الأربعة التي يجب أن تتضمنها الجملة؟"},
   {"en": "What have you gained when the answer is no?", "ar": "ماذا كسبت إن كان الجواب لا؟"},
   {"en": "What must you not say on the telephone?", "ar": "ما الذي يجب ألا تقوله على الهاتف؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write the one question and the one sentence your pharmacy would use on that call. Take out of them everything that is about the patient rather than the medicine.",
  "ar": "اكتب السؤال الواحد والجملة الواحدة اللذين ستستعملهما صيدليتك في تلك المكالمة. واحذف منهما كل ما يتعلق بالمريض لا بالدواء."},
), "p7text3")
