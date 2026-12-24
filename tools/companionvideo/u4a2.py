# -*- coding: utf-8 -*-
"""Companion Unit 4, Listening 2 — Audio 2: A week of arrangements."""
import common
from common import cue

SPK = {
    "fadi": common.person("fadi", "head office, Damascus", "practice_office",
                          "left", placeAr="المكتب الرئيسي، دمشق"),
    "rana": common.person("rana", "head office, Damascus", "practice_office",
                          "right", placeAr="المكتب الرئيسي، دمشق"),
}

D = [
    ("fadi", "This is next week. I will read it out, and please stop me.",
     "هذا هو الأسبوع القادم. سأقرؤه، وأرجو أن توقفيني.", "neutral",
     [cue("will", "agenda", "will · decided now", tone="key")]),
    ("rana", "Go ahead.",
     "تفضّل.", "warm", [cue("ahead", "approve", "go ahead")]),
    ("fadi", "Sunday. Mr. Tarek is flying to Aleppo at seven in the morning.",
     "الأحد. السيد طارق يسافر جواً إلى حلب في السابعة صباحاً.", "neutral",
     [cue("flying", "schedule", "arrangement · a ticket exists", tone="key",
          term=True)]),
    ("rana", "Is he coming back the same day?",
     "هل يعود في اليوم نفسه؟", "neutral",
     [cue("coming", "question", "present continuous question")]),
    ("fadi", "He is. Monday, two containers are arriving at Lattakia.",
     "نعم. الاثنين، تصل حاويتان إلى اللاذقية.", "neutral",
     [cue("arriving", "cargo_ship", "2 containers · Lattakia")]),
    ("rana", "Which supplier?",
     "أي مورّد؟", "neutral",
     [cue("supplier", "question", "which supplier?")]),
    ("fadi", "Delta. Tuesday, the auditor is coming at nine, and he is "
     "staying all day.",
     "دلتا. الثلاثاء، يأتي المدقق في التاسعة، ويبقى طوال اليوم.", "neutral",
     [cue("auditor", "auditor", "auditor · 9:00 · all day", tone="warn")]),
    ("rana", "All day. Should I book the small meeting room?",
     "طوال اليوم. هل أحجز قاعة الاجتماعات الصغيرة؟", "neutral",
     [cue("book", "meeting_table", "book the room?")]),
    ("fadi", "Please. Wednesday, Karim is going to the bank at eleven.",
     "من فضلك. الأربعاء، كريم ذاهب إلى المصرف في الحادية عشرة.", "neutral",
     [cue("going", "bank_send", "Karim · bank · 11:00")]),
    ("rana", "And Thursday?",
     "والخميس؟", "neutral",
     [cue("Thursday", "calendar_fri", "and Thursday?")]),
    ("fadi", "Nothing. Thursday is empty, and so is Friday.",
     "لا شيء. الخميس فارغ، والجمعة كذلك.", "neutral",
     [cue("empty", "freeze", "two empty days", tone="key")]),
    ("rana", "Two empty days in one week. That is unusual.",
     "يومان فارغان في أسبوع واحد. هذا غير معتاد.", "surprised",
     [cue("unusual", "variance", "unusual?")]),
    ("fadi", "It is not unusual. It is on purpose. The auditor always leaves "
     "work behind him.",
     "ليس غير معتاد، بل مقصود. المدقق يترك وراءه عملاً دائماً.", "neutral",
     [cue("purpose", "shield", "empty on purpose", tone="good", term=True)]),
]

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Listening 2 · Audio 2",
    mode="inPerson",
    title="A week of arrangements",
    titleAr="أسبوع من الترتيبات",
    setting="head office · next week's diary, read out loud, with two days "
            "left deliberately empty",
    settingAr="المكتب الرئيسي · مفكرة الأسبوع القادم تُقرأ بصوت عالٍ، ويومان "
              "تُركا فارغين عن قصد",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Where Mr. Tarek is flying, and at what time",
          "إلى أين يسافر السيد طارق، وفي أي ساعة", "schedule"),
         ("What is arriving on Monday, and from whom",
          "ما الذي يصل يوم الاثنين، وممن", "cargo_ship"),
         ("How long the auditor is staying",
          "كم يبقى المدقق", "auditor"),
         ("Why two days are empty",
          "لماذا يومان فارغان", "freeze")],
        "Every line in this diary is in the present continuous, because "
        "every line is an arrangement somebody else is expecting.",
        "كل سطر في هذه المفكرة بالمضارع المستمر، لأن كل سطر ترتيب ينتظره شخص "
        "آخر."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a diary", "the book of what is arranged, day by day", "مفكرة",
          "دفتر ما هو مرتَّب يوماً بيوم", "schedule"),
         ("an arrangement", "a plan with a time and another person",
          "ترتيب", "خطة بوقت وشخص آخر", "meeting_table"),
         ("an auditor", "somebody who checks the books", "مدقق",
          "من يراجع الدفاتر", "auditor"),
         ("to book a room", "to keep it for a time", "يحجز قاعة",
          "يحتفظ بها لوقت معيّن", "calendar2"),
         ("on purpose", "because somebody decided it", "عن قصد",
          "لأن أحدهم قرر ذلك", "shield")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "An empty day in a diary is not a day nobody wanted. In a good "
        "diary it is the day somebody kept for the work that is coming.",
        "اليوم الفارغ في المفكرة ليس يوماً لم يرده أحد. في المفكرة الجيدة هو "
        "اليوم الذي حفظه أحدهم للعمل القادم.",
        "freeze"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What is Mr. Tarek doing on Sunday?",
          "ماذا يفعل السيد طارق يوم الأحد؟"),
         ("What is arriving on Monday, and where?",
          "ما الذي يصل يوم الاثنين، وأين؟"),
         ("When is the auditor coming, and how long is he staying?",
          "متى يأتي المدقق، وكم يبقى؟"),
         ("Where is Karim going on Wednesday, and at what time?",
          "إلى أين يذهب كريم يوم الأربعاء، وفي أي ساعة؟"),
         ("Why are Thursday and Friday empty?",
          "لماذا الخميس والجمعة فارغان؟")]),
    discussion=common.talk(
        "Fadi keeps two days empty on purpose, after the auditor. What "
        "would you keep a day empty for?",
        "يترك فادي يومين فارغين عن قصد بعد المدقق. ولأي شيء تترك أنت يوماً "
        "فارغاً؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u4a2")
