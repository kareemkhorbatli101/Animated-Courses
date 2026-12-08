# -*- coding: utf-8 -*-
"""Text 1 — Nine things, and one of them stuck."""
import common

P = [
 ("dental_surgery", "Ninety seconds at the door", "تسعون ثانية عند الباب", [
   ("Peter Hallam had a tooth out on a Tuesday morning. An extraction is the removal of a tooth.",
    "خُلع لبيتر هالام سنّ صباح الثلاثاء. والخلع هو إزالة سنّ.",
    [{"at": "extraction", "icon": "scissors", "label": "an extraction",
      "tone": "key", "term": True}]),
   ("At the surgery door, with his coat half on, he was given nine instructions in about ninety seconds.",
    "وعند باب الغرفة، ومعطفه نصف ملبوس، أُعطي تسع تعليمات في نحو تسعين ثانية.",
    [{"at": "nine", "prop": "three_on_card", "label": "nine instructions, ninety seconds",
      "tone": "bad", "big": True}]),
   ("He is a competent man of fifty-four. He got home and remembered no smoking, which he does not do anyway.",
    "وهو رجل كفؤ في الرابعة والخمسين. وصل البيت وتذكّر «لا تدخين»، وهو لا يدخّن أصلاً.",
    [{"at": "smoking", "prop": "one_line_missing", "label": "one of nine, and useless",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "Three things against him", "ثلاثة أمور ضدّه", [
   ("He was numb, and a numb face is strangely absorbing. Numb means unable to feel, because of an injection.",
    "كان مخدَّراً، والوجه المخدَّر مُستغرِق بشكل غريب. و«مخدَّر» تعني غير قادر على الإحساس، بسبب حُقنة.",
    [{"at": "Numb", "icon": "freeze", "label": "numb", "tone": "key", "term": True}]),
   ("He was relieved it was over, which uses up more attention than people expect.",
    "وكان مرتاحاً لانتهائه، وهذا يستهلك انتباهاً أكثر مما يتوقّع الناس.",
    [{"at": "relieved", "prop": "two_readings", "label": "relief uses attention",
      "tone": "warn"}]),
   ("And he was standing up with his coat on, which the body reads as leaving. A person leaving a room is not listening.",
    "وكان واقفاً ومعطفه عليه، وهذا ما يقرأه الجسد: مغادرة. والشخص المغادر غرفةً لا يستمع.",
    [{"at": "leaving", "prop": "doors_open", "label": "a leaving body does not listen",
      "tone": "key", "big": True}]),
 ]),
 ("dental_surgery", "Three, and one is a time", "ثلاثة، وأحدها وقت", [
   ("So the instructions moved. They are given in the chair, before the patient sits up.",
    "فتحرّكت التعليمات. تُعطى في الكرسي، قبل أن يجلس المريض.",
    [{"at": "chair", "prop": "chair_up_money", "label": "in the chair, before sitting up",
      "tone": "good", "big": True}]),
   ("And the number came down from nine to three. Three is where it stops falling off.",
    "ونزل العدد من تسعة إلى ثلاثة. والثلاثة هي حيث يتوقّف التساقط.",
    [{"at": "three", "prop": "three_on_card", "label": "nine becomes three",
      "tone": "key", "big": True, "term": True}]),
   ("Three things, and one of them must be a time. A time turns advice into an appointment with yourself.",
    "ثلاثة أمور، وأحدها يجب أن يكون وقتاً. فالوقت يحوّل النصيحة إلى موعد مع نفسك.",
    [{"at": "time", "prop": "honest_time", "label": "take them at two, not when it hurts",
      "tone": "good", "big": True}]),
 ]),
 ("reception", "Six on the card", "ستة على البطاقة", [
   ("The other six did not disappear. They went on a card, under a line that says the things you can read later.",
    "والستة الأخرى لم تختفِ. ذهبت إلى بطاقة، تحت سطر يقول: أمور تستطيع قراءتها لاحقاً.",
    [{"at": "card", "prop": "three_on_card", "label": "six, on a card",
      "tone": "good", "big": True}]),
   ("The card has the practice number in a size you can read without glasses, and the out-of-hours number underneath.",
    "وعلى البطاقة رقم العيادة بحجم تقرؤه دون نظّارة، ورقم خارج ساعات العمل تحته.",
    [{"at": "out-of-hours", "prop": "ring_us_three", "label": "the number nobody can find",
      "tone": "good", "big": True}]),
   ("Peter came back for a review and could repeat all three. He had also read the other six, because he had them in his pocket.",
    "وعاد بيتر للمراجعة واستطاع تكرار الثلاثة كلها. وقرأ الستة الأخرى أيضاً، لأنها كانت في جيبه.",
    [{"at": "pocket", "prop": "notes_line", "label": "in his pocket, not his memory",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d9text1", unit=common.UNIT9, number="Text 1",
 title="Nine things, and one of them stuck", titleAr="تسعة أمور، وواحد منها ثبت",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Nine instructions, given at a door in ninety seconds.",
    "ar": "تسع تعليمات، تُعطى عند باب في تسعين ثانية.", "icon": "log_list"},
   {"en": "He remembered the one that did not apply to him.",
    "ar": "وتذكّر الواحدة التي لا تنطبق عليه.", "icon": "variance"},
   {"en": "Listen for the three things working against him.",
    "ar": "انتبه للأمور الثلاثة التي كانت ضدّه.", "icon": "question"}],
  "teaser": {"en": "A person leaving a room is not listening.",
             "ar": "الشخص المغادر غرفةً لا يستمع."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an extraction", "ipa": "/ɪkˈstræk.ʃən/",
    "def": "the removal of a tooth",
    "ar": "خلع", "arDef": "إزالة سنّ", "icon": "scissors"},
   {"term": "numb", "ipa": "/nʌm/",
    "def": "unable to feel, because of an injection",
    "ar": "مخدَّر", "arDef": "غير قادر على الإحساس، بسبب حُقنة", "icon": "freeze"},
   {"term": "gauze", "ipa": "/ɡɔːz/",
    "def": "soft material bitten on to stop bleeding",
    "ar": "شاش", "arDef": "مادة لينة يُعضّ عليها لإيقاف النزف", "icon": "patch"},
   {"term": "to be relieved", "ipa": "/rɪˈliːvd/",
    "def": "glad that something difficult is over",
    "ar": "أن يرتاح", "arDef": "أن يُسرّ بانتهاء أمر صعب", "icon": "approve"},
   {"term": "the out-of-hours number", "ipa": "",
    "def": "who to ring when the practice is shut",
    "ar": "رقم خارج ساعات العمل", "arDef": "بمن تتّصل عندما تُغلق العيادة", "icon": "phone_call"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "A numb, relieved patient standing up with their coat on is not listening. Give three instructions in the chair, make one of them a time, and put the other six on a card with the numbers in a size that can be read without glasses.",
  "ar": "المريض المخدَّر المرتاح الواقف ومعطفه عليه لا يستمع. أعطِ ثلاث تعليمات في الكرسي، واجعل إحداها وقتاً، وضع الستة الأخرى على بطاقة بأرقام بحجم يُقرأ دون نظّارة.",
  "icon": "log_list"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What is an extraction, and when was Peter's?",
    "ar": "ما الخلع، ومتى كان خلع بيتر؟"},
   {"en": "How many instructions, in how long, and where?",
    "ar": "كم تعليمة، في كم وقت، وأين؟"},
   {"en": "Which one did he remember, and why was that useless?",
    "ar": "أيّها تذكّر، ولماذا كانت بلا نفع؟"},
   {"en": "What three things were working against him?",
    "ar": "ما الأمور الثلاثة التي كانت ضدّه؟"},
   {"en": "Where are instructions given now, and how many?",
    "ar": "أين تُعطى التعليمات الآن، وكم عددها؟"},
   {"en": "Why must one of the three be a time?",
    "ar": "لماذا يجب أن يكون أحد الثلاثة وقتاً؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Take a procedure you do often. Say the three things out loud, with one of them containing a clock time. Then name three more that belong on the card rather than in the sentence, and say where you would be standing while you spoke.",
  "ar": "خُذ إجراءً تجريه كثيراً. وقل الأمور الثلاثة بصوت مسموع، وأحدها فيه وقت بالساعة. ثم سمِّ ثلاثة أخرى تنتمي إلى البطاقة لا إلى الجملة، وبيّن أين ستكون واقفاً أثناء كلامك."},
)

if __name__ == "__main__":
    common.write(LESSON, "d9text1")
