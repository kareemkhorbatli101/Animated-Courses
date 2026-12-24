# -*- coding: utf-8 -*-
"""Companion Unit 5, Listening 4 — Audio 4: Will it reach us this week?"""
import common
from common import cue

SPK = {
    "dana": common.person("dana", "the depot, Damascus", "plant", "left",
                          placeAr="المستودع، دمشق"),
    "samir": common.person("samir", "Komosh, Damascus", "damascus", "right",
                           placeAr="كوموش، دمشق"),
}

D = [
    ("dana", "Will the valves reach us this week?",
     "هل تصلنا الصمامات هذا الأسبوع؟", "concerned",
     [cue("valves", "valve", "will they arrive?", term=True)]),
    ("samir", "I cannot promise. The container was moved to the inspection "
     "bay on Wednesday.",
     "لا أستطيع الوعد. نُقلت الحاوية إلى ساحة التفتيش يوم الأربعاء.",
     "neutral",
     [cue("moved", "crane", "was moved · passive", tone="key")]),
    ("dana", "Has it been opened?",
     "هل فُتحت؟", "concerned",
     [cue("opened", "question", "passive question", tone="key")]),
    ("samir", "It has not. The amendment has not been accepted either.",
     "لم تُفتح. ولم يُقبل التعديل أيضاً.", "neutral",
     [cue("accepted", "no_stamp", "not opened · not accepted",
          tone="warn")]),
    ("dana", "What is being done today?",
     "ما الذي يجري اليوم؟", "neutral",
     [cue("being", "question", "what is being done?", tone="key",
          term=True)]),
    ("samir", "Nothing. Nothing is reviewed at the weekend.",
     "لا شيء. لا يُراجَع شيء في عطلة الأسبوع.", "concerned",
     [cue("Nothing", "freeze", "nothing at the weekend", tone="bad")]),
    ("dana", "And tomorrow?",
     "وغداً؟", "neutral",
     [cue("tomorrow", "calendar2", "and tomorrow?")]),
    ("samir", "The amendment will be reviewed. If it is accepted, the "
     "release note is issued the same day.",
     "سيُراجَع التعديل. وإن قُبل، يصدر إشعار الإفراج في اليوم نفسه.",
     "neutral",
     [cue("reviewed", "inspect", "will be reviewed"),
      cue("issued", "padlock_open", "accepted → note the same day",
          tone="good")]),
    ("dana", "Then I will book the truck for Thursday.",
     "إذاً سأحجز الشاحنة ليوم الخميس.", "neutral",
     [cue("book", "lorry", "book the truck · Thursday")]),
    ("samir", "Book it. If I am wrong, you can cancel it for nothing.",
     "احجزيها. وإن أخطأت، تستطيعين إلغاءها دون كلفة.", "warm",
     [cue("cancel", "approve", "cancelling costs nothing", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Listening 4 · Audio 4",
    mode="phone",
    title="Will it reach us this week?",
    titleAr="هل تصلنا هذا الأسبوع؟",
    setting="a telephone call · the depot wants a date, and clearance will "
            "not give one",
    settingAr="مكالمة هاتفية · المستودع يريد تاريخاً، والتخليص لا يعطيه",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Two things that have NOT happened yet",
          "أمران لم يحدثا بعد", "no_stamp"),
         ("What is being done today, and why",
          "ما الذي يجري اليوم، ولماذا", "freeze"),
         ("What happens if the amendment is accepted",
          "ماذا يحدث إن قُبل التعديل", "padlock_open"),
         ("Why Ms. Dana books the truck anyway",
          "لماذا تحجز السيدة دانا الشاحنة رغم ذلك", "lorry")],
        "He will not promise a date. She books the truck anyway, and the "
        "reason she can is the last line of the call.",
        "لا يَعِد بتاريخ. وهي تحجز الشاحنة رغم ذلك، وسبب قدرتها على ذلك هو "
        "آخر سطر في المكالمة."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("an inspection bay", "where a container waits to be opened",
          "ساحة تفتيش", "حيث تنتظر الحاوية لتُفتح", "crane"),
         ("an amendment", "a correction filed to change a paper", "تعديل",
          "تصحيح يُقدَّم لتغيير ورقة", "no_edit"),
         ("to be accepted", "to be agreed by the office", "يُقبل",
          "توافق عليه الدائرة", "approve"),
         ("a release note", "the paper that lets the container go",
          "إشعار إفراج", "الورقة التي تسمح للحاوية بالمغادرة",
          "padlock_open"),
         ("to cancel", "to stop something you booked", "يلغي",
          "يوقف أمراً حجزته", "no_stamp")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "He cannot promise, so he tells her exactly what is true and what "
        "is not. She can then make a booking that costs nothing if he is "
        "wrong, which is the whole value of an honest answer.",
        "لا يستطيع الوعد، فيخبرها بدقة بما هو صحيح وما ليس كذلك. فتستطيع هي "
        "حجزاً لا يكلّف شيئاً إن أخطأ، وهذه هي قيمة الجواب الصادق كلها.",
        "scale_fair"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("Where was the container moved, and when?",
          "إلى أين نُقلت الحاوية، ومتى؟"),
         ("Name two things that have not happened yet.",
          "اذكر أمرين لم يحدثا بعد."),
         ("What is being done today, and why?",
          "ما الذي يجري اليوم، ولماذا؟"),
         ("What will happen tomorrow if the amendment is accepted?",
          "ماذا يحدث غداً إن قُبل التعديل؟"),
         ("Why does Ms. Dana book the truck anyway?",
          "لماذا تحجز السيدة دانا الشاحنة رغم ذلك؟")]),
    discussion=common.talk(
        "Mr. Samir refuses to promise a date. Is that unhelpful, or is it "
        "the most useful thing he says in the call?",
        "يرفض السيد سمير الوعد بتاريخ. هل هذا تقصير، أم هو أنفع ما قاله في "
        "المكالمة؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u5a4")
