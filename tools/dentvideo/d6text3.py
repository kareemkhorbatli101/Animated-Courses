# -*- coding: utf-8 -*-
"""Text 3 — The price that grew with the chair back."""
import common

P = [
 ("dental_surgery", "Numb, and ninety pounds agreed", "مخدَّرة، وتسعون جنيهاً مُتّفق عليها", [
   ("Fiona Brightwell was in the chair, numb, with a two-surface filling agreed in writing at ninety pounds.",
    "كانت فيونا برايتويل في الكرسي، مخدَّرة، وحشوة بسطحين مُتّفق عليها كتابةً بتسعين جنيهاً.",
    [{"at": "writing", "prop": "estimate_card", "label": "agreed, in writing, at ninety",
      "tone": "good", "big": True}]),
   ("Numb means the area cannot feel pain, because of an injection.",
    "«مخدَّر» تعني أن المنطقة لا تشعر بالألم، بسبب حُقنة.",
    [{"at": "Numb", "icon": "freeze", "label": "numb", "tone": "key", "term": True}]),
   ("A numb mouth with a mirror in it cannot hold a conversation about money.",
    "والفم المخدَّر وفيه مرآة لا يستطيع إجراء حوار عن المال.",
    [{"at": "money", "prop": "chair_up_money", "label": "no money talk, lying down",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "Thirty seconds to decide", "ثلاثون ثانية للقرار", [
   ("Nadia opened the tooth and found decay running further than the x-ray had shown.",
    "فتحت نادية السنّ فوجدت تسوّساً يمتدّ أبعد مما أظهرته الصورة.",
    [{"at": "further", "prop": "xray_film", "label": "further than the x-ray showed",
      "tone": "warn", "big": True}]),
   ("X-rays miss decay. Everybody who has held a handpiece knows it, and no patient does.",
    "الصور تفوتها تسوّسات. يعرف ذلك كل من حمل قبضة الحفر، ولا يعرفه أيّ مريض.",
    [{"at": "miss", "prop": "may_find_more", "label": "x-rays miss decay",
      "tone": "key", "big": True}]),
   ("The honest work was now four surfaces and a hundred and fifty pounds, not ninety.",
    "صار العمل الصادق الآن أربعة أسطح ومئة وخمسين جنيهاً، لا تسعين.",
    [{"at": "fifty", "icon": "price_gap", "label": "ninety · a hundred and fifty",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "Three choices, one right", "ثلاثة خيارات، واحد صحيح", [
   ("She could carry on and bill the difference. That is the common one, and it is the one that produces the letter.",
    "كان يمكنها المتابعة وإضافة الفرق إلى الفاتورة. وهذا الشائع، وهو الذي يُنتج الخطاب.",
    [{"at": "letter", "prop": "complaint", "label": "carry on, bill later · the letter",
      "tone": "bad", "big": True}]),
   ("She could do only what was paid for, and leave decay under a brand new filling.",
    "وكان يمكنها أن تفعل ما دُفع ثمنه فقط، وتترك تسوّساً تحت حشوة جديدة تماماً.",
    [{"at": "leave", "prop": "one_line_missing", "label": "worse, not better",
      "tone": "bad", "big": True}]),
   ("Or she could stop. She stopped, took everything out, and sat the chair up first.",
    "أو كان يمكنها أن تتوقّف. فتوقّفت، وأخرجت كل شيء، وأجلست الكرسي أولاً.",
    [{"at": "stop", "prop": "chair_up_money", "label": "stop · everything out · chair up",
      "tone": "good", "big": True}]),
 ]),
 ("dental_surgery", "Eleven minutes, and a decision", "إحدى عشرة دقيقة، وقرار", [
   ("Then she said three things: what she had found, what it now cost, and what would happen if Fiona wanted to think.",
    "ثم قالت ثلاثة أمور: ما وجدته، وما تكلفته الآن، وما سيحدث إن أرادت فيونا أن تفكّر.",
    [{"at": "three", "prop": "three_sentences", "label": "found · costs · if you want to think",
      "tone": "good", "big": True}]),
   ("A temporary filling today, a decision next week, and no extra charge for the temporary.",
    "حشوة مؤقتة اليوم، وقرار الأسبوع القادم، ولا رسم إضافي على المؤقتة.",
    [{"at": "temporary", "prop": "safe_meanwhile", "label": "a way to go home and think",
      "tone": "good", "big": True, "term": True}]),
   ("Fiona said carry on. The appointment ran eleven minutes late, and eleven minutes is cheaper than a refund.",
    "قالت فيونا: تابعي. فتأخّر الموعد إحدى عشرة دقيقة، وإحدى عشرة دقيقة أرخص من استرداد.",
    [{"at": "cheaper", "prop": "count_220", "label": "eleven minutes · cheaper than a refund",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d6text3", unit=common.UNIT6, number="Text 3",
 title="The price that grew with the chair back", titleAr="السعر الذي نما والكرسي مُمال",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Ninety pounds was agreed in writing.",
    "ar": "تسعون جنيهاً مُتّفق عليها كتابةً.", "icon": "contract"},
   {"en": "The tooth turns out to need twice as much work.",
    "ar": "ثم يتبيّن أن السنّ يحتاج ضعف العمل.", "icon": "variance"},
   {"en": "Listen for where the chair is during the conversation.",
    "ar": "انتبه لموضع الكرسي أثناء الحوار.", "icon": "question"}],
  "teaser": {"en": "Nobody talks about money with the chair back.",
             "ar": "لا أحد يتحدّث عن المال والكرسي مُمال."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "numb", "ipa": "/nʌm/",
    "def": "unable to feel pain, because of an injection",
    "ar": "مخدَّر", "arDef": "غير قادر على الشعور بالألم، بسبب حُقنة", "icon": "freeze"},
   {"term": "decay", "ipa": "/dɪˈkeɪ/",
    "def": "the part of a tooth that has broken down",
    "ar": "تسوّس", "arDef": "الجزء المتحلّل من السنّ", "icon": "bottle_bad"},
   {"term": "a temporary filling", "ipa": "/ˈtem.pə.rər.i/",
    "def": "a filling meant to last weeks rather than years",
    "ar": "حشوة مؤقتة", "arDef": "حشوة تُراد لأسابيع لا لسنوات", "icon": "patch"},
   {"term": "a refund", "ipa": "/ˈriː.fʌnd/",
    "def": "money given back to a patient",
    "ar": "استرداد", "arDef": "مال يُعاد إلى المريض", "icon": "credit_note"},
   {"term": "I would rather stop and tell you.", "ipa": "",
    "def": "the sentence that replaces billing the difference afterwards",
    "ar": "أفضّل أن أتوقّف وأخبرك.",
    "arDef": "الجملة التي تحلّ محلّ إضافة الفرق لاحقاً", "icon": "hold_back"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "A person lying down with a numb mouth cannot say no. If the price changes, stop, take everything out, sit the chair up, and offer a way to go home and think about it at no extra charge.",
  "ar": "من يستلقي وفمه مخدَّر لا يستطيع أن يقول لا. فإن تغيّر السعر، توقّف، وأخرج كل شيء، وأجلس الكرسي، واعرض سبيلاً للعودة إلى البيت والتفكير بلا رسم إضافي.",
  "icon": "hold_back"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What had been agreed, how, and for how much?",
    "ar": "ما الذي اتُّفق عليه، وكيف، وبكم؟"},
   {"en": "Why can a numb patient not discuss money?",
    "ar": "لماذا لا يستطيع المريض المخدَّر مناقشة المال؟"},
   {"en": "What did Nadia find, and what do x-rays miss?",
    "ar": "ماذا وجدت نادية، وما الذي تفوته الصور؟"},
   {"en": "Name the three choices and what is wrong with the first two.",
    "ar": "اذكر الخيارات الثلاثة وما العيب في الأولين."},
   {"en": "What does she do before saying anything about money?",
    "ar": "ماذا تفعل قبل أن تقول شيئاً عن المال؟"},
   {"en": "What three things does she then say, and what did Fiona decide?",
    "ar": "أيّ ثلاثة أمور تقولها بعد ذلك، وبماذا قرّرت فيونا؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "You are two minutes into a treatment and have found more than you expected. Say out loud, in order, the first four sentences you will use — and say where the chair is while you say each of them.",
  "ar": "مضت دقيقتان على علاج ووجدت أكثر مما توقّعت. قل بصوت مسموع، بالترتيب، أول أربع جمل ستستعملها — وبيّن موضع الكرسي أثناء قول كل منها."},
)

if __name__ == "__main__":
    common.write(LESSON, "d6text3")
