# -*- coding: utf-8 -*-
"""Unit 6 · Text 1 — The ninety seconds after no."""
import pcommon as P

PAR = [
 P.para("counter", "A refusal that stopped at no", "رفض توقّف عند كلمة «لا»", [
  ("On Tuesday a man asked Grace for something she was not able to sell him. She was right to refuse.",
   "يوم الثلاثاء طلب رجل من غرايس شيئاً لم يكن بوسعها بيعه له. وكانت محقّة في الرفض.",
   [{"at": "refuse", "prop": "four_part_no", "label": "the refusal was correct", "tone": "neutral"}]),
  ("What she said was, “I'm sorry, I can't sell you that.” Polite, true, and finished.",
   "ما قالته كان: «آسفة، لا أستطيع بيعك هذا». مهذّب وصحيح ومنتهٍ.",
   [{"at": "finished", "prop": "four_part_no", "label": "polite, true, finished", "tone": "warn", "big": True, "term": True}]),
  ("He said nothing. He put his coat back on and left.",
   "لم يقل شيئاً. أعاد ارتداء معطفه وغادر.",
   [{"at": "left", "icon": "door_open", "label": "he said nothing and left", "tone": "bad"}]),
  ("Twenty minutes later he bought the same thing two streets away, where nobody asked him anything at all.",
   "وبعد عشرين دقيقة اشترى الشيء نفسه على بعد شارعين، حيث لم يسأله أحد أيّ شيء.",
   [{"at": "nobody", "icon": "shop", "label": "two streets away, no questions", "tone": "bad", "big": True}])]),

 P.para("counter", "Which problem did you solve", "أيّ مشكلة حللت", [
  ("A refusal that ends at the word no is not the end of the problem.",
   "الرفض الذي ينتهي عند كلمة «لا» ليس نهاية المشكلة.",
   [{"at": "end", "prop": "four_part_no", "label": "no is not the end", "tone": "key", "big": True}]),
  ("It is the problem walking out of your door and going somewhere with less care in it than yours.",
   "بل هي المشكلة تخرج من بابك وتذهب إلى مكان فيه عناية أقلّ من عنايتك.",
   [{"at": "door", "icon": "door_open", "label": "the problem walks out", "tone": "bad", "big": True}]),
  ("He had not wanted the argument. He had wanted the thing.",
   "لم يكن يريد الجدال. كان يريد الشيء نفسه.",
   [{"at": "wanted", "icon": "question", "label": "he wanted the thing, not the argument", "tone": "neutral"}]),
  ("Give him a route to the thing, and he will take the route.",
   "امنحه طريقاً إلى ذلك الشيء، وسيسلك الطريق.",
   [{"at": "route", "prop": "what_i_can_do", "label": "give him a route", "tone": "good", "big": True, "term": True}])]),

 P.para("counter", "The four parts", "الأجزاء الأربعة", [
  ("A refusal that works has four parts, and together they take about ninety seconds.",
   "الرفض الناجح له أربعة أجزاء، ومعاً تستغرق نحو تسعين ثانية.",
   [{"at": "four", "prop": "four_part_no", "label": "four parts, ninety seconds", "tone": "key", "big": True}]),
  ("First the no itself, and it has to be clear. “I can't” is a refusal.",
   "أولاً «لا» نفسها، ويجب أن تكون واضحة. «لا أستطيع» رفض.",
   [{"at": "clear", "prop": "plain_words", "label": "“I can't” — clear", "tone": "good"}]),
  ("“I'm not sure we can really do that today” is not a refusal. It is an invitation to argue.",
   "أما «لست متأكدة أننا نستطيع ذلك اليوم» فليست رفضاً. إنها دعوة إلى الجدال.",
   [{"at": "invitation", "icon": "flag_alert", "label": "a hedge invites an argument", "tone": "bad", "big": True}]),
  ("Second the reason, in one short sentence, about the rule — never about him.",
   "ثانياً السبب، في جملة واحدة قصيرة، عن القاعدة — لا عنه أبداً.",
   [{"at": "rule", "prop": "rule_at_front", "label": "about the rule, not the man", "tone": "key", "big": True}])]),

 P.para("counter", "What I can do is", "ما أستطيع فعله هو", [
  ("Third, and this is the part that was missing on Tuesday: what I can do is.",
   "ثالثاً، وهذا هو الجزء الذي غاب يوم الثلاثاء: «ما أستطيع فعله هو».",
   [{"at": "missing", "prop": "what_i_can_do", "label": "the missing part", "tone": "key", "big": True}]),
  ("There is almost always something — a smaller quantity, an appointment, a telephone call.",
   "هناك دائماً تقريباً شيء ما — كمية أصغر، أو موعد، أو مكالمة هاتفية.",
   [{"at": "telephone", "prop": "handset", "label": "there is almost always something", "tone": "good"}]),
  ("Fourth, a time. “Thursday” is a completely different answer from “later”.",
   "رابعاً، وقت. «الخميس» جواب مختلف تماماً عن «لاحقاً».",
   [{"at": "Thursday", "prop": "honest_time", "label": "a day, not “later”", "tone": "good", "big": True, "term": True}]),
  ("The following week Grace said all four. He waited until Thursday.",
   "في الأسبوع التالي قالت غرايس الأجزاء الأربعة كلها. فانتظر حتى الخميس.",
   [{"at": "waited", "icon": "approve", "label": "he waited until Thursday", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p6text1", unit=P.UNIT6, number="Text 1",
 title="The ninety seconds after no", titleAr="التسعون ثانية بعد «لا»",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A refusal was correct, polite and quick.", "ar": "كان الرفض صحيحاً ومهذّباً وسريعاً.", "icon": "approve"},
   {"en": "Twenty minutes later he bought it two streets away.", "ar": "وبعد عشرين دقيقة اشتراه على بعد شارعين.", "icon": "shop"},
   {"en": "Listen for the part that was missing.", "ar": "انتبه للجزء الذي كان ناقصاً.", "icon": "question"}],
  "teaser": {"en": "I can't sell you that one. What I can do is ring the surgery this afternoon.",
             "ar": "لا أستطيع بيعك هذا. وما أستطيع فعله هو الاتصال بالعيادة بعد الظهر."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a refusal", "ipa": "/rɪˈfjuː.zəl/", "def": "saying no to a request",
    "ar": "رفض", "arDef": "قول «لا» لطلب ما", "icon": "block_rule"},
   {"term": "a hedge", "ipa": "/hedʒ/", "def": "a word that makes a sentence weaker and less certain",
    "ar": "تحوّط لفظي", "arDef": "كلمة تُضعف الجملة وتقلّل يقينها", "icon": "flag_alert"},
   {"term": "What I can do is …", "ipa": "", "def": "the four most useful words at a counter",
    "ar": "ما أستطيع فعله هو…", "arDef": "أنفع أربع كلمات على الكاونتر", "icon": "handshake"},
   {"term": "a route", "ipa": "/ruːt/", "def": "a way of getting to the thing you wanted",
    "ar": "طريق", "arDef": "وسيلة للوصول إلى ما أردته", "icon": "delegate"},
   {"term": "a quantity", "ipa": "/ˈkwɒn.tɪ.ti/", "def": "how much is supplied at one time",
    "ar": "كمية", "arDef": "مقدار ما يُصرف في المرة الواحدة", "icon": "pouch"}]},
 paragraphs=PAR,
 takeaway={
  "en": "A refusal that stops at the word no sends the problem to somebody less careful. Say the no clearly, give a reason about the rule, say what you can do, and give a day.",
  "ar": "الرفض الذي يتوقف عند كلمة «لا» يرسل المشكلة إلى من هو أقلّ عناية. قل «لا» بوضوح، وأعطِ سبباً عن القاعدة، وقل ما تستطيع فعله، وحدّد يوماً.",
  "icon": "role_card"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Grace say on Tuesday?", "ar": "ماذا قالت غرايس يوم الثلاثاء؟"},
   {"en": "Where did the man go, and why does that matter?", "ar": "إلى أين ذهب الرجل، ولماذا يهمّ ذلك؟"},
   {"en": "Name the four parts of a refusal.", "ar": "اذكر الأجزاء الأربعة للرفض."},
   {"en": "Why is a hedge worse than “I can't”?", "ar": "لماذا التحوّط أسوأ من «لا أستطيع»؟"},
   {"en": "Who must the reason be about?", "ar": "عمّن يجب أن يكون السبب؟"},
   {"en": "Why is “Thursday” different from “later”?", "ar": "لماذا يختلف «الخميس» عن «لاحقاً»؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Think of the last refusal you gave at your counter. Which of the four parts did it have? Say the missing ones out loud now, in ninety seconds.",
  "ar": "تذكّر آخر رفض قلته على الكاونتر. أيّ الأجزاء الأربعة كان فيه؟ قل الناقص منها بصوت عالٍ الآن، في تسعين ثانية."},
), "p6text1")
