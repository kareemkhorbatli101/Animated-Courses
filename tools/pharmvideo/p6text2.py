# -*- coding: utf-8 -*-
"""Unit 6 · Text 2 — Whose name is at the front of the sentence."""
import pcommon as P

PAR = [
 P.para("counter", "The same rule, twice", "القاعدة نفسها، مرّتين", [
  ("Petra had to tell a young man that he could not buy three packets of a painkiller.",
   "كان على بيترا أن تخبر شاباً أنه لا يستطيع شراء ثلاث عبوات من مسكّن للألم.",
   [{"at": "three", "prop": "medicine_box", "label": "he asked for three", "tone": "neutral"}]),
  ("There is a quantity limit on it — a fixed amount that may be sold at one time.",
   "عليه حدّ كمّي — مقدار ثابت يجوز بيعه في المرة الواحدة.",
   [{"at": "limit", "prop": "one_line_rule", "label": "a quantity limit", "tone": "key", "term": True}]),
  ("There are two ways to say this, and they are nearly the same sentence.",
   "وهناك طريقتان لقول ذلك، وهما جملة واحدة تقريباً.",
   [{"at": "two", "prop": "two_readings", "label": "two ways to say it", "tone": "neutral"}]),
  ("“I am not allowed to sell more than two.” And: “You can only have two.”",
   "«لا يُسمح لي ببيع أكثر من اثنتين». و«لا يمكنك أن تأخذ إلا اثنتين».",
   [{"at": "allowed", "prop": "rule_at_front", "label": "two sentences, one rule", "tone": "key", "big": True, "term": True}])]),

 P.para("counter", "Look at the first word", "انظر إلى الكلمة الأولى", [
  ("In the first sentence the subject is I, and the verb is not allowed.",
   "في الجملة الأولى الفاعل هو «أنا»، والفعل هو «لا يُسمح».",
   [{"at": "subject", "prop": "rule_at_front", "label": "the subject is I", "tone": "good", "big": True}]),
  ("Nobody in that sentence has done anything wrong, and the person restricted is Petra.",
   "لم يفعل أحد في تلك الجملة شيئاً خاطئاً، والمقيَّدة فيها هي بيترا.",
   [{"at": "wrong", "icon": "approve", "label": "nobody is accused", "tone": "good"}]),
  ("In the second the subject is you. Same rule — and it sounds like a decision about him.",
   "أما في الثانية فالفاعل «أنت». القاعدة نفسها — لكنها تبدو قراراً بشأنه هو.",
   [{"at": "decision", "prop": "second_person", "label": "“you” sounds like a judgement", "tone": "bad", "big": True}]),
  ("A man who feels accused argues, and an argument takes four minutes instead of one.",
   "والرجل الذي يشعر بالاتهام يجادل، والجدال يستغرق أربع دقائق بدل دقيقة.",
   [{"at": "argues", "prop": "four_minutes", "label": "four minutes instead of one", "tone": "bad"}])]),

 P.para("counter", "Put the rule at the front", "ضع القاعدة في المقدمة", [
  ("The same move works for everything a pharmacy cannot do.",
   "الحركة نفسها تنفع في كل ما لا تستطيع الصيدلية فعله.",
   [{"at": "same", "prop": "rule_at_front", "label": "the same move every time", "tone": "key"}]),
  ("“I am not allowed to.” “We are not able to supply that.” “The limit is two.”",
   "«لا يُسمح لي». «لا يمكننا صرف ذلك». «الحدّ اثنتان».",
   [{"at": "limit", "prop": "plain_words", "label": "the rule goes first", "tone": "good", "big": True}]),
  ("The rule goes at the front, and the customer does not appear in the sentence at all.",
   "القاعدة تأتي في المقدمة، ولا يظهر الزبون في الجملة إطلاقاً.",
   [{"at": "appear", "icon": "shield", "label": "the customer is not in it", "tone": "good", "big": True}]),
  ("This is not politeness for its own sake. It is the shortest route to the right answer.",
   "وهذا ليس تهذيباً لذاته. بل هو أقصر طريق إلى الجواب الصحيح.",
   [{"at": "shortest", "icon": "clock_fast", "label": "the shortest route", "tone": "key"}])]),

 P.para("counter", "And then the harder one", "ثم الأصعب", [
  ("Then comes proof of age — something that shows how old a person is.",
   "ثم يأتي إثبات العمر — شيء يبيّن كم عمر الشخص.",
   [{"at": "proof", "prop": "dob_card", "label": "proof of age", "tone": "key", "term": True}]),
  ("“You don't look eighteen” is a judgement about a face, and he will carry it all day.",
   "«لا تبدو في الثامنة عشرة» حكم على وجه، وسيحمله طوال اليوم.",
   [{"at": "judgement", "icon": "flag_alert", "label": "never judge a face", "tone": "bad", "big": True}]),
  ("What you can do is make it about everybody. “I ask everybody who looks under twenty-five.”",
   "ما تستطيع فعله هو أن تجعله عن الجميع: «أسأل كل من يبدو دون الخامسة والعشرين».",
   [{"at": "everybody", "prop": "ask_everybody", "label": "I ask everybody", "tone": "good", "big": True}]),
  ("“I would rather ask you than guess.” The reason is yours, and there is no opinion about him in it.",
   "«أفضّل أن أسألك على أن أخمّن». السبب سببك، وليس فيه رأي عنه.",
   [{"at": "guess", "prop": "ask_everybody", "label": "the reason is mine, not yours", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p6text2", unit=P.UNIT6, number="Text 2",
 title="Whose name is at the front of the sentence", titleAr="اسم مَن في مقدمة الجملة",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Two refusals carry the same rule.", "ar": "رفضان يحملان القاعدة نفسها.", "icon": "two_docs"},
   {"en": "One of them sounds like an accusation.", "ar": "وأحدهما يبدو كاتهام.", "icon": "flag_alert"},
   {"en": "Listen for the first word of each sentence.", "ar": "انتبه للكلمة الأولى في كل جملة.", "icon": "question"}],
  "teaser": {"en": "I am not allowed to sell more than two. The limit is two.",
             "ar": "لا يُسمح لي ببيع أكثر من اثنتين. الحدّ اثنتان."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a quantity limit", "ipa": "", "def": "a fixed amount that may be sold at one time",
    "ar": "حدّ كمّي", "arDef": "مقدار ثابت يجوز بيعه في المرة الواحدة", "icon": "block_rule"},
   {"term": "the subject", "ipa": "/ˈsʌb.dʒɪkt/", "def": "the person or thing a sentence is about",
    "ar": "الفاعل", "arDef": "الشخص أو الشيء الذي تدور حوله الجملة", "icon": "handwritten"},
   {"term": "proof of age", "ipa": "", "def": "something that shows how old a person is",
    "ar": "إثبات العمر", "arDef": "ما يبيّن عمر الشخص", "icon": "role_card"},
   {"term": "a judgement", "ipa": "/ˈdʒʌdʒ.mənt/", "def": "an opinion about somebody, said as a fact",
    "ar": "حكم", "arDef": "رأي في شخص يُقال وكأنه حقيقة", "icon": "flag_alert"},
   {"term": "I am not allowed to …", "ipa": "", "def": "the rule restricts me, not you",
    "ar": "لا يُسمح لي بـ…", "arDef": "القاعدة تقيّدني أنا لا أنت", "icon": "shield"}]},
 paragraphs=PAR,
 takeaway={
  "en": "Put the rule at the front of the sentence and keep the customer out of it. For age, ask everybody who looks under twenty-five, and make the reason your own: I would rather ask than guess.",
  "ar": "ضع القاعدة في مقدمة الجملة وأبقِ الزبون خارجها. وفي العمر، اسأل كل من يبدو دون الخامسة والعشرين، واجعل السبب سببك: أفضّل أن أسأل على أن أخمّن.",
  "icon": "shield"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What is a quantity limit?", "ar": "ما الحدّ الكمّي؟"},
   {"en": "Write the two sentences and name each subject.", "ar": "اكتب الجملتين وسمِّ فاعل كلّ منهما."},
   {"en": "What happens when a man feels accused?", "ar": "ماذا يحدث حين يشعر الرجل بالاتهام؟"},
   {"en": "Where should the rule go, and who should not appear?", "ar": "أين توضع القاعدة، ومَن يجب ألا يظهر؟"},
   {"en": "Why is “you don't look eighteen” wrong?", "ar": "لماذا «لا تبدو في الثامنة عشرة» خطأ؟"},
   {"en": "What does Petra say instead?", "ar": "ماذا تقول بيترا بدلاً من ذلك؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Take three things your pharmacy cannot do. Write each twice — once with you at the front, once with the rule at the front. Read both aloud and ask a partner which they would argue with.",
  "ar": "خذ ثلاثة أشياء لا تستطيع صيدليتك فعلها. اكتب كلّاً منها مرتين — مرة بـ«أنت» في المقدمة، ومرة بالقاعدة في المقدمة. اقرأ الاثنتين بصوت عالٍ واسأل زميلاً أيّهما سيجادل فيها."},
), "p6text2")
