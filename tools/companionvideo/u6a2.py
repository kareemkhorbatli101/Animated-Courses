# -*- coding: utf-8 -*-
"""Companion Unit 6, Listening 2 — Audio 2: A stock check."""
import common
from common import cue

SPK = {
    "haitham": common.person("haitham", "the depot floor", "shopfloor",
                             "left", placeAr="أرض المستودع"),
    "rana": common.person("rana", "the depot floor", "shopfloor", "right",
                          placeAr="أرض المستودع"),
}

D = [
    ("haitham", "Bay one. Twelve-millimetre bar, batch H-2219, 240 lengths.",
     "الممر الأول: حديد ١٢ ملم، دفعة H-2219، مئتان وأربعون قضيباً.",
     "neutral",
     [cue("Bay", "crate", "bay 1 · 12 mm · H-2219 · 240", tone="key")]),
    ("rana", "The system says 240 as well.",
     "النظام يقول ٢٤٠ أيضاً.", "neutral",
     [cue("system", "ledger", "the system agrees", tone="good")]),
    ("haitham", "Good. Bay two. Sixteen millimetre, two batches, 180 "
     "lengths.",
     "جيد. الممر الثاني: ١٦ ملم، دفعتان، مئة وثمانون قضيباً.", "neutral",
     [cue("batches", "steel", "bay 2 · two batches · 180")]),
    ("rana", "The system says 180.",
     "النظام يقول ١٨٠.", "neutral",
     [cue("180", "approve", "agrees again", tone="good")]),
    ("haitham", "Bay three is cement. Four hundred bags, all one batch.",
     "الممر الثالث إسمنت: أربعمئة كيس، كلها دفعة واحدة.", "neutral",
     [cue("cement", "cement", "bay 3 · 400 bags")]),
    ("rana", "The system says 406.",
     "النظام يقول ٤٠٦.", "surprised",
     [cue("406", "variance", "406 against 400", tone="bad")]),
    ("haitham", "Then the system is wrong, or six bags are somewhere else.",
     "إذاً النظام مخطئ، أو ستة أكياس في مكان آخر.", "neutral",
     [cue("somewhere", "question", "two possible explanations",
          tone="key")]),
    ("rana", "Which is more likely?",
     "أيهما أرجح؟", "neutral",
     [cue("likely", "scale_fair", "which is more likely?")]),
    ("haitham", "Six bags are somewhere else. The system does not lose "
     "things; people move them.",
     "ستة أكياس في مكان آخر. النظام لا يفقد الأشياء، بل الناس ينقلونها.",
     "neutral",
     [cue("move", "role_card", "systems don't move · people do",
          tone="key")]),
    ("rana", "Bay four?",
     "والممر الرابع؟", "neutral",
     [cue("four", "question", "bay four?")]),
    ("haitham", "Packing bags. Three hundred, and the system says three "
     "hundred.",
     "أكياس تعبئة: ثلاثمئة، والنظام يقول ثلاثمئة.", "neutral",
     [cue("hundred", "pouch", "bay 4 · 300 · agrees", tone="good")]),
    ("rana", "So one item out of four does not match.",
     "إذاً صنف واحد من أربعة لا يتطابق.", "neutral",
     [cue("match", "variance", "1 of 4 does not match", tone="key")]),
    ("haitham", "One out of four, and it is always the one that is sold in "
     "small amounts. Write it down as a difference, not as a loss.",
     "واحد من أربعة، ودائماً هو الصنف الذي يُباع بكميات صغيرة. سجّليه "
     "فرقاً لا خسارة.", "neutral",
     [cue("that", "price_gap", "the one THAT is sold in small amounts",
          tone="key"),
      cue("difference", "ledger", "a difference, not a loss", tone="key",
          term=True)]),
    ("rana", "What is the difference between those two words?",
     "ما الفرق بين هاتين الكلمتين؟", "neutral",
     [cue("words", "question", "difference vs loss?")]),
    ("haitham", "A loss is a thing you have stopped looking for.",
     "الخسارة شيء توقفت عن البحث عنه.", "warm",
     [cue("looking", "write_off", "a loss = you stopped looking",
          tone="key")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Listening 2 · Audio 2",
    mode="inPerson",
    title="A stock check",
    titleAr="جرد المخزون",
    setting="the depot floor · four bays read out against a screen",
    settingAr="أرض المستودع · أربعة ممرات تُقرأ أمام شاشة",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Four bays, and which one does not match",
          "أربعة ممرات، وأيها لا يتطابق", "crate"),
         ("Two possible explanations for six bags",
          "تفسيران محتملان لستة أكياس", "question"),
         ("Why one of them is far more likely",
          "لماذا أحدهما أرجح بكثير", "role_card"),
         ("The difference between a difference and a loss",
          "الفرق بين الفرق والخسارة", "ledger")],
        "Three bays agree and one does not. The last line of the "
        "conversation is a definition you will use for the rest of your "
        "working life.",
        "ثلاثة ممرات تتطابق وواحد لا. والسطر الأخير من الحوار تعريف ستستعمله "
        "طوال حياتك العملية."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("stock", "the goods a company is holding", "مخزون",
          "البضاعة التي تحتفظ بها الشركة", "crate"),
         ("a bay", "one numbered area of a depot", "ممر",
          "منطقة مرقّمة في المستودع", "shop"),
         ("a quantity", "how many or how much", "كمية",
          "كم عدداً أو كم مقداراً", "log_list"),
         ("a difference", "a number that does not agree, yet", "فرق",
          "رقم لا يتطابق، بعد", "variance"),
         ("to record", "to write down so it can be found again", "يسجّل",
          "يكتب ليُعثر عليه لاحقاً", "ledger")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A system does not lose things; people move them. Write every "
        "mismatch down as a difference, because the moment you call it a "
        "loss you have stopped looking.",
        "النظام لا يفقد الأشياء، بل الناس ينقلونها. سجّل كل عدم تطابق فرقاً، "
        "فلحظة تسميه خسارة تكون قد توقفت عن البحث.",
        "ledger"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What is in each of the four bays?",
          "ماذا في كل ممر من الممرات الأربعة؟"),
         ("Which bay does not match, and by how much?",
          "أي ممر لا يتطابق، وبكم؟"),
         ("What are the two possible explanations?",
          "ما التفسيران المحتملان؟"),
         ("Why does Mr. Haitham prefer one of them?",
          "لماذا يرجّح السيد هيثم أحدهما؟"),
         ("What, according to him, is a loss?",
          "ما هي الخسارة في رأيه؟")]),
    discussion=common.talk(
        "The item that did not match is the one sold in small amounts. Why "
        "would that be true in almost any depot?",
        "الصنف الذي لم يتطابق هو الذي يُباع بكميات صغيرة. لماذا يصحّ هذا في "
        "أي مستودع تقريباً؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u6a2")
