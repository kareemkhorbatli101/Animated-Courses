# -*- coding: utf-8 -*-
"""Unit 9 · Text 2 — The person who is not in the room."""
import pcommon as P

PAR = [
 P.para("counter", "A daughter with a list", "ابنة تحمل قائمة", [
  ("A woman collects her father's medicines every fortnight. He is eighty-six.",
   "امرأة تستلم أدوية والدها كل أسبوعين. وهو في السادسة والثمانين.",
   [{"at": "father's", "prop": "not_in_room", "label": "the patient is not here", "tone": "key", "big": True}]),
  ("Petra has handed her the bag forty times and has never met him.",
   "سلّمتها بيترا الكيس أربعين مرة ولم تقابله قطّ.",
   [{"at": "never", "prop": "blank_name", "label": "forty times, never met him", "tone": "warn", "big": True}]),
  ("Everything she knows about him, she knows from his daughter.",
   "وكل ما تعرفه عنه تعرفه من ابنته.",
   [{"at": "knows", "prop": "not_in_room", "label": "everything, second hand", "tone": "warn"}]),
  ("That is normal, it is legal, and it is where things go quietly wrong.",
   "وهذا طبيعي وقانوني، وهو حيث تسوء الأمور بهدوء.",
   [{"at": "quietly", "prop": "the_gap", "label": "normal, legal, and risky", "tone": "bad", "big": True}])]),

 P.para("dispensary", "Two different questions", "سؤالان مختلفان", [
  ("Asking the daughter is he all right gets the answer she hopes is true.",
   "وسؤال الابنة: هل هو بخير؟ يحصّل الجواب الذي تأمل أن يكون صحيحاً.",
   [{"at": "hopes", "prop": "yes_no_trap", "label": "“is he all right?” → yes", "tone": "bad", "big": True}]),
  ("Asking what she has seen gets something she watched happen.",
   "وسؤالها عمّا رأته يحصّل شيئاً شاهدته يحدث.",
   [{"at": "seen", "prop": "open_question", "label": "ask what she has seen", "tone": "good", "big": True}]),
  ("Has he been getting up at night? How is he on the stairs?",
   "هل كان يستيقظ ليلاً؟ كيف حاله على السلّم؟",
   [{"at": "stairs", "prop": "how_many_left", "label": "questions she can answer", "tone": "good"}]),
  ("These are things a daughter sees and a pharmacist cannot.",
   "وهذه أمور تراها الابنة ولا يراها الصيدلاني.",
   [{"at": "sees", "prop": "not_in_room", "label": "she is the eyes", "tone": "key", "big": True}])]),

 P.para("counter", "The thing she cannot agree to", "ما لا يجوز لها الموافقة عليه", [
  ("A representative may collect. That is all the word representative means.",
   "يجوز للممثل أن يستلم. وهذا كل ما تعنيه كلمة «ممثل».",
   [{"at": "collect", "prop": "rule_at_front", "label": "collect — and nothing more", "tone": "key", "big": True, "term": True}]),
  ("She may not consent to a change in his medicine on his behalf.",
   "ولا يجوز لها الموافقة على تغيير في دوائه نيابةً عنه.",
   [{"at": "consent", "icon": "block_rule", "label": "cannot consent for him", "tone": "bad", "big": True, "term": True}]),
  ("If she says stop the water tablet, he is still the one who must be asked.",
   "فإن قالت: أوقفوا حبة الماء، فهو مَن يجب أن يُسأل.",
   [{"at": "asked", "prop": "prescriber_only", "label": "he must be asked", "tone": "key", "big": True}]),
  ("Unless there is a legal document saying otherwise, and you have seen it.",
   "إلّا إن وُجدت وثيقة قانونية تقول غير ذلك، وقد رأيتها بنفسك.",
   [{"at": "seen", "prop": "wall_page", "label": "seen it yourself", "tone": "warn", "big": True}])]),

 P.para("dispensary", "Once a year, meet him", "مرة في السنة، اذهب إليه", [
  ("Rosa made one rule for patients who never come in themselves.",
   "وضعت روزا قاعدة واحدة للمرضى الذين لا يحضرون بأنفسهم أبداً.",
   [{"at": "rule", "prop": "rule_at_front", "label": "one rule for them", "tone": "key"}]),
  ("Once a year, somebody speaks to the patient, by telephone if not in person.",
   "مرة في السنة، يتحدث أحد إلى المريض، بالهاتف إن لم يكن وجهاً لوجه.",
   [{"at": "telephone", "prop": "phone_card", "label": "once a year, his own voice", "tone": "good", "big": True}]),
  ("The first year, four of eleven patients said something nobody had been told.",
   "وفي السنة الأولى، قال أربعة من أحد عشر مريضاً شيئاً لم يُخبَر به أحد.",
   [{"at": "four", "prop": "count_220", "label": "four out of eleven", "tone": "good", "big": True}]),
  ("One of them had not taken the water tablet since the summer.",
   "وأحدهم لم يتناول حبة الماء منذ الصيف.",
   [{"at": "summer", "prop": "drawer_84", "label": "not since the summer", "tone": "bad", "big": True}])]),
]

P.write(P.reading(
 id="p9text2", unit=P.UNIT9, number="Text 2",
 title="The person who is not in the room", titleAr="الشخص غير الموجود في الغرفة",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Somebody else collects the bag.", "ar": "شخص آخر يستلم الكيس.", "icon": "users_group"},
   {"en": "The patient has never been seen.", "ar": "والمريض لم يُرَ قطّ.", "icon": "no_stamp"},
   {"en": "Listen for what a representative may not do.", "ar": "انتبه لما لا يجوز للممثل فعله.", "icon": "block_rule"}],
  "teaser": {"en": "She may collect. She may not consent.", "ar": "يجوز لها أن تستلم. ولا يجوز لها أن توافق."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a representative", "ipa": "/ˌrep.rɪˈzen.tə.tɪv/", "def": "somebody who collects for the patient",
    "ar": "ممثل", "arDef": "من يستلم بدلاً من المريض", "icon": "users_group"},
   {"term": "on his behalf", "ipa": "/bɪˈhɑːf/", "def": "in his place, as if he had said it",
    "ar": "نيابةً عنه", "arDef": "بدلاً منه، كأنه قاله", "icon": "delegate"},
   {"term": "to consent", "ipa": "/kənˈsent/", "def": "to agree to something being done",
    "ar": "يوافق", "arDef": "أن يقبل بأن يُفعل أمر", "icon": "approve"},
   {"term": "every fortnight", "ipa": "/ˈfɔːt.naɪt/", "def": "every two weeks",
    "ar": "كل أسبوعين", "arDef": "مرة كل أسبوعين", "icon": "calendar2"},
   {"term": "What have you seen?", "ipa": "",
    "def": "the question only the carer can answer",
    "ar": "ماذا رأيت؟", "arDef": "السؤال الذي لا يجيبه إلا المرافق", "icon": "question"}]},
 paragraphs=PAR,
 takeaway={
  "en": "When the patient never comes in, the carer is your eyes — so ask what she has seen, not whether he is all right. But she may collect and she may not consent, and once a year somebody should hear the patient's own voice.",
  "ar": "حين لا يحضر المريض أبداً، يكون المرافق عينيك — فاسأل عمّا رآه، لا هل هو بخير. لكن يجوز له الاستلام ولا تجوز له الموافقة، ومرة في السنة ينبغي أن يسمع أحد صوت المريض نفسه.",
  "icon": "phone_off"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "How often does the daughter collect, and has Petra met him?", "ar": "كم مرة تستلم الابنة، وهل قابلت بيترا الأب؟"},
   {"en": "Why is “is he all right?” the wrong question?", "ar": "لماذا «هل هو بخير؟» سؤال خاطئ؟"},
   {"en": "Give two questions that work instead.", "ar": "اذكر سؤالين يصلحان بدلاً منه."},
   {"en": "What may a representative do, and not do?", "ar": "ما يجوز للممثل وما لا يجوز له؟"},
   {"en": "What rule did Rosa make?", "ar": "ما القاعدة التي وضعتها روزا؟"},
   {"en": "What happened in the first year of that rule?", "ar": "ما الذي حدث في السنة الأولى من تلك القاعدة؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "A son says: my mother wants to stop one of her tablets. Say out loud what you will do next, in order, and name the one thing you will not do.",
  "ar": "يقول ابن: أمي تريد التوقف عن أحد أقراصها. قل بصوت مسموع ما ستفعله تالياً، بالترتيب، وسمِّ الشيء الواحد الذي لن تفعله."},
), "p9text2")
