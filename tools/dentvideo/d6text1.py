# -*- coding: utf-8 -*-
"""Text 1 — Before the chair goes back."""
import common

P = [
 ("dental_surgery", "A number in a corridor", "رقم في ممرّ", [
   ("Ruth Ngozi asked what her two fillings would cost while Nadia was walking past her in the corridor.",
    "سألت روث نغوزي عن تكلفة حشوتيها بينما كانت نادية تمرّ بجانبها في الممرّ.",
    [{"at": "corridor", "prop": "estimate_card", "label": "a price asked in a corridor",
      "tone": "warn", "big": True}]),
   ("Nadia said about a hundred and forty. She had not looked at the chart, so she said the word about.",
    "قالت نادية: نحو مئة وأربعين. ولم تكن قد نظرت في المخطّط، فقالت كلمة «نحو».",
    [{"at": "about", "prop": "a_while", "label": "the word nobody hears",
      "tone": "bad", "big": True}]),
   ("Ruth heard a hundred and forty. The bill was two hundred and ten, and she paid it and never came back.",
    "سمعت روث مئة وأربعين. وكانت الفاتورة مئتين وعشرة، فدفعتها ولم تعد قطّ.",
    [{"at": "ten", "prop": "count_220", "label": "a hundred and forty · two hundred and ten",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "Did she ever hold a piece of paper", "هل أمسكت ورقةً قطّ", [
   ("Nothing clinical had gone wrong. One tooth needed three surfaces, which the x-ray had shown and the notes recorded.",
    "لم يحدث خطأ علاجي. فقد احتاج أحد الأسنان ثلاثة أسطح، وهو ما أظهرته الصورة وسجّلته الملاحظات.",
    [{"at": "notes", "prop": "notes_line", "label": "written in the notes — afterwards",
      "tone": "neutral"}]),
   ("Beatriz, the practice manager, asked Nadia one question. Did Ruth ever hold a piece of paper?",
    "سألت بياتريس، مديرة العيادة، نادية سؤالاً واحداً: هل أمسكت روث ورقةً قطّ؟",
    [{"at": "paper", "prop": "estimate_card", "label": "one question, and only one",
      "tone": "key", "big": True}]),
   ("Nadia said no. Beatriz said then it did not happen, and she was right.",
    "قالت نادية لا. فقالت بياتريس: إذن لم يحدث، وكانت محقّة.",
    [{"at": "happen", "prop": "blank_name", "label": "no paper · no conversation",
      "tone": "bad", "big": True}]),
 ]),
 ("dental_surgery", "Four parts, before the chair", "أربعة أجزاء، قبل الكرسي", [
   ("An estimate is a written list of what is planned and what each item costs.",
    "التقدير قائمة مكتوبة بما هو مخطّط وبتكلفة كل بند.",
    [{"at": "written", "prop": "estimate_card", "label": "an estimate",
      "tone": "key", "big": True, "term": True}]),
   ("The number is written down, before the chair goes back, and the patient is given their own copy.",
    "يُكتب الرقم، قبل أن يُمال الكرسي، ويُعطى المريض نسخته.",
    [{"at": "before", "prop": "chair_up_money", "label": "sitting up · copy in hand",
      "tone": "good", "big": True}]),
   ("And then the fourth part, which looks strange written down and is the part that works.",
    "ثم الجزء الرابع، الذي يبدو غريباً مكتوباً وهو الجزء الذي ينفع.",
    [{"at": "fourth", "prop": "four_part_no", "label": "four parts, and the fourth is odd",
      "tone": "key", "big": True}]),
 ]),
 ("dental_surgery", "Say the total out loud", "قل المجموع بصوت مسموع", [
   ("The patient is asked to say the total back. A patient who says two hundred and ten has heard two hundred and ten.",
    "يُطلب من المريض أن يكرّر المجموع. فمن يقول مئتين وعشرة فقد سمع مئتين وعشرة.",
    [{"at": "says", "prop": "say_it_back", "label": "say the total back to me",
      "tone": "good", "big": True, "term": True}]),
   ("Nadia disliked the rule for a month. She said it made her feel like a shopkeeper.",
    "كرهت نادية القاعدة شهراً. وقالت إنها جعلتها تشعر كأنها صاحبة دكّان.",
    [{"at": "shopkeeper", "prop": "ceiling_talk", "label": "it felt like shopkeeping",
      "tone": "warn"}]),
   ("Then a patient said eighty back to her instead of a hundred and eighty, and she never complained again.",
    "ثم كرّر مريض أمامها ثمانين بدلاً من مئة وثمانين، فلم تشتكِ بعدها قطّ.",
    [{"at": "eighty", "prop": "two_readings", "label": "eighty · a hundred and eighty",
      "tone": "bad", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d6text1", unit=common.UNIT6, number="Text 1",
 title="Before the chair goes back", titleAr="قبل أن يُمال الكرسي",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient asks the price in a corridor.",
    "ar": "مريضة تسأل عن السعر في ممرّ.", "icon": "price_tag"},
   {"en": "Nothing clinical goes wrong, and she never comes back.",
    "ar": "ولا يحدث خطأ علاجي، ولا تعود قطّ.", "icon": "question"},
   {"en": "Listen for the four parts of the rule.",
    "ar": "انتبه لأجزاء القاعدة الأربعة.", "icon": "agenda"}],
  "teaser": {"en": "Did she ever hold a piece of paper?",
             "ar": "هل أمسكت ورقةً قطّ؟"}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an estimate", "ipa": "/ˈes.tɪ.mət/",
    "def": "a written list of planned work and what each item costs",
    "ar": "تقدير", "arDef": "قائمة مكتوبة بالعمل المخطّط وتكلفة كل بند", "icon": "contract"},
   {"term": "a filling", "ipa": "/ˈfɪl.ɪŋ/",
    "def": "a repair to a tooth that has decay in it",
    "ar": "حشوة", "arDef": "ترميم لسنّ فيه تسوّس", "icon": "patch"},
   {"term": "a surface", "ipa": "/ˈsɜː.fɪs/",
    "def": "one face of a tooth that is being repaired",
    "ar": "سطح", "arDef": "وجه من وجوه السنّ الذي يُرمّم", "icon": "scale_fair"},
   {"term": "about", "ipa": "/əˈbaʊt/",
    "def": "the word that makes a patient hear only the number after it",
    "ar": "نحو", "arDef": "الكلمة التي تجعل المريض يسمع الرقم بعدها فقط", "icon": "variance"},
   {"term": "Could you say that back to me?", "ipa": "",
    "def": "the fourth part of the rule, and the one that works",
    "ar": "هل يمكنك أن تكرّر ذلك لي؟",
    "arDef": "الجزء الرابع من القاعدة، وهو الذي ينفع", "icon": "role_card"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "A figure said in a corridor belongs to nobody. Write the number down, write it before the chair goes back, give the patient a copy, and ask them to say the total out loud.",
  "ar": "الرقم الذي يُقال في ممرّ لا يملكه أحد. اكتب الرقم، واكتبه قبل أن يُمال الكرسي، وأعطِ المريض نسخة، واطلب منه أن يقول المجموع بصوت مسموع.",
  "icon": "contract"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "Where did Ruth ask the price, and what did Nadia answer?",
    "ar": "أين سألت روث عن السعر، وبماذا أجابت نادية؟"},
   {"en": "Why did Nadia use the word about?",
    "ar": "لماذا استعملت نادية كلمة «نحو»؟"},
   {"en": "Why was the bill higher, and had anything gone wrong clinically?",
    "ar": "لماذا كانت الفاتورة أعلى، وهل حدث خطأ علاجي؟"},
   {"en": "What single question did Beatriz ask?",
    "ar": "ما السؤال الواحد الذي سألته بياتريس؟"},
   {"en": "Give the four parts of the rule.",
    "ar": "اذكر أجزاء القاعدة الأربعة."},
   {"en": "What changed Nadia's mind about the fourth part?",
    "ar": "ما الذي غيّر رأي نادية في الجزء الرابع؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Say out loud the sentence you would use to give a patient a total of two hundred and ten, in writing, before the chair goes back. It must contain the number twice and the word about not at all. Then say the sentence that asks them to repeat it, in a way that does not sound like a test.",
  "ar": "قل بصوت مسموع الجملة التي ستستعملها لإعطاء مريض مجموعاً قدره مئتان وعشرة، كتابةً، قبل أن يُمال الكرسي. ويجب أن تحتوي الرقم مرتين وألّا تحتوي كلمة «نحو» إطلاقاً. ثم قل الجملة التي تطلب منه تكرارها، بطريقة لا تبدو اختباراً."},
)

if __name__ == "__main__":
    common.write(LESSON, "d6text1")
