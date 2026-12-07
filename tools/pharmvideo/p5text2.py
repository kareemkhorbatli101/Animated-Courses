# -*- coding: utf-8 -*-
"""Unit 5 · Text 2 — The words are my job, not yours."""
import pcommon as P

PAR = [
 P.para("counter", "Take it on an empty stomach", "تناوله على معدة فارغة", [
  ("Petra handed over a box and said, “Take it on an empty stomach, and avoid grapefruit.”",
   "سلّمت بيترا علبة وقالت: «تناوله على معدة فارغة، وتجنّب الجريب فروت».",
   [{"at": "empty", "prop": "words_my_job", "label": "take it on an empty stomach", "tone": "warn", "big": True}]),
  ("Every word of that is correct. It is printed on the box in those words.",
   "كل كلمة فيها صحيحة. وهي مطبوعة على العلبة بهذه الكلمات.",
   [{"at": "printed", "icon": "stamp_ok", "label": "correct, and printed", "tone": "neutral"}]),
  ("The patient nodded and went home and took it with his breakfast for eleven days.",
   "أومأ المريض وذهب إلى بيته وتناوله مع فطوره أحد عشر يوماً.",
   [{"at": "breakfast", "icon": "flag_alert", "label": "with breakfast, for eleven days", "tone": "bad", "big": True}]),
  ("He did not think breakfast was food. He thought food meant a meal.",
   "فلم يحسب الفطور طعاماً. وحسب أن الطعام يعني وجبة.",
   [{"at": "meal", "prop": "two_readings", "label": "food meant a meal to him", "tone": "bad", "big": True}])]),

 P.para("dispensary", "Whose job the words are", "لمن تُعدّ الكلمات", [
  ("There is a sentence that ends every argument about this, and Rosa says it to new staff on the first day.",
   "هناك جملة تحسم كل جدال في هذا، وتقولها روزا للموظفين الجدد في اليوم الأول.",
   [{"at": "sentence", "prop": "words_my_job", "label": "the sentence for the first day", "tone": "key", "term": True}]),
  ("“The words are my job, not the patient's.”",
   "«الكلمات عملي، لا عمل المريض».",
   [{"at": "my", "prop": "words_my_job", "label": "the words are my job", "tone": "key", "big": True}]),
  ("If he misunderstands empty stomach, that is not his failure of vocabulary. It is my choice of phrase.",
   "فإن أخطأ فهم «معدة فارغة» فليس ذلك فشلاً في مفرداته. بل خيار في عبارتي.",
   [{"at": "choice", "icon": "scale_fair", "label": "my phrase, not his vocabulary", "tone": "key", "big": True}]),
  ("The box may say empty stomach. I am not a box.",
   "قد تقول العلبة «معدة فارغة». وأنا لست علبة.",
   [{"at": "box", "icon": "pouch", "label": "I am not a box", "tone": "key", "big": True}])]),

 P.para("counter", "An hour before you eat", "ساعة قبل أن تأكل", [
  ("So the counter words are different from the box words, deliberately.",
   "فكلمات الكاونتر تختلف عن كلمات العلبة، عن قصد.",
   [{"at": "different", "prop": "plain_words", "label": "counter words ≠ box words", "tone": "key", "big": True}]),
  ("Not “on an empty stomach” but “an hour before you eat anything at all, including tea with milk in it”.",
   "لا «على معدة فارغة» بل «ساعة قبل أن تأكل أي شيء إطلاقاً، بما في ذلك الشاي بالحليب».",
   [{"at": "hour", "prop": "plain_words", "label": "an hour before you eat anything", "tone": "good", "big": True}]),
  ("Not “avoid grapefruit” but “no grapefruit and no grapefruit juice, not even a small glass”.",
   "ولا «تجنّب الجريب فروت» بل «لا جريب فروت ولا عصير جريب فروت، ولا كأس صغير».",
   [{"at": "juice", "prop": "plain_words", "label": "and no juice either", "tone": "good"}]),
  ("Longer, plainer, and it closes the two doors a patient walks through without noticing.",
   "أطول وأبسط، وتُغلق البابين الذين يمرّ المريض منهما دون أن يلاحظ.",
   [{"at": "doors", "icon": "door_open", "label": "two doors, closed", "tone": "key", "big": True}])]),

 P.para("counter", "Tell me when you will take it", "قل لي متى ستتناوله", [
  ("And one question at the end, which is the only test there is.",
   "وسؤال واحد في النهاية، وهو الاختبار الوحيد الموجود.",
   [{"at": "test", "prop": "read_together", "label": "the only test there is", "tone": "key"}]),
  ("Not “is that clear?” — nobody has ever answered no to that in the history of pharmacy.",
   "لا «هل هذا واضح؟» — فلم يُجب أحد بـ«لا» على ذلك في تاريخ الصيدلة.",
   [{"at": "clear", "prop": "yes_i_know", "label": "nobody answers no to that", "tone": "bad", "big": True}]),
  ("But: “Tell me when you are going to take tomorrow's one.”",
   "بل: «قل لي متى ستتناول قرص الغد».",
   [{"at": "Tell", "prop": "words_my_job", "label": "tell me when you will take it", "tone": "key", "big": True, "term": True}]),
  ("Eleven days of breakfast would have been caught in the first four seconds by that one question.",
   "لكان ذلك السؤال الواحد كشف أحد عشر يوماً من الفطور في أول أربع ثوانٍ.",
   [{"at": "four", "prop": "four_sec_wait", "label": "four seconds, eleven days saved", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p5text2", unit=P.UNIT5, number="Text 2",
 title="The words are my job, not yours", titleAr="الكلمات عملي، لا عملك",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient is told to take it on an empty stomach.", "ar": "يُقال لمريض أن يتناوله على معدة فارغة.", "icon": "pouch"},
   {"en": "He takes it with breakfast for eleven days.", "ar": "فيتناوله مع فطوره أحد عشر يوماً.", "icon": "flag_alert"},
   {"en": "Listen for the question that would have caught it.", "ar": "انتبه للسؤال الذي كان سيكشف ذلك.", "icon": "question"}],
  "teaser": {"en": "The box may say empty stomach. I am not a box.",
             "ar": "قد تقول العلبة «معدة فارغة». وأنا لست علبة."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "on an empty stomach", "ipa": "", "def": "with no food inside you — but patients read it narrowly",
    "ar": "على معدة فارغة", "arDef": "بلا طعام في جوفك — لكن المرضى يقرؤونها بضيق", "icon": "pouch"},
   {"term": "to avoid", "ipa": "/əˈvɔɪd/", "def": "to keep away from completely",
    "ar": "يتجنّب", "arDef": "أن يبتعد عنه تماماً", "icon": "block_rule"},
   {"term": "deliberately", "ipa": "/dɪˈlɪb.ər.ət.li/", "def": "on purpose, not by accident",
    "ar": "عن قصد", "arDef": "بإرادة لا بالخطأ", "icon": "approve"},
   {"term": "plain words", "ipa": "", "def": "longer, simpler wording chosen for the person in front of you",
    "ar": "كلمات بسيطة", "arDef": "صياغة أطول وأبسط تُختار لمن أمامك", "icon": "handwritten"},
   {"term": "Tell me when you are going to take it.", "ipa": "",
    "def": "a test of understanding that cannot be passed by nodding",
    "ar": "قل لي متى ستتناوله.",
    "arDef": "اختبار فهم لا يُجتاز بالإيماء", "icon": "question"}]},
 paragraphs=PAR,
 takeaway={
  "en": "The words are your job, not the patient's. Say an hour before you eat anything at all, not on an empty stomach — and never ask “is that clear?”. Ask when he is going to take tomorrow's one.",
  "ar": "الكلمات عملك لا عمل المريض. قل «ساعة قبل أن تأكل أي شيء إطلاقاً» لا «على معدة فارغة» — ولا تسأل أبداً «هل هذا واضح؟». اسأل متى سيتناول قرص الغد.",
  "icon": "handwritten"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Petra say, and was it correct?", "ar": "ماذا قالت بيترا، وهل كان صحيحاً؟"},
   {"en": "What did the patient do for eleven days, and why?", "ar": "ماذا فعل المريض أحد عشر يوماً، ولماذا؟"},
   {"en": "What sentence does Rosa tell new staff?", "ar": "ما الجملة التي تقولها روزا للموظفين الجدد؟"},
   {"en": "Rewrite “avoid grapefruit” in counter words.", "ar": "أعد كتابة «تجنّب الجريب فروت» بكلمات الكاونتر."},
   {"en": "Why is “is that clear?” useless?", "ar": "لماذا تُعدّ «هل هذا واضح؟» بلا فائدة؟"},
   {"en": "What question should be asked instead?", "ar": "ما السؤال الذي يجب أن يُسأل بدلاً منها؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Take four phrases straight off boxes in your shop and rewrite each in counter words. Then read your version to a partner who must find one door you left open.",
  "ar": "خذوا أربع عبارات من علب متجركم مباشرةً وأعيدوا كتابة كل واحدة بكلمات الكاونتر. ثم اقرؤوا نسختكم على زميل عليه أن يجد باباً واحداً تركتموه مفتوحاً."},
), "p5text2")
