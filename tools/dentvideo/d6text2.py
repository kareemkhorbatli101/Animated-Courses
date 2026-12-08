# -*- coding: utf-8 -*-
"""Text 2 — On the plan, or not on the plan."""
import common

P = [
 ("reception", "Four years, and nobody said", "أربع سنوات، ولم يقل أحد", [
   ("Dimitar Kolev has paid into the practice plan every month for four years.",
    "دفع ديميتار كوليف في خطة العيادة كل شهر لأربع سنوات.",
    [{"at": "plan", "prop": "plan_or_private", "label": "a practice plan",
      "tone": "neutral", "term": True}]),
   ("For four years he needed only check-ups and cleaning, and both of those are covered.",
    "ولأربع سنوات لم يحتج إلا الفحوصات والتنظيف، وكلاهما مشمول.",
    [{"at": "covered", "icon": "approve", "label": "four years · all covered",
      "tone": "good"}]),
   ("So nobody ever had to tell him what the plan does not cover, and nobody did.",
    "فلم يضطر أحد قطّ لإخباره بما لا تشمله الخطة، ولم يخبره أحد.",
    [{"at": "nobody", "prop": "blank_name", "label": "never said, because never needed",
      "tone": "warn", "big": True}]),
 ]),
 ("dental_surgery", "The word crown, eleven times", "كلمة تاج، إحدى عشرة مرة", [
   ("In March he needed a crown — a cover made for a broken tooth and cemented on top of it.",
    "في مارس احتاج تاجاً — غطاء يُصنع لسنّ مكسور ويُثبَّت فوقه.",
    [{"at": "crown", "icon": "shield", "label": "a crown", "tone": "key", "term": True}]),
   ("He was told the word crown eleven times, by three different people, over five weeks.",
    "قيلت له كلمة «تاج» إحدى عشرة مرة، على لسان ثلاثة أشخاص، خلال خمسة أسابيع.",
    [{"at": "eleven", "prop": "count_220", "label": "eleven times, three people",
      "tone": "neutral", "big": True}]),
   ("He was told the word private not once, and at reception he was asked for four hundred and sixty pounds.",
    "ولم تُقل له كلمة «خاصّ» ولا مرة، وفي الاستقبال طُلب منه أربعمئة وستون جنيهاً.",
    [{"at": "private", "prop": "plan_or_private", "label": "private · said not once",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "What a patient hears", "ما يسمعه المريض", [
   ("Private here means the patient pays for it themselves, outside the plan and outside any state scheme.",
    "«خاصّ» هنا تعني أن المريض يدفع ثمنه بنفسه، خارج الخطة وخارج أيّ نظام حكومي.",
    [{"at": "themselves", "prop": "plan_or_private", "label": "the patient pays, themselves",
      "tone": "key", "big": True}]),
   ("A patient hears private and thinks of a choice. A nicer material. Something extra.",
    "يسمع المريض «خاصّ» فيفكّر في خيار. مادة أفضل. شيء إضافي.",
    [{"at": "choice", "prop": "two_readings", "label": "two meanings of one word",
      "tone": "bad", "big": True}]),
   ("They do not hear a bill they never agreed to, which is what the word actually meant.",
    "ولا يسمعون فاتورة لم يوافقوا عليها قطّ، وهو ما كانت الكلمة تعنيه فعلاً.",
    [{"at": "bill", "icon": "price_gap", "label": "a bill nobody agreed to",
      "tone": "bad"}]),
 ]),
 ("dental_surgery", "Three words, inside the sentence", "ثلاث كلمات، داخل الجملة", [
   ("Lena Brandt says the same thing at every practice she visits in the group.",
    "تقول لينا براندت الأمر نفسه في كل عيادة تزورها في المجموعة.",
    [{"at": "every", "prop": "agency_letter", "label": "the same sentence, everywhere",
      "tone": "neutral"}]),
   ("Two words cause more complaints than any clinical error, and they are private and plan.",
    "كلمتان تسبّبان شكاوى أكثر من أيّ خطأ علاجي، وهما «خاصّ» و«خطة».",
    [{"at": "complaints", "prop": "plan_or_private", "label": "two words · more than error",
      "tone": "bad", "big": True}]),
   ("So every treatment named in front of a patient is followed by three words: on the plan, or not.",
    "فكل علاج يُسمّى أمام مريض تتبعه ثلاث كلمات: مشمول بالخطة، أو لا.",
    [{"at": "three", "prop": "name_number_action", "label": "three words, in the sentence",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d6text2", unit=common.UNIT6, number="Text 2",
 title="On the plan, or not on the plan", titleAr="مشمول بالخطة، أو غير مشمول",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient has paid in monthly for four years.",
    "ar": "مريض دفع شهرياً لأربع سنوات.", "icon": "loyalty"},
   {"en": "He is asked for four hundred and sixty pounds.",
    "ar": "ويُطلب منه أربعمئة وستون جنيهاً.", "icon": "invoice_bad"},
   {"en": "Listen for the word nobody said.",
    "ar": "انتبه للكلمة التي لم يقلها أحد.", "icon": "question"}],
  "teaser": {"en": "Two words cause more complaints than any clinical error.",
             "ar": "كلمتان تسبّبان شكاوى أكثر من أيّ خطأ علاجي."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a practice plan", "ipa": "",
    "def": "a monthly payment covering some treatment and not other treatment",
    "ar": "خطة عيادة", "arDef": "دفعة شهرية تشمل بعض العلاج دون غيره", "icon": "loyalty"},
   {"term": "a crown", "ipa": "/kraʊn/",
    "def": "a cover made for a broken tooth and cemented on top of it",
    "ar": "تاج", "arDef": "غطاء يُصنع لسنّ مكسور ويُثبَّت فوقه", "icon": "shield"},
   {"term": "private", "ipa": "/ˈpraɪ.vət/",
    "def": "paid for by the patient, outside any plan or scheme",
    "ar": "خاصّ", "arDef": "يدفعه المريض بنفسه، خارج أيّ خطة أو نظام", "icon": "price_tag"},
   {"term": "to cover something", "ipa": "/ˈkʌv.ər/",
    "def": "to pay for it as part of the plan",
    "ar": "أن يشمل شيئاً", "arDef": "أن يدفع ثمنه كجزء من الخطة", "icon": "paid"},
   {"term": "an instalment", "ipa": "/ɪnˈstɔːl.mənt/",
    "def": "one of several equal payments spread over time",
    "ar": "قسط", "arDef": "واحدة من دفعات متساوية موزّعة على الوقت", "icon": "batch_pay"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "Private and plan are ordinary words inside a practice and almost meaningless outside one. Say the three words on the plan, or not on the plan inside the sentence that names the treatment, the first time you name it.",
  "ar": "«خاصّ» و«خطة» كلمتان عاديتان داخل العيادة وتكادان لا تعنيان شيئاً خارجها. قل الكلمات الثلاث «مشمول بالخطة أو غير مشمول» داخل الجملة التي تسمّي العلاج، في أول مرة تسمّيه.",
  "icon": "price_tag"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What is a practice plan?",
    "ar": "ما خطة العيادة؟"},
   {"en": "Why had nobody explained it to Dimitar in four years?",
    "ar": "لماذا لم يشرحها أحد لديميتار في أربع سنوات؟"},
   {"en": "How many times was he told the word crown, and by how many people?",
    "ar": "كم مرة قيلت له كلمة «تاج»، وعلى لسان كم شخص؟"},
   {"en": "What does private mean here, and what does a patient think it means?",
    "ar": "ماذا تعني «خاصّ» هنا، وماذا يظنّ المريض أنها تعني؟"},
   {"en": "Which two words does Lena say cause the most complaints?",
    "ar": "أيّ كلمتين تقول لينا إنهما تسبّبان أكثر الشكاوى؟"},
   {"en": "What three words now follow every treatment that is named?",
    "ar": "أيّ ثلاث كلمات تتبع الآن كل علاج يُسمّى؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Name a treatment you discuss often. Say out loud the sentence that introduces it, with the three words inside the sentence rather than added afterwards. Then say what you would do in the two seconds after saying it.",
  "ar": "سمِّ علاجاً تتحدّث عنه كثيراً. وقل بصوت مسموع الجملة التي تعرّفه، مع الكلمات الثلاث داخل الجملة لا مضافةً بعدها. ثم قل ما ستفعله في الثانيتين التاليتين لقولها."},
)

if __name__ == "__main__":
    common.write(LESSON, "d6text2")
