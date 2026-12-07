# -*- coding: utf-8 -*-
"""Unit 5 · Text 1 — Yes, yes, I know."""
import pcommon as P

PAR = [
 P.para("counter", "Three words that close a counter", "ثلاث كلمات تُغلق الكاونتر", [
  ("“Yes, yes, I know.” It is the politest way a patient has of asking you to stop talking.",
   "«نعم، نعم، أعرف». إنها أكثر الطرق لطفاً ليطلب المريض منك أن تتوقف عن الكلام.",
   [{"at": "stop", "prop": "yes_i_know", "label": "yes, yes, I know", "tone": "bad", "big": True, "term": True}]),
  ("Mr Oyelaran said it twice while Rosa was explaining the new tablet.",
   "قالها السيد أويلاران مرتين وروزا تشرح القرص الجديد.",
   [{"at": "twice", "prop": "yes_i_know", "label": "he said it twice", "tone": "warn"}]),
  ("He was not being rude and he was not in a hurry. There was nobody behind him.",
   "لم يكن وقحاً ولم يكن مستعجلاً. ولم يكن أحد خلفه.",
   [{"at": "nobody", "icon": "shop", "label": "nobody behind him", "tone": "neutral"}]),
  ("He was embarrassed, and the thing he was embarrassed about was not the tablet.",
   "كان محرجاً، وما أحرجه لم يكن القرص.",
   [{"at": "embarrassed", "icon": "flag_alert", "label": "embarrassed, not impatient", "tone": "key", "big": True}])]),

 P.para("counter", "What he was hiding", "ما كان يخفيه", [
  ("Rosa had handed him the leaflet and said, “It is all in here as well.”",
   "كانت روزا قد سلّمته المنشور وقالت: «كل هذا موجود هنا أيضاً».",
   [{"at": "leaflet", "prop": "notice", "label": "it is all in the leaflet", "tone": "neutral"}]),
  ("That sentence is kind and it is a trap, because it assumes the leaflet can be read.",
   "هذه الجملة لطيفة وهي فخّ، لأنها تفترض أن المنشور يمكن قراءته.",
   [{"at": "assumes", "prop": "third_reader", "label": "it assumes he can read it", "tone": "bad", "big": True}]),
  ("Six point type, both sides, and he had left his glasses in the car.",
   "خطّ بحجم ستّ نقاط، على الوجهين، وقد ترك نظارته في السيارة.",
   [{"at": "glasses", "prop": "notice", "label": "six point type, both sides", "tone": "bad"}]),
  ("Some patients leave their glasses in the car every day of their lives.",
   "وبعض المرضى يتركون نظاراتهم في السيارة كل يوم من حياتهم.",
   [{"at": "every", "icon": "variance", "label": "and some leave them every day", "tone": "key", "big": True}])]),

 P.para("counter", "Do not ask whether", "لا تسأل هل", [
  ("You cannot ask a man whether he can read. He will say yes, and he will be telling you to stop.",
   "لا يمكنك أن تسأل رجلاً هل يستطيع القراءة. سيقول نعم، وسيكون يطلب منك أن تتوقف.",
   [{"at": "whether", "prop": "yes_i_know", "label": "never ask whether", "tone": "bad", "big": True}]),
  ("So you do not ask. You offer, and you make the offer about the print.",
   "فلا تسأل. بل تعرض، وتجعل العرض عن الخطّ.",
   [{"at": "print", "prop": "read_together", "label": "make it about the print", "tone": "key", "big": True, "term": True}]),
  ("“The print on this is very small. Shall we read the important line together?”",
   "«الخطّ هنا صغير جداً. هل نقرأ السطر المهم معاً؟»",
   [{"at": "together", "prop": "read_together", "label": "shall we read it together?", "tone": "key", "big": True}]),
  ("Nothing in that sentence is about him. Everything in it is about the leaflet.",
   "لا شيء في هذه الجملة عنه. وكل ما فيها عن المنشور.",
   [{"at": "leaflet", "icon": "shield", "label": "about the leaflet, not the man", "tone": "good", "big": True}])]),

 P.para("counter", "The one line", "السطر الواحد", [
  ("And notice the word important. Rosa does not offer to read two sides of a leaflet aloud.",
   "ولاحظ كلمة «المهم». فروزا لا تعرض قراءة وجهَي منشور بصوت عالٍ.",
   [{"at": "important", "icon": "inspect", "label": "one line, not two sides", "tone": "key", "big": True}]),
  ("One line, chosen by her, is a small favour. A whole leaflet is a scene in a shop.",
   "فسطر واحد تختاره هي خدمة صغيرة. أما منشور كامل فمَشهد في متجر.",
   [{"at": "scene", "icon": "shop", "label": "a whole leaflet is a scene", "tone": "bad"}]),
  ("He said yes. They read nine words about food, and he said, “Nobody has ever told me that.”",
   "قال نعم. فقرآ تسع كلمات عن الطعام، فقال: «لم يخبرني أحد بذلك قط».",
   [{"at": "nine", "prop": "read_together", "label": "nine words, read together", "tone": "good", "big": True}]),
  ("Somebody had, four times, on paper he could not read.",
   "وقد أخبره أحد، أربع مرات، على ورق لم يستطع قراءته.",
   [{"at": "four", "icon": "clock_late", "label": "four times, on paper", "tone": "bad", "big": True}])]),
]

P.write(P.reading(
 id="p5text1", unit=P.UNIT5, number="Text 1",
 title="Yes, yes, I know", titleAr="نعم، نعم، أعرف",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient says “yes, yes, I know” twice.", "ar": "مريض يقول «نعم، نعم، أعرف» مرتين.", "icon": "users_group"},
   {"en": "He is not in a hurry.", "ar": "وهو ليس مستعجلاً.", "icon": "clock_fast"},
   {"en": "Listen for what Rosa offers instead of asking.", "ar": "انتبه لما تعرضه روزا بدل أن تسأل.", "icon": "question"}],
  "teaser": {"en": "The print on this is very small. Shall we read the important line together?",
             "ar": "الخطّ هنا صغير جداً. هل نقرأ السطر المهم معاً؟"}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a leaflet", "ipa": "/ˈliː.flət/", "def": "the printed paper folded inside a medicine box",
    "ar": "منشور", "arDef": "الورقة المطبوعة المطوية داخل علبة الدواء", "icon": "three_docs"},
   {"term": "Yes, yes, I know.", "ipa": "", "def": "a polite request to stop talking",
    "ar": "نعم، نعم، أعرف.", "arDef": "طلب لطيف بالتوقف عن الكلام", "icon": "hold_back"},
   {"term": "embarrassed", "ipa": "/ɪmˈbær.əst/", "def": "ashamed of something small, in front of someone",
    "ar": "محرَج", "arDef": "يخجل من أمر صغير أمام أحد", "icon": "flag_alert"},
   {"term": "the print", "ipa": "/prɪnt/", "def": "the letters as printed, and their size",
    "ar": "الخطّ المطبوع", "arDef": "الحروف كما طُبعت وحجمها", "icon": "handwritten"},
   {"term": "Shall we read it together?", "ipa": "", "def": "an offer that blames the paper",
    "ar": "هل نقرأه معاً؟", "arDef": "عرض يحمّل الورقة المسؤولية", "icon": "users_group"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Never ask whether someone can read it — he will say yes to make you stop. Blame the print instead, and offer one important line, not two sides.",
  "ar": "لا تسأل أبداً هل يستطيع أحد قراءته — فسيقول نعم ليُسكتك. حمّل الخطّ المسؤولية بدلاً من ذلك، واعرض سطراً مهماً واحداً، لا وجهين.",
  "icon": "users_group"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "How many times did Mr Oyelaran say the three words?", "ar": "كم مرة قال السيد أويلاران الكلمات الثلاث؟"},
   {"en": "Why was he not in a hurry?", "ar": "لماذا لم يكن مستعجلاً؟"},
   {"en": "Why is “it is all in here as well” a trap?", "ar": "لماذا تُعدّ «كل هذا موجود هنا أيضاً» فخاً؟"},
   {"en": "Why can you not ask whether he can read?", "ar": "لماذا لا يمكنك أن تسأل هل يستطيع القراءة؟"},
   {"en": "What does Rosa's offer blame?", "ar": "على من يُحمّل عرض روزا المسؤولية؟"},
   {"en": "Why one line and not the whole leaflet?", "ar": "لماذا سطر واحد لا المنشور كله؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Take a leaflet you have in the shop and choose the one line you would read aloud. Compare with a partner. If you chose different lines, argue it out — only one of you gets nine words.",
  "ar": "خذوا منشوراً موجوداً في المتجر واختاروا السطر الواحد الذي ستقرؤونه بصوت عالٍ. قارنوا مع زميل. وإن اخترتم سطرين مختلفين فتناقشوا — فواحد منكم فقط يحصل على تسع كلمات."},
), "p5text1")
