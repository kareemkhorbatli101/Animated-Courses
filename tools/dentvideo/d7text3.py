# -*- coding: utf-8 -*-
"""Text 3 — It never hurts when I am here."""
import common

P = [
 ("dental_surgery", "Apologising for a tooth", "الاعتذار عن سنّ", [
   ("Ernest Chikondi has been in four times, and every time he says the same sentence.",
    "حضر إرنست تشيكوندي أربع مرات، وفي كل مرة يقول الجملة نفسها.",
    [{"at": "four", "prop": "history_line", "label": "four visits, same sentence",
      "tone": "warn", "big": True}]),
   ("It is not hurting now, I am sorry. He is apologising to a clinician for his own symptom.",
    "لا يؤلم الآن، أعتذر. إنه يعتذر لطبيب عن عرَضه هو.",
    [{"at": "sorry", "prop": "never_nuisance", "label": "apologising for a symptom",
      "tone": "bad", "big": True}]),
   ("What usually follows is a tap, nothing found, let us keep an eye on it, and three months.",
    "وما يتبع عادةً هو نقرة، ولا شيء يُوجد، و«لنراقبه»، وثلاثة أشهر.",
    [{"at": "months", "prop": "not_today", "label": "tapped · nothing · three months",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "Intermittent is not mild", "المتقطّع ليس خفيفاً", [
   ("Intermittent means it comes and goes. Intermittent pain is not the same as mild pain.",
    "«متقطّع» تعني أنه يأتي ويذهب. والألم المتقطّع ليس كالألم الخفيف.",
    [{"at": "Intermittent", "prop": "history_line", "label": "intermittent",
      "tone": "key", "big": True, "term": True}]),
   ("Some of the worst things a tooth does, it does intermittently, for months.",
    "فبعض أسوأ ما يفعله السنّ يفعله متقطّعاً، لأشهر.",
    [{"at": "worst", "prop": "may_find_more", "label": "the worst things, intermittently",
      "tone": "bad", "big": True}]),
   ("Twenty minutes twice a week and nothing in between is a tooth with something wrong with it. The gaps are not evidence of health.",
    "عشرون دقيقة مرتين في الأسبوع ولا شيء بينهما يعني سنّاً فيه خلل. والفجوات ليست دليل صحة.",
    [{"at": "gaps", "prop": "the_gap", "label": "gaps are not evidence",
      "tone": "key", "big": True}]),
 ]),
 ("dental_surgery", "A memory can be examined", "الذاكرة يمكن فحصها", [
   ("The chair is the one place the symptom is never available, so the clinician has nothing to examine.",
    "الكرسي هو المكان الوحيد الذي لا يتوفّر فيه العرَض أبداً، فلا يبقى للطبيب ما يفحصه.",
    [{"at": "nothing", "prop": "mirror_too_late", "label": "nothing to examine",
      "tone": "warn", "big": True}]),
   ("But a memory can be examined. You cannot tap the pain. You can take a history of it.",
    "لكن الذاكرة يمكن فحصها. فلا تستطيع أن تنقر الألم. وتستطيع أن تأخذ سيرته.",
    [{"at": "history", "prop": "history_line", "label": "take a history of it",
      "tone": "good", "big": True}]),
   ("A history here is the shape of the symptom over time: when it started, how often, how long, what sets it off, and whether it is changing.",
    "والسيرة هنا هي شكل العرَض عبر الزمن: متى بدأ، وكم مرة، وكم يطول، وما يُحرّضه، وهل يتغيّر.",
    [{"at": "shape", "prop": "full_list", "label": "five questions, in order",
      "tone": "good", "big": True}]),
 ]),
 ("dental_surgery", "Eleven entries on a telephone", "أحد عشر سجلاً على هاتف", [
   ("Ernest's answers were: August, twice a week then, most days now, twenty minutes, cold, and getting longer.",
    "كانت أجوبة إرنست: أغسطس، ومرتين أسبوعياً حينها، ومعظم الأيام الآن، وعشرين دقيقة، والبرد، ويطول.",
    [{"at": "longer", "prop": "history_line", "label": "and getting longer",
      "tone": "bad", "big": True}]),
   ("A symptom that is growing has a direction, and a direction is almost as good as a finding.",
    "والعرَض الذي ينمو له اتجاه، والاتجاه يكاد يعادل الموجودة السريرية.",
    [{"at": "direction", "prop": "first_then", "label": "a direction, not a finding",
      "tone": "key", "big": True}]),
   ("Then she asked him to write the date and time on his telephone every time, for two weeks. He came back with eleven entries.",
    "ثم طلبت منه أن يكتب التاريخ والوقت على هاتفه كل مرة، لأسبوعين. فعاد بأحد عشر سجلاً.",
    [{"at": "eleven", "prop": "count_220", "label": "eleven entries · not a memory",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d7text3", unit=common.UNIT7, number="Text 3",
 title="It never hurts when I am here", titleAr="لا يؤلم أبداً عندما أكون هنا",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A patient apologises because his tooth has gone quiet.",
    "ar": "مريض يعتذر لأن سنّه سكن.", "icon": "question"},
   {"en": "Three clinicians have found nothing.",
    "ar": "وثلاثة أطبّاء لم يجدوا شيئاً.", "icon": "no_stamp"},
   {"en": "Listen for what can be examined instead.",
    "ar": "انتبه لما يمكن فحصه بدلاً من ذلك.", "icon": "audit_trail"}],
  "teaser": {"en": "You cannot tap the pain. You can take a history of it.",
             "ar": "لا تستطيع أن تنقر الألم. وتستطيع أن تأخذ سيرته."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "intermittent", "ipa": "/ˌɪn.təˈmɪt.ənt/",
    "def": "coming and going rather than constant",
    "ar": "متقطّع", "arDef": "يأتي ويذهب لا مستمرّ", "icon": "two_clocks"},
   {"term": "a history", "ipa": "/ˈhɪs.tər.i/",
    "def": "the shape of a symptom over time",
    "ar": "سيرة مرضية", "arDef": "شكل العرَض عبر الزمن", "icon": "audit_trail"},
   {"term": "to tap a tooth", "ipa": "/tæp/",
    "def": "to strike it lightly as a test",
    "ar": "أن ينقر سنّاً", "arDef": "أن يضربه ضربة خفيفة اختباراً", "icon": "inspect"},
   {"term": "a finding", "ipa": "/ˈfaɪn.dɪŋ/",
    "def": "something you can see or feel in the mouth today",
    "ar": "موجودة سريرية", "arDef": "ما تراه أو تحسّه في الفم اليوم", "icon": "match_docs"},
   {"term": "and getting longer", "ipa": "",
    "def": "the three words that gave the symptom a direction",
    "ar": "ويطول", "arDef": "الكلمات التي أعطت العرَض اتجاهاً", "icon": "growth_arrow"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "Intermittent is not mild, and the gaps between episodes are not evidence of health. When the symptom will not appear in the chair, take a history of five items and send the patient home to collect dates — eleven entries is data, not a memory.",
  "ar": "المتقطّع ليس خفيفاً، والفجوات بين النوبات ليست دليل صحة. وحين لا يظهر العرَض في الكرسي، خُذ سيرة من خمسة بنود وأرسل المريض ليجمع التواريخ — فأحد عشر سجلاً بيانات لا ذاكرة.",
  "icon": "audit_trail"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What sentence does Ernest say every time?",
    "ar": "ما الجملة التي يقولها إرنست كل مرة؟"},
   {"en": "What usually happens after a patient says that?",
    "ar": "ما الذي يحدث عادةً بعد أن يقول المريض ذلك؟"},
   {"en": "What does intermittent mean, and why is it not mild?",
    "ar": "ماذا تعني «متقطّع»، ولماذا ليست خفيفاً؟"},
   {"en": "Why can the chair not help here?",
    "ar": "لماذا لا يساعد الكرسي هنا؟"},
   {"en": "What are the five things a history asks?",
    "ar": "ما الأمور الخمسة التي تسألها السيرة؟"},
   {"en": "Which of Ernest's answers mattered most, and what did she ask him to do?",
    "ar": "أيّ أجوبة إرنست كان الأهمّ، وماذا طلبت منه أن يفعل؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "A patient apologises because their pain has stopped. Say the two sentences you will reply with, then take a five-item history out loud without touching anything, and finish with the one piece of homework you would set.",
  "ar": "مريض يعتذر لأن ألمه توقّف. قل الجملتين التي ستردّ بهما، ثم خُذ سيرة من خمسة بنود بصوت مسموع دون أن تلمس شيئاً، واختم بالواجب الواحد الذي ستكلّفه به."},
)

if __name__ == "__main__":
    common.write(LESSON, "d7text3")
