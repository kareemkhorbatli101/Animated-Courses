# -*- coding: utf-8 -*-
"""Unit 10 · Text 1 — The apology with an excuse inside it."""
import pcommon as P

PAR = [
 P.para("counter", "Two apologies, same morning", "اعتذاران، في الصباح نفسه", [
  ("On the same Tuesday, two people were told sorry at the same counter.",
   "في الثلاثاء نفسه، قيل لشخصين «آسف» على الكاونتر نفسه.",
   [{"at": "sorry", "prop": "apology_excuse", "label": "two apologies, one counter", "tone": "neutral"}]),
  ("The first was: I am sorry, but we are two staff down today.",
   "الأول كان: أنا آسف، لكننا ناقصان موظفين اليوم.",
   [{"at": "but", "prop": "apology_excuse", "label": "sorry, but…", "tone": "bad", "big": True}]),
  ("The second was: I am sorry. We said Thursday and it was not here.",
   "والثاني كان: أنا آسف. قلنا الخميس ولم يكن هنا.",
   [{"at": "sorry.", "prop": "three_sentences", "label": "sorry. full stop.", "tone": "good", "big": True}]),
  ("One of those two people came back the next week.",
   "وأحد هذين الشخصين عاد في الأسبوع التالي.",
   [{"at": "came", "icon": "history_good", "label": "one of them came back", "tone": "key", "big": True}])]),

 P.para("dispensary", "What the word but does", "ما تفعله كلمة «لكن»", [
  ("The word but takes everything in front of it back.",
   "كلمة «لكن» تسحب كل ما قبلها.",
   [{"at": "back", "prop": "apology_excuse", "label": "“but” cancels the sorry", "tone": "bad", "big": True, "term": True}]),
  ("Sorry, but we are short-staffed means the problem is ours and the fault is not.",
   "«آسف، لكننا ناقصو موظفين» تعني أن المشكلة لنا والذنب ليس كذلك.",
   [{"at": "fault", "prop": "two_readings", "label": "our problem, not our fault", "tone": "bad"}]),
  ("The patient did not ask whose fault it was. They asked for their medicine.",
   "والمريض لم يسأل عن ذنب من. بل سأل عن دوائه.",
   [{"at": "asked", "prop": "open_question", "label": "they asked for their medicine", "tone": "key", "big": True}]),
  ("An excuse answers a question nobody put.",
   "والعذر يجيب عن سؤال لم يطرحه أحد.",
   [{"at": "excuse", "prop": "blank_name", "label": "answering nothing", "tone": "bad", "big": True}])]),

 P.para("counter", "Three sentences, in order", "ثلاث جمل، بالترتيب", [
  ("A real apology at a counter is three sentences and no more.",
   "والاعتذار الحقيقي على الكاونتر ثلاث جمل لا أكثر.",
   [{"at": "three", "prop": "three_sentences", "label": "three sentences, no more", "tone": "key", "big": True}]),
  ("One: I am sorry. Two: this is what happened. Three: this is what I am doing now.",
   "الأولى: أنا آسف. الثانية: هذا ما حدث. الثالثة: هذا ما أفعله الآن.",
   [{"at": "doing", "prop": "name_number_action", "label": "sorry · what happened · what now", "tone": "good", "big": True}]),
  ("Sentence two has no names in it, and no department either.",
   "والجملة الثانية لا أسماء فيها، ولا قسم أيضاً.",
   [{"at": "names", "prop": "rule_at_front", "label": "no names, no department", "tone": "key", "big": True}]),
  ("Sentence three has a time in it, or it is not sentence three.",
   "والجملة الثالثة فيها وقت، وإلّا فليست الجملة الثالثة.",
   [{"at": "time", "prop": "honest_time", "label": "a time, or it is not an action", "tone": "good", "big": True}])]),

 P.para("dispensary", "Sorry is not an admission", "«آسف» ليست إقراراً", [
  ("Some people will not say sorry because they think it is a confession.",
   "وبعض الناس لا يقولون «آسف» لأنهم يحسبونها إقراراً.",
   [{"at": "confession", "icon": "block_rule", "label": "“sorry” feels like a confession", "tone": "warn", "big": True}]),
  ("In most places the law says the opposite, and so does every complaints body.",
   "وفي معظم الأماكن يقول القانون العكس، وكذلك كل جهة شكاوى.",
   [{"at": "opposite", "prop": "rule_at_front", "label": "the law says the opposite", "tone": "good", "big": True}]),
  ("Saying sorry early is the single thing most likely to stop a complaint.",
   "وقول «آسف» مبكراً هو الأمر الأقدر وحده على إيقاف شكوى.",
   [{"at": "stop", "prop": "count_220", "label": "the thing that stops complaints", "tone": "good", "big": True}]),
  ("What people complain about is not the mistake. It is being managed afterwards.",
   "وما يشتكي منه الناس ليس الخطأ. بل أن يُدار بعده.",
   [{"at": "managed", "prop": "apology_excuse", "label": "they complain about the handling", "tone": "key", "big": True}])]),
]

P.write(P.reading(
 id="p10text1", unit=P.UNIT10, number="Text 1",
 title="The apology with an excuse inside it", titleAr="الاعتذار الذي فيه عذر",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Two apologies at the same counter.", "ar": "اعتذاران على الكاونتر نفسه.", "icon": "duplicate"},
   {"en": "One of them had the word but in it.", "ar": "وفي أحدهما كلمة «لكن».", "icon": "flag_alert"},
   {"en": "Listen for the three sentences.", "ar": "انتبه للجمل الثلاث.", "icon": "question"}],
  "teaser": {"en": "People do not complain about the mistake. They complain about being managed afterwards.",
             "ar": "الناس لا يشتكون من الخطأ. بل من أن يُداروا بعده."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an excuse", "ipa": "/ɪkˈskjuːs/", "def": "a reason given to move the blame",
    "ar": "عذر", "arDef": "سبب يُقال لنقل اللوم", "icon": "variance"},
   {"term": "short-staffed", "ipa": "", "def": "not enough people working",
    "ar": "ناقصو موظفين", "arDef": "عدد العاملين غير كافٍ", "icon": "users_group"},
   {"term": "an admission", "ipa": "/ədˈmɪʃ.ən/", "def": "accepting that you did something wrong",
    "ar": "إقرار", "arDef": "قبول أنك أخطأت", "icon": "approve"},
   {"term": "a complaint", "ipa": "/kəmˈpleɪnt/", "def": "a formal statement that something was wrong",
    "ar": "شكوى", "arDef": "بيان رسمي بأن شيئاً كان خطأً", "icon": "block_rule"},
   {"term": "I am sorry. This is what happened. This is what I am doing now.",
    "ipa": "", "def": "the whole apology, in order",
    "ar": "أنا آسف. هذا ما حدث. هذا ما أفعله الآن.", "arDef": "الاعتذار كله، بالترتيب", "icon": "three_docs"}]},
 paragraphs=PAR,
 takeaway={
  "en": "“But” takes the sorry back, and an excuse answers a question nobody asked. Say three sentences: sorry, what happened with no names in it, and what you are doing now with a time in it.",
  "ar": "«لكن» تسحب الاعتذار، والعذر يجيب عن سؤال لم يسأله أحد. قل ثلاث جمل: آسف، وما حدث بلا أسماء، وما تفعله الآن وفيه وقت.",
  "icon": "three_docs"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What were the two apologies?", "ar": "ما الاعتذاران؟"},
   {"en": "What does the word “but” do?", "ar": "ماذا تفعل كلمة «لكن»؟"},
   {"en": "What did the patient actually ask for?", "ar": "ما الذي طلبه المريض فعلاً؟"},
   {"en": "Name the three sentences, in order.", "ar": "اذكر الجمل الثلاث بالترتيب."},
   {"en": "What must not be in sentence two, and what must be in sentence three?", "ar": "ما لا يجوز في الجملة الثانية، وما يجب في الثالثة؟"},
   {"en": "Why do some people refuse to say sorry, and are they right?", "ar": "لماذا يرفض بعض الناس قول «آسف»، وهل هم محقّون؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Take a sentence you have actually said that began “I am sorry, but…”. Rewrite it as three sentences with no but, no names and a time in the last one. Say both versions out loud and hear the difference.",
  "ar": "خُذ جملة قلتها فعلاً وبدأت بـ«أنا آسف، لكن…». وأعد كتابتها في ثلاث جمل بلا «لكن» وبلا أسماء وبوقت في الأخيرة. وقل النسختين بصوت مسموع واسمع الفرق."},
), "p10text1")
