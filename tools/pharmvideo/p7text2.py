# -*- coding: utf-8 -*-
"""Unit 7 · Text 2 — The same medicine in a different coat."""
import pcommon as P

PAR = [
 P.para("counter", "These are the wrong ones", "هذه ليست الصحيحة", [
  ("Mr Lindqvist opened his bag at the counter and said, “These are the wrong ones.”",
   "فتح السيد ليندكفيست كيسه على الكاونتر وقال: «هذه ليست الصحيحة».",
   [{"at": "wrong", "prop": "different_coat", "label": "“these are the wrong ones”", "tone": "bad", "big": True, "term": True}]),
  ("They were not. They were the same medicine from a different manufacturer.",
   "لم تكن كذلك. كانت الدواء نفسه من شركة مصنّعة أخرى.",
   [{"at": "manufacturer", "prop": "different_coat", "label": "a different manufacturer", "tone": "neutral", "term": True}]),
  ("Same drug, same strength, different colour, different shape, different name on the box.",
   "الدواء نفسه، والقوة نفسها، ولون مختلف، وشكل مختلف، واسم مختلف على العلبة.",
   [{"at": "strength", "prop": "medicine_box", "label": "same strength, different coat", "tone": "key"}]),
  ("To the pharmacy this is nothing. To the patient it is everything.",
   "بالنسبة للصيدلية هذا لا شيء. وبالنسبة للمريض هو كل شيء.",
   [{"at": "everything", "icon": "flag_alert", "label": "nothing to you, everything to him", "tone": "key", "big": True}])]),

 P.para("counter", "Six years of pink", "ست سنوات من اللون الوردي", [
  ("A generic is a medicine sold under the name of what is in it rather than a brand name.",
   "الدواء الجنيس هو دواء يُباع باسم مادته لا باسم تجاري.",
   [{"at": "generic", "prop": "different_coat", "label": "a generic", "tone": "key", "term": True}]),
  ("Which generic arrives depends on what the wholesaler sent that week.",
   "وأيّ جنيس يصل يعتمد على ما أرسله المورّد ذلك الأسبوع.",
   [{"at": "wholesaler", "prop": "van", "label": "whatever came on the van", "tone": "neutral"}]),
  ("For six years the pink one has been his proof that he is taking the right thing.",
   "فلست سنوات كان القرص الوردي دليله على أنه يتناول الشيء الصحيح.",
   [{"at": "proof", "prop": "tick_vs_name", "label": "the colour was his proof", "tone": "warn", "big": True}]),
  ("The wrong answer is the true one: “It is the same medicine.” He has heard that.",
   "والجواب الخاطئ هو الجواب الصحيح: «إنه الدواء نفسه». فقد سمع ذلك.",
   [{"at": "heard", "icon": "hold_back", "label": "true, and it does not work", "tone": "bad", "big": True}])]),

 P.para("counter", "Say it before he does", "قلها قبله", [
  ("What works is to say the change out loud before he does, and to say why.",
   "ما ينفع هو أن تذكر التغيير بصوت عالٍ قبله، وأن تقول لماذا.",
   [{"at": "before", "prop": "out_first", "label": "say it first", "tone": "good", "big": True}]),
  ("“You will see these look different. Same medicine, same strength — different company makes them.”",
   "«سترى أن شكلها مختلف. الدواء نفسه، والقوة نفسها — لكن تصنعها شركة أخرى».",
   [{"at": "different", "prop": "different_coat", "label": "same medicine, different coat", "tone": "good", "big": True}]),
  ("Then show him where to check: the name on the label, and the number after it.",
   "ثم أرِه أين يتحقق: الاسم على الملصق، والرقم بعده.",
   [{"at": "number", "prop": "bag_label", "label": "the name and the number", "tone": "key", "big": True}]),
  ("If he can verify it at home at ten at night, he does not need to believe you.",
   "فإن استطاع التحقق في بيته في العاشرة ليلاً، فلن يحتاج إلى تصديقك.",
   [{"at": "verify", "prop": "tell_at_home", "label": "he does not need to believe you", "tone": "good", "big": True}])]),

 P.para("counter", "Four white tablets", "أربعة أقراص بيضاء", [
  ("Then the question that is not about belief at all: will you be able to tell these apart from your others?",
   "ثم السؤال الذي لا علاقة له بالتصديق إطلاقاً: هل ستستطيع تمييزها عن بقية أدويتك؟",
   [{"at": "apart", "prop": "two_people_same_name", "label": "can you tell them apart?", "tone": "key", "big": True}]),
  ("A man with four white tablets in four boxes has a different problem from a man with one pink one.",
   "فمن لديه أربعة أقراص بيضاء في أربع علب لديه مشكلة تختلف عمن لديه قرص وردي واحد.",
   [{"at": "four", "prop": "full_list", "label": "four white, four boxes", "tone": "warn", "big": True}]),
  ("And that problem is yours to solve, not his, because the pharmacy created it.",
   "وتلك المشكلة عليك حلّها لا عليه، لأن الصيدلية هي التي صنعتها.",
   [{"at": "created", "icon": "shield", "label": "the pharmacy created it", "tone": "key", "big": True}]),
  ("He went home with the white ones and MORNING taped to the box in Petra's handwriting.",
   "عاد إلى بيته بالأقراص البيضاء وكلمة «الصباح» ملصقة على العلبة بخطّ بيترا.",
   [{"at": "handwriting", "prop": "bag_label", "label": "MORNING, in big letters", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p7text2", unit=P.UNIT7, number="Text 2",
 title="The same medicine in a different coat", titleAr="الدواء نفسه بمعطف مختلف",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "The tablet in the box is white.", "ar": "القرص في العلبة أبيض.", "icon": "pouch"},
   {"en": "The one he has taken for six years is pink.", "ar": "والذي يتناوله منذ ست سنوات وردي.", "icon": "duplicate"},
   {"en": "He has already decided somebody made a mistake.", "ar": "وقد قرّر سلفاً أن أحدهم أخطأ.", "icon": "flag_alert"}],
  "teaser": {"en": "The colour is the box, not the medicine.", "ar": "اللون هو العلبة، لا الدواء."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "the manufacturer", "ipa": "/ˌmæn.jʊˈfæk.tʃər.ər/", "def": "the company that makes a medicine",
    "ar": "الشركة المصنّعة", "arDef": "الشركة التي تصنع الدواء", "icon": "factory"},
   {"term": "a generic", "ipa": "/dʒəˈner.ɪk/", "def": "a medicine sold under the name of what is in it",
    "ar": "دواء جنيس", "arDef": "دواء يُباع باسم مادته", "icon": "duplicate"},
   {"term": "the strength", "ipa": "/streŋθ/", "def": "how much of the drug is in each tablet",
    "ar": "القوة", "arDef": "مقدار المادة في كل قرص", "icon": "scale_fair"},
   {"term": "to verify", "ipa": "/ˈver.ɪ.faɪ/", "def": "to check something for yourself",
    "ar": "يتحقق", "arDef": "أن تتأكد بنفسك", "icon": "match_docs"},
   {"term": "Same medicine, different coat.", "ipa": "", "def": "the change said out loud, first",
    "ar": "الدواء نفسه بمعطف مختلف.", "arDef": "ذكر التغيير بصوت عالٍ أولاً", "icon": "swap"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Say the change before the patient does, show him the name and the number rather than asking him to believe you, and then solve the problem the pharmacy created: four white tablets in four boxes.",
  "ar": "اذكر التغيير قبل أن يذكره المريض، وأرِه الاسم والرقم بدل أن تطلب منه تصديقك، ثم حُلّ المشكلة التي صنعتها الصيدلية: أربعة أقراص بيضاء في أربع علب.",
  "icon": "swap"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Mr Lindqvist say, and was he right?", "ar": "ماذا قال السيد ليندكفيست، وهل كان محقاً؟"},
   {"en": "What is a generic, and what decides which one arrives?", "ar": "ما الدواء الجنيس، وما الذي يحدد أيّه يصل؟"},
   {"en": "Why is “it is the same medicine” the wrong answer?", "ar": "لماذا «إنه الدواء نفسه» جواب خاطئ؟"},
   {"en": "What two things should he be shown?", "ar": "ما الشيئان اللذان يجب أن يُريا له؟"},
   {"en": "What is the last question, and what does it find?", "ar": "ما السؤال الأخير، وماذا يكتشف؟"},
   {"en": "Whose problem is it, and why?", "ar": "مشكلة مَن هي، ولماذا؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Count the white round tablets in a typical patient's bag. How would somebody with poor eyesight tell them apart at six in the morning? Design the cheapest thing your counter could do.",
  "ar": "عُدّ الأقراص البيضاء المستديرة في كيس مريض عادي. كيف يميّزها ضعيف البصر في السادسة صباحاً؟ صمّم أرخص ما يستطيع كاونترك فعله."},
), "p7text2")
