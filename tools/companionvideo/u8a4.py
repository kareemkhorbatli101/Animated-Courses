# -*- coding: utf-8 -*-
"""Companion Unit 8, Listening 4 — Audio 4: One line in the wrong column."""
import common
from common import cue

SPK = {
    "karim": common.person("karim", "head office, Damascus", "staff_room",
                           "left", placeAr="الإدارة العامة، دمشق"),
    "lina": common.person("lina", "head office, Damascus", "staff_room",
                          "right", placeAr="الإدارة العامة، دمشق"),
}

D = [
    ("karim", "Look at the Hamdan statement.",
     "انظري إلى كشف حمدان.", "neutral",
     [cue("statement", "statement", "one customer statement", tone="key",
          term=True)]),
    ("lina", "Total four thousand eight hundred. Limit five thousand.",
     "المجموع أربعة آلاف وثمانمئة. والسقف خمسة آلاف.", "neutral",
     [cue("Limit", "scale_fair", "4,800 against a 5,000 limit")]),
    ("karim", "Now look at 4402. It is in the thirty-day column.",
     "والآن انظري إلى ٤٤٠٢. إنها في عمود الثلاثين يوماً.", "neutral",
     [cue("column", "ledger", "4402 · the 30-day column", tone="key")]),
    ("lina", "And the date?",
     "والتاريخ؟", "neutral",
     [cue("date", "question", "and the date?")]),
    ("karim", "Twenty-eighth of March. Today is the thirty-first of May.",
     "الثامن والعشرون من آذار. واليوم الحادي والثلاثون من أيار.", "neutral",
     [cue("March", "calendar2", "28 March · today 31 May", tone="key")]),
    ("lina", "So it is over sixty days, sitting in the thirty-day column.",
     "إذاً تجاوزت الستين يوماً وهي قابعة في عمود الثلاثين.", "surprised",
     [cue("sixty", "variance", "60+ days in the 30-day column",
          tone="bad")]),
    ("karim", "Three hundred and ten dollars.",
     "ثلاثمئة وعشرة دولارات.", "neutral",
     [cue("hundred", "money_part", "only $310")]),
    ("lina", "The amount is nothing. The column is everything. That is how "
     "an old debt hides.",
     "المبلغ لا شيء، والعمود كل شيء. هكذا يختبئ دين قديم.", "concerned",
     [cue("hides", "no_name", "the column, not the amount", tone="key")]),
    ("karim", "Shall I correct it?",
     "هل أصححها؟", "neutral",
     [cue("Shall", "question", "shall I correct it?")]),
    ("lina", "Correct it, and telephone about that one first. Before the "
     "newer ones.",
     "صححها، واتصل بشأنها أولاً، قبل الأحدث.", "neutral",
     [cue("first", "queue", "oldest first, always", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[8], number="Listening 4 · Audio 4",
    mode="inPerson",
    title="One line in the wrong column",
    titleAr="سطر واحد في العمود الخطأ",
    setting="head office · a statement, a date and three hundred and ten "
            "dollars",
    settingAr="الإدارة العامة · كشف وتاريخ وثلاثمئة وعشرة دولارات",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The total, and the limit it sits under",
          "المجموع والسقف الذي يقع تحته", "scale_fair"),
         ("Which column invoice 4402 is in",
          "في أي عمود تقع الفاتورة ٤٤٠٢", "ledger"),
         ("How old it really is",
          "كم عمرها في الحقيقة", "calendar2"),
         ("Which invoice to telephone about first",
          "عن أي فاتورة تتصل أولاً", "queue")],
        "Three hundred and ten dollars is not worth a telephone call. The "
        "column it is in is worth the whole afternoon.",
        "ثلاثمئة وعشرة دولارات لا تستحق مكالمة. أما العمود الذي هي فيه "
        "فيستحق بعد الظهر كله."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a statement", "a list of everything a customer owes", "كشف حساب",
          "قائمة بكل ما يدين به الزبون", "statement"),
         ("a column", "one vertical line of figures", "عمود",
          "خط رأسي واحد من الأرقام", "ledger"),
         ("a balance", "the amount still owed", "رصيد",
          "المبلغ الذي ما زال مستحقاً", "net_balance"),
         ("ageing", "sorting debts by how old they are", "تقادم",
          "ترتيب الديون بحسب عمرها", "calendar10"),
         ("a limit", "the most we will let one customer owe", "سقف",
          "أقصى ما نسمح لزبون أن يدين به", "scale_fair")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A small amount in the wrong column is worse than a large one in the "
        "right column, because nobody will ever telephone about it. Fix the "
        "column, then call about the oldest first.",
        "مبلغ صغير في العمود الخطأ أسوأ من مبلغ كبير في العمود الصحيح، لأن "
        "أحداً لن يتصل بشأنه أبداً. صحّح العمود ثم اتصل عن الأقدم أولاً.",
        "ledger"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What is the total, and what is the limit?",
          "ما المجموع وما السقف؟"),
         ("Which column is invoice 4402 in?",
          "في أي عمود تقع الفاتورة ٤٤٠٢؟"),
         ("How old is it really?", "كم عمرها في الحقيقة؟"),
         ("Why does Lina say the amount is nothing?",
          "لماذا تقول لينا إن المبلغ لا شيء؟"),
         ("Which invoice should Karim telephone about first?",
          "عن أي فاتورة ينبغي أن يتصل كريم أولاً؟")]),
    discussion=common.talk(
        "An old debt hid in a young column for two months. What else in "
        "your own records could be hiding in the wrong place?",
        "اختبأ دين قديم في عمود حديث شهرين. فماذا غير ذلك قد يختبئ في المكان "
        "الخطأ في سجلاتك؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u8a4")
