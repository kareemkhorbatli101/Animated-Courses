# -*- coding: utf-8 -*-
"""Text 3 — Fine, and crying."""
import common

P = [
 ("dental_surgery", "One word for every question", "كلمة واحدة لكل سؤال", [
   ("Amira Saleh is nine. Are you all right? Fine. Does that hurt? Fine. Shall I stop? Fine.",
    "أميرة صالح في التاسعة. هل أنت بخير؟ بخير. هل يؤلم؟ بخير. أتوقّف؟ بخير.",
    [{"at": "Fine", "prop": "yes_i_know", "label": "one word for everything",
      "tone": "warn", "big": True}]),
   ("Then there are tears on her cheeks and she is still saying fine.",
    "ثم تظهر الدموع على وجنتيها وهي لا تزال تقول «بخير».",
    [{"at": "tears", "prop": "tight_hands", "label": "crying, and still saying fine",
      "tone": "bad", "big": True}]),
   ("Nine is an age that has learned what adults want to hear, and will protect you from their own discomfort.",
    "والتاسعة سنّ تعلّم فيه ما يريد البالغون سماعه، وسيحميك فيه الطفل من انزعاجه هو.",
    [{"at": "protect", "prop": "their_word", "label": "she is protecting you",
      "tone": "key", "big": True}]),
 ]),
 ("practice_office", "Taking words at face value", "أخذ الكلمات بظاهرها", [
   ("To take something at face value means to believe exactly what the words say and look no further.",
    "«أخذ الشيء بظاهره» يعني أن تصدّق ما تقوله الكلمات حرفياً ولا تنظر أبعد.",
    [{"at": "further", "prop": "yes_i_know", "label": "at face value",
      "tone": "key", "big": True, "term": True}]),
   ("Are you all right is a question with one acceptable answer, and children know which one it is.",
    "و«هل أنت بخير؟» سؤال له جواب مقبول واحد، والأطفال يعرفون أيّه.",
    [{"at": "acceptable", "prop": "closed_question", "label": "one acceptable answer",
      "tone": "bad", "big": True}]),
   ("What replaced it is a pair, shorter than for an adult. Is it the cold, or is it the noise?",
    "وما حلّ محلّه زوج، أقصر منه للبالغ. هل هو البرد، أم هو الصوت؟",
    [{"at": "pair", "prop": "sharp_or_ache", "label": "a pair cannot be answered “fine”",
      "tone": "good", "big": True}]),
 ]),
 ("dental_surgery", "Hands tell the truth", "اليدان تقولان الحقّ", [
   ("A child's hands tell the truth when their mouth will not. Mei-Ling watches hands.",
    "يدا الطفل تقولان الحقّ عندما يرفض فمه. ومي-لينغ تراقب اليدين.",
    [{"at": "hands", "prop": "tight_hands", "label": "watch the hands",
      "tone": "key", "big": True, "term": True}]),
   ("Fists, or hands gripping the arms of the chair, or feet crossing at the ankles.",
    "قبضات، أو يدان تقبضان على مسندَي الكرسي، أو قدمان تتصالبان عند الكاحلين.",
    [{"at": "Fists", "prop": "tight_hands", "label": "fists · gripping · ankles",
      "tone": "warn", "big": True}]),
   ("She says stop before the child does, every time, and she says why out loud: your hands have gone tight.",
    "وتقول «توقّف» قبل أن يقولها الطفل، كل مرة، وتقول السبب بصوت مسموع: يداك شدّتا.",
    [{"at": "tight", "prop": "tight_hands", "label": "say why, out loud",
      "tone": "good", "big": True}]),
 ]),
 ("dental_surgery", "Nobody says very brave", "لا أحد يقول «شجاع جدّاً»", [
   ("Brave means carrying on although you are frightened.",
    "«شجاع» تعني المواصلة وأنت خائف.",
    [{"at": "Brave", "prop": "we_said", "label": "what brave actually means",
      "tone": "key", "big": True}]),
   ("Told to a child mid-treatment, it is a quiet instruction to keep going and say nothing.",
    "وقولها لطفل في منتصف العلاج أمرٌ هادئ بأن يواصل ولا يقول شيئاً.",
    [{"at": "nothing", "prop": "closed_question", "label": "keep going · say nothing",
      "tone": "bad", "big": True}]),
   ("What Mei-Ling says afterwards instead is: you told me when it was cold, and that helped me.",
    "وما تقوله مي-لينغ بعد ذلك بدلاً منها: أخبرتِني عندما كان بارداً، وهذا ساعدني.",
    [{"at": "helped", "icon": "thanks", "label": "praise the thing they did",
      "tone": "good", "big": True}]),
 ]),
]

LESSON = common.reading(
 id="d8text3", unit=common.UNIT8, number="Text 3",
 title="Fine, and crying", titleAr="«بخير»، وهي تبكي",
 preview={
  "headline": "Before you read", "headlineAr": "قبل القراءة",
  "lines": [
   {"en": "A nine-year-old answers every question with one word.",
    "ar": "طفلة في التاسعة تجيب كل سؤال بكلمة واحدة.", "icon": "question"},
   {"en": "There are tears, and the word does not change.",
    "ar": "وهناك دموع، والكلمة لا تتغيّر.", "icon": "flag_alert"},
   {"en": "Listen for what Mei-Ling watches instead.",
    "ar": "انتبه لما تراقبه مي-لينغ بدلاً من ذلك.", "icon": "inspect"}],
  "teaser": {"en": "I am stopping because your hands have gone tight.",
             "ar": "أتوقّف لأن يديك شدّتا."}},
 vocab={
  "headline": "Words in the text", "headlineAr": "كلمات في النص",
  "items": [
   {"term": "to take at face value", "ipa": "",
    "def": "to believe exactly what the words say and look no further",
    "ar": "أن يأخذ بظاهره", "arDef": "أن يصدّق الكلمات حرفياً ولا ينظر أبعد", "icon": "question"},
   {"term": "brave", "ipa": "/breɪv/",
    "def": "carrying on although you are frightened",
    "ar": "شجاع", "arDef": "المواصلة وأنت خائف", "icon": "shield"},
   {"term": "fists", "ipa": "/fɪsts/",
    "def": "hands closed tight",
    "ar": "قبضات", "arDef": "يدان مغلقتان بشدّة", "icon": "hold_back"},
   {"term": "to grip", "ipa": "/ɡrɪp/",
    "def": "to hold on very tightly",
    "ar": "أن يقبض", "arDef": "أن يتمسّك بشدّة", "icon": "padlock"},
   {"term": "praise", "ipa": "/preɪz/",
    "def": "saying that somebody did something well",
    "ar": "مدح", "arDef": "القول إن أحداً أحسن فعل شيء", "icon": "thanks"}]},
 paragraphs=[{"scene": s, "chapter": c, "chapterAr": ca,
              "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in ls]}
             for s, c, ca, ls in P],
 takeaway={
  "en": "Fine is what a nine-year-old says to protect you. Replace yes-or-no questions with a short pair, watch the hands rather than the words, say out loud why you are stopping, and praise what the child actually did instead of calling them brave.",
  "ar": "«بخير» هي ما تقوله طفلة في التاسعة لتحميك. استبدل أسئلة نعم ولا بزوج قصير، وراقب اليدين لا الكلمات، وقل بصوت مسموع لماذا تتوقّف، وامدح ما فعله الطفل فعلاً بدلاً من تسميته شجاعاً.",
  "icon": "inspect"},
 questions={
  "headline": "Comprehension", "headlineAr": "أسئلة الفهم",
  "items": [
   {"en": "What word does Amira use for everything?",
    "ar": "أيّ كلمة تستعملها أميرة لكل شيء؟"},
   {"en": "What does taking something at face value mean?",
    "ar": "ماذا يعني أخذ الشيء بظاهره؟"},
   {"en": "Why is are you all right a bad question for a child?",
    "ar": "لماذا «هل أنت بخير؟» سؤال سيّئ لطفل؟"},
   {"en": "What replaced it, and why can it not be answered with fine?",
    "ar": "ما الذي حلّ محلّه، ولماذا لا يُجاب بـ«بخير»؟"},
   {"en": "What does Mei-Ling watch, and what does she say when she stops?",
    "ar": "ما تراقبه مي-لينغ، وماذا تقول عندما تتوقّف؟"},
   {"en": "Why does nobody say you are being very brave, and what is said instead?",
    "ar": "لماذا لا يقول أحد «أنت شجاعة جدّاً»، وما يُقال بدلاً منها؟"}]},
 discussion={
  "headline": "Talk about it", "headlineAr": "تحدّثوا عن ذلك",
  "en": "Turn are you all right? into two closed pairs for a nine-year-old. Then say out loud the sentence you would use to stop treatment because of something you could see, rather than something you were told.",
  "ar": "حوّل «هل أنت بخير؟» إلى زوجين مغلقين لطفل في التاسعة. ثم قل بصوت مسموع الجملة التي ستستعملها لإيقاف العلاج بسبب شيء رأيته، لا شيء قيل لك."},
)

if __name__ == "__main__":
    common.write(LESSON, "d8text3")
