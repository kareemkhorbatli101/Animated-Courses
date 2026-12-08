# -*- coding: utf-8 -*-
"""Text 1 — Sharp, or an ache."""
import common

P = [
 ("dental_surgery", "One word for everything", "كلمة واحدة لكل شيء", [
   ("Tomasz Wrona sat down and said, it just hurts. Then he waited, because he thought he had answered.",
    "جلس توماش ورونا وقال: إنه يؤلم فقط. ثم انتظر، لأنه ظنّ أنه أجاب.",
    [{"at": "hurts", "prop": "plain_words", "label": "one word for everything",
      "tone": "warn", "big": True}]),
   ("Nadia asked what kind of pain. He said bad pain. She asked where, and he moved his hand across half his face.",
    "سألت نادية عن نوع الألم. فقال: ألم شديد. وسألت عن موضعه، فمرّر يده على نصف وجهه.",
    [{"at": "half", "prop": "open_question", "label": "half a face is not a place",
      "tone": "bad", "big": True}]),
   ("This is not an unhelpful patient. This is a man with no words for the inside of his own mouth.",
    "هذا ليس مريضاً غير متعاون. بل رجل لا كلمات عنده لداخل فمه.",
    [{"at": "words", "prop": "their_word", "label": "no words, not no cooperation",
      "tone": "key", "big": True}]),
 ]),
 ("practice_office", "Four things, and one word", "أربعة أمور، وكلمة واحدة", [
   ("A patient has one word for pain. A clinician needs four things: what kind, where, how long, and what sets it off.",
    "للمريض كلمة واحدة للألم. والطبيب يحتاج أربعة أمور: النوع، والموضع، والمدة، وما يُحرّضه.",
    [{"at": "four", "prop": "four_part_no", "label": "kind · place · length · trigger",
      "tone": "key", "big": True}]),
   ("An open question is one the patient must answer in their own words. What kind of pain is it?",
    "السؤال المفتوح هو ما يجب أن يجيبه المريض بكلماته. ما نوع الألم؟",
    [{"at": "open", "prop": "open_question", "label": "an open question",
      "tone": "warn", "big": True, "term": True}]),
   ("A closed pair is two words offered to choose between. Is it sharp, or is it a dull ache?",
    "والزوج المغلق كلمتان تُعرضان للاختيار بينهما. هل هو حادّ، أم وجع خفيف ممتدّ؟",
    [{"at": "closed", "prop": "sharp_or_ache", "label": "a closed pair",
      "tone": "good", "big": True, "term": True}]),
 ]),
 ("dental_surgery", "Why the polite question fails", "لماذا يفشل السؤال المؤدَّب", [
   ("Open questions are polite, and here they fail, because the patient does not have the vocabulary.",
    "الأسئلة المفتوحة مؤدَّبة، وهي تفشل هنا، لأن المريض لا يملك المفردات.",
    [{"at": "fail", "prop": "closed_question", "label": "polite, and useless",
      "tone": "bad", "big": True}]),
   ("So they say bad, or terrible, or it just hurts, and then they feel stupid for saying it.",
    "فيقولون: شديد، أو فظيع، أو يؤلم فقط، ثم يشعرون بالغباء لقولهم ذلك.",
    [{"at": "stupid", "prop": "never_nuisance", "label": "and then they feel stupid",
      "tone": "bad", "big": True}]),
   ("Sharp means short and like a point — it arrives and goes. An ache is slow, spread out, and does not stop.",
    "«حادّ» تعني قصيراً كالنقطة — يأتي ويذهب. و«الوجع» بطيء ممتدّ ولا يتوقّف.",
    [{"at": "Sharp", "prop": "sharp_or_ache", "label": "sharp · an ache",
      "tone": "key", "big": True}]),
 ]),
 ("dental_surgery", "The patient's own words", "كلمات المريض نفسه", [
   ("Nadia gave him the pair, and he said: an ache. It sits there. The whole appointment moved.",
    "أعطته نادية الزوج، فقال: وجع. يمكث هناك. فتحرّك الموعد كله.",
    [{"at": "sits", "prop": "sharp_or_ache", "label": "“an ache — it sits there”",
      "tone": "good", "big": True}]),
   ("Then a second pair. Does it come when you bite, or does it come on its own? On its own, he said. At night.",
    "ثم زوج ثانٍ. هل يأتي عند العضّ، أم يأتي من تلقاء نفسه؟ من تلقاء نفسه، قال. في الليل.",
    [{"at": "own", "prop": "woke_at_three", "label": "on its own · at night",
      "tone": "warn", "big": True}]),
   ("She wrote his words in the notes, in quotation marks. It sits there, at night is worth more in six months than moderate pain.",
    "وكتبت كلماته في الملاحظات، بين علامتَي تنصيص. فـ«يمكث هناك، في الليل» أثمن بعد ستة أشهر من «ألم متوسط».",
    [{"at": "quotation", "prop": "their_word", "label": "his words, not a translation",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d7text1", unit=common.UNIT7, number="Text 1",
 title="Sharp, or an ache", titleAr="حادّ، أم وجع",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient has exactly one word for pain.",
    "ar": "مريض لديه كلمة واحدة فقط للألم.", "icon": "question"},
   {"en": "Polite questions make it worse.",
    "ar": "والأسئلة المؤدَّبة تزيد الأمر سوءاً.", "icon": "variance"},
   {"en": "Listen for the two pairs she offers.",
    "ar": "انتبه للزوجين الذين تعرضهما.", "icon": "two_docs"}],
  "teaser": {"en": "He had all of it ten minutes ago. He just did not have the words.",
             "ar": "كان كل ذلك عنده قبل عشر دقائق. لكنه لم يملك الكلمات."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an open question", "ipa": "",
    "def": "one the patient must answer in their own words",
    "ar": "سؤال مفتوح", "arDef": "ما يجب أن يجيبه المريض بكلماته", "icon": "question"},
   {"term": "a closed pair", "ipa": "",
    "def": "two words offered for the patient to choose between",
    "ar": "زوج مغلق", "arDef": "كلمتان تُعرضان ليختار المريض بينهما", "icon": "two_docs"},
   {"term": "sharp", "ipa": "/ʃɑːp/",
    "def": "short and like a point, arriving and going",
    "ar": "حادّ", "arDef": "قصير كالنقطة، يأتي ويذهب", "icon": "scissors"},
   {"term": "a dull ache", "ipa": "/dʌl eɪk/",
    "def": "slow, spread out, and not stopping",
    "ar": "وجع خفيف ممتدّ", "arDef": "بطيء ممتدّ ولا يتوقّف", "icon": "clock_late"},
   {"term": "a trigger", "ipa": "/ˈtrɪɡ.ər/",
    "def": "the thing that sets a pain off",
    "ar": "مُحرِّض", "arDef": "ما يُحرّض الألم", "icon": "flag_alert"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "A patient who says it just hurts is not being difficult — they have no vocabulary for the inside of their own mouth. Offer two ordinary words and let them pick, then write down the words they picked rather than your translation of them.",
  "ar": "من يقول «يؤلم فقط» ليس متعنّتاً — بل لا مفردات له لداخل فمه. اعرض كلمتين عاديتين واتركه يختار، ثم اكتب الكلمتين التي اختارهما لا ترجمتك لهما.",
  "icon": "two_docs"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What are the only words Tomasz has?",
    "ar": "ما الكلمات الوحيدة التي يملكها توماش؟"},
   {"en": "What four things does a clinician need?",
    "ar": "ما الأمور الأربعة التي يحتاجها الطبيب؟"},
   {"en": "What is the difference between an open question and a closed pair?",
    "ar": "ما الفرق بين السؤال المفتوح والزوج المغلق؟"},
   {"en": "Why do polite open questions fail here?",
    "ar": "لماذا تفشل الأسئلة المفتوحة المؤدَّبة هنا؟"},
   {"en": "What do sharp and a dull ache each mean?",
    "ar": "ماذا تعني «حادّ» و«وجع خفيف ممتدّ»؟"},
   {"en": "How does Nadia record what he said, and why?",
    "ar": "كيف تسجّل نادية ما قاله، ولماذا؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Choose a symptom you ask about often. Turn the open question you normally use into a closed pair of two ordinary words, say it out loud twice, and then say the second pair you would use after whichever answer you get.",
  "ar": "اختر عرَضاً تسأل عنه كثيراً. وحوّل السؤال المفتوح الذي تستعمله عادةً إلى زوج مغلق من كلمتين عاديتين، وقله بصوت مسموع مرتين، ثم قل الزوج الثاني الذي ستستعمله بعد أيّ جواب تحصل عليه."},
)

if __name__ == "__main__":
    common.write(LESSON, "d7text1")
