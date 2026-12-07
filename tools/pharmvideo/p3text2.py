# -*- coding: utf-8 -*-
"""Unit 3 · Text 2 — Everything you say is true."""
import pcommon as P

PAR = [
 P.para("dispensary", "A strong case", "حجّة قوية", [
  ("The strength line was unclear. Samir looked at it and said it was clearly the usual one.",
   "كان سطر الجرعة غير واضح. نظر إليه سمير وقال إنه بوضوح الجرعة المعتادة.",
   [{"at": "unclear", "prop": "two_readings", "label": "the line is unclear", "tone": "warn", "big": True}]),
  ("She has it every month. It is in her record — the written history of what a patient has had before.",
   "فهي تتناوله كل شهر. وهو في سجلّها — التاريخ المكتوب لما تناولته المريضة سابقاً.",
   [{"at": "record", "prop": "screen", "label": "it is in her record", "tone": "neutral", "term": True}]),
  ("The surgery's telephone had been busy for an hour. There was a queue.",
   "وكان هاتف العيادة مشغولاً منذ ساعة. وكان هناك طابور.",
   [{"at": "busy", "prop": "handset", "label": "busy for an hour", "tone": "warn"}]),
  ("Every one of those things was true. Samir is careful and he was not inventing anything.",
   "كل واحد من هذه الأمور كان صحيحاً. وسمير دقيق ولم يكن يختلق شيئاً.",
   [{"at": "true", "icon": "approve", "label": "every one of them true", "tone": "good", "big": True}])]),

 P.para("dispensary", "And, not but", "«و»، لا «لكن»", [
  ("Rosa had to answer a colleague who was right about everything except one thing.",
   "كان على روزا أن تجيب زميلاً كان محقاً في كل شيء إلا أمراً واحداً.",
   [{"at": "except", "icon": "scale_fair", "label": "right about all but one thing", "tone": "key"}]),
  ("What she said was: “Everything you say is true. And the paper is still unclear.”",
   "وما قالته كان: «كل ما تقوله صحيح. والورقة ما زالت غير واضحة».",
   [{"at": "And", "prop": "and_not_but", "label": "joined with and, not but", "tone": "key", "big": True, "term": True}]),
  ("But takes away what came before it. And keeps it.",
   "فـ«لكن» تُلغي ما قبلها. أما «و» فتُبقيه.",
   [{"at": "takes", "prop": "and_not_but", "label": "but cancels · and keeps", "tone": "key", "big": True}]),
  ("Samir's facts stayed facts, the line stayed unclear, and both could be carried at once.",
   "فبقيت حقائق سمير حقائق، وبقي السطر غير واضح، وأمكن حمل الأمرين معاً.",
   [{"at": "both", "icon": "scale_fair", "label": "both carried at once", "tone": "good", "big": True}])]),

 P.para("dispensary", "Only the writer", "الكاتب وحده", [
  ("The record can confirm what a patient has had. Only the writer can confirm what this paper means.",
   "السجل يؤكّد ما تناولته المريضة. والكاتب وحده يؤكّد ما تعنيه هذه الورقة.",
   [{"at": "writer", "prop": "prescriber_only", "label": "only the writer can say", "tone": "key", "big": True, "term": True}]),
  ("A prescription is not a report of a habit. It is an instruction written on a day.",
   "فالوصفة ليست تقريراً عن عادة. إنها تعليمة كُتبت في يوم بعينه.",
   [{"at": "instruction", "prop": "prescription", "label": "an instruction, written on a day", "tone": "key", "big": True}]),
  ("It can differ from last month on purpose.",
   "وقد تختلف عن الشهر الماضي عن قصد.",
   [{"at": "purpose", "icon": "variance", "label": "it may differ on purpose", "tone": "warn"}]),
  ("So the query stayed open. What changed was what they did while it was open.",
   "فبقي الاستفسار مفتوحاً. وما تغيّر هو ما فعلوه بينما كان مفتوحاً.",
   [{"at": "while", "prop": "safe_meanwhile", "label": "what you may do meanwhile", "tone": "key", "big": True, "term": True}])]),

 P.para("counter", "Half at eleven", "النصف في الحادية عشرة", [
  ("Rosa could prepare the first item, which was clear. The second item must wait.",
   "استطاعت روزا تجهيز البند الأول الواضح. أما البند الثاني فوجب أن ينتظر.",
   [{"at": "first", "prop": "safe_meanwhile", "label": "the first can · the second must wait", "tone": "good", "big": True}]),
  ("The patient got half her medicines at ten past eleven instead of all of them at three.",
   "حصلت المريضة على نصف أدويتها في الحادية عشرة وعشر دقائق بدل كلها في الثالثة.",
   [{"at": "half", "prop": "waiting_bag", "label": "half at eleven, not all at three", "tone": "good", "big": True}]),
  ("The surgery rang back at twenty to twelve. Samir had been right about the strength.",
   "اتصلت العيادة في الثانية عشرة إلا عشرين دقيقة. وكان سمير محقاً بشأن الجرعة.",
   [{"at": "right", "icon": "approve", "label": "he had been right", "tone": "good"}]),
  ("He had been wrong about who gets to decide it, and those are different kinds of right.",
   "لكنه كان مخطئاً بشأن من يحقّ له الحسم، وهذان نوعان مختلفان من الصواب.",
   [{"at": "decide", "prop": "prescriber_only", "label": "right about the answer, not the authority", "tone": "key", "big": True}])]),
]

P.write(P.reading(
 id="p3text2", unit=P.UNIT3, number="Text 2",
 title="Everything you say is true", titleAr="كل ما تقوله صحيح",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A colleague argues for something sensible.", "ar": "زميل يدافع عن أمر معقول.", "icon": "users_group"},
   {"en": "Every fact he gives you is correct.", "ar": "وكل حقيقة يقدّمها صحيحة.", "icon": "approve"},
   {"en": "Listen for the word Rosa joins her sentences with.", "ar": "انتبه للكلمة التي تربط بها روزا جملتيها.", "icon": "question"}],
  "teaser": {"en": "Everything you say is true. And the paper is still unclear.",
             "ar": "كل ما تقوله صحيح. والورقة ما زالت غير واضحة."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "the record", "ipa": "/ˈrek.ɔːd/", "def": "the written history of what a patient has had before",
    "ar": "السجل", "arDef": "التاريخ المكتوب لما تناوله المريض سابقاً", "icon": "ledger"},
   {"term": "the prescriber", "ipa": "/prɪˈskraɪ.bər/", "def": "the person who wrote the prescription",
    "ar": "الواصف", "arDef": "الشخص الذي كتب الوصفة", "icon": "handwritten"},
   {"term": "the safe meanwhile", "ipa": "",
    "def": "what may be done while a question is still open",
    "ar": "الحيّز الآمن في الأثناء", "arDef": "ما يجوز فعله بينما السؤال مفتوح", "icon": "shield"},
   {"term": "an instruction", "ipa": "/ɪnˈstrʌk.ʃən/", "def": "something written to be followed, on a day",
    "ar": "تعليمة", "arDef": "شيء كُتب ليُتّبع، في يوم بعينه", "icon": "contract"},
   {"term": "Everything you say is true. And …", "ipa": "",
    "def": "agreeing without giving way",
    "ar": "كل ما تقوله صحيح. و…",
    "arDef": "الموافقة دون التنازل", "icon": "scale_fair"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Join it with and, not but: his facts stay facts and the line stays unclear. Then move what can move. Half the medicines at eleven beats all of them at three.",
  "ar": "اربطها بـ«و» لا بـ«لكن»: تبقى حقائقه حقائق ويبقى السطر غير واضح. ثم حرّك ما يمكن تحريكه. فنصف الأدوية في الحادية عشرة خير من كلها في الثالثة.",
  "icon": "scale_fair"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What was Samir's case? Give three facts.", "ar": "ما حجّة سمير؟ اذكر ثلاث حقائق."},
   {"en": "What did Rosa say to him?", "ar": "ماذا قالت له روزا؟"},
   {"en": "What is the difference between joining with “and” and with “but”?", "ar": "ما الفرق بين الربط بـ«و» والربط بـ«لكن»؟"},
   {"en": "What can the record confirm, and what can only the writer confirm?", "ar": "ماذا يؤكّد السجل، وماذا يؤكّده الكاتب وحده؟"},
   {"en": "What could be prepared, and what had to wait?", "ar": "ما الذي أمكن تجهيزه، وما الذي وجب أن ينتظر؟"},
   {"en": "Explain the text's last sentence.", "ar": "اشرح جملة النص الأخيرة."}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Rosa prepared one item and held the other. Some pharmacies would hold both, and some would hold neither. Argue for all three positions, then say which one your own written procedure actually takes.",
  "ar": "جهّزت روزا بنداً وأوقفت الآخر. بعض الصيدليات توقف الاثنين، وبعضها لا توقف أياً منهما. دافعوا عن المواقف الثلاثة، ثم بيّنوا أيها يتبنّاه إجراؤكم المكتوب فعلاً."},
), "p3text2")
