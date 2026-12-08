# -*- coding: utf-8 -*-
"""Text 2 — Upper right, upper left."""
import common

P = [
 ("dental_surgery", "One word, and hands away", "كلمة واحدة، واليدان بعيداً", [
   ("Heather Quill was numb, in the chair, with the handpiece picked up, when Mei-Ling said one word. Stop.",
    "كانت هيذر كويل مخدَّرة، في الكرسي، وقبضة الحفر مرفوعة، حين قالت مي-لينغ كلمة واحدة: توقّفي.",
    [{"at": "Stop", "prop": "stop_one_word", "label": "one word, not a question",
      "tone": "key", "big": True, "term": True}]),
   ("The chart said upper right. The tooth that needed treating was upper left.",
    "المخطّط يقول الأيمن الأعلى. والسنّ الذي يحتاج العلاج كان الأيسر الأعلى.",
    [{"at": "left", "prop": "upper_lr", "label": "upper right · upper left",
      "tone": "bad", "big": True}]),
   ("A chart is the diagram of the patient's teeth in their record.",
    "والمخطّط هو رسم أسنان المريض في سجلّه.",
    [{"at": "chart", "prop": "upper_lr", "label": "a chart",
      "tone": "key", "term": True}]),
 ]),
 ("practice_office", "Nobody was careless", "لم يكن أحد مهملاً", [
   ("The tooth had been diagnosed correctly six weeks earlier by Hugo. The error happened when the appointment was typed in.",
    "كان هيوغو قد شخّص السنّ بصواب قبل ستة أسابيع. وحدث الخطأ عند إدخال الموعد.",
    [{"at": "typed", "prop": "no_date", "label": "the error was in the typing",
      "tone": "warn", "big": True}]),
   ("Right and left in a mouth are also reversed, because the chart is drawn as the clinician sees it.",
    "واليمين واليسار في الفم معكوسان أيضاً، لأن المخطّط يُرسم كما يراه الطبيب.",
    [{"at": "reversed", "prop": "upper_lr", "label": "drawn as you see it, not as they feel it",
      "tone": "bad", "big": True}]),
   ("It is a famous trap and it catches somebody every year.",
    "وهو فخّ مشهور يُسقط أحداً كل سنة.",
    [{"at": "trap", "icon": "duplicate", "label": "somebody, every year",
      "tone": "bad"}]),
 ]),
 ("dental_surgery", "Telling her anyway", "إخبارها رغم ذلك", [
   ("This is a near miss — an error caught before it reached the patient. Nothing was done to the wrong tooth.",
    "هذا خطأ كاد يقع — خطأ اكتُشف قبل أن يصل المريض. ولم يُفعل شيء بالسنّ الخطأ.",
    [{"at": "near", "prop": "near_miss", "label": "a near miss",
      "tone": "key", "big": True, "term": True}]),
   ("She was told, which is the part most practices get wrong, because nothing had happened to her.",
    "وأُخبرت، وهذا الجزء الذي تخطئ فيه معظم العيادات، لأن شيئاً لم يحدث لها.",
    [{"at": "told", "prop": "rule_at_front", "label": "told, although nothing happened",
      "tone": "good", "big": True}]),
   ("Lena Brandt's reason is practical. A patient who is told becomes a witness for the practice rather than against it.",
    "وسبب لينا براندت عملي. فالمريض الذي يُخبَر يصبح شاهداً للعيادة لا عليها.",
    [{"at": "witness", "prop": "two_readings", "label": "a witness for, not against",
      "tone": "key", "big": True}]),
 ]),
 ("dental_surgery", "Words in full, out loud", "الكلمات كاملة، بصوت مسموع", [
   ("The report is one line in a book: the date, the two things, and the place. No name of the person who did it.",
    "والتقرير سطر واحد في دفتر: التاريخ، والشيئان، والمكان. ولا اسم لمن فعلها.",
    [{"at": "name", "prop": "no_blame", "label": "no names — a rule, not a kindness",
      "tone": "key", "big": True}]),
   ("If names went in the book, the book would be empty. An empty book is not a safe practice, it is a quiet one.",
    "فلو دخلت الأسماء الدفتر، لبقي فارغاً. والدفتر الفارغ ليس عيادة آمنة، بل عيادة هادئة.",
    [{"at": "empty", "prop": "no_blame", "label": "names in · entries out",
      "tone": "bad", "big": True}]),
   ("What changed was the typing — words in full, not letters — and the tooth is now read aloud before the chair goes back.",
    "وما تغيّر هو الإدخال — كلمات كاملة لا أحرفاً — ويُقرأ السنّ الآن بصوت مسموع قبل أن يُمال الكرسي.",
    [{"at": "aloud", "prop": "read_together", "label": "out loud, to each other",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d10text2", unit=common.UNIT10, number="Text 2",
 title="Upper right, upper left", titleAr="الأيمن الأعلى، الأيسر الأعلى",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "The chart said one tooth. The mouth needed the other.",
    "ar": "المخطّط يقول سنّاً. والفم يحتاج الآخر.", "icon": "variance"},
   {"en": "Nothing reached the patient.",
    "ar": "ولم يصل شيء إلى المريضة.", "icon": "approve"},
   {"en": "Listen for whether they told her.",
    "ar": "انتبه هل أخبروها.", "icon": "question"}],
  "teaser": {"en": "If names went in the book, the book would be empty.",
             "ar": "لو دخلت الأسماء الدفتر، لبقي فارغاً."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a chart", "ipa": "/tʃɑːt/",
    "def": "the diagram of a patient's teeth in their record",
    "ar": "مخطّط", "arDef": "رسم أسنان المريض في سجلّه", "icon": "two_docs"},
   {"term": "a near miss", "ipa": "",
    "def": "an error caught before it reached the patient",
    "ar": "خطأ كاد يقع", "arDef": "خطأ اكتُشف قبل أن يصل المريض", "icon": "flag_alert"},
   {"term": "a witness", "ipa": "/ˈwɪt.nəs/",
    "def": "somebody who can say what they saw",
    "ar": "شاهد", "arDef": "من يستطيع أن يقول ما رأى", "icon": "users_group"},
   {"term": "reversed", "ipa": "/rɪˈvɜːst/",
    "def": "turned round, so right becomes left",
    "ar": "معكوس", "arDef": "مقلوب، فيصير اليمين يساراً", "icon": "swap"},
   {"term": "Stop.", "ipa": "/stɒp/",
    "def": "one word, and never a question",
    "ar": "توقّف.", "arDef": "كلمة واحدة، وليست سؤالاً أبداً", "icon": "hold_back"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "Right and left on a chart are reversed, and the error is almost never carelessness — it is usually typing. Tell the patient even though nothing happened, write one line with no name in it, and read the tooth out loud to each other before the chair goes back.",
  "ar": "اليمين واليسار في المخطّط معكوسان، والخطأ لا يكون إهمالاً تقريباً — بل إدخالاً عادةً. أخبر المريض وإن لم يحدث شيء، واكتب سطراً واحداً بلا اسم، واقرأ السنّ بصوت مسموع لبعضكم قبل أن يُمال الكرسي.",
  "icon": "flag_alert"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What did Mei-Ling say, and when?",
    "ar": "ماذا قالت مي-لينغ، ومتى؟"},
   {"en": "Where did the error happen, and where had it not?",
    "ar": "أين حدث الخطأ، وأين لم يحدث؟"},
   {"en": "Why are right and left a trap on a chart?",
    "ar": "لماذا اليمين واليسار فخّ في المخطّط؟"},
   {"en": "What is a near miss, and why is the patient told?",
    "ar": "ما الخطأ الذي كاد يقع، ولماذا يُخبَر المريض؟"},
   {"en": "What goes in the one-line report, and what does not?",
    "ar": "ما يوضع في تقرير السطر الواحد، وما لا يوضع؟"},
   {"en": "What two things changed afterwards?",
    "ar": "أيّ أمرين تغيّرا بعد ذلك؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Write the one line you would put in a near-miss book for an error you have seen: date, the two things, the place, no name. Then say the one thing you would change in the room this week.",
  "ar": "اكتب السطر الواحد الذي ستضعه في دفتر الأخطاء التي كادت تقع لخطأ رأيته: التاريخ، والشيئان، والمكان، بلا اسم. ثم قل الأمر الواحد الذي ستغيّره في الغرفة هذا الأسبوع."},
)

if __name__ == "__main__":
    common.write(LESSON, "d10text2")
