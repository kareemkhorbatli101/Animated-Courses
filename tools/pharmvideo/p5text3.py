# -*- coding: utf-8 -*-
"""Unit 5 · Text 3 — Who will read it to her at nine?"""
import pcommon as P

PAR = [
 P.para("counter", "A nephew with a car", "ابن أخ وسيارة", [
  ("Mrs Demir's nephew collects her tablets, because she cannot easily get out and he has a car.",
   "ابن أخ السيدة دمير يستلم أقراصها، لأنها لا تخرج بسهولة وعنده سيارة.",
   [{"at": "nephew", "prop": "who_at_home", "label": "a nephew, with a car", "tone": "neutral", "term": True}]),
  ("He is twenty-four, he is kind, and he is in a hurry on his way to work.",
   "عمره أربعة وعشرون، وهو طيّب، وهو مستعجل في طريقه إلى العمل.",
   [{"at": "hurry", "icon": "rush", "label": "kind, and in a hurry", "tone": "warn"}]),
  ("The tablet in the bag is a new one, and it has a time attached to it.",
   "والقرص في الكيس جديد، وله وقت مرتبط به.",
   [{"at": "time", "prop": "first_then", "label": "a new tablet, with a time", "tone": "warn", "big": True}]),
  ("Everything about handing it over is now a question about somebody who is not in the shop.",
   "وصار كل ما يتعلق بتسليمه سؤالاً عن شخص غير موجود في المتجر.",
   [{"at": "not", "prop": "who_at_home", "label": "the person who is not here", "tone": "key", "big": True}])]),

 P.para("counter", "The wrong three questions", "الأسئلة الثلاثة الخاطئة", [
  ("It is tempting to ask him whether she understands, whether she manages, whether she will remember.",
   "من المغري أن تسأله: هل تفهم؟ هل تتدبّر؟ هل ستتذكّر؟",
   [{"at": "whether", "prop": "yes_i_know", "label": "three questions he cannot answer", "tone": "bad", "big": True}]),
  ("He will say yes to all three, because he loves her and because he is going to be late.",
   "سيقول «نعم» للثلاثة، لأنه يحبّها ولأنه سيتأخّر.",
   [{"at": "late", "icon": "rush", "label": "yes, because he is late", "tone": "bad"}]),
  ("None of those questions has a checkable answer. Each one invites a nephew to be loyal.",
   "ولا واحد من تلك الأسئلة له جواب قابل للتحقق. وكل واحد يدعو ابن الأخ إلى الوفاء.",
   [{"at": "loyal", "icon": "scale_fair", "label": "loyalty, not information", "tone": "bad", "big": True}]),
  ("So Rosa asks one question that has only one true answer, and it is not about understanding at all.",
   "فتسأل روزا سؤالاً واحداً له جواب صحيح واحد، وهو ليس عن الفهم إطلاقاً.",
   [{"at": "one", "prop": "who_at_nine", "label": "one question, one true answer", "tone": "key", "big": True, "term": True}])]),

 P.para("counter", "Who will be there", "من سيكون هناك", [
  ("“Who will be with her at nine o'clock tonight?”",
   "«من سيكون معها في التاسعة الليلة؟»",
   [{"at": "nine", "prop": "who_at_nine", "label": "who will be with her at nine?", "tone": "key", "big": True}]),
  ("A name, or nobody. There is no polite middle answer to that question, which is why it works.",
   "اسم، أو لا أحد. ولا جواب وسط مؤدّب لهذا السؤال، ولهذا ينجح.",
   [{"at": "nobody", "prop": "who_at_nine", "label": "a name, or nobody", "tone": "key", "big": True}]),
  ("He said: “Nobody. I drop them off at eight and go.”",
   "قال: «لا أحد. أوصلها عند الثامنة وأذهب».",
   [{"at": "Nobody", "icon": "flag_alert", "label": "nobody, and that is the answer", "tone": "bad", "big": True}]),
  ("That single word changed everything in the bag.",
   "تلك الكلمة الواحدة غيّرت كل شيء في الكيس.",
   [{"at": "changed", "icon": "swap", "label": "one word changed the bag", "tone": "key", "big": True}])]),

 P.para("counter", "Nine becomes eight", "التاسعة تصير الثامنة", [
  ("Rosa did not ask the nephew to stay until nine. He cannot and it is not his to do.",
   "لم تطلب روزا من ابن الأخ أن يبقى حتى التاسعة. فهو لا يستطيع وليس ذلك واجبه.",
   [{"at": "cannot", "icon": "shield", "label": "not his to do", "tone": "good"}]),
  ("She telephoned the surgery and asked whether the tablet could be taken at eight.",
   "فاتصلت بالعيادة وسألت هل يمكن تناول القرص في الثامنة.",
   [{"at": "eight", "prop": "channel_surgery", "label": "can it be eight instead?", "tone": "key", "big": True}]),
  ("It could. One hour's difference, agreed by the person who gets to agree it, and the plan now fits a real evening.",
   "وكان يمكن. فرق ساعة واحدة، وافق عليه من يحقّ له أن يوافق، وصارت الخطة تلائم مساءً حقيقياً.",
   [{"at": "agreed", "prop": "prescriber_only", "label": "agreed by the one who may agree", "tone": "good", "big": True}]),
  ("A handover is not finished when the bag leaves your hand. It is finished when somebody at the other end can do it.",
   "التسليم لا ينتهي حين يفارق الكيس يدك. بل ينتهي حين يستطيع أحد في الطرف الآخر أن ينفّذه.",
   [{"at": "finished", "prop": "promise_handover", "label": "finished when they can do it", "tone": "key", "big": True}])]),
]

P.write(P.reading(
 id="p5text3", unit=P.UNIT5, number="Text 3",
 title="Who will read it to her at nine?", titleAr="من سيقرؤه لها في التاسعة؟",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A nephew collects tablets for his aunt.", "ar": "ابن أخ يستلم أقراصاً لعمّته.", "icon": "lorry"},
   {"en": "The patient is not in the shop.", "ar": "والمريضة ليست في المتجر.", "icon": "shop"},
   {"en": "Listen for the one question Rosa asks him.", "ar": "انتبه للسؤال الواحد الذي تسأله له روزا.", "icon": "question"}],
  "teaser": {"en": "A name, or nobody. There is no polite middle answer.",
             "ar": "اسم، أو لا أحد. ولا جواب وسط مؤدّب."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "to collect for somebody", "ipa": "", "def": "to fetch another person's medicine",
    "ar": "يستلم لأحد", "arDef": "أن يجلب دواء شخص آخر", "icon": "delegate"},
   {"term": "a representative", "ipa": "/ˌrep.rɪˈzen.tə.tɪv/", "def": "the person collecting instead of the patient",
    "ar": "من ينوب", "arDef": "الشخص الذي يستلم بدل المريض", "icon": "role_card"},
   {"term": "to manage", "ipa": "/ˈmæn.ɪdʒ/", "def": "to cope on your own",
    "ar": "يتدبّر", "arDef": "أن يتولّى أمره وحده", "icon": "approve"},
   {"term": "Who will be with her at nine?", "ipa": "",
    "def": "a question with only one true answer",
    "ar": "من سيكون معها في التاسعة؟", "arDef": "سؤال له جواب صحيح واحد", "icon": "question"},
   {"term": "a handover", "ipa": "/ˈhænd.əʊ.vər/",
    "def": "finished when somebody at the other end can do it",
    "ar": "تسليم", "arDef": "ينتهي حين يستطيع أحد في الطرف الآخر تنفيذه", "icon": "handshake"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Never ask a representative whether she understands — he will say yes out of loyalty. Ask who will be with her at nine. The answer is a name or nobody, and nobody changes the plan.",
  "ar": "لا تسأل من ينوب أبداً هل تفهم — فسيقول نعم وفاءً. اسأل من سيكون معها في التاسعة. فالجواب اسم أو لا أحد، و«لا أحد» تغيّر الخطة.",
  "icon": "handshake"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "Why does the nephew collect the tablets?", "ar": "لماذا يستلم ابن الأخ الأقراص؟"},
   {"en": "Name the three tempting questions.", "ar": "اذكر الأسئلة الثلاثة المغرية."},
   {"en": "Why will he answer yes to all of them?", "ar": "لماذا سيجيب بـ«نعم» عنها كلها؟"},
   {"en": "What does Rosa ask instead?", "ar": "ماذا تسأل روزا بدلاً منها؟"},
   {"en": "What was his answer, and what did she do about it?", "ar": "ما جوابه، وماذا فعلت بشأنه؟"},
   {"en": "When is a handover finished?", "ar": "متى ينتهي التسليم؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Write two more questions with only one true answer, for a representative collecting for somebody else. Then try them out and see which one a loyal nephew can still get around.",
  "ar": "اكتبوا سؤالين آخرين لهما جواب صحيح واحد، لمن ينوب في الاستلام عن غيره. ثم جرّبوهما وانظروا أيّهما يستطيع ابن أخ وفيّ أن يتفلّت منه."},
), "p5text3")
