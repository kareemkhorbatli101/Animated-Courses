# -*- coding: utf-8 -*-
"""Companion Unit 3, Listening 3 — Audio 3: Lina explains the margin."""
import common
from common import cue

LINA = {"voice": common.CAST["lina"]["voice"], "rate": common.RATE,
        "look": common.CAST["lina"]["look"]}

P = common.paras([
    ("What it is not", "ما ليست هي", "damascus", [
        ("People think the margin is profit. It is not.",
         "يظن الناس أن الهامش هو الربح. وليس كذلك.",
         [cue("margin", "profit_loss", "margin ≠ profit", tone="key",
              term=True)]),
    ]),
    ("What comes out of it", "ما يُدفع منه", "damascus", [
        ("Out of the margin we pay every salary in this building.",
         "من الهامش ندفع كل راتب في هذا المبنى.",
         [cue("salary", "users_group", "every salary", tone="warn")]),
        ("We pay the telephone bill and the accountant.",
         "وندفع فاتورة الهاتف وأتعاب المحاسب.",
         [cue("accountant", "accountant_f", "bills and fees")]),
        ("We pay the bank when we borrow.",
         "وندفع للمصرف حين نقترض.",
         [cue("bank", "bank_send", "and the bank")]),
    ]),
    ("What is left", "ما يتبقى", "damascus", [
        ("What is left after all of that is profit. On a good tonne it is "
         "about nine dollars.",
         "ما يتبقى بعد ذلك كله هو الربح. وعلى الطن الجيد نحو تسعة دولارات.",
         [cue("nine", "net_balance", "≈ $9 a tonne", tone="key")]),
        ("That is why I ask about the margin and not only the price.",
         "لهذا أسأل عن الهامش لا عن السعر وحده.",
         [cue("price", "price_gap", "margin, not only price", tone="good")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[3], number="Listening 3 · Audio 3",
    narrator=LINA,
    title="Lina explains the margin",
    titleAr="لينا تشرح الهامش",
    setting="head office · what the margin actually pays for, before anybody "
            "calls it profit",
    settingAr="المكتب الرئيسي · ماذا يغطي الهامش فعلاً قبل أن يسميه أحد ربحاً",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The thing the margin is NOT",
          "ما ليس الهامش إياه", "profit_loss"),
         ("Three things that come out of it",
          "ثلاثة أمور تُدفع منه", "ledger"),
         ("What a good tonne actually leaves",
          "ما يتركه الطن الجيد فعلاً", "net_balance"),
         ("Why Lina asks about margin, not price",
          "لماذا تسأل لينا عن الهامش لا السعر", "price_gap")],
        "Everybody in the building is paid out of the margin, and what is "
        "left at the end of that is about nine dollars.",
        "كل من في المبنى يُدفع له من الهامش، وما يتبقى في النهاية نحو تسعة "
        "دولارات."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("cost", "what we pay the supplier", "الكلفة",
          "ما ندفعه للمورّد", "deduct"),
         ("price", "what our customer pays us", "السعر",
          "ما يدفعه لنا الزبون", "price_tag"),
         ("margin", "what is left between the two, before salaries",
          "الهامش", "ما يتبقى بينهما قبل الرواتب", "profit_loss"),
         ("profit", "what is left after everything is paid", "الربح",
          "ما يتبقى بعد دفع كل شيء", "net_balance"),
         ("to borrow", "to take money from a bank and pay it back",
          "يقترض", "يأخذ مالاً من المصرف ويعيده", "bank_send")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "Price minus cost is the margin, not the profit. Every salary, every "
        "bill and every bank charge comes out of it first, and about nine "
        "dollars a tonne survives to the end.",
        "السعر ناقص الكلفة هو الهامش لا الربح. كل راتب وكل فاتورة وكل فائدة "
        "تُدفع منه أولاً، وينجو إلى النهاية نحو تسعة دولارات للطن.",
        "net_balance"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What do people wrongly think the margin is?",
          "ما الذي يظنه الناس خطأً عن الهامش؟"),
         ("Name three things paid out of the margin.",
          "اذكر ثلاثة أمور تُدفع من الهامش."),
         ("What is profit, in Lina's words?",
          "ما الربح بكلمات لينا؟"),
         ("How much is left on a good tonne?",
          "كم يتبقى من الطن الجيد؟"),
         ("Why does Lina ask about the margin and not only the price?",
          "لماذا تسأل لينا عن الهامش لا عن السعر وحده؟")]),
    discussion=common.talk(
        "If a salesman is paid for the price he gets and not the margin he "
        "leaves, what will he sell? Unit 10 answers this question.",
        "إن كان البائع يُكافأ على السعر الذي يحققه لا على الهامش الذي يتركه، "
        "فماذا سيبيع؟ الوحدة العاشرة تجيب عن هذا السؤال."),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u3a3")
