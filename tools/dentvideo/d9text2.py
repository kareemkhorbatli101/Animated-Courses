# -*- coding: utf-8 -*-
"""Text 2 — Do not rinse."""
import common

P = [
 ("dental_surgery", "Eleven times, carefully", "إحدى عشرة مرة، بعناية", [
   ("Yusuf Demir was told do not rinse. He went home and rinsed his mouth out eleven times before bedtime.",
    "قيل ليوسف دمير: لا تمضمض. فعاد إلى البيت ومضمض فمه إحدى عشرة مرة قبل النوم.",
    [{"at": "eleven", "prop": "the_clot", "label": "told not to · did it eleven times",
      "tone": "bad", "big": True}]),
   ("Carefully, with warm salty water. He was not being difficult.",
    "بعناية، بماء ملحي دافئ. ولم يكن متعنّتاً.",
    [{"at": "Carefully", "prop": "their_word", "label": "carefully, and wrongly",
      "tone": "warn", "big": True}]),
   ("He had heard do not rinse as advice about cleanliness, and he thought he was improving on it.",
    "فقد سمع «لا تمضمض» كنصيحة عن النظافة، وظنّ أنه يحسّنها.",
    [{"at": "cleanliness", "prop": "two_readings", "label": "heard as advice about cleaning",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "There is something in the hole", "في الحفرة شيء", [
   ("A blood clot is the soft plug that forms in the socket where a tooth was.",
    "الخَثرة هي السدادة اللينة التي تتكوّن في الجُحر الذي كان فيه السنّ.",
    [{"at": "clot", "prop": "the_clot", "label": "a blood clot",
      "tone": "key", "big": True, "term": True}]),
   ("The socket is the hole left in the bone, and the clot is what the healing is built on.",
    "والجُحر هو الحفرة الباقية في العظم، والخَثرة هي ما يُبنى عليه الشفاء.",
    [{"at": "healing", "prop": "the_clot", "label": "the healing is built on it",
      "tone": "key", "big": True}]),
   ("Nobody had told Yusuf there was anything in the hole. He imagined a hole, which you would obviously want to clean.",
    "ولم يخبر أحد يوسف أن في الحفرة شيئاً. فتخيّل حفرة، ومن الطبيعي أن تريد تنظيفها.",
    [{"at": "imagined", "prop": "mirror_too_late", "label": "he imagined an empty hole",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "People rewrite, they do not disobey", "الناس يعيدون الصياغة لا يعصون", [
   ("A prohibition is an instruction not to do something. A prohibition without a reason gets reinterpreted.",
    "النهي تعليمة بعدم فعل شيء. والنهي بلا سبب يُعاد تفسيره.",
    [{"at": "prohibition", "icon": "block_rule", "label": "a prohibition",
      "tone": "key", "big": True, "term": True}]),
   ("People do not disobey instructions as often as they rewrite them.",
    "فالناس لا يعصون التعليمات بقدر ما يعيدون صياغتها.",
    [{"at": "rewrite", "prop": "their_word", "label": "rewritten, not disobeyed",
      "tone": "key", "big": True}]),
   ("And they rewrite them using whatever picture they have in their head, which in a mouth is usually wrong.",
    "ويعيدون صياغتها بأيّ صورة في رؤوسهم، وهي في الفم خاطئة عادةً.",
    [{"at": "picture", "prop": "two_readings", "label": "rewritten from the wrong picture",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "Four seconds per reason", "أربع ثوانٍ لكل سبب", [
   ("So every do not gets a reason attached, in one clause, in ordinary words. Not a lecture — eight words.",
    "فيُلحق بكل «لا تفعل» سبب، في عبارة واحدة، بكلمات عادية. لا محاضرة — ثماني كلمات.",
    [{"at": "reason", "prop": "the_clot", "label": "a reason, in eight words",
      "tone": "good", "big": True}]),
   ("Do not rinse until tomorrow, because there is a clot in there and rinsing washes it out.",
    "لا تمضمض حتى الغد، لأن هناك خَثرة ومضمضتك تجرفها.",
    [{"at": "washes", "prop": "the_clot", "label": "the whole instruction, with its reason",
      "tone": "good", "big": True}]),
   ("Mei-Ling timed it. Saying the reason adds about four seconds, and a patient who knows about the clot will not poke it or use a straw either.",
    "وقاست مي-لينغ الوقت. فقول السبب يضيف نحو أربع ثوانٍ، ومن يعرف بالخَثرة لن ينكزها ولا يستعمل قشّة.",
    [{"at": "four", "prop": "four_seconds", "label": "four seconds · three instructions",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d9text2", unit=common.UNIT9, number="Text 2",
 title="Do not rinse", titleAr="لا تمضمض",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "He was told not to rinse, and he rinsed eleven times.",
    "ar": "قيل له لا تمضمض، فمضمض إحدى عشرة مرة.", "icon": "water"},
   {"en": "He thought he was doing better than he had been told.",
    "ar": "وظنّ أنه يفعل أفضل مما قيل له.", "icon": "variance"},
   {"en": "Listen for how long a reason takes to say.",
    "ar": "انتبه لكم يستغرق قول السبب.", "icon": "countdown"}],
  "teaser": {"en": "People do not disobey instructions as often as they rewrite them.",
             "ar": "الناس لا يعصون التعليمات بقدر ما يعيدون صياغتها."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a blood clot", "ipa": "/klɒt/",
    "def": "the soft plug that forms where a tooth was",
    "ar": "خَثرة دموية", "arDef": "السدادة اللينة التي تتكوّن مكان السنّ", "icon": "patch"},
   {"term": "a socket", "ipa": "/ˈsɒk.ɪt/",
    "def": "the hole left in the bone",
    "ar": "جُحر", "arDef": "الحفرة الباقية في العظم", "icon": "crate"},
   {"term": "a prohibition", "ipa": "/ˌprəʊ.ɪˈbɪʃ.ən/",
    "def": "an instruction not to do something",
    "ar": "نهي", "arDef": "تعليمة بعدم فعل شيء", "icon": "block_rule"},
   {"term": "to throb", "ipa": "/θrɒb/",
    "def": "to beat or pulse painfully",
    "ar": "أن ينبض وجعاً", "arDef": "أن يخفق أو ينبض بألم", "icon": "flag_alert"},
   {"term": "a straw", "ipa": "/strɔː/",
    "def": "a thin tube for drinking through",
    "ar": "قشّة", "arDef": "أنبوب رقيق للشرب", "icon": "water"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "A prohibition with no reason gets rewritten from whatever picture the patient has in their head. Attach the reason in one clause of ordinary words — it costs four seconds, and a patient who knows about the clot obeys three instructions instead of one.",
  "ar": "النهي بلا سبب يُعاد صياغته من أيّ صورة في رأس المريض. فألحِق السبب في عبارة واحدة بكلمات عادية — فهو يكلّف أربع ثوانٍ، ومن يعرف بالخَثرة يلتزم ثلاث تعليمات بدل واحدة.",
  "icon": "block_rule"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Yusuf do, and how many times?",
    "ar": "ماذا فعل يوسف، وكم مرة؟"},
   {"en": "Why did he do it?",
    "ar": "لماذا فعل ذلك؟"},
   {"en": "What is a blood clot, and what is a socket?",
    "ar": "ما الخَثرة الدموية، وما الجُحر؟"},
   {"en": "What is a prohibition, and what happens to one with no reason?",
    "ar": "ما النهي، وما الذي يحدث لنهي بلا سبب؟"},
   {"en": "How much time does the reason add?",
    "ar": "كم وقتاً يضيف السبب؟"},
   {"en": "Which three instructions does one reason cover?",
    "ar": "أيّ ثلاث تعليمات يغطّيها سبب واحد؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Choose three instructions that begin do not. Add a reason to each in eight words or fewer, in words a patient would use themselves, and say all three out loud in under twenty seconds.",
  "ar": "اختر ثلاث تعليمات تبدأ بـ«لا تفعل». وأضف سبباً لكل منها في ثماني كلمات أو أقلّ، بكلمات يستعملها المريض نفسه، وقل الثلاثة بصوت مسموع في أقلّ من عشرين ثانية."},
)

if __name__ == "__main__":
    common.write(LESSON, "d9text2")
