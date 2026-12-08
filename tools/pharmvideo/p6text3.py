# -*- coding: utf-8 -*-
"""Unit 6 · Text 3 — Eleven days early, and a reason nobody asked for."""
import pcommon as P

PAR = [
 P.para("dispensary", "A date, and a decision", "تاريخ، وقرار", [
  ("Mrs Agyeman asked for her inhalers. Samir looked at the record.",
   "طلبت السيدة أجيمان بخّاخاتها. فنظر سمير في السجلّ.",
   [{"at": "record", "prop": "screen", "label": "he looked at the record", "tone": "neutral"}]),
  ("The last ones had gone out seventeen days ago, and they were a twenty-eight-day supply.",
   "آخر كمية صُرفت قبل سبعة عشر يوماً، وكانت تكفي ثمانية وعشرين يوماً.",
   [{"at": "seventeen", "prop": "no_date", "label": "seventeen days ago", "tone": "warn"}]),
  ("Eleven days early. He said no, and by the written procedure he was right.",
   "أحد عشر يوماً قبل الموعد. فقال لا، وبحسب الإجراء المكتوب كان محقّاً.",
   [{"at": "procedure", "prop": "procedure_doc", "label": "by the procedure, correct", "tone": "neutral"}]),
  ("But too soon is not a fact. It is a conclusion.",
   "لكن «مبكّر جداً» ليست حقيقة. إنها استنتاج.",
   [{"at": "conclusion", "prop": "why_today", "label": "a conclusion, not a fact", "tone": "key", "big": True, "term": True}])]),

 P.para("dispensary", "Why today", "لماذا اليوم", [
  ("The fact is a date, and a date does not say why somebody is standing in front of you today.",
   "الحقيقة هي تاريخ، والتاريخ لا يقول لماذا يقف أحدهم أمامك اليوم.",
   [{"at": "today", "prop": "why_today", "label": "a date is not a reason", "tone": "key"}]),
  ("The question that had not been asked was: why today?",
   "والسؤال الذي لم يُطرح هو: لماذا اليوم؟",
   [{"at": "question", "prop": "why_today", "label": "why today?", "tone": "key", "big": True}]),
  ("She flies on Friday, to stay with her sister, for three weeks.",
   "إنها تسافر يوم الجمعة لتقيم عند أختها ثلاثة أسابيع.",
   [{"at": "flies", "prop": "bus_twelve", "label": "she flies on Friday", "tone": "warn", "big": True}]),
  ("Asking costs about eight seconds. Not asking would have cost her three weeks.",
   "السؤال يكلّف نحو ثماني ثوانٍ. وعدم السؤال كان سيكلّفها ثلاثة أسابيع.",
   [{"at": "eight", "prop": "eight_seconds", "label": "eight seconds either way", "tone": "good", "big": True}])]),

 P.para("dispensary", "Four lines below the rule", "أربعة أسطر تحت القاعدة", [
  ("An early supply is medicine given before the day it is due.",
   "الصرف المبكر هو دواء يُعطى قبل موعده.",
   [{"at": "early", "prop": "procedure_doc", "label": "an early supply", "tone": "key", "term": True}]),
  ("Most procedures do not say no to it. They say no unless.",
   "ومعظم الإجراءات لا تقول «لا» له. بل تقول «لا، إلا إذا».",
   [{"at": "unless", "prop": "one_line_rule", "label": "no, unless", "tone": "key", "big": True}]),
  ("Rosa read the paragraph out loud. It took forty seconds. Samir had not read it in a year.",
   "قرأت روزا الفقرة بصوت عالٍ. استغرق ذلك أربعين ثانية. ولم يكن سمير قد قرأها منذ عام.",
   [{"at": "loud", "prop": "procedure_doc", "label": "read it out loud", "tone": "good"}]),
  ("The exception was four lines below the rule, and he had stopped reading at the rule.",
   "كان الاستثناء على بعد أربعة أسطر تحت القاعدة، وقد توقف عن القراءة عند القاعدة.",
   [{"at": "exception", "prop": "one_line_rule", "label": "four lines below", "tone": "bad", "big": True}])]),

 P.para("counter", "It is not a test", "ليس اختباراً", [
  ("Sometimes the answer makes the no firmer. “They were stolen.” “I lost them.”",
   "أحياناً يجعل الجواب «لا» أكثر حزماً. «سُرقت». «أضعتها».",
   [{"at": "firmer", "prop": "four_part_no", "label": "sometimes the no gets firmer", "tone": "warn"}]),
  ("Either way you asked, and either way you know something you did not know before.",
   "وفي الحالتين سألت، وفي الحالتين تعرف شيئاً لم تكن تعرفه من قبل.",
   [{"at": "know", "icon": "approve", "label": "asking is not agreeing", "tone": "good", "big": True}]),
  ("Rosa's sentence is this: “I am going to ask you something, and it is not a test.”",
   "وجملة روزا هي: «سأسألك شيئاً، وهو ليس اختباراً».",
   [{"at": "test", "prop": "not_a_test", "label": "it is not a test", "tone": "key", "big": True, "term": True}]),
  ("Without those words it sounds like a refusal starting. With them, it sounds like somebody looking for a way to say yes.",
   "بدون تلك الكلمات تبدو كبداية رفض. ومعها تبدو كمن يبحث عن طريقة ليقول نعم.",
   [{"at": "yes", "prop": "not_a_test", "label": "looking for a way to say yes", "tone": "good", "big": True}])]),
]

P.write(P.reading(
 id="p6text3", unit=P.UNIT6, number="Text 3",
 title="Eleven days early, and a reason nobody asked for", titleAr="أحد عشر يوماً مبكراً، وسبب لم يسأل عنه أحد",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "The record says eleven days too early.", "ar": "يقول السجلّ: أحد عشر يوماً قبل الموعد.", "icon": "calendar2"},
   {"en": "The written procedure says no.", "ar": "والإجراء المكتوب يقول لا.", "icon": "block_rule"},
   {"en": "Listen for the question nobody asked.", "ar": "انتبه للسؤال الذي لم يطرحه أحد.", "icon": "question"}],
  "teaser": {"en": "I am going to ask you something, and it is not a test. Is there a reason you need them today?",
             "ar": "سأسألك شيئاً، وهو ليس اختباراً. هل من سبب يجعلك تحتاجها اليوم؟"}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an early supply", "ipa": "", "def": "medicine given before the day it is due",
    "ar": "صرف مبكر", "arDef": "دواء يُعطى قبل موعده", "icon": "clock_fast"},
   {"term": "a conclusion", "ipa": "/kənˈkluː.ʒən/", "def": "something you decide from a fact, which may be wrong",
    "ar": "استنتاج", "arDef": "ما تقرره من حقيقة وقد يكون خاطئاً", "icon": "variance"},
   {"term": "an exception", "ipa": "/ɪkˈsep.ʃən/", "def": "a part of a rule that allows what the rule forbids",
    "ar": "استثناء", "arDef": "جزء من القاعدة يسمح بما تمنعه", "icon": "split"},
   {"term": "the procedure", "ipa": "/prəˈsiː.dʒər/", "def": "the written document a pharmacy must follow",
    "ar": "الإجراء", "arDef": "الوثيقة المكتوبة التي تلتزم بها الصيدلية", "icon": "contract"},
   {"term": "It is not a test.", "ipa": "", "def": "words that stop a question sounding like a refusal",
    "ar": "ليس اختباراً.", "arDef": "كلمات تمنع السؤال من أن يبدو رفضاً", "icon": "handshake"}]},
 paragraphs=PAR,
 takeaway={
  "en": "“Too soon” is a conclusion drawn from a date. Ask why today before you refuse — it costs eight seconds, the exception is usually four lines below the rule, and asking is not agreeing.",
  "ar": "«مبكّر جداً» استنتاج من تاريخ. اسأل «لماذا اليوم» قبل أن ترفض — فذلك يكلّف ثماني ثوانٍ، والاستثناء عادةً على بعد أربعة أسطر تحت القاعدة، والسؤال ليس موافقة.",
  "icon": "role_card"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Samir see, and what did he decide?", "ar": "ماذا رأى سمير، وماذا قرّر؟"},
   {"en": "Why is “too soon” not a fact?", "ar": "لماذا «مبكّر جداً» ليست حقيقة؟"},
   {"en": "What was Mrs Agyeman's reason?", "ar": "ما سبب السيدة أجيمان؟"},
   {"en": "What do most procedures actually say?", "ar": "ماذا تقول معظم الإجراءات فعلاً؟"},
   {"en": "Give an answer that would make the no firmer.", "ar": "اذكر جواباً يجعل «لا» أكثر حزماً."},
   {"en": "What work do the words “it is not a test” do?", "ar": "ما الدور الذي تؤديه عبارة «ليس اختباراً»؟"}]},
 discussion={
  "headline": "Over to you", "headlineAr": "دورك الآن",
  "en": "Find the early-supply paragraph in your own procedure and read it aloud to the end. How many lines below the rule does the exception begin, and who decides?",
  "ar": "ابحث عن فقرة الصرف المبكر في إجرائك واقرأها بصوت عالٍ حتى نهايتها. على بعد كم سطراً تحت القاعدة يبدأ الاستثناء، ومن يقرّر؟"},
), "p6text3")
