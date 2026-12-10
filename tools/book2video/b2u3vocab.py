# -*- coding: utf-8 -*-
"""Unit 3, Vocabulary — Part 1: reading an offer, and the money words.

Treatment B. Every answer is marked fromKey=True: all fourteen come from the
Student Book's own Answer Key (P1 A-H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("An offer has eight lines, and every one of them changes the real "
           "cost.",
           "للعرض ثمانية أسطر، وكل واحد منها يغيّر الكلفة الحقيقية.",
           icon="email_doc",
           note="unit price · total value · deposit · balance · valid until · "
                "volume discount",
           noteAr="سعر الوحدة · القيمة الإجمالية · العربون · الرصيد · ساري حتى "
                  "· خصم الكمية"),
     "The price of one tonne or one item is the ____.",
     "سعر طن واحد أو قطعة واحدة هو ____.",
     ["total value", "unit price"], 1, 3,
     "One tonne, one item — that is the unit price.",
     "طن واحد، قطعة واحدة — ذلك سعر الوحدة.",
     "price_tag", True),

    (None,
     "Unit price multiplied by quantity is the ____.",
     "سعر الوحدة مضروباً بالكمية هو ____.",
     ["landed cost", "total value"], 1, 3,
     "640 dollars × 500 tonnes = the total value of the order.",
     "ستمئة وأربعون دولاراً × خمسمئة طن = القيمة الإجمالية للطلب.",
     "net_balance", True),

    (teach("Money comes in two parts: the DEPOSIT first, the BALANCE later.",
           "المال يأتي على جزأين: العربون أولاً، والرصيد لاحقاً.",
           icon="money_part",
           note="“We pay a 30% deposit before they start. The balance is due "
                "when the goods are shipped.”",
           noteAr="«ندفع عربوناً ثلاثين بالمئة قبل أن يبدأوا. والرصيد مستحق "
                  "حين تُشحن البضاعة»."),
     "The first part of the money, paid early, is the ____.",
     "الجزء الأول من المال، المدفوع مبكراً، هو ____.",
     ["balance", "deposit"], 1, 3,
     "The deposit comes first; the balance is the rest.",
     "العربون يأتي أولاً، والرصيد هو الباقي.",
     "money_part", True),

    (None,
     "“The ____ is due when the goods are shipped.”",
     "«إن ____ مستحق حين تُشحن البضاعة».",
     ["deposit", "balance"], 1, 3,
     "The rest of the money, paid later, is the balance.",
     "باقي المال، المدفوع لاحقاً، هو الرصيد.",
     "net_balance", True),

    (teach("Two lines protect the seller: VALID UNTIL and the VOLUME "
           "DISCOUNT.",
           "سطران يحميان البائع: «ساري حتى» وخصم الكمية.",
           icon="due_date",
           note="“The offer is valid until 31 October.” · “At 2,000 tonnes we "
                "get a discount of seven per cent.”",
           noteAr="«العرض ساري حتى الحادي والثلاثين من تشرين الأول». · «عند "
                  "ألفي طن نحصل على خصم سبعة بالمئة»."),
     "The last day the price is good is shown by ____.",
     "آخر يوم يكون السعر فيه سارياً يظهر بعبارة ____.",
     ["“total value”", "“valid until”"], 1, 3,
     "“Valid until” is the offer's expiry date.",
     "«ساري حتى» هو تاريخ انتهاء العرض.",
     "due_date", True),

    (None,
     "Money off for a large order is a ____.",
     "التخفيض مقابل طلب كبير هو ____.",
     ["deposit", "volume discount"], 1, 3,
     "Off for quantity — that is a volume discount.",
     "تخفيض مقابل الكمية — ذلك خصم الكمية.",
     "price_gap", True),

    (teach("Four costs, four different people being paid.",
           "أربع كلف، وأربعة أشخاص مختلفين يُدفع لهم.",
           icon="ledger",
           note="freight → the ship · customs duty → the government · "
                "clearance fee → the agent · inland transport → the trucks",
           noteAr="الشحن → السفينة · الرسم الجمركي → الحكومة · أجر التخليص → "
                  "الوكيل · النقل الداخلي → الشاحنات"),
     "Which cost pays for the ship from the supplier's port to Lattakia?",
     "أي كلفة تدفع ثمن السفينة من ميناء المورّد إلى اللاذقية؟",
     ["customs duty", "freight"], 1, 4,
     "Freight is the ship. Duty is the government.",
     "الشحن هو السفينة. والرسم هو الحكومة.",
     "cargo_ship", True),

    (None,
     "Which cost is paid to the government on imported goods?",
     "أي كلفة تُدفع للحكومة على البضائع المستوردة؟",
     ["clearance fee", "customs duty"], 1, 4,
     "The customs duty goes to the government.",
     "الرسم الجمركي يذهب إلى الحكومة.",
     "deduct", True),

    (None,
     "Which cost pays the agent who handles the papers at the port?",
     "أي كلفة تدفع للوكيل الذي يتولّى الأوراق في الميناء؟",
     ["inland transport", "clearance fee"], 1, 4,
     "The clearance fee pays the agent at the port.",
     "أجر التخليص يُدفع للوكيل في الميناء.",
     "stamp_ok", True),

    (teach("At the top of the ladder sit two numbers that are ours, not "
           "theirs.",
           "في أعلى السلّم يقف رقمان لنا، لا لهم.",
           icon="growth_arrow",
           note="the LANDED COST is what it costs us · the MARGIN is what we "
                "add",
           noteAr="الكلفة الواصلة ما يكلّفنا · والهامش ما نضيفه"),
     "What the goods cost us in our own depot is the ____.",
     "ما تكلّفه البضاعة في مستودعنا هو ____.",
     ["unit price", "landed cost"], 1, 4,
     "In your own depot, every bill paid — the landed cost.",
     "في مستودعك، وكل فاتورة مدفوعة — الكلفة الواصلة.",
     "crate", True),

    (None,
     "What we add on top of our cost is the ____.",
     "ما نضيفه فوق كلفتنا هو ____.",
     ["duty", "margin"], 1, 3,
     "The margin is our own profit on the sale.",
     "الهامش هو ربحنا من البيع.",
     "growth_arrow", True),

    (teach("Odd one out. Three of these are costs somebody charges us. One is "
           "ours.",
           "الكلمة الشاذة. ثلاث من هذه كلف يتقاضاها أحدهم منا. وواحدة لنا.",
           icon="question",
           note="duty · freight · clearance · margin",
           noteAr="الرسم · الشحن · التخليص · الهامش"),
     "Which word is different: duty · freight · clearance · margin?",
     "أي كلمة مختلفة: الرسم · الشحن · التخليص · الهامش؟",
     ["clearance", "margin"], 1, 4,
     "The first three are bills we pay. The margin is what we add.",
     "الثلاث الأولى فواتير ندفعها. والهامش ما نضيفه.",
     "growth_arrow", True),

    (None,
     "Which word is different: discount · reduction · increase · cut?",
     "أي كلمة مختلفة: الخصم · التخفيض · الزيادة · القطع؟",
     ["reduction", "increase"], 1, 4,
     "Three mean the price goes down. Only “increase” goes up.",
     "ثلاث تعني أن السعر ينزل. و«الزيادة» وحدها ترفعه.",
     "growth_arrow", True),

    (teach("Fixed pairs. These money words always travel with the same "
           "partner.",
           "أزواج ثابتة. كلمات المال هذه تسافر دائماً مع الشريك نفسه.",
           icon="match_docs",
           note="a volume discount · the landed cost · the unit price · "
                "customs duty · the exchange rate · payment terms",
           noteAr="خصم الكمية · الكلفة الواصلة · سعر الوحدة · الرسم الجمركي · "
                  "سعر الصرف · شروط الدفع"),
     "Complete the pair: “the exchange ____”.",
     "أكمل الزوج: «سعر ____».",
     ["terms", "rate"], 1, 3,
     "The exchange rate — the price of one currency in another.",
     "سعر الصرف — سعر عملة بعملة أخرى.",
     "exchange", True),
])

LESSON = common.quiz(
    unit=common.UNIT[3], number="Vocabulary",
    title="Reading an offer",
    titleAr="قراءة عرض",
    setting="Part 1 · eight lines in an offer, four costs between their price "
            "and ours, and the two numbers that are ours alone",
    settingAr="الجزء الأول · ثمانية أسطر في العرض، وأربع كلف بين سعرهم وسعرنا، "
              "والرقمان اللذان لنا وحدنا",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A word, a picture, and what it really means",
             "ar": "كلمة وصورة ومعناها الحقيقي", "icon": "training"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "Six hundred and forty dollars is one line in an offer. "
                  "Seven hundred and twelve is what a tonne actually costs. "
                  "These are the words that get you from one to the other.",
            "ar": "ستمئة وأربعون دولاراً سطر في عرض. وسبعمئة واثنا عشر ما "
                  "يكلّفه الطن فعلاً. وهذه هي الكلمات التي تنقلك من الأول إلى "
                  "الثاني."},
    },
    vocab={
        "headline": "The six that matter most",
        "headlineAr": "الست الأهم",
        "items": [
            {"term": "the unit price", "def": "the price of one tonne or item",
             "ar": "سعر الوحدة", "arDef": "سعر طن واحد أو قطعة", "icon": "price_tag"},
            {"term": "the total value", "def": "unit price × quantity",
             "ar": "القيمة الإجمالية", "arDef": "سعر الوحدة × الكمية",
             "icon": "net_balance"},
            {"term": "a deposit", "def": "the first part of the money, early",
             "ar": "عربون", "arDef": "الجزء الأول من المال، مبكراً",
             "icon": "money_part"},
            {"term": "the balance", "def": "the rest of the money, later",
             "ar": "الرصيد", "arDef": "باقي المال، لاحقاً", "icon": "net_balance"},
            {"term": "the landed cost",
             "def": "what the goods cost us in our own depot",
             "ar": "الكلفة الواصلة", "arDef": "ما تكلّفه البضاعة في مستودعنا",
             "icon": "crate"},
            {"term": "the margin", "def": "what we add on top of our cost",
             "ar": "الهامش", "arDef": "ما نضيفه فوق كلفتنا", "icon": "growth_arrow"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Sort every money word by who is paid. The supplier charges the "
              "unit price and the freight. Syria charges the duty and the "
              "clearance. We add the margin. Nothing else in an offer matters "
              "until those three piles are straight.",
        "ar": "رتّب كل كلمة مال حسب من يُدفع له. المورّد يتقاضى سعر الوحدة "
              "والشحن. وسوريا تتقاضى الرسم والتخليص. ونحن نضيف الهامش. ولا شيء "
              "آخر في العرض يهمّ قبل أن تستقيم هذه الكومات الثلاث.",
        "icon": "ledger"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Take one thing your company imports. Name its unit price, one "
              "cost Syria charges, and who decides the margin.",
        "ar": "خذ شيئاً تستورده شركتك. اذكر سعر وحدته، وكلفة واحدة تتقاضاها "
              "سوريا، ومن يقرّر الهامش."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3vocab")
