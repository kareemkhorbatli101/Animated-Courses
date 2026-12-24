# -*- coding: utf-8 -*-
"""Companion Unit 8, Listening 2 — Audio 2: Should we give them credit?"""
import common
from common import cue

SPK = {
    "lina": common.person("lina", "head office, Damascus",
                          "practice_office", "left",
                          placeAr="الإدارة العامة، دمشق"),
    "karim": common.person("karim", "head office, Damascus",
                           "practice_office", "right",
                           placeAr="الإدارة العامة، دمشق"),
}

D = [
    ("lina", "Three names. Tell me what you think, and then I will tell you "
     "what I think.",
     "ثلاثة أسماء. قل لي رأيك ثم أقول لك رأيي.", "neutral",
     [cue("Three", "users_group", "three customers to decide",
          tone="key")]),
    ("karim", "The shop in Homs. Late six times this year.",
     "المتجر في حمص: تأخر ست مرات هذا العام.", "neutral",
     [cue("Late", "clock_late", "Homs · late 6 times", tone="warn")]),
    ("lina", "How late?",
     "كم تأخر؟", "neutral",
     [cue("How", "question", "how late?")]),
    ("karim", "Between four and nine days. Always paid.",
     "بين أربعة وتسعة أيام. ودفع دائماً.", "neutral",
     [cue("Always", "paid", "4–9 days · always paid", tone="good")]),
    ("lina", "Then they should have what they ask for. That is a habit, not "
     "a risk.",
     "إذاً ينبغي أن يأخذوا ما يطلبون. فتلك عادة لا مخاطرة.", "neutral",
     [cue("should", "approve", "a habit, not a risk", tone="key",
          term=True)]),
    ("karim", "Huda thinks we should refuse. Late is late.",
     "ترى هدى أنه ينبغي أن نرفض. فالتأخير تأخير.", "neutral",
     [cue("refuse", "hold_back", "Huda would refuse")]),
    ("lina", "Late is late if the money stops coming. It has not.",
     "التأخير تأخير إن توقف المال عن المجيء. وهو لم يتوقف.", "neutral",
     [cue("stops", "cashflow", "late ≠ unpaid", tone="key")]),
    ("karim", "Second, the contractor. Never late, and he wants ninety "
     "days.",
     "ثانياً المقاول: لم يتأخر قط، ويريد تسعين يوماً.", "neutral",
     [cue("ninety", "calendar10", "never late · wants 90 days",
          tone="key")]),
    ("lina", "Ninety is a lot. We could say yes if the limit comes down.",
     "تسعون كثير. يمكننا الموافقة إن انخفض السقف.", "neutral",
     [cue("could", "scale_fair", "COULD · in our hands", tone="key",
          term=True)]),
    ("karim", "So he may have the time, but not the amount.",
     "إذاً قد يأخذ الوقت لا المبلغ.", "neutral",
     [cue("may", "split", "time OR amount, never both", tone="key")]),
    ("lina", "Exactly. One or the other, never both.",
     "بالضبط. أحدهما لا كلاهما.", "neutral",
     [cue("both", "block_rule", "the rule of the unit", tone="good")]),
    ("karim", "And the new one. No record at all.",
     "والزبون الجديد: لا سجل له إطلاقاً.", "concerned",
     [cue("record", "empty_account", "no record at all", tone="warn")]),
    ("lina", "We might give thirty days on half, and cash on the rest. Then "
     "we will have a record in three months.",
     "قد نمنح ثلاثين يوماً على النصف ونقداً على الباقي. فيكون لدينا سجل بعد "
     "ثلاثة أشهر.", "neutral",
     [cue("might", "money_part", "half on terms, half cash", tone="key")]),
    ("karim", "And if he refuses?",
     "وإن رفض؟", "neutral",
     [cue("refuses", "question", "and if he refuses?")]),
    ("lina", "Then he has told us something, and it was cheap to find out.",
     "عندئذ يكون قد أخبرنا شيئاً، وكان اكتشافه رخيصاً.", "warm",
     [cue("cheap", "shield", "a refusal is information", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[8], number="Listening 2 · Audio 2",
    mode="inPerson",
    title="Should we give them credit?",
    titleAr="هل نمنحهم ائتماناً؟",
    setting="head office, Sunday morning · three customers and three "
            "different answers",
    settingAr="الإدارة العامة صباح الأحد · ثلاثة زبائن وثلاثة أجوبة مختلفة",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Why six late payments are not a risk",
          "لماذا ست دفعات متأخرة ليست مخاطرة", "clock_late"),
         ("The rule about time and amount",
          "القاعدة عن الوقت والمبلغ", "split"),
         ("What to offer a customer with no record",
          "ماذا تعرض على زبون بلا سجل", "money_part"),
         ("Why a refusal is worth having",
          "لماذا يستحق الرفض أن يُسمع", "shield")],
        "Three decisions, and none of them is yes or no. Each one changes "
        "either the time or the amount, and never both.",
        "ثلاثة قرارات، ولا واحد منها نعم أو لا. كل قرار يغيّر إما الوقت وإما "
        "المبلغ، ولا يغيّر كليهما."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("credit", "goods now, money later", "ائتمان",
          "بضاعة الآن ومال لاحقاً", "credit_line"),
         ("a limit", "the most we will let one customer owe", "سقف",
          "أقصى ما نسمح لزبون أن يدين به", "scale_fair"),
         ("a term", "an agreed condition, such as 30 days", "شرط أجل",
          "شرط متفق عليه، كثلاثين يوماً", "calendar2"),
         ("a risk", "the chance that something goes wrong", "مخاطرة",
          "احتمال أن يسوء شيء", "flag_alert"),
         ("a record", "what a customer's past behaviour shows", "سجل",
          "ما يبيّنه سلوك الزبون الماضي", "history_good")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Late is not the same as unpaid. Give a good payer either more time "
        "or more money, never both. And give a stranger half on terms, "
        "because three months of record is cheap at that price.",
        "التأخير ليس كعدم الدفع. امنح الدافع الجيد وقتاً أطول أو مبلغاً "
        "أكبر، لا كليهما. وامنح الغريب نصفاً بالأجل، فثلاثة أشهر من السجل "
        "رخيصة بهذا الثمن.",
        "scale_fair"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What is the record of the shop in Homs?",
          "ما سجل المتجر في حمص؟"),
         ("Why does Lina call that a habit and not a risk?",
          "لماذا تسمّيه لينا عادة لا مخاطرة؟"),
         ("What does the contractor want, and what does Lina offer?",
          "ماذا يريد المقاول، وماذا تعرض لينا؟"),
         ("What is offered to the customer with no record?",
          "ماذا يُعرض على الزبون الذي لا سجل له؟"),
         ("What does Lina say if he refuses?",
          "ماذا تقول لينا إن رفض؟")]),
    discussion=common.talk(
        "Lina says one or the other, never both. Why would giving a "
        "customer more time AND more money at once be dangerous?",
        "تقول لينا أحدهما لا كلاهما. فلماذا يكون منح الزبون وقتاً أطول "
        "ومبلغاً أكبر معاً خطراً؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u8a2")
