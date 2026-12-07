# -*- coding: utf-8 -*-
"""Unit 3 · Text 3 — A change cannot travel through the patient."""
import pcommon as P

PAR = [
 P.para("counter", "He had already been told", "كان قد أُخبِر فعلاً", [
  ("Mr Oyelaran came in holding his paper and said the doctor had changed his dose on Friday.",
   "جاء السيد أويلاران ممسكاً ورقته وقال إن الطبيب غيّر جرعته يوم الجمعة.",
   [{"at": "changed", "prop": "prescription", "label": "the doctor changed it on Friday", "tone": "neutral"}]),
  ("One tablet twice a day now, not two in the morning. The paper in his hand still said two in the morning.",
   "قرص واحد مرتين يومياً الآن، لا قرصين صباحاً. والورقة في يده ما زالت تقول قرصين صباحاً.",
   [{"at": "still", "prop": "two_readings", "label": "paper says one thing, patient says another", "tone": "bad", "big": True}]),
  ("He was not confused and he was not guessing. He remembered the conversation clearly.",
   "ولم يكن مرتبكاً ولم يكن يخمّن. كان يتذكّر الحديث بوضوح.",
   [{"at": "clearly", "icon": "approve", "label": "he remembered clearly", "tone": "good"}]),
  ("He may well be right. That is not the difficulty.",
   "وقد يكون محقاً تماماً. ليست هذه هي المشكلة.",
   [{"at": "not", "icon": "question", "label": "being right is not the difficulty", "tone": "key", "big": True}])]),

 P.para("dispensary", "The channel", "القناة", [
  ("A change to a prescription travels from the surgery to the pharmacy.",
   "التغيير في الوصفة ينتقل من العيادة إلى الصيدلية.",
   [{"at": "travels", "prop": "channel_surgery", "label": "surgery → pharmacy", "tone": "key", "big": True, "term": True}]),
  ("It does not travel from the surgery to the patient to the pharmacy.",
   "ولا ينتقل من العيادة إلى المريض إلى الصيدلية.",
   [{"at": "not", "prop": "channel_surgery", "label": "not surgery → patient → pharmacy", "tone": "bad", "big": True}]),
  ("This is not because patients lie. It is because a dose is four things — the drug, the amount, how often, how long.",
   "وهذا ليس لأن المرضى يكذبون. بل لأن الجرعة أربعة أشياء — الدواء والكمية وعدد المرات والمدة.",
   [{"at": "four", "icon": "log_list", "label": "four things, all carried together", "tone": "key", "big": True}]),
  ("All four must arrive together, in writing, from the person who decided them.",
   "ويجب أن تصل الأربعة معاً، مكتوبةً، من الشخص الذي قرّرها.",
   [{"at": "writing", "prop": "prescriber_only", "label": "in writing, from the decider", "tone": "key", "big": True}])]),

 P.para("counter", "I believe you", "أنا أصدّقك", [
  ("So Rosa does not say “I cannot take your word for it.” That is true and it is unkind, and it invites an argument.",
   "فلا تقول روزا «لا أستطيع الأخذ بكلامك». فهذا صحيح وقاسٍ، ويفتح باب الجدال.",
   [{"at": "unkind", "icon": "alert_mail", "label": "true, unkind, and it starts an argument", "tone": "bad", "big": True}]),
  ("She says: “I believe you, and I still need it from them in writing.”",
   "بل تقول: «أنا أصدّقك، ومع ذلك أحتاجه منهم مكتوباً».",
   [{"at": "believe", "prop": "and_not_but", "label": "I believe you — and I still need it in writing", "tone": "key", "big": True, "term": True}]),
  ("Then the sentence that does the real work: “It is not your word I am checking. It is the channel.”",
   "ثم الجملة التي تؤدي العمل الحقيقي: «لست أتحقق من كلامك. بل من القناة».",
   [{"at": "channel", "prop": "channel_surgery", "label": "not your word · the channel", "tone": "key", "big": True}]),
  ("That moves the doubt off him and onto the paper, where it belongs.",
   "وهذا ينقل الشكّ عنه إلى الورقة، حيث ينتمي.",
   [{"at": "paper", "icon": "shield", "label": "the doubt moves to the paper", "tone": "good", "big": True}])]),

 P.para("counter", "Not nothing", "ليس لا شيء", [
  ("And she does not send him away with nothing.",
   "وهي لا تصرفه بلا شيء.",
   [{"at": "nothing", "prop": "safe_meanwhile", "label": "not away with nothing", "tone": "good", "big": True}]),
  ("The old paper is still valid, so she can dispense what it says and he can take the old dose today.",
   "فالورقة القديمة ما زالت صالحة، فتستطيع صرف ما فيها ويمكنه تناول الجرعة القديمة اليوم.",
   [{"at": "valid", "prop": "prescription", "label": "the old paper is still valid", "tone": "good"}]),
  ("One day at the old dose will not harm him, and one day with no tablets at all might.",
   "فيوم واحد على الجرعة القديمة لن يضرّه، ويوم واحد بلا أقراص إطلاقاً قد يضرّه.",
   [{"at": "might", "icon": "flag_alert", "label": "a day of none is the real risk", "tone": "warn", "big": True}]),
  ("That is the judgement: the channel stays closed, and the patient does not pay for it.",
   "هذا هو الحكم: تبقى القناة مغلقة، ولا يدفع المريض ثمن ذلك.",
   [{"at": "pay", "icon": "scale_fair", "label": "the rule holds · he does not pay for it", "tone": "key", "big": True}])]),
]

P.write(P.reading(
 id="p3text3", unit=P.UNIT3, number="Text 3",
 title="A change cannot travel through the patient", titleAr="التغيير لا ينتقل عبر المريض",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient says his dose was changed on Friday.", "ar": "مريض يقول إن جرعته تغيّرت يوم الجمعة.", "icon": "users_group"},
   {"en": "His paper still says the old dose.", "ar": "وورقته ما زالت تقول الجرعة القديمة.", "icon": "handwritten"},
   {"en": "Listen for what Rosa says she is checking.", "ar": "انتبه لما تقول روزا إنها تتحقق منه.", "icon": "question"}],
  "teaser": {"en": "It is not your word I am checking. It is the channel.",
             "ar": "لست أتحقق من كلامك. بل من القناة."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "the channel", "ipa": "/ˈtʃæn.əl/", "def": "the route a change must travel: surgery to pharmacy",
    "ar": "القناة", "arDef": "الطريق الذي يجب أن يسلكه التغيير: من العيادة إلى الصيدلية", "icon": "delegate"},
   {"term": "valid", "ipa": "/ˈvæl.ɪd/", "def": "still able to be used",
    "ar": "صالح", "arDef": "ما زال قابلاً للاستخدام", "icon": "approve"},
   {"term": "to dispense", "ipa": "/dɪˈspens/", "def": "to prepare and hand over the medicine on a paper",
    "ar": "يصرف", "arDef": "يجهّز الدواء المكتوب على الورقة ويسلّمه", "icon": "delegate"},
   {"term": "a dose", "ipa": "/dəʊs/", "def": "the drug, the amount, how often, and how long",
    "ar": "جرعة", "arDef": "الدواء والكمية وعدد المرات والمدة", "icon": "log_list"},
   {"term": "I believe you, and I still need …", "ipa": "",
    "def": "accepting the person while holding the rule",
    "ar": "أنا أصدّقك، ومع ذلك أحتاج…",
    "arDef": "قبول الشخص مع التمسك بالقاعدة", "icon": "scale_fair"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Say “I believe you, and I still need it from them in writing.” It is not his word you are checking; it is the channel. Then dispense the old paper, because a day of nothing is the bigger risk.",
  "ar": "قل: «أنا أصدّقك، ومع ذلك أحتاجه منهم مكتوباً». فأنت لا تتحقق من كلامه بل من القناة. ثم اصرف الورقة القديمة، لأن يوماً بلا دواء هو الخطر الأكبر.",
  "icon": "delegate"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What does Mr Oyelaran's paper say, and what does he say?", "ar": "ماذا تقول ورقة السيد أويلاران، وماذا يقول هو؟"},
   {"en": "Which route must a change travel, and which route must it not?", "ar": "أي طريق يجب أن يسلكه التغيير، وأي طريق لا يجوز؟"},
   {"en": "Name the four parts of a dose.", "ar": "اذكر الأجزاء الأربعة للجرعة."},
   {"en": "Why does Rosa not say “I cannot take your word for it”?", "ar": "لماذا لا تقول روزا «لا أستطيع الأخذ بكلامك»؟"},
   {"en": "What does the sentence about the channel do?", "ar": "ماذا تؤدي الجملة عن القناة؟"},
   {"en": "Why does she dispense the old paper?", "ar": "لماذا تصرف الورقة القديمة؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "A patient's memory of a consultation is evidence of something, even if it is not evidence of a dose. What is it evidence of, and what should a pharmacy do with it? Give one concrete thing you would write down.",
  "ar": "ذاكرة المريض عن الاستشارة دليل على شيء، وإن لم تكن دليلاً على جرعة. على ماذا هي دليل، وماذا تفعل الصيدلية بها؟ اذكر أمراً واحداً محدداً تكتبه."},
), "p3text3")
