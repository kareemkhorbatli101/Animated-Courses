# -*- coding: utf-8 -*-
"""Unit 10 · Text 2 — The Friday nobody wrote down."""
import pcommon as P

PAR = [
 P.para("dispensary", "A near miss", "خطأ كاد يقع", [
  ("On a Friday in July, Samir picked up the wrong strength of a heart tablet.",
   "في جمعة من يوليو، أخذ سمير العيار الخطأ من قرص للقلب.",
   [{"at": "wrong", "prop": "near_miss", "label": "the wrong strength, picked up", "tone": "bad", "big": True}]),
  ("Rosa caught it at the final check, forty seconds before the bag was sealed.",
   "واكتشفتها روزا في الفحص النهائي، أربعين ثانية قبل إغلاق الكيس.",
   [{"at": "caught", "icon": "approve", "label": "caught at the final check", "tone": "good", "big": True}]),
  ("Nobody was harmed. Nobody outside the dispensary ever knew.",
   "ولم يُصَب أحد. ولم يعلم أحد خارج غرفة التحضير قطّ.",
   [{"at": "harmed", "prop": "safety_net", "label": "nobody was harmed", "tone": "good"}]),
  ("And nobody wrote it down, which is the only part that mattered.",
   "ولم يكتبها أحد، وهذا الجزء الوحيد الذي كان مهمّاً.",
   [{"at": "wrote", "prop": "blank_name", "label": "nobody wrote it down", "tone": "bad", "big": True}])]),

 P.para("dispensary", "Why a near miss is worth more", "لماذا الخطأ الذي كاد يقع أثمن", [
  ("A near miss is an error that was caught before it reached the patient.",
   "الخطأ الذي كاد يقع هو خطأ اكتُشف قبل أن يصل إلى المريض.",
   [{"at": "caught", "prop": "near_miss", "label": "a near miss", "tone": "key", "big": True, "term": True}]),
  ("It carries all the information of a real error and none of the harm.",
   "ويحمل كل معلومات الخطأ الحقيقي ولا شيء من ضرره.",
   [{"at": "none", "prop": "two_readings", "label": "all the information, no harm", "tone": "good", "big": True}]),
  ("It is the cheapest lesson a pharmacy will ever be offered.",
   "وهو أرخص درس تُعرَض عليه صيدلية.",
   [{"at": "cheapest", "prop": "count_220", "label": "the cheapest lesson there is", "tone": "key", "big": True}]),
  ("And it is thrown away almost every time, because nothing happened.",
   "ويُرمى في كل مرة تقريباً، لأن شيئاً لم يحدث.",
   [{"at": "thrown", "prop": "bin_waste", "label": "thrown away, every time", "tone": "bad", "big": True}])]),

 P.para("dispensary", "What the Friday was really about", "ما كانت تلك الجمعة عنه حقّاً", [
  ("In September the same thing happened again, with a different technician.",
   "وفي سبتمبر حدث الأمر نفسه مرة أخرى، مع فنّي آخر.",
   [{"at": "again", "icon": "duplicate", "label": "the same thing, again", "tone": "bad", "big": True}]),
  ("Then Rosa looked at the shelf. Two strengths, same box, same colour, side by side.",
   "فنظرت روزا إلى الرفّ. عيارَان، العلبة نفسها واللون نفسه، جنباً إلى جنب.",
   [{"at": "side", "prop": "on_the_shelf", "label": "two strengths, side by side", "tone": "bad", "big": True}]),
  ("The July near miss was never about Samir. It was about the shelf.",
   "فالخطأ في يوليو لم يكن عن سمير أصلاً. بل كان عن الرفّ.",
   [{"at": "shelf", "prop": "no_blame", "label": "about the shelf, not the person", "tone": "key", "big": True}]),
  ("Two months and a second technician were the price of not writing it down.",
   "وكان شهران وفنّي ثانٍ هما ثمن عدم كتابتها.",
   [{"at": "price", "prop": "count_220", "label": "the price of silence", "tone": "bad", "big": True}])]),

 P.para("dispensary", "A sentence, not a form", "جملة، لا استمارة", [
  ("People will not fill in a form about something that did not happen.",
   "والناس لا يملؤون استمارة عن شيء لم يحدث.",
   [{"at": "form", "prop": "tick_form", "label": "nobody fills in the form", "tone": "warn"}]),
  ("So Rosa asked for one line in a book: the date, the two things, and nothing else.",
   "فطلبت روزا سطراً واحداً في دفتر: التاريخ، والشيئان، ولا شيء غير ذلك.",
   [{"at": "line", "prop": "wall_page", "label": "one line, in a book", "tone": "good", "big": True}]),
  ("No name of the person who did it. That is a rule, not a kindness.",
   "ولا اسم لمن فعلها. وهذه قاعدة، لا لطف.",
   [{"at": "name", "prop": "no_blame", "label": "no names — a rule, not a kindness", "tone": "key", "big": True, "term": True}]),
  ("By December the book had thirty-one lines, and the shelf had been rebuilt twice.",
   "وبحلول ديسمبر كان في الدفتر واحد وثلاثون سطراً، وقد أُعيد بناء الرفّ مرتين.",
   [{"at": "thirty-one", "prop": "count_220", "label": "thirty-one lines by December", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p10text2", unit=P.UNIT10, number="Text 2",
 title="The Friday nobody wrote down", titleAr="الجمعة التي لم يكتبها أحد",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "The wrong strength, caught in time.", "ar": "العيار الخطأ، اكتُشف في الوقت.", "icon": "flag_alert"},
   {"en": "Nobody was harmed, so nobody recorded it.", "ar": "ولم يُصَب أحد، فلم يسجّلها أحد.", "icon": "no_stamp"},
   {"en": "Listen for what it was really about.", "ar": "انتبه لما كان الأمر عنه حقّاً.", "icon": "question"}],
  "teaser": {"en": "The July near miss was never about Samir. It was about the shelf.",
             "ar": "خطأ يوليو لم يكن عن سمير أصلاً. بل عن الرفّ."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a near miss", "ipa": "", "def": "an error caught before it reached the patient",
    "ar": "خطأ كاد يقع", "arDef": "خطأ اكتُشف قبل أن يصل المريض", "icon": "flag_alert"},
   {"term": "the strength of a tablet", "ipa": "", "def": "how much medicine is in it",
    "ar": "عيار القرص", "arDef": "كم دواء فيه", "icon": "scale_fair"},
   {"term": "the final check", "ipa": "", "def": "the last look before the bag is sealed",
    "ar": "الفحص النهائي", "arDef": "النظرة الأخيرة قبل إغلاق الكيس", "icon": "match_docs"},
   {"term": "to be harmed", "ipa": "/hɑːmd/", "def": "to be hurt by what was done",
    "ar": "يُصاب بضرر", "arDef": "أن يتضرر بما فُعل", "icon": "flag_alert"},
   {"term": "No name of the person who did it.", "ipa": "",
    "def": "the rule that makes people write it down",
    "ar": "ولا اسم لمن فعلها.", "arDef": "القاعدة التي تجعل الناس يكتبون", "icon": "no_name"}]},
 paragraphs=PAR,
 takeaway={
  "en": "A near miss has all the information of a real error and none of the harm, and it is thrown away because nothing happened. One line in a book, with the date and no name, is what turns it into a rebuilt shelf.",
  "ar": "الخطأ الذي كاد يقع يحمل كل معلومات الخطأ الحقيقي ولا شيء من ضرره، ويُرمى لأن شيئاً لم يحدث. وسطر واحد في دفتر، بتاريخ وبلا اسم، هو ما يحوّله إلى رفّ أُعيد بناؤه.",
  "icon": "flag_alert"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What happened in July, and who caught it?", "ar": "ما الذي حدث في يوليو، ومن اكتشفه؟"},
   {"en": "What is a near miss?", "ar": "ما الخطأ الذي كاد يقع؟"},
   {"en": "Why is a near miss worth more than it looks?", "ar": "لماذا الخطأ الذي كاد يقع أثمن مما يبدو؟"},
   {"en": "What did Rosa find on the shelf?", "ar": "ماذا وجدت روزا على الرفّ؟"},
   {"en": "What was the price of not writing it down?", "ar": "ما ثمن عدم كتابتها؟"},
   {"en": "What goes in the one line, and what does not?", "ar": "ما يوضع في السطر الواحد، وما لا يوضع؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Think of one near miss you have seen. Write the one line for the book: the date and the two things, with no name in it. Then say what you would look at on the shelf.",
  "ar": "فكّر في خطأ كاد يقع ورأيته. اكتب السطر الواحد للدفتر: التاريخ والشيئان، بلا اسم فيه. ثم قل ما ستنظر فيه على الرفّ."},
), "p10text2")
