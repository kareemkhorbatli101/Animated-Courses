# -*- coding: utf-8 -*-
"""Unit 4 · Text 3 — They cannot both be whole truths."""
import pcommon as P

PAR = [
 P.para("counter", "Every morning, and I ran out", "كل صباح، ونفد مني", [
  ("Mrs Demir answered the second question and the third one, and the two answers did not fit together.",
   "أجابت السيدة دمير عن السؤال الثاني والثالث، ولم يتّفق الجوابان.",
   [{"at": "fit", "prop": "both_true", "label": "the two answers do not fit", "tone": "bad", "big": True, "term": True}]),
  ("She said she takes it every morning without fail.",
   "قالت إنها تتناوله كل صباح دون أن تفوّت.",
   [{"at": "fail", "icon": "approve", "label": "every morning, without fail", "tone": "neutral"}]),
  ("She also said she ran out a fortnight ago and has been waiting for this one.",
   "وقالت أيضاً إنه نفد منها قبل أسبوعين وإنها تنتظر هذا.",
   [{"at": "fortnight", "icon": "clock_late", "label": "ran out a fortnight ago", "tone": "warn"}]),
  ("Both sentences were said calmly, two minutes apart, by a woman telling the truth as she understood it.",
   "قيلت الجملتان بهدوء، بفارق دقيقتين، من امرأة تقول الحق كما تفهمه.",
   [{"at": "truth", "prop": "both_true", "label": "both said in good faith", "tone": "key", "big": True}])]),

 P.para("counter", "Not a trap", "ليس فخاً", [
  ("They cannot both be whole truths. One of them is a habit described, not a fortnight counted.",
   "لا يمكن أن يكون الجوابان حقيقتين كاملتين. فأحدهما عادة موصوفة، لا أسبوعان محسوبان.",
   [{"at": "habit", "prop": "both_true", "label": "a habit described, not days counted", "tone": "key", "big": True}]),
  ("When a patient says every morning, they often mean that is what I do, not that is what happened.",
   "فحين يقول المريض «كل صباح»، يعني غالباً «هذا ما أفعله»، لا «هذا ما حدث».",
   [{"at": "mean", "icon": "variance", "label": "what I do ≠ what happened", "tone": "warn", "big": True}]),
  ("The wrong move is to point out the contradiction, because that turns a question into an accusation.",
   "والحركة الخاطئة هي الإشارة إلى التناقض، لأن ذلك يحوّل السؤال إلى اتهام.",
   [{"at": "accusation", "icon": "alert_mail", "label": "a question becomes an accusation", "tone": "bad", "big": True}]),
  ("Once accused, a patient defends the first answer, and the first answer was the vague one.",
   "وإذا اتُّهم المريض دافع عن جوابه الأول، والجواب الأول هو الغامض.",
   [{"at": "defends", "icon": "block_rule", "label": "and defends the vaguer answer", "tone": "bad"}])]),

 P.para("counter", "The last one you took", "آخر واحد تناولتِه", [
  ("So Rosa does not mention the two sentences at all. She asks about one morning.",
   "فلا تذكر روزا الجملتين إطلاقاً. بل تسأل عن صباح واحد.",
   [{"at": "one", "prop": "honest_time", "label": "ask about one morning", "tone": "key", "big": True}]),
  ("“When was the last one you took?” Not how often. Not do you remember. When.",
   "«متى آخر واحد تناولتِه؟» لا كم مرة. لا هل تتذكّرين. بل متى.",
   [{"at": "When", "prop": "ask_everybody", "label": "when, not how often", "tone": "key", "big": True, "term": True}]),
  ("A date is a thing a person can look for. A frequency is a thing a person estimates.",
   "فالتاريخ شيء يستطيع المرء أن يبحث عنه. والتكرار شيء يقدّره المرء.",
   [{"at": "estimates", "icon": "two_clocks", "label": "a date is found · a frequency is guessed", "tone": "key", "big": True}]),
  ("Mrs Demir thought, and said, “The Tuesday before last. The one with the storm.”",
   "فكّرت السيدة دمير وقالت: «الثلاثاء قبل الماضي. يوم العاصفة».",
   [{"at": "storm", "prop": "honest_time", "label": "the Tuesday with the storm", "tone": "good", "big": True}])]),

 P.para("dispensary", "Thirteen days", "ثلاثة عشر يوماً", [
  ("Thirteen days. Not a fortnight and not every morning, and neither of her sentences had been a lie.",
   "ثلاثة عشر يوماً. لا أسبوعان ولا كل صباح، ولم تكن أي من جملتيها كذباً.",
   [{"at": "Thirteen", "prop": "honest_time", "label": "thirteen days, found not guessed", "tone": "good", "big": True}]),
  ("Thirteen days changes what Rosa does next. It is long enough to matter for this particular tablet.",
   "وثلاثة عشر يوماً تغيّر ما تفعله روزا بعد ذلك. فهي مدة تكفي لتكون مهمة لهذا القرص بعينه.",
   [{"at": "matter", "icon": "flag_alert", "label": "long enough to matter", "tone": "warn", "big": True}]),
  ("She telephoned the surgery before she handed anything over.",
   "فاتصلت بالعيادة قبل أن تسلّم أي شيء.",
   [{"at": "before", "prop": "channel_surgery", "label": "ring before you hand over", "tone": "key", "big": True}]),
  ("Two sentences that did not fit became one number, and the number was the thing the doctor needed.",
   "جملتان لم تتّفقا صارتا رقماً واحداً، وكان الرقم هو ما يحتاجه الطبيب.",
   [{"at": "number", "icon": "scale_fair", "label": "two sentences → one number", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p4text3", unit=P.UNIT4, number="Text 3",
 title="They cannot both be whole truths", titleAr="لا يمكن أن يكونا حقيقتين كاملتين",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient gives two answers that conflict.", "ar": "مريضة تعطي جوابين متناقضين.", "icon": "two_docs"},
   {"en": "She is not lying in either of them.", "ar": "وهي لا تكذب في أي منهما.", "icon": "approve"},
   {"en": "Listen for the one question Rosa asks.", "ar": "انتبه للسؤال الواحد الذي تسأله روزا.", "icon": "question"}],
  "teaser": {"en": "A date is found. A frequency is guessed.", "ar": "التاريخ يُوجَد. والتكرار يُخمَّن."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a fortnight", "ipa": "/ˈfɔːt.naɪt/", "def": "two weeks",
    "ar": "أسبوعان", "arDef": "أربعة عشر يوماً", "icon": "calendar2"},
   {"term": "to run out", "ipa": "", "def": "to have none left",
    "ar": "ينفد", "arDef": "أن لا يبقى منه شيء", "icon": "empty_account"},
   {"term": "a contradiction", "ipa": "/ˌkɒn.trəˈdɪk.ʃən/", "def": "two statements that cannot both be whole",
    "ar": "تناقض", "arDef": "عبارتان لا يمكن أن تكونا كاملتين معاً", "icon": "two_docs"},
   {"term": "a frequency", "ipa": "/ˈfriː.kwən.si/", "def": "how often something happens",
    "ar": "تكرار", "arDef": "عدد مرات حدوث الشيء", "icon": "two_clocks"},
   {"term": "When was the last one you took?", "ipa": "",
    "def": "asking for a date instead of a habit",
    "ar": "متى آخر واحد تناولته؟",
    "arDef": "طلب تاريخ بدل عادة", "icon": "due_date"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Never point out the contradiction — it turns a question into an accusation. Ask for a date, not a frequency: “When was the last one you took?” Dates are found; frequencies are guessed.",
  "ar": "لا تشر إلى التناقض أبداً — فذلك يحوّل السؤال إلى اتهام. اطلب تاريخاً لا تكراراً: «متى آخر واحد تناولته؟» فالتواريخ تُوجَد والتكرارات تُخمَّن.",
  "icon": "due_date"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What were Mrs Demir's two answers?", "ar": "ما جوابا السيدة دمير؟"},
   {"en": "Why is neither of them a lie?", "ar": "لماذا لا يُعدّ أي منهما كذباً؟"},
   {"en": "What happens if you point out the contradiction?", "ar": "ماذا يحدث إذا أشرت إلى التناقض؟"},
   {"en": "Which answer does an accused patient defend?", "ar": "أي جواب يدافع عنه المريض المتّهم؟"},
   {"en": "What is the difference between a date and a frequency?", "ar": "ما الفرق بين التاريخ والتكرار؟"},
   {"en": "What did Rosa do once she had the number?", "ar": "ماذا فعلت روزا بعد أن حصلت على الرقم؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Mrs Demir found the date by remembering a storm. Collect three anchors people really use — a birthday, a match, a power cut — and write a question for each that uses the anchor instead of the calendar.",
  "ar": "وجدت السيدة دمير التاريخ بتذكّر عاصفة. اجمعوا ثلاث علامات يستخدمها الناس فعلاً — عيد ميلاد، مباراة، انقطاع كهرباء — واكتبوا لكل واحدة سؤالاً يستخدم العلامة بدل التقويم."},
), "p4text3")
