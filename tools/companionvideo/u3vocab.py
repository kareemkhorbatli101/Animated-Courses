# -*- coding: utf-8 -*-
"""Companion Unit 3, Vocabulary practice — the words of price and margin."""
import common
from common import teach

Q = common.blocks([
    (teach("COST is what we pay the supplier. PRICE is what our customer "
           "pays us. MARGIN is what is left between them.",
           "الكلفة ما ندفعه للمورّد، والسعر ما يدفعه لنا الزبون، والهامش ما "
           "يتبقى بينهما.",
           icon="price_gap",
           note="cost → margin → price",
           noteAr="كلفة ← هامش ← سعر"),
     "We buy at 172 and sell at 190. What is 172?",
     "نشتري بـ ١٧٢ ونبيع بـ ١٩٠. ما هو ١٧٢؟",
     ["the price", "the cost", "the margin"], 1, 4,
     "The cost: it is what we pay out.",
     "الكلفة: هي ما ندفعه نحن.",
     "deduct", True),

    (None,
     "And what is the difference, 18 dollars?",
     "وما الفرق، ثمانية عشر دولاراً؟",
     ["the margin", "the profit"], 0, 4,
     "The margin. Salaries and bills still come out of it.",
     "الهامش. فالرواتب والفواتير لم تُدفع منه بعد.",
     "profit_loss", True),

    (teach("MARGIN is not PROFIT. Every salary and every bill is paid out "
           "of the margin first.",
           "الهامش ليس الربح: كل راتب وكل فاتورة يُدفع من الهامش أولاً.",
           icon="ledger",
           note="margin − salaries − bills − bank = profit",
           noteAr="هامش − رواتب − فواتير − مصرف = ربح"),
     "The margin is 18 dollars a tonne. The profit is about…",
     "الهامش ثمانية عشر دولاراً للطن. والربح نحو…",
     ["18 dollars", "9 dollars"], 1, 4,
     "About nine. The other nine paid for the building and the people in it.",
     "نحو تسعة. والتسعة الأخرى دفعت ثمن المبنى ومن فيه.",
     "net_balance", True),

    (teach("A DISCOUNT is money taken off the price, for a reason. There is "
           "always a reason, and it is usually the freight.",
           "الحسم مبلغ يُخصم من السعر لسبب، وهناك سبب دائماً، وغالباً ما يكون "
           "أجور الشحن.",
           icon="deduct",
           note="40 tonnes fills a container",
           noteAr="أربعون طناً تملأ حاوية"),
     "Why is the 40-tonne band cheapest?",
     "لماذا نطاق الأربعين طناً هو الأرخص؟",
     ["Because big customers deserve it.",
      "Because forty tonnes fills a container."],
     1, 5,
     "The seller stops paying to move half-empty containers.",
     "البائع يتوقف عن دفع أجور نقل حاويات نصف فارغة.",
     "crate", True),

    (teach("A QUANTITY is how much we buy at one time. A BAND is one range "
           "of quantities with one price.",
           "الكمية كم نشتري في المرة الواحدة، والنطاق مدى من الكميات بسعر "
           "واحد.",
           icon="log_list",
           note="1–19 · 20–39 · 40+",
           noteAr="١–١٩ · ٢٠–٣٩ · ٤٠ فأكثر"),
     "A customer wants 25 tonnes. Which band is he in?",
     "زبون يريد خمسة وعشرين طناً. في أي نطاق هو؟",
     ["1–19", "20–39", "40 and above"], 1, 4,
     "The middle band. He is not close to filling a container.",
     "النطاق الأوسط. فهو بعيد عن ملء حاوية.",
     "price_tag", True),

    (teach("A DEPOSIT is part of the money, paid before the goods move. It "
           "is not a discount and it is not a fee.",
           "الدفعة المقدمة جزء من المبلغ يُدفع قبل تحرك البضاعة، وليست حسماً "
           "ولا أجراً.",
           icon="money_part",
           note="30% now, the rest at 30 days",
           noteAr="٣٠٪ الآن، والباقي بعد ثلاثين يوماً"),
     "The deposit is 30%. What is the other 70%?",
     "الدفعة ثلاثون بالمئة. فما السبعون الباقية؟",
     ["a discount", "the rest of the price, paid later"], 1, 4,
     "The rest of the same price. A deposit changes when you pay, not how "
     "much.",
     "بقية السعر نفسه. الدفعة تغيّر متى تدفع لا كم تدفع.",
     "money_ready", True),

    (teach("VALID means still true, until a date. After that date the page "
           "is only a story.",
           "valid تعني ما زالت سارية حتى تاريخ. وبعده تصبح الصفحة مجرد حكاية.",
           icon="due_date",
           note="valid until 31 March",
           noteAr="سارية حتى ٣١ آذار"),
     "A customer quotes a list that expired in January. You…",
     "زبون يستشهد بقائمة انتهت في كانون الثاني. أنت…",
     ["sell at the old price, to be polite",
      "send the new list, politely"],
     1, 5,
     "Polite and firm. The date is the most important thing on the page.",
     "مهذب وحازم. التاريخ أهم ما في الصفحة.",
     "email_confirm", True),

    (teach("To COUNTER is to answer an offer with a different offer — not "
           "with yes or no.",
           "to counter أن تجيب على عرض بعرض مختلف، لا بنعم أو لا.",
           icon="exchange",
           note="not 178 for 20 — 172 for 40 at 30 days",
           noteAr="ليس ١٧٨ لعشرين — بل ١٧٢ لأربعين بثلاثين يوماً"),
     "Which of these is a counter-offer?",
     "أي من هذه عرض مقابل؟",
     ["That price is too high for us.",
      "If we take 40 at 30 days, can you hold 172?"],
     1, 5,
     "A counter names a quantity, a price and a payment term. The other is "
     "only a complaint.",
     "العرض المقابل يحدد كمية وسعراً وشرط سداد. أما الآخر فشكوى فقط.",
     "handshake", True),

    (teach("Three words from the language of figures: to CALCULATE, a RATE, "
           "and NET.",
           "ثلاث كلمات من لغة الأرقام: to calculate و a rate و net.",
           icon="accountant_f",
           note="a rate per tonne · net of everything",
           noteAr="سعر لكل طن · صافٍ بعد كل شيء"),
     "“After everything is taken off” is…",
     "«بعد خصم كل شيء» هي…",
     ["net", "a rate", "a discount"], 0, 4,
     "Net. A rate is a price for each one.",
     "net. أما rate فهي سعر الوحدة.",
     "net_balance", True),

    (None,
     "“One hundred and seventy-two dollars a tonne” is…",
     "«مئة واثنان وسبعون دولاراً للطن» هي…",
     ["a rate", "net", "a deposit"], 0, 4,
     "A rate: a price for each tonne.",
     "rate: سعر لكل طن.",
     "price_tag", True),

    (teach("Now put the whole negotiation in order, as Lina had it.",
           "والآن رتّب المفاوضة كاملة كما أجرتها لينا.",
           icon="agenda",
           note="offer → counter → hold → deposit → load",
           noteAr="عرض ← عرض مقابل ← تثبيت ← دفعة ← تحميل"),
     "Which comes straight after the counter-offer?",
     "ما الذي يأتي مباشرة بعد العرض المقابل؟",
     ["the deposit", "holding the price", "loading"], 1, 5,
     "He holds the price first. Only then is a deposit worth sending.",
     "يثبّت السعر أولاً. وعندئذ فقط يستحق إرسال الدفعة.",
     "freeze", True),

    (None,
     "And what does Lina ask for before she sends any money?",
     "وماذا تطلب لينا قبل أن ترسل أي مال؟",
     ["a discount", "the price confirmed in writing"], 1, 5,
     "In writing. A number in a telephone call is not a number.",
     "كتابةً. فالرقم في مكالمة هاتفية ليس رقماً.",
     "email_confirm", True),
])

LESSON = common.quiz(
    unit=common.UNIT[3], number="Vocabulary practice",
    title="The words of price and margin",
    titleAr="مفردات السعر والهامش",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Cost, price and margin, as three different numbers",
          "الكلفة والسعر والهامش كثلاثة أرقام مختلفة", "price_gap"),
         ("Why margin is not profit",
          "لماذا الهامش ليس الربح", "ledger"),
         ("What a discount is really paying for",
          "ماذا يغطي الحسم في حقيقته", "deduct"),
         ("How to counter instead of refusing",
          "كيف تقابل العرض بدل أن ترفض", "exchange")],
        "Three numbers hold each other up, and the one everybody quotes is "
        "the one that matters least.",
        "ثلاثة أرقام يسند بعضها بعضاً، والرقم الذي يذكره الجميع هو أقلها "
        "أهمية."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("cost", "what we pay the supplier", "الكلفة", "ما ندفعه للمورّد",
          "deduct"),
         ("price", "what our customer pays us", "السعر",
          "ما يدفعه لنا الزبون", "price_tag"),
         ("margin", "what is left between the two, before salaries",
          "الهامش", "ما يتبقى بينهما قبل الرواتب", "profit_loss"),
         ("a discount", "money taken off the price, for a reason", "حسم",
          "مبلغ يُخصم من السعر لسبب", "price_gap"),
         ("a quantity", "how much we buy or sell at one time", "كمية",
          "كم نشتري أو نبيع في المرة الواحدة", "crate"),
         ("a deposit", "part of the money, paid before the goods move",
          "دفعة مقدمة", "جزء من المبلغ يُدفع قبل تحرك البضاعة", "money_part"),
         ("valid", "still true, until a date", "سارية",
          "ما زالت صحيحة حتى تاريخ", "due_date"),
         ("to counter", "to answer an offer with a different offer",
          "يقابل بعرض", "يجيب على عرض بعرض آخر", "exchange")]),
    quiz=Q,
    takeaway=common.takeaway(
        "A price is three numbers holding each other up: the cost, the "
        "margin and the days. Move any one of them and the other two move "
        "too.",
        "السعر ثلاثة أرقام يسند بعضها بعضاً: الكلفة والهامش والأيام. حرّك "
        "واحداً منها تتحرك الاثنان الآخران.",
        "exchange"),
    discussion=common.talk(
        "Take one product your company sells. Say its cost, its price and "
        "its margin out loud — and then say honestly which of the three you "
        "actually know.",
        "خذ منتجاً تبيعه شركتك. قل كلفته وسعره وهامشه بصوت مسموع، ثم قل بصدق "
        "أي الثلاثة تعرفه فعلاً.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u3vocab")
