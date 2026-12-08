# -*- coding: utf-8 -*-
"""Text 2 — Four out of ten, and nine weeks."""
import common

P = [
 ("dental_surgery", "A number, and a routine slot", "رقم، وموعد عادي", [
   ("A pain scale asks the patient for a number from nought to ten, where ten is the worst pain they can imagine.",
    "مقياس الألم يطلب من المريض رقماً من صفر إلى عشرة، حيث العشرة أسوأ ألم يمكنه تخيّله.",
    [{"at": "scale", "prop": "ten_scale", "label": "a pain scale",
      "tone": "neutral", "big": True, "term": True}]),
   ("Grace Afolabi said four. Hugo wrote four. The appointment was booked as routine, three weeks away.",
    "قالت غريس أفولابي أربعة. فكتب هيوغو أربعة. وحُدّد الموعد عادياً، بعد ثلاثة أسابيع.",
    [{"at": "routine", "prop": "not_today", "label": "four · routine · three weeks",
      "tone": "bad", "big": True}]),
   ("Nine days later she rang in tears at half past seven in the morning. Nothing in her tooth had changed.",
    "وبعد تسعة أيام اتّصلت باكية في السابعة والنصف صباحاً. ولم يتغيّر شيء في سنّها.",
    [{"at": "tears", "prop": "woke_at_three", "label": "nine days later, in tears",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "Two fours are not the same", "أربعتان ليستا واحدة", [
   ("Ten is the worst pain you can imagine, and people imagine very different things.",
    "العشرة أسوأ ألم تتخيّله، والناس يتخيّلون أموراً شديدة الاختلاف.",
    [{"at": "imagine", "prop": "ten_scale", "label": "ten is imagined, not measured",
      "tone": "key", "big": True}]),
   ("Grace had given birth twice. Against that, a tooth was a four.",
    "كانت غريس قد ولدت مرتين. وبالمقارنة، كان السنّ أربعة.",
    [{"at": "birth", "prop": "two_readings", "label": "measured against what?",
      "tone": "warn", "big": True}]),
   ("A man who has never broken a bone might give the same tooth an eight.",
    "ورجل لم يُكسر له عظم قد يعطي السنّ نفسه ثمانية.",
    [{"at": "eight", "prop": "count_220", "label": "same tooth · four, or eight",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "What cannot be stretched", "ما لا يمكن تمطيطه", [
   ("Sleep cannot be exaggerated. Chewing cannot be exaggerated. Painkillers taken in a week cannot be exaggerated.",
    "النوم لا يمكن تهويله. والمضغ لا يمكن تهويله. ومسكّنات أسبوع لا يمكن تهويلها.",
    [{"at": "Sleep", "prop": "woke_at_three", "label": "three things that cannot be stretched",
      "tone": "key", "big": True}]),
   ("So Fairgate asks three behaviour questions after the number, every time, in the same order.",
    "فتسأل فيرغيت ثلاثة أسئلة عن السلوك بعد الرقم، كل مرة، بالترتيب نفسه.",
    [{"at": "three", "prop": "name_number_action", "label": "three questions, same order",
      "tone": "good", "big": True}]),
   ("Does it wake you up? What have you stopped eating? How many painkillers this week?",
    "هل يوقظك؟ وما الذي توقّفت عن أكله؟ وكم مسكّناً هذا الأسبوع؟",
    [{"at": "wake", "prop": "how_many_left", "label": "wake · stopped eating · how many",
      "tone": "good", "big": True, "term": True}]),
 ]),
 ("practice_office", "A number four and a life nine", "رقم أربعة وحياة تسعة", [
   ("Grace's answers were: every night, anything cold, and fourteen tablets in six days.",
    "كانت أجوبة غريس: كل ليلة، وأيّ شيء بارد، وأربعة عشر قرصاً في ستة أيام.",
    [{"at": "fourteen", "prop": "count_220", "label": "every night · cold · fourteen",
      "tone": "bad", "big": True}]),
   ("Her number was a four and her life was a nine. Both of those were true at the same time.",
    "كان رقمها أربعة وحياتها تسعة. وكان الأمران صحيحين في الوقت نفسه.",
    [{"at": "nine", "prop": "ten_scale", "label": "a four, and a nine",
      "tone": "key", "big": True}]),
   ("Lena Brandt calls the number a door handle. It gets you into the conversation. It is not the room.",
    "تسمّي لينا براندت الرقم مقبض باب. فهو يُدخلك الحوار. لكنه ليس الغرفة.",
    [{"at": "handle", "prop": "first_then", "label": "a door handle, not the room",
      "tone": "key", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d7text2", unit=common.UNIT7, number="Text 2",
 title="Four out of ten, and nine weeks", titleAr="أربعة من عشرة، وتسعة أسابيع",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient scores her pain four out of ten.",
    "ar": "مريضة تعطي ألمها أربعة من عشرة.", "icon": "scale_fair"},
   {"en": "She has not slept through a night since October.",
    "ar": "ولم تنم ليلة كاملة منذ أكتوبر.", "icon": "clock_late"},
   {"en": "Listen for the three questions that cannot be exaggerated.",
    "ar": "انتبه للأسئلة الثلاثة التي لا يمكن تهويلها.", "icon": "question"}],
  "teaser": {"en": "The number is a door handle. It is not the room.",
             "ar": "الرقم مقبض باب. وليس الغرفة."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a pain scale", "ipa": "",
    "def": "nought to ten, where ten is the worst pain imaginable",
    "ar": "مقياس ألم", "arDef": "من صفر إلى عشرة، والعشرة أسوأ ألم يُتخيّل", "icon": "scale_fair"},
   {"term": "routine", "ipa": "/ruːˈtiːn/",
    "def": "usual, and not urgent",
    "ar": "عادي", "arDef": "معتاد وغير عاجل", "icon": "schedule"},
   {"term": "to triage", "ipa": "/ˈtriː.ɑːʒ/",
    "def": "to sort patients by how urgently they need to be seen",
    "ar": "أن يفرز", "arDef": "ترتيب المرضى بحسب عجلة حاجتهم", "icon": "rush"},
   {"term": "to exaggerate", "ipa": "/ɪɡˈzadʒ.ə.reɪt/",
    "def": "to make something sound bigger than it is",
    "ar": "أن يهوّل", "arDef": "أن يجعل الشيء يبدو أكبر مما هو", "icon": "variance"},
   {"term": "Does it wake you up?", "ipa": "",
    "def": "the first of the three questions a patient cannot stretch",
    "ar": "هل يوقظك؟",
    "arDef": "أول الأسئلة الثلاثة التي لا يستطيع المريض تمطيطها", "icon": "clock_late"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "A number out of ten measures the patient's imagination as much as their tooth, so two fours are not the same four. Sleep, chewing and painkillers cannot be exaggerated — ask those three, in that order, every time.",
  "ar": "الرقم من عشرة يقيس خيال المريض بقدر ما يقيس سنّه، فالأربعتان ليستا واحدة. والنوم والمضغ والمسكّنات لا يمكن تهويلها — فاسأل هذه الثلاثة، بهذا الترتيب، كل مرة.",
  "icon": "scale_fair"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What is a pain scale, and what did Grace score?",
    "ar": "ما مقياس الألم، وبكم قدّرت غريس؟"},
   {"en": "What happened nine days after the appointment was booked?",
    "ar": "ماذا حدث بعد تسعة أيام من تحديد الموعد؟"},
   {"en": "Why are two fours not the same four?",
    "ar": "لماذا الأربعتان ليستا واحدة؟"},
   {"en": "Which three things cannot be exaggerated?",
    "ar": "أيّ ثلاثة أمور لا يمكن تهويلها؟"},
   {"en": "What are the three behaviour questions, and what were Grace's answers?",
    "ar": "ما أسئلة السلوك الثلاثة، وما أجوبة غريس؟"},
   {"en": "What does Lena compare the number to?",
    "ar": "بماذا تشبّه لينا الرقم؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Ask a partner the three behaviour questions, in order, without using the word pain in any of them. Then say which of their three answers you would act on first, and what you would do about it today.",
  "ar": "اسأل زميلاً أسئلة السلوك الثلاثة، بالترتيب، دون استعمال كلمة «ألم» في أيّ منها. ثم قل أيّ أجوبته الثلاثة ستتصرّف بناءً عليه أولاً، وما ستفعله بشأنه اليوم."},
)

if __name__ == "__main__":
    common.write(LESSON, "d7text2")
