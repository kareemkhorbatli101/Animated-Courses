# -*- coding: utf-8 -*-
"""Text 3 — Sorry, and the question about money."""
import common

P = [
 ("reception", "The question underneath", "السؤال الذي تحت", [
   ("When a crown fails early, the patient asks two questions, and only says one of them.",
    "حين يفشل التاج مبكّراً، يسأل المريض سؤالين، ولا يقول إلا واحداً.",
    [{"at": "two", "prop": "two_readings", "label": "two questions, one spoken",
      "tone": "key", "big": True}]),
   ("The spoken one is: what are you going to do about it.",
    "والمنطوق هو: ماذا ستفعلون في الأمر.",
    [{"at": "spoken", "icon": "question", "label": "what are you going to do",
      "tone": "neutral"}]),
   ("The unspoken one is: am I paying twice.",
    "وغير المنطوق هو: هل أدفع مرتين.",
    [{"at": "twice", "prop": "chair_up_money", "label": "am I paying twice?",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "Answering only one of them", "الإجابة عن واحد فقط", [
   ("A clinician who answers only the spoken question sounds evasive, although they have told the truth.",
    "والطبيب الذي يجيب عن المنطوق وحده يبدو متهرّباً، وإن قال الحق.",
    [{"at": "evasive", "prop": "apology_excuse", "label": "true, and still evasive",
      "tone": "bad", "big": True}]),
   ("Beatriz Alves answers both in one breath, and she answers the money first.",
    "وبياتريس ألفيس تجيب عنهما بنفس واحد، وتجيب عن المال أولاً.",
    [{"at": "first", "prop": "chair_up_money", "label": "money first, then clinical",
      "tone": "good", "big": True}]),
   ("Her sentence is: there is no charge for this, and here is what I want to do.",
    "وجملتها: لا رسوم على هذا، وهذا ما أريد أن أفعله.",
    [{"at": "charge", "prop": "no_charge", "label": "no charge · and the plan",
      "tone": "good", "big": True, "term": True}]),
 ]),
 ("reception", "A guarantee is not a promise", "الضمان ليس وعداً", [
   ("Most practices have a guarantee period, which is the time inside which they redo work for nothing.",
    "ومعظم العيادات لديها مدة ضمان، وهي المدة التي يعيدون فيها العمل بلا مقابل.",
    [{"at": "guarantee", "prop": "no_charge", "label": "a guarantee period",
      "tone": "key", "term": True}]),
   ("At this practice it is twelve months, and the crown had been in for five.",
    "وفي هذه العيادة اثنا عشر شهراً، وكان التاج قد مضى عليه خمسة.",
    [{"at": "five", "prop": "honest_time", "label": "5 of 12 months",
      "tone": "good", "big": True}]),
   ("Nobody told Mr Oyelaran the number, so he spent four days believing he owed six hundred pounds.",
    "ولم يخبر أحد السيد أويلاران بالرقم، فأمضى أربعة أيام يحسب أنه مدين بستمئة جنيه.",
    [{"at": "four", "prop": "the_gap", "label": "4 days of a wrong belief",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "Two sentences and nothing else", "جملتان ولا شيء غيرهما", [
   ("Lena's instruction to the group is two sentences, and she will not accept a longer version.",
    "وتوجيه لينا للمجموعة جملتان، ولا تقبل نسخة أطول.",
    [{"at": "two", "prop": "three_sentences", "label": "two sentences, no more",
      "tone": "key", "big": True}]),
   ("I am sorry this has happened, and it is inside our guarantee, so there is nothing to pay.",
    "آسفة لحدوث هذا، وهو داخل ضماننا، فلا شيء يُدفع.",
    [{"at": "nothing", "prop": "no_charge", "label": "nothing to pay — said early",
      "tone": "good", "big": True}]),
   ("Said at minute one, it costs the practice a crown. Said at week three, it costs them the patient and the review.",
    "وإن قيلت في الدقيقة الأولى كلّفت العيادة تاجاً. وإن قيلت في الأسبوع الثالث كلّفتهم المريض والتقييم.",
    [{"at": "week", "prop": "two_readings", "label": "minute one · week three",
      "tone": "key", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d10text3", unit=common.UNIT10, number="Text 3",
 title="Sorry, and the question about money", titleAr="الاعتذار، وسؤال المال",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A crown failed after five months.",
    "ar": "فشل تاج بعد خمسة أشهر.", "icon": "flag_alert"},
   {"en": "The patient asked one question and meant two.",
    "ar": "وسأل المريض سؤالاً وقصد اثنين.", "icon": "question"},
   {"en": "Listen for which one gets answered first.",
    "ar": "انتبه أيّهما يُجاب أولاً.", "icon": "agenda"}],
  "teaser": {"en": "He spent four days believing he owed six hundred pounds.",
             "ar": "أمضى أربعة أيام يحسب أنه مدين بستمئة جنيه."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a guarantee period", "ipa": "/ˌɡær.ənˈtiː/",
    "def": "the time inside which work is redone for nothing",
    "ar": "مدة ضمان", "arDef": "المدة التي يُعاد فيها العمل بلا مقابل", "icon": "shield"},
   {"term": "evasive", "ipa": "/ɪˈveɪ.sɪv/",
    "def": "seeming to avoid the real question",
    "ar": "متهرّب", "arDef": "يبدو كأنه يتجنّب السؤال الحقيقي", "icon": "phone_off"},
   {"term": "There is no charge for this.", "ipa": "",
    "def": "you are not paying — said plainly, and early",
    "ar": "لا رسوم على هذا.", "arDef": "لن تدفع — بوضوح، ومبكّراً", "icon": "stamp_ok"},
   {"term": "to redo", "ipa": "/riːˈduː/",
    "def": "to do the same work again",
    "ar": "يعيد العمل", "arDef": "يفعل العمل نفسه مرة أخرى", "icon": "two_docs"},
   {"term": "to owe", "ipa": "/əʊ/",
    "def": "to have money that you must pay",
    "ar": "يكون مديناً", "arDef": "أن يكون عليه مال يجب أن يدفعه", "icon": "invoice"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "When work fails, the patient asks what you will do and silently asks whether they are paying twice. Answer the money first and in one sentence — there is no charge for this — then the plan. The same sentence at week three costs you the patient.",
  "ar": "حين يفشل العمل، يسأل المريض ماذا ستفعل ويسأل بصمت هل يدفع مرتين. أجب عن المال أولاً وبجملة واحدة — لا رسوم على هذا — ثم الخطة. والجملة نفسها في الأسبوع الثالث تكلّفك المريض.",
  "icon": "stamp_ok"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What are the two questions, and which one is spoken?",
    "ar": "ما السؤالان، وأيّهما منطوق؟"},
   {"en": "Why does answering only the spoken one sound evasive?",
    "ar": "لماذا تبدو الإجابة عن المنطوق وحده تهرّباً؟"},
   {"en": "Which one does Beatriz answer first?",
    "ar": "عن أيّهما تجيب بياتريس أولاً؟"},
   {"en": "What is a guarantee period, and what was it here?",
    "ar": "ما مدة الضمان، وكم كانت هنا؟"},
   {"en": "What did Mr Oyelaran believe for four days?",
    "ar": "بماذا كان السيد أويلاران يعتقد أربعة أيام؟"},
   {"en": "What does the same sentence cost at minute one, and at week three?",
    "ar": "ماذا تكلّف الجملة نفسها في الدقيقة الأولى، وفي الأسبوع الثالث؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Say your practice's guarantee period out loud. If you had to look it up, that is the finding. Then say the two-sentence version to a partner, with the money in the first one.",
  "ar": "قل مدة ضمان عيادتك بصوت مسموع. فإن احتجت أن تبحث عنها، فتلك هي النتيجة. ثم قل النسخة ذات الجملتين لزميل، والمال في الأولى."},
)

if __name__ == "__main__":
    common.write(LESSON, "d10text3")
