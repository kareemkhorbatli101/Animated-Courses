# -*- coding: utf-8 -*-
"""Companion Unit 10, Listening 3 — Audio 3: One more column."""
import common
from common import cue

LINA = {"voice": common.CAST["lina"]["voice"], "rate": common.RATE,
        "look": common.CAST["lina"]["look"]}

P = common.paras([
    ("One more column", "عمود واحد إضافي", "damascus", [
        ("From this month there is one more column on your report.",
         "من هذا الشهر هناك عمود واحد إضافي في تقريركم.",
         [cue("column", "ledger", "one more column", tone="key")]),
        ("It says margin, and it sits beside sales.",
         "يقول «هامش»، ويقع إلى جانب المبيعات.",
         [cue("margin", "price_gap", "margin, beside sales", tone="key")]),
    ]),
    ("What it is not", "ما ليس هو", "damascus", [
        ("I am not telling anybody to sell less cement. I am not setting a "
         "target on it.",
         "لا أطلب من أحد أن يبيع إسمنتاً أقل. ولا أضع هدفاً عليه.",
         [cue("target", "no_stamp", "no target, no instruction",
              tone="key")]),
        ("The column does not decide anything.",
         "العمود لا يقرر شيئاً.",
         [cue("decide", "no_name", "it decides nothing")]),
    ]),
    ("What it does", "ما يفعله", "damascus", [
        ("It only means that from now on you cannot not notice.",
         "إنه يعني فقط أنكم من الآن لا تستطيعون عدم الملاحظة.",
         [cue("notice", "inspect", "you cannot NOT notice", tone="key")]),
    ]),
    ("Last year", "العام الماضي", "damascus", [
        ("Last year every one of you had a good year, and the Group had a "
         "bad year.",
         "العام الماضي كان لكل واحد منكم عام جيد، وكان للمجموعة عام سيئ.",
         [cue("Group", "profit_loss", "good years, a bad year",
              tone="bad")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[10], number="Listening 3 · Audio 3",
    narrator=LINA,
    title="One more column",
    titleAr="عمود واحد إضافي",
    setting="the Altintash sales office · the smallest change in the whole "
            "course",
    settingAr="مكتب مبيعات ألتنتاش · أصغر تغيير في المنهج كله",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What the new column says, and where it sits",
          "ماذا يقول العمود الجديد وأين يقع", "ledger"),
         ("What Lina is NOT asking for",
          "ما لا تطلبه لينا", "no_stamp"),
         ("The one thing the column actually does",
          "الشيء الوحيد الذي يفعله العمود فعلاً", "inspect"),
         ("The last sentence, and what it means",
          "الجملة الأخيرة ومعناها", "profit_loss")],
        "No target, no instruction, no telling off. One column, and a last "
        "sentence that explains the whole year.",
        "لا هدف ولا تعليمة ولا توبيخ. عمود واحد وجملة أخيرة تفسّر العام كله."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a column", "one vertical line of figures on a report", "عمود",
          "خط رأسي من الأرقام في تقرير", "ledger"),
         ("a target", "a number somebody must reach", "هدف",
          "رقم يجب أن يبلغه أحدهم", "growth_arrow"),
         ("a margin", "what is left between cost and price", "هامش",
          "ما يتبقى بين الكلفة والسعر", "price_gap"),
         ("to notice", "to see something you were not looking for",
          "يلاحظ", "يرى ما لم يكن يبحث عنه", "inspect"),
         ("the Group", "all the companies together", "المجموعة",
          "كل الشركات مجتمعة", "partnership")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "Every salesman had a good year and the Group had a bad one. That "
        "is what happens when the numbers people are measured on are not "
        "the numbers the business lives on.",
        "كان لكل بائع عام جيد وللمجموعة عام سيئ. وهذا ما يحدث حين تختلف "
        "الأرقام التي يُقاس بها الناس عن الأرقام التي تعيش عليها الشركة.",
        "scale_fair"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What does the new column say, and where is it?",
          "ماذا يقول العمود الجديد وأين هو؟"),
         ("What is Lina NOT asking the team to do?",
          "ما الذي لا تطلبه لينا من الفريق؟"),
         ("What does the column decide?", "ماذا يقرر العمود؟"),
         ("What does it actually change?", "ماذا يغيّر فعلاً؟"),
         ("What does her last sentence mean?",
          "ماذا تعني جملتها الأخيرة؟")]),
    discussion=common.talk(
        "Everyone had a good year and the Group had a bad one. How is that "
        "possible, and could it be happening where you work?",
        "كان للجميع عام جيد وللمجموعة عام سيئ. كيف يكون ذلك ممكناً، وهل قد "
        "يحدث حيث تعمل؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u10a3")
