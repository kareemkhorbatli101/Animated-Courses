# -*- coding: utf-8 -*-
"""Unit 9 · Text 1 — Eighty-four in the drawer."""
import pcommon as P

PAR = [
 P.para("counter", "A bag she did not want", "كيس لم تكن تريده", [
  ("Mrs Ferris collects the same four items on the same Thursday every month.",
   "تستلم السيدة فيريس الأصناف الأربعة نفسها في الخميس نفسه كل شهر.",
   [{"at": "same", "icon": "history_good", "label": "the same four, every month", "tone": "neutral"}]),
  ("In March she looked at the bag and said, I do not need the blue inhaler.",
   "في مارس نظرت إلى الكيس وقالت: لا أحتاج البخّاخ الأزرق.",
   [{"at": "need", "prop": "drawer_84", "label": "“I do not need this one”", "tone": "warn", "big": True}]),
  ("Grace asked how many she had at home. Mrs Ferris said, about seven.",
   "سألتها غرايس كم لديها في البيت. قالت السيدة فيريس: نحو سبعة.",
   [{"at": "seven", "prop": "count_220", "label": "about seven at home", "tone": "bad", "big": True}]),
  ("Seven inhalers is seven months of ordering something nobody was using.",
   "سبعة بخّاخات تعني سبعة أشهر من طلب شيء لا يستعمله أحد.",
   [{"at": "months", "prop": "drawer_84", "label": "seven months of ordering", "tone": "bad"}])]),

 P.para("dispensary", "Why the bag keeps coming", "لماذا يستمر الكيس في القدوم", [
  ("A repeat prescription is an order the surgery will fill again without a visit.",
   "الوصفة المتكررة طلب تعيد العيادة تلبيته دون زيارة.",
   [{"at": "repeat", "icon": "history_good", "label": "a repeat prescription", "tone": "key", "big": True, "term": True}]),
  ("Many pharmacies order the whole list for the patient, which is a kindness.",
   "وصيدليات كثيرة تطلب القائمة كلها للمريض، وهذا لطف.",
   [{"at": "kindness", "prop": "as_practicable", "label": "ordering the whole list", "tone": "neutral"}]),
  ("The kindness has a cost. Nobody is asked what is left in the drawer.",
   "ولهذا اللطف ثمن. فلا يُسأل أحد عمّا بقي في الدرج.",
   [{"at": "drawer", "prop": "drawer_84", "label": "nobody asks about the drawer", "tone": "bad", "big": True}]),
  ("So the drawer fills up, and the medicine that is actually needed runs out.",
   "فيمتلئ الدرج، وينفد الدواء المحتاج إليه فعلاً.",
   [{"at": "runs", "prop": "zero_box", "label": "the needed one runs out", "tone": "bad", "big": True}])]),

 P.para("counter", "One question, every month", "سؤال واحد، كل شهر", [
  ("The question is not do you need everything. People say yes to that.",
   "والسؤال ليس: هل تحتاج كل شيء؟ فالناس يجيبون بنعم على ذلك.",
   [{"at": "yes", "prop": "yes_no_trap", "label": "“do you need everything?” → yes", "tone": "bad", "big": True}]),
  ("The question is: how many have you got left at home?",
   "السؤال هو: كم بقي لديك في البيت؟",
   [{"at": "many", "prop": "how_many_left", "label": "how many have you got left?", "tone": "key", "big": True, "term": True}]),
  ("It asks for a number, so a wrong answer sounds wrong to the person saying it.",
   "فهو يطلب رقماً، ولذلك يبدو الجواب الخطأ خطأً لقائله نفسه.",
   [{"at": "number", "prop": "count_220", "label": "a number, not a yes", "tone": "good", "big": True}]),
  ("Grace now asks it while the bag is still on her side of the counter.",
   "وغرايس تسأله الآن والكيس لا يزال في جهتها من الكاونتر.",
   [{"at": "still", "prop": "on_the_shelf", "label": "ask before you hand it over", "tone": "good", "big": True}])]),

 P.para("dispensary", "What eighty-four cost", "ما ثمن أربعة وثمانين", [
  ("In April a man brought back a bag for disposal. Eighty-four tablets, unopened.",
   "في أبريل أعاد رجل كيساً للتخلّص منه. أربعة وثمانون قرصاً، لم تُفتح.",
   [{"at": "Eighty-four", "prop": "drawer_84", "label": "eighty-four, unopened", "tone": "bad", "big": True}]),
  ("Returned medicine cannot be reused. It is destroyed, by law, all of it.",
   "والدواء المُعاد لا يمكن إعادة استعماله. بل يُدمَّر، بحكم القانون، كلّه.",
   [{"at": "destroyed", "icon": "block_rule", "label": "destroyed, by law", "tone": "bad", "big": True, "term": True}]),
  ("He had stopped them in January. His prescription had not stopped in January.",
   "كان قد توقف عنها في يناير. أما وصفته فلم تتوقف في يناير.",
   [{"at": "January", "prop": "since_tuesday", "label": "he stopped, the order did not", "tone": "bad", "big": True}]),
  ("Nobody had asked him anything for three months, because the bag always fitted.",
   "ولم يسأله أحد شيئاً لثلاثة أشهر، لأن الكيس كان يناسب دائماً.",
   [{"at": "asked", "prop": "blank_name", "label": "three months, no question", "tone": "bad"}])]),
]

P.write(P.reading(
 id="p9text1", unit=P.UNIT9, number="Text 1",
 title="Eighty-four in the drawer", titleAr="أربعة وثمانون في الدرج",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "The same bag, every month, for years.", "ar": "الكيس نفسه، كل شهر، لسنوات.", "icon": "history_good"},
   {"en": "Nobody asks what is already at home.", "ar": "ولا يسأل أحد عمّا في البيت أصلاً.", "icon": "question"},
   {"en": "Listen for the question that gets a number.", "ar": "انتبه للسؤال الذي يُحصّل رقماً.", "icon": "log_list"}],
  "teaser": {"en": "“Do you need everything?” gets a yes. “How many have you got left?” gets a number.",
             "ar": "«هل تحتاج كل شيء؟» يحصّل نعم. و«كم بقي لديك؟» يحصّل رقماً."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a repeat prescription", "ipa": "", "def": "an order the surgery fills again without a visit",
    "ar": "وصفة متكررة", "arDef": "طلب تعيد العيادة تلبيته دون زيارة", "icon": "history_good"},
   {"term": "to run out of something", "ipa": "", "def": "to have none left",
    "ar": "ينفد منه شيء", "arDef": "أن لا يبقى منه شيء", "icon": "empty_account"},
   {"term": "disposal", "ipa": "/dɪˈspəʊ.zəl/", "def": "getting rid of medicine safely",
    "ar": "التخلّص", "arDef": "التخلّص من الدواء بأمان", "icon": "write_off"},
   {"term": "unopened", "ipa": "/ʌnˈəʊ.pənd/", "def": "never used, still sealed",
    "ar": "غير مفتوح", "arDef": "لم يُستعمل، ولا يزال مغلقاً", "icon": "padlock"},
   {"term": "How many have you got left at home?", "ipa": "",
    "def": "the question that cannot be answered with yes",
    "ar": "كم بقي لديك في البيت؟", "arDef": "السؤال الذي لا يُجاب بنعم", "icon": "net_balance"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Ordering the whole list every month is a kindness with a cost: the drawer fills with what nobody uses while the needed medicine runs out. Ask for a number, before the bag crosses the counter.",
  "ar": "طلب القائمة كلها كل شهر لطف له ثمن: يمتلئ الدرج بما لا يستعمله أحد وينفد الدواء المحتاج إليه. اطلب رقماً، قبل أن يعبر الكيس الكاونتر.",
  "icon": "hold_back"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Mrs Ferris say in March, and what did Grace ask?", "ar": "ماذا قالت السيدة فيريس في مارس، وماذا سألت غرايس؟"},
   {"en": "What is a repeat prescription?", "ar": "ما الوصفة المتكررة؟"},
   {"en": "What is the cost of ordering the whole list?", "ar": "ما ثمن طلب القائمة كلها؟"},
   {"en": "Why is “do you need everything?” a bad question?", "ar": "لماذا «هل تحتاج كل شيء؟» سؤال سيئ؟"},
   {"en": "What happens to returned medicine?", "ar": "ماذا يحدث للدواء المُعاد؟"},
   {"en": "Why did nobody notice the man had stopped in January?", "ar": "لماذا لم يلاحظ أحد أن الرجل توقف في يناير؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write the exact sentence you would say to a patient who collects six items a month, every month. It must ask for a number and it must not sound like an accusation. Say it out loud twice.",
  "ar": "اكتب الجملة التي ستقولها بالضبط لمريض يستلم ستة أصناف شهرياً، كل شهر. يجب أن تطلب رقماً، وألّا تبدو اتهاماً. وقلها بصوت مسموع مرتين."},
), "p9text1")
