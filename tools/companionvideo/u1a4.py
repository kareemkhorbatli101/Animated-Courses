# -*- coding: utf-8 -*-
"""Companion Unit 1, Listening 4 — Audio 4: Three weeks in."""
import common
from common import cue

SPK = {
    "tarek": common.person("tarek", "head office, Damascus",
                           "practice_office", "left",
                           placeAr="المكتب الرئيسي، دمشق"),
    "rana": common.person("rana", "head office, Damascus", "practice_office",
                          "right", placeAr="المكتب الرئيسي، دمشق"),
}

D = [
    ("tarek", "Rana, how long have you been with us now?",
     "رنا، كم مضى على وجودك معنا الآن؟", "warm",
     [cue("long", "two_clocks", "How long have you …?", tone="key",
          term=True)]),
    ("rana", "Three weeks.",
     "ثلاثة أسابيع.", "neutral",
     [cue("Three", "calendar2", "three weeks")]),
    ("tarek", "And your sheet is on the wall.",
     "وورقتك معلّقة على الحائط.", "warm",
     [cue("sheet", "living_doc", "the sheet went up", tone="good")]),
    ("rana", "Fadi put it there. He added a fourth column.",
     "فادي علّقها. وأضاف عموداً رابعاً.", "neutral",
     [cue("fourth", "no_name", "a fourth column")]),
    ("tarek", "I saw. What did the stock report say?",
     "رأيت ذلك. وماذا قال تقرير المخزون؟", "neutral",
     [cue("say", "question", "past simple: a finished report")]),
    ("rana", "Three items had no name on them. The bags were one.",
     "ثلاثة أصناف بلا اسم عليها. والأكياس أحدها.", "concerned",
     [cue("name", "no_name", "3 items, no owner", tone="bad")]),
    ("tarek", "Three. In twelve companies.",
     "ثلاثة. في اثنتي عشرة شركة.", "concerned",
     [cue("twelve", "variance", "3 items · 12 companies")]),
    ("rana", "I have not checked Aleppo yet.",
     "لم أتحقق من حلب بعد.", "neutral",
     [cue("yet", "clock_late", "have not … yet", tone="key", term=True)]),
    ("tarek", "Do that next. Same four columns.",
     "افعلي ذلك تالياً. بالأعمدة الأربعة نفسها.", "warm",
     [cue("Same", "duplicate", "same four columns", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Listening 4 · Audio 4",
    mode="inPerson",
    title="Three weeks in",
    titleAr="بعد ثلاثة أسابيع",
    setting="head office · Mr. Tarek asks the newest member of staff what "
            "she has found",
    settingAr="المكتب الرئيسي · السيد طارق يسأل أحدث الموظفين عمّا وجدته",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How long Rana has been with the company",
          "كم مضى على عمل رنا في الشركة", "two_clocks"),
         ("Who put her sheet on the wall, and what he added",
          "من علّق ورقتها، وما الذي أضافه", "living_doc"),
         ("How many items had no name on them",
          "كم صنفاً بلا اسم عليه", "no_name"),
         ("The place she has not checked yet",
          "المكان الذي لم تتحقق منه بعد", "clock_late")],
        "Three weeks, one sheet of paper, and three items in twelve "
        "companies that belong to nobody at all.",
        "ثلاثة أسابيع، وورقة واحدة، وثلاثة أصناف في اثنتي عشرة شركة لا "
        "تخصّ أحداً على الإطلاق."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a stock report", "a list of what is in the store and how much",
          "تقرير مخزون", "قائمة بما في المستودع وكمّيته", "log_list"),
         ("an item", "one thing on a list", "صنف", "بند واحد في قائمة",
          "crate"),
         ("to add a column", "to put one more line down a table",
          "يضيف عموداً", "يضيف خانة رأسية إلى الجدول", "no_edit"),
         ("to check", "to look at something to see if it is right",
          "يتحقق", "ينظر في الشيء ليرى إن كان صحيحاً", "inspect"),
         ("yet", "up to now — used in negatives and questions", "بعد",
          "حتى الآن، تُستخدم في النفي والسؤال", "clock_late")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Have you …? and I have not … yet are the two sentences of a review. "
        "One asks what is done, the other says honestly what is not — and "
        "the second is the useful one.",
        "«هل …؟» و«لم … بعد» هما جملتا المراجعة. الأولى تسأل عمّا أُنجز، "
        "والثانية تقول بصدق ما لم يُنجز — والثانية هي المفيدة.",
        "two_clocks"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("How long has Rana been with the company?",
          "كم مضى على عمل رنا في الشركة؟"),
         ("Who put the sheet on the wall, and what did he add?",
          "من علّق الورقة، وما الذي أضافه؟"),
         ("How many items had no name on them?",
          "كم صنفاً لم يكن عليه اسم؟"),
         ("Which place has Rana not checked yet?",
          "أي مكان لم تتحقق منه رنا بعد؟"),
         ("What does Mr. Tarek ask her to do next?",
          "ماذا يطلب منها السيد طارق أن تفعل تالياً؟")]),
    discussion=common.talk(
        "Three items in twelve companies have no owner. Is three a small "
        "number or a large one — and how would you find out?",
        "ثلاثة أصناف في اثنتي عشرة شركة بلا مسؤول. هل الثلاثة رقم صغير أم "
        "كبير — وكيف تتحقق من ذلك؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u1a4")
