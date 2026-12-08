# -*- coding: utf-8 -*-
"""Text 1 — It will not hurt."""
import common

P = [
 ("dental_surgery", "The kindest lie in the building", "ألطف كذبة في المبنى", [
   ("Jonah Pryce is seven. Before he came in, somebody told him it would not hurt.",
    "جونا برايس في السابعة. وقبل أن يحضر، أخبره أحد أنه لن يؤلم.",
    [{"at": "hurt", "prop": "we_said", "label": "“it will not hurt”",
      "tone": "bad", "big": True}]),
   ("It was meant kindly, and it was the worst thing anybody said to him that week.",
    "قُصد بها اللطف، وكانت أسوأ ما قيل له في ذلك الأسبوع.",
    [{"at": "kindly", "prop": "two_readings", "label": "meant kindly · worst thing said",
      "tone": "warn", "big": True}]),
   ("Because something did hurt. Not much, and not for long, and it hurt.",
    "لأن شيئاً آلم فعلاً. ليس كثيراً، ولا طويلاً، لكنه آلم.",
    [{"at": "did", "prop": "mirror_too_late", "label": "it hurt, a bit",
      "tone": "bad", "big": True}]),
 ]),
 ("practice_office", "What he actually learned", "ما تعلّمه فعلاً", [
   ("He learned that adults in this building say things that are not true.",
    "تعلّم أن البالغين في هذا المبنى يقولون أموراً غير صحيحة.",
    [{"at": "true", "prop": "their_word", "label": "adults here are not reliable",
      "tone": "bad", "big": True}]),
   ("He is seven. He will be having teeth looked at for another seventy years.",
    "إنه في السابعة. وسيُنظر في أسنانه سبعين سنة أخرى.",
    [{"at": "seventy", "prop": "ten_years", "label": "seventy more years of this",
      "tone": "key", "big": True}]),
   ("A promise is a thing you say will happen. You can promise what you will do. You cannot promise what somebody else will feel.",
    "الوعد شيء تقول إنه سيحدث. وتستطيع أن تَعِد بما ستفعله. ولا تستطيع أن تَعِد بما سيشعر به غيرك.",
    [{"at": "feel", "prop": "we_said", "label": "what you do · what they feel",
      "tone": "key", "big": True, "term": True}]),
 ]),
 ("dental_surgery", "Three parts instead", "ثلاثة أجزاء بدلاً منها", [
   ("First, what it will feel like, in true words: a push, cold water, a buzz, a funny taste.",
    "أولاً، كيف سيكون الإحساس، بكلمات صادقة: دفعة، وماء بارد، وطنين، وطعم غريب.",
    [{"at": "push", "prop": "plain_words", "label": "feelings, not judgements",
      "tone": "good", "big": True}]),
   ("Second, how long. Children cannot measure half an hour, and they can measure counting to twenty.",
    "ثانياً، المدة. فالأطفال لا يستطيعون قياس نصف ساعة، ويستطيعون قياس العدّ إلى عشرين.",
    [{"at": "twenty", "prop": "count_twenty", "label": "counting, not minutes",
      "tone": "good", "big": True, "term": True}]),
   ("Third, what stops it. If you put your hand up, I stop — not after this bit, at once.",
    "ثالثاً، ما يوقفه. إن رفعت يدك، أتوقّف — لا بعد هذا الجزء، بل فوراً.",
    [{"at": "once", "prop": "raised_hand", "label": "at once, not after this bit",
      "tone": "good", "big": True}]),
 ]),
 ("dental_surgery", "Practising beats promising", "التمرين يسبق الوعد", [
   ("Then the child practises putting the hand up, twice, before anything begins.",
    "ثم يتمرّن الطفل على رفع اليد، مرتين، قبل أن يبدأ أيّ شيء.",
    [{"at": "practises", "prop": "hand_first", "label": "practise it, twice",
      "tone": "key", "big": True}]),
   ("A child who has lifted their hand and seen an adult stop has evidence. A child who has only been told has a hope.",
    "والطفل الذي رفع يده ورأى بالغاً يتوقّف لديه دليل. والطفل الذي أُخبر فقط لديه أمل.",
    [{"at": "evidence", "prop": "two_readings", "label": "evidence · or a hope",
      "tone": "key", "big": True}]),
   ("Jonah stopped Nadia at six, on purpose. She stopped. He said carry on, and she counted from six.",
    "أوقف جونا نادية عند الستة، عن قصد. فتوقّفت. فقال: تابعي، فعدّت من الستة.",
    [{"at": "six", "prop": "count_twenty", "label": "stopped at six · resumed at six",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d8text1", unit=common.UNIT8, number="Text 1",
 title="It will not hurt", titleAr="لن يؤلم",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A seven-year-old has been promised something nobody can promise.",
    "ar": "طفل في السابعة وُعد بما لا يستطيع أحد أن يَعِد به.", "icon": "handshake"},
   {"en": "Something hurts, a little, in the middle.",
    "ar": "وشيء يؤلم، قليلاً، في الوسط.", "icon": "flag_alert"},
   {"en": "Listen for the three parts that replace the promise.",
    "ar": "انتبه للأجزاء الثلاثة التي تحلّ محلّ الوعد.", "icon": "agenda"}],
  "teaser": {"en": "You can promise what you will do. You cannot promise what somebody else will feel.",
             "ar": "تستطيع أن تَعِد بما ستفعله. ولا تستطيع أن تَعِد بما سيشعر به غيرك."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "a promise", "ipa": "/ˈprɒm.ɪs/",
    "def": "a thing you say will happen",
    "ar": "وعد", "arDef": "شيء تقول إنه سيحدث", "icon": "handshake"},
   {"term": "a buzz", "ipa": "/bʌz/",
    "def": "a feeling like a small vibration",
    "ar": "طنين", "arDef": "إحساس كاهتزاز صغير", "icon": "broadcast"},
   {"term": "to practise", "ipa": "/ˈpræk.tɪs/",
    "def": "to do something beforehand so you can do it when it matters",
    "ar": "أن يتمرّن", "arDef": "أن يفعل شيئاً مسبقاً ليفعله عند الحاجة", "icon": "training"},
   {"term": "evidence", "ipa": "/ˈev.ɪ.dəns/",
    "def": "something you have seen with your own eyes",
    "ar": "دليل", "arDef": "ما رأيته بعينيك", "icon": "match_docs"},
   {"term": "at once", "ipa": "",
    "def": "now, and not after the bit I am doing",
    "ar": "فوراً", "arDef": "الآن، لا بعد الجزء الذي أفعله", "icon": "rush"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "A child told it will not hurt and then hurt learns that adults here are not reliable, and he has seventy years of appointments ahead of him. Say what it will feel like, say how long in counting, say what stops it — and make him practise the stop signal before anything begins.",
  "ar": "الطفل الذي يُقال له «لن يؤلم» ثم يؤلم يتعلّم أن البالغين هنا غير موثوقين، وأمامه سبعون سنة من المواعيد. قل كيف سيكون الإحساس، وقل المدة بالعدّ، وقل ما يوقفه — واجعله يتمرّن على إشارة التوقّف قبل أن يبدأ أيّ شيء.",
  "icon": "training"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What had Jonah been told before he came in?",
    "ar": "بماذا أُخبر جونا قبل أن يحضر؟"},
   {"en": "What did he learn when something hurt?",
    "ar": "ماذا تعلّم عندما آلمه شيء؟"},
   {"en": "What can you promise, and what can you not?",
    "ar": "بماذا تستطيع أن تَعِد، وبماذا لا تستطيع؟"},
   {"en": "What are the three parts of what Fairgate says instead?",
    "ar": "ما الأجزاء الثلاثة لما تقوله فيرغيت بدلاً من ذلك؟"},
   {"en": "Why is practising better than promising?",
    "ar": "لماذا التمرين أفضل من الوعد؟"},
   {"en": "What happened when Jonah stopped Nadia at six?",
    "ar": "ماذا حدث عندما أوقف جونا نادية عند الستة؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Describe one procedure to a seven-year-old in three sentences: what it will feel like, how long in counting, and what stops it. Use no word longer than two syllables, then say how you would make them practise the signal.",
  "ar": "اشرح إجراءً واحداً لطفل في السابعة في ثلاث جمل: كيف سيكون الإحساس، والمدة بالعدّ، وما يوقفه. ولا تستعمل كلمة أطول من مقطعين، ثم بيّن كيف ستجعله يتمرّن على الإشارة."},
)

if __name__ == "__main__":
    common.write(LESSON, "d8text1")
