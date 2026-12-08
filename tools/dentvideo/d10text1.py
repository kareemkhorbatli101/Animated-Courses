# -*- coding: utf-8 -*-
"""Text 1 — The sorry with a but in it."""
import common

P = [
 ("reception", "Two apologies, one morning", "اعتذاران، صباح واحد", [
   ("On the same Tuesday, two patients were told sorry at the same desk.",
    "في الثلاثاء نفسه، قيل لمريضين «آسف» على المكتب نفسه.",
    [{"at": "sorry", "prop": "apology_excuse", "label": "two apologies, one desk",
      "tone": "neutral"}]),
   ("The first was: I am sorry, but the laboratory let us down.",
    "الأول كان: أنا آسف، لكن المعمل أخلف بنا.",
    [{"at": "but", "prop": "apology_excuse", "label": "sorry, but…",
      "tone": "bad", "big": True}]),
   ("The second was: I am sorry. We said Thursday, and it was not here.",
    "والثاني كان: أنا آسف. قلنا الخميس، ولم يكن هنا.",
    [{"at": "sorry.", "prop": "three_sentences", "label": "sorry. full stop.",
      "tone": "good", "big": True}]),
 ]),
 ("practice_office", "What but does", "ما تفعله «لكن»", [
   ("The word but takes everything in front of it back.",
    "كلمة «لكن» تسحب كل ما قبلها.",
    [{"at": "back", "prop": "apology_excuse", "label": "but cancels the sorry",
      "tone": "bad", "big": True, "term": True}]),
   ("Sorry, but the laboratory means the problem is ours and the fault is not.",
    "«آسف، لكن المعمل» تعني أن المشكلة لنا والذنب ليس كذلك.",
    [{"at": "fault", "prop": "two_readings", "label": "our problem · not our fault",
      "tone": "bad", "big": True}]),
   ("The patient did not ask whose fault it was. An excuse answers a question nobody put.",
    "والمريض لم يسأل عن ذنب من. والعذر يجيب عن سؤال لم يطرحه أحد.",
    [{"at": "excuse", "prop": "blank_name", "label": "answering nothing",
      "tone": "key", "big": True}]),
 ]),
 ("reception", "Three sentences, in order", "ثلاث جمل، بالترتيب", [
   ("A real apology at a desk is three sentences and no more.",
    "الاعتذار الحقيقي على المكتب ثلاث جمل لا أكثر.",
    [{"at": "three", "prop": "three_sentences", "label": "three sentences, no more",
      "tone": "key", "big": True}]),
   ("I am sorry. This is what happened. This is what I am doing now.",
    "أنا آسف. هذا ما حدث. هذا ما أفعله الآن.",
    [{"at": "now", "prop": "name_number_action", "label": "sorry · what happened · what now",
      "tone": "good", "big": True}]),
   ("Sentence two has no names in it, and no department either. Sentence three has a time in it, or it is not sentence three.",
    "والجملة الثانية لا أسماء فيها، ولا قسم أيضاً. والجملة الثالثة فيها وقت، وإلّا فليست الثالثة.",
    [{"at": "time", "prop": "honest_time", "label": "a time, or it is not an action",
      "tone": "good", "big": True}]),
 ]),
 ("practice_office", "Sorry is not an admission", "«آسف» ليست إقراراً", [
   ("Some clinicians will not say sorry because they believe it is a confession.",
    "وبعض الأطبّاء لا يقولون «آسف» لأنهم يحسبونها إقراراً.",
    [{"at": "confession", "icon": "block_rule", "label": "it feels like a confession",
      "tone": "warn", "big": True}]),
   ("In most places the law says the opposite, and so does every complaints body.",
    "وفي معظم الأماكن يقول القانون العكس، وكذلك كل جهة شكاوى.",
    [{"at": "opposite", "prop": "rule_at_front", "label": "the law says the opposite",
      "tone": "good", "big": True}]),
   ("What people complain about is not the mistake. It is being managed afterwards.",
    "وما يشتكي منه الناس ليس الخطأ. بل أن يُداروا بعده.",
    [{"at": "managed", "prop": "apology_excuse", "label": "they complain about the handling",
      "tone": "key", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d10text1", unit=common.UNIT10, number="Text 1",
 title="The sorry with a but in it", titleAr="الاعتذار الذي فيه «لكن»",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "Two apologies at the same desk on the same morning.",
    "ar": "اعتذاران على المكتب نفسه في الصباح نفسه.", "icon": "duplicate"},
   {"en": "One of them had the word but in it.",
    "ar": "وفي أحدهما كلمة «لكن».", "icon": "flag_alert"},
   {"en": "Listen for the three sentences.",
    "ar": "انتبه للجمل الثلاث.", "icon": "agenda"}],
  "teaser": {"en": "People do not complain about the mistake. They complain about being managed afterwards.",
             "ar": "الناس لا يشتكون من الخطأ. بل من أن يُداروا بعده."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "an excuse", "ipa": "/ɪkˈskjuːs/",
    "def": "a reason given to move the blame",
    "ar": "عذر", "arDef": "سبب يُقال لنقل اللوم", "icon": "variance"},
   {"term": "an admission", "ipa": "/ədˈmɪʃ.ən/",
    "def": "accepting that you did something wrong",
    "ar": "إقرار", "arDef": "قبول أنك أخطأت", "icon": "stamp_ok"},
   {"term": "a complaint", "ipa": "/kəmˈpleɪnt/",
    "def": "a formal statement that something was wrong",
    "ar": "شكوى", "arDef": "بيان رسمي بأن شيئاً كان خطأً", "icon": "block_rule"},
   {"term": "a laboratory", "ipa": "/ləˈbɒr.ə.tər.i/",
    "def": "the place where a crown or denture is made",
    "ar": "معمل", "arDef": "المكان الذي يُصنع فيه التاج أو الطقم", "icon": "factory"},
   {"term": "I am sorry. This is what happened. This is what I am doing now.",
    "ipa": "", "def": "the whole apology, in order",
    "ar": "أنا آسف. هذا ما حدث. هذا ما أفعله الآن.",
    "arDef": "الاعتذار كله، بالترتيب", "icon": "agenda"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "But takes the sorry back, and an excuse answers a question nobody asked. Say three sentences: sorry, what happened with no names in it, and what you are doing now with a time in it.",
  "ar": "«لكن» تسحب الاعتذار، والعذر يجيب عن سؤال لم يسأله أحد. قل ثلاث جمل: آسف، وما حدث بلا أسماء، وما تفعله الآن وفيه وقت.",
  "icon": "agenda"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What were the two apologies?",
    "ar": "ما الاعتذاران؟"},
   {"en": "What does the word but do?",
    "ar": "ماذا تفعل كلمة «لكن»؟"},
   {"en": "What had the patient actually asked for?",
    "ar": "ما الذي طلبه المريض فعلاً؟"},
   {"en": "Name the three sentences, in order.",
    "ar": "اذكر الجمل الثلاث بالترتيب."},
   {"en": "What must not be in sentence two, and what must be in sentence three?",
    "ar": "ما لا يجوز في الجملة الثانية، وما يجب في الثالثة؟"},
   {"en": "Why do some clinicians refuse to say sorry, and are they right?",
    "ar": "لماذا يرفض بعض الأطبّاء قول «آسف»، وهل هم محقّون؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Take a sentence you have actually said that began I am sorry, but. Rewrite it as three sentences with no but, no names, and a time in the last one. Say both versions out loud and hear the difference.",
  "ar": "خُذ جملة قلتها فعلاً وبدأت بـ«أنا آسف، لكن». وأعد كتابتها في ثلاث جمل بلا «لكن» وبلا أسماء وبوقت في الأخيرة. وقل النسختين بصوت مسموع واسمع الفرق."},
)

if __name__ == "__main__":
    common.write(LESSON, "d10text1")
