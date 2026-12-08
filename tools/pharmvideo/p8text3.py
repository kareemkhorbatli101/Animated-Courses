# -*- coding: utf-8 -*-
"""Unit 8 · Text 3 — Nobody wrote it down."""
import pcommon as P

PAR = [
 P.para("staff_room", "Three patients, by accident", "ثلاث مريضات، بالصدفة", [
  ("It came out at a staff meeting, by accident, in the way these things do.",
   "ظهر الأمر في اجتماع للموظفين، بالصدفة، كما تظهر هذه الأمور عادةً.",
   [{"at": "accident", "prop": "six_line_brief", "label": "it came out by accident", "tone": "neutral"}]),
  ("Petra mentioned a patient who had felt dizzy on a new medicine.",
   "ذكرت بيترا مريضة شعرت بدوار مع دواء جديد.",
   [{"at": "dizzy", "prop": "suspected_card", "label": "one dizzy patient", "tone": "warn", "term": True}]),
  ("Grace said that was funny, because hers had too. Samir had had one in September.",
   "قالت غرايس إن هذا غريب، فمريضتها أيضاً. وكان لدى سمير واحدة في سبتمبر.",
   [{"at": "funny", "prop": "two_readings", "label": "“mine did that too”", "tone": "key", "big": True}]),
  ("Three patients. And nothing written down anywhere, by anybody.",
   "ثلاث مريضات. ولا شيء مكتوب في أيّ مكان، من أيّ أحد.",
   [{"at": "nothing", "prop": "blank_name", "label": "nothing written anywhere", "tone": "bad", "big": True}])]),

 P.para("dispensary", "Why nobody sends it", "لماذا لا يرسلها أحد", [
  ("A suspected adverse reaction is harm a medicine may have caused.",
   "التفاعل الضارّ المشتبه به هو ضرر ربما سبّبه دواء.",
   [{"at": "suspected", "prop": "suspected_card", "label": "a suspected reaction", "tone": "key", "big": True}]),
  ("Most countries have a scheme — a short form that anybody may send, including the patient.",
   "ومعظم البلدان لديها نظام — استمارة قصيرة يجوز لأيّ أحد إرسالها، بمن فيهم المريض.",
   [{"at": "form", "prop": "tick_form", "label": "a short form, anybody may send", "tone": "good"}]),
  ("The first reason nobody sends it is that it feels like an accusation.",
   "والسبب الأول لعدم إرسالها هو أنها تبدو اتهاماً.",
   [{"at": "accusation", "icon": "flag_alert", "label": "it feels like an accusation", "tone": "bad", "big": True}]),
  ("It is not. The word in the name is suspected. You are saying it might have.",
   "وهي ليست كذلك. فالكلمة في الاسم هي «مشتبه به». أنت تقول إنه ربما فعل.",
   [{"at": "might", "prop": "suspected_card", "label": "might have, not did", "tone": "key", "big": True}])]),

 P.para("dispensary", "Not being sure is the point", "عدم اليقين هو المقصد", [
  ("The second reason is the one people do not admit: you are not sure.",
   "والسبب الثاني هو ما لا يعترف به الناس: أنك لست متأكداً.",
   [{"at": "sure", "prop": "a_while", "label": "you are not sure", "tone": "warn", "big": True}]),
  ("Being unsure feels like a reason to say nothing. It is the whole purpose of the scheme.",
   "وعدم اليقين يبدو سبباً للصمت. وهو في الحقيقة كلّ الغرض من النظام.",
   [{"at": "purpose", "prop": "suspected_card", "label": "unsure is the point", "tone": "key", "big": True}]),
  ("One dizzy patient is a story. Four hundred dizzy patients is a safety signal.",
   "مريضة واحدة بدوار حكاية. وأربعمئة مريض بدوار إشارة سلامة.",
   [{"at": "signal", "prop": "count_220", "label": "one is a story, four hundred is a signal", "tone": "key", "big": True}]),
  ("The only way from one to the other is for people who are not sure to send it anyway.",
   "والسبيل الوحيد من الأولى إلى الثانية هو أن يرسلها غير المتأكدين رغم ذلك.",
   [{"at": "anyway", "icon": "approve", "label": "send it anyway", "tone": "good"}])]),

 P.para("staff_room", "A board by the kettle", "لوح بجانب الغلّاية", [
  ("The third reason is that it takes ten minutes and the shop is busy, which is true.",
   "والسبب الثالث أنها تستغرق عشر دقائق والمتجر مزدحم، وهذا صحيح.",
   [{"at": "busy", "prop": "queue", "label": "ten minutes, and the shop is busy", "tone": "warn"}]),
  ("Rosa changed one thing. Not a policy — a habit.",
   "غيّرت روزا أمراً واحداً. ليس سياسة — بل عادة.",
   [{"at": "habit", "prop": "wall_page", "label": "a habit, not a policy", "tone": "key", "big": True}]),
  ("Anybody who says “mine did that too” writes the initials on the board by the kettle.",
   "فمن يقول «ومريضتي أيضاً» يكتب الأحرف الأولى على اللوح بجانب الغلّاية.",
   [{"at": "initials", "prop": "wall_page", "label": "initials on the board", "tone": "good", "big": True}]),
  ("By Christmas there were nine. One changed what four people were taking.",
   "وبحلول عيد الميلاد كانت تسعاً. وواحدة منها غيّرت ما كان يتناوله أربعة أشخاص.",
   [{"at": "nine", "prop": "count_220", "label": "nine by Christmas", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p8text3", unit=P.UNIT8, number="Text 3",
 title="Nobody wrote it down", titleAr="لم يكتبها أحد",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Three people had seen the same thing.", "ar": "ثلاثة أشخاص رأوا الأمر نفسه.", "icon": "users_group"},
   {"en": "None of them had written anything.", "ar": "ولم يكتب أيّ منهم شيئاً.", "icon": "no_stamp"},
   {"en": "Listen for the three reasons.", "ar": "انتبه للأسباب الثلاثة.", "icon": "question"}],
  "teaser": {"en": "One dizzy patient is a story. Four hundred is a safety signal.",
             "ar": "مريضة واحدة بدوار حكاية. وأربعمئة إشارة سلامة."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a suspected adverse reaction", "ipa": "", "def": "harm a medicine may have caused",
    "ar": "تفاعل ضارّ مشتبه به", "arDef": "ضرر ربما سبّبه دواء", "icon": "bottle_bad"},
   {"term": "a safety signal", "ipa": "", "def": "a sign of danger seen across many patients",
    "ar": "إشارة سلامة", "arDef": "علامة خطر تُرى عبر مرضى كثيرين", "icon": "flag_alert"},
   {"term": "an accusation", "ipa": "/ˌæk.jʊˈzeɪ.ʃən/", "def": "saying somebody did something wrong",
    "ar": "اتهام", "arDef": "القول إن أحداً أخطأ", "icon": "block_rule"},
   {"term": "a habit", "ipa": "/ˈhæb.ɪt/", "def": "a thing people do regularly without deciding to",
    "ar": "عادة", "arDef": "ما يفعله الناس بانتظام دون قرار", "icon": "history_good"},
   {"term": "Mine did that too.", "ipa": "", "def": "the sentence that starts a pattern",
    "ar": "ومريضتي أيضاً.", "arDef": "الجملة التي تبدأ نمطاً", "icon": "duplicate"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Nobody reports a suspected reaction because it feels like an accusation, because they are not sure, and because the shop is busy. Being unsure is the whole point: one is a story, four hundred is a signal.",
  "ar": "لا يبلّغ أحد عن تفاعل مشتبه به لأنه يبدو اتهاماً، ولأنه غير متأكد، ولأن المتجر مزدحم. وعدم اليقين هو كل المقصد: واحدة حكاية، وأربعمئة إشارة.",
  "icon": "log_list"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "How did it come out?", "ar": "كيف ظهر الأمر؟"},
   {"en": "What is a suspected adverse reaction, and who may report one?", "ar": "ما التفاعل الضارّ المشتبه به، ومن يجوز له التبليغ؟"},
   {"en": "Give the three reasons nobody sends it.", "ar": "اذكر الأسباب الثلاثة لعدم إرسالها."},
   {"en": "What does the word “suspected” mean here?", "ar": "ماذا تعني كلمة «مشتبه به» هنا؟"},
   {"en": "Why is being unsure not a reason to stay quiet?", "ar": "لماذا عدم اليقين ليس سبباً للصمت؟"},
   {"en": "What did Rosa change, and what came of it?", "ar": "ماذا غيّرت روزا، وما الذي نتج عن ذلك؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "How would three people in your pharmacy find out they had each seen the same thing? Design the cheapest possible way, and say who looks at it and on which day.",
  "ar": "كيف يكتشف ثلاثة أشخاص في صيدليتك أن كلاً منهم رأى الأمر نفسه؟ صمّم أرخص طريقة ممكنة، وحدّد من ينظر فيها وفي أيّ يوم."},
), "p8text3")
