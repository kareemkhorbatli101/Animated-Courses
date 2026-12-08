# -*- coding: utf-8 -*-
"""Unit 10 · Text 3 — The first ten minutes."""
import pcommon as P

PAR = [
 P.para("dispensary", "A telephone call at four", "اتصال في الرابعة", [
  ("A woman rang at four o'clock. Her mother had been given the wrong tablets.",
   "اتصلت امرأة في الرابعة. فقد أُعطيت والدتها الأقراص الخطأ.",
   [{"at": "wrong", "prop": "near_miss", "label": "the wrong tablets, already home", "tone": "bad", "big": True}]),
  ("She had taken two of them. That was eight hours ago.",
   "وقد تناولت قرصين منها. وكان ذلك قبل ثماني ساعات.",
   [{"at": "eight", "prop": "since_tuesday", "label": "two taken, eight hours ago", "tone": "bad", "big": True}]),
  ("What happens in the next ten minutes decides everything after it.",
   "وما يحدث في العشر دقائق التالية يحدّد كل ما بعده.",
   [{"at": "ten", "prop": "first_ten", "label": "the first ten minutes", "tone": "key", "big": True}]),
  ("Not the investigation. Not the letter. The next ten minutes.",
   "لا التحقيق. ولا الخطاب. بل العشر دقائق التالية.",
   [{"at": "minutes.", "prop": "first_ten", "label": "not the letter — the ten minutes", "tone": "key"}])]),

 P.para("dispensary", "The patient comes first, twice", "المريض أولاً، مرتين", [
  ("The first job is not finding out how. It is finding out whether she is all right.",
   "والمهمة الأولى ليست معرفة كيف. بل معرفة هل هي بخير.",
   [{"at": "whether", "prop": "safety_net", "label": "is she all right — first", "tone": "key", "big": True}]),
  ("What was taken, how much, when, and how she is now.",
   "ما تناولته، وكم، ومتى، وكيف هي الآن.",
   [{"at": "much", "prop": "name_number_action", "label": "what · how much · when · now", "tone": "good", "big": True}]),
  ("Then the clinical decision, which belongs to the pharmacist, immediately.",
   "ثم القرار العلاجي، وهو من اختصاص الصيدلاني، فوراً.",
   [{"at": "immediately", "prop": "prescriber_only", "label": "straight to the pharmacist", "tone": "key", "big": True}]),
  ("Only then does anybody ask who picked the box off the shelf.",
   "وبعد ذلك فقط يسأل أحد من أخذ العلبة عن الرفّ.",
   [{"at": "who", "prop": "no_blame", "label": "“who” comes last", "tone": "good", "big": True}])]),

 P.para("counter", "Four things never to say", "أربعة أمور لا تُقَل أبداً", [
  ("Do not say it cannot have come from here. You do not know that yet.",
   "لا تقل: لا يمكن أن يكون من هنا. فأنت لا تعرف ذلك بعد.",
   [{"at": "cannot", "icon": "block_rule", "label": "“it cannot have come from here”", "tone": "bad", "big": True}]),
  ("Do not name a colleague. Do not say who was on that day.",
   "ولا تسمِّ زميلاً. ولا تقل من كان في ذلك اليوم.",
   [{"at": "name", "prop": "no_blame", "label": "no names, ever", "tone": "bad", "big": True}]),
  ("Do not guess at what the tablets will do. Pass that to the pharmacist.",
   "ولا تخمّن ما ستفعله الأقراص. أحِل ذلك إلى الصيدلاني.",
   [{"at": "guess", "prop": "prescriber_only", "label": "do not guess at effects", "tone": "bad", "big": True}]),
  ("And do not say we will look into it and leave the sentence there.",
   "ولا تقل: سننظر في الأمر، وتترك الجملة هناك.",
   [{"at": "look", "prop": "a_while", "label": "“we will look into it” — then nothing", "tone": "bad", "big": True}])]),

 P.para("dispensary", "What to say instead", "ما يُقال بدلاً من ذلك", [
  ("Say: I am sorry, and I am taking this seriously right now.",
   "قل: أنا آسف، وأنا آخذ هذا بجدّية الآن.",
   [{"at": "now", "prop": "three_sentences", "label": "sorry, and now", "tone": "good", "big": True}]),
  ("Say: the pharmacist will speak to you within ten minutes, from this number.",
   "وقل: سيتحدث إليك الصيدلاني خلال عشر دقائق، من هذا الرقم.",
   [{"at": "ten", "prop": "honest_time", "label": "ten minutes, this number", "tone": "good", "big": True}]),
  ("Say: please keep the box and everything in it, and do not take any more.",
   "وقل: احتفظي بالعلبة وبكل ما فيها، ولا تتناولي المزيد.",
   [{"at": "keep", "prop": "on_the_shelf", "label": "keep the box — it is the evidence", "tone": "good", "big": True}]),
  ("Then write down the time you said ten minutes, and keep that promise.",
   "ثم اكتب الوقت الذي قلت فيه عشر دقائق، والتزم بذلك الوعد.",
   [{"at": "promise", "prop": "wall_page", "label": "write the time, keep the promise", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p10text3", unit=P.UNIT10, number="Text 3",
 title="The first ten minutes", titleAr="العشر دقائق الأولى",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "The wrong tablets are already at home.", "ar": "الأقراص الخطأ في البيت أصلاً.", "icon": "flag_alert"},
   {"en": "Two have been taken.", "ar": "وقد تُناول منها قرصان.", "icon": "flag_alert"},
   {"en": "Listen for the order things happen in.", "ar": "انتبه لترتيب حدوث الأمور.", "icon": "question"}],
  "teaser": {"en": "The first job is not finding out how. It is finding out whether she is all right.",
             "ar": "المهمة الأولى ليست معرفة كيف. بل معرفة هل هي بخير."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an investigation", "ipa": "/ɪnˌves.tɪˈɡeɪ.ʃən/", "def": "finding out how something happened",
    "ar": "تحقيق", "arDef": "معرفة كيف حدث شيء", "icon": "audit_trail"},
   {"term": "to take something seriously", "ipa": "",
    "def": "to act on it now, not later",
    "ar": "يأخذ الأمر بجدّية", "arDef": "أن يتصرف الآن لا لاحقاً", "icon": "flag_alert"},
   {"term": "to keep the box", "ipa": "", "def": "to keep what proves what happened",
    "ar": "يحتفظ بالعلبة", "arDef": "أن يحفظ ما يثبت ما حدث", "icon": "padlock"},
   {"term": "We will look into it.", "ipa": "",
    "def": "a sentence that promises nothing on its own",
    "ar": "سننظر في الأمر.", "arDef": "جملة لا تَعِد بشيء وحدها", "icon": "clock_late"},
   {"term": "within ten minutes, from this number", "ipa": "",
    "def": "what makes it a promise instead",
    "ar": "خلال عشر دقائق، من هذا الرقم", "arDef": "ما يجعلها وعداً بدلاً من ذلك", "icon": "due_date"}]},
 paragraphs=PAR,
 takeaway={
  "en": "In the first ten minutes: ask whether she is all right, get the facts — what, how much, when, how she is now — hand it to the pharmacist, and keep the box. Never say it cannot have come from here, never name a colleague, never guess.",
  "ar": "في العشر دقائق الأولى: اسأل هل هي بخير، واجمع الوقائع — ماذا، وكم، ومتى، وكيف هي الآن — وأحِلها إلى الصيدلاني، واحفظ العلبة. ولا تقل أبداً إنه لا يمكن أن يكون من هنا، ولا تسمِّ زميلاً، ولا تخمّن.",
  "icon": "rush"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What has happened, and how long ago?", "ar": "ما الذي حدث، ومنذ متى؟"},
   {"en": "What is the first job, and what is not?", "ar": "ما المهمة الأولى، وما ليست؟"},
   {"en": "Which four facts do you need?", "ar": "أيّ أربع وقائع تحتاجها؟"},
   {"en": "When does anybody ask who picked the box?", "ar": "متى يسأل أحد من أخذ العلبة؟"},
   {"en": "Give the four things never to say.", "ar": "اذكر الأمور الأربعة التي لا تُقَل."},
   {"en": "What makes “we will look into it” into a promise?", "ar": "ما الذي يحوّل «سننظر في الأمر» إلى وعد؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write out, word for word, what you would say in the first thirty seconds of that telephone call. Four sentences at most. Then check it against the four things never to say.",
  "ar": "اكتب حرفياً ما ستقوله في الثلاثين ثانية الأولى من ذلك الاتصال. أربع جمل على الأكثر. ثم راجعه مقابل الأمور الأربعة التي لا تُقَل."},
), "p10text3")
