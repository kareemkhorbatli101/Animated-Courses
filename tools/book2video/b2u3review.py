# -*- coding: utf-8 -*-
"""Unit 3, Review — Part 10: review and can-do.

Treatment B. All fourteen answers come from the Student Book's own Answer Key
(P10 A, B, C, D, G, H, I).
"""
import common
from common import teach

Q = common.blocks([
    (teach("Five words carry this whole unit. Here they are again.",
           "خمس كلمات تحمل هذه الوحدة كلها. وهذه هي مرة أخرى.",
           icon="training",
           note="unit price · volume discount · landed cost · margin · "
                "deposit",
           noteAr="سعر الوحدة · خصم الكمية · الكلفة الواصلة · الهامش · "
                  "العربون"),
     "The price of one tonne is the ____.",
     "سعر طن واحد هو ____.",
     ["landed cost", "unit price"], 1, 3,
     "One tonne, one price — the unit price.",
     "طن واحد، سعر واحد — سعر الوحدة.",
     "price_tag", True),

    (None,
     "What the goods cost in our own depot is the ____.",
     "ما تكلّفه البضاعة في مستودعنا هو ____.",
     ["total value", "landed cost"], 1, 3,
     "Every bill paid, standing in your depot — the landed cost.",
     "كل فاتورة مدفوعة، وواقفة في مستودعك — الكلفة الواصلة.",
     "crate", True),

    (None,
     "What we add on top of our cost is the ____.",
     "ما نضيفه فوق كلفتنا هو ____.",
     ["duty", "margin"], 1, 3,
     "The margin is our own profit on the sale.",
     "الهامش هو ربحنا من البيع.",
     "growth_arrow", True),

    (None,
     "The first part of the money, paid early, is the ____.",
     "الجزء الأول من المال، المدفوع مبكراً، هو ____.",
     ["balance", "deposit"], 1, 3,
     "The deposit comes first; the balance is the rest.",
     "العربون يأتي أولاً، والرصيد هو الباقي.",
     "money_part", True),

    (teach("Now the grammar. After if, unless, when, as soon as and until, "
           "the verb is present simple.",
           "الآن القواعد. بعد if وunless وwhen وas soon as وuntil، يكون الفعل "
           "مضارعاً بسيطاً.",
           icon="block_rule",
           note="“Will” lives only in the other half of the sentence.",
           noteAr="«will» تسكن في النصف الآخر من الجملة فقط."),
     "“If we ____ (confirm) today, they will hold the price.”",
     "«إن ____ اليوم، فسيثبّتون السعر».",
     ["will confirm", "confirm"], 1, 3,
     "The if-part takes the present simple: if we confirm.",
     "جزء «if» يأخذ المضارع البسيط: if we confirm.",
     "email_confirm", True),

    (None,
     "“They won't ship unless we ____ (pay) the deposit.”",
     "«لن يشحنوا ما لم ____ العربون».",
     ["will pay", "pay"], 1, 3,
     "Unless takes the present simple, and no second negative.",
     "«unless» تأخذ المضارع البسيط، وبلا نفي ثانٍ.",
     "money_part", True),

    (None,
     "“We will unload it as soon as it ____ (arrive).”",
     "«سنفرّغها حالما ____».",
     ["will arrive", "arrives"], 1, 3,
     "After “as soon as”, present simple: as soon as it arrives.",
     "بعد «as soon as» مضارع بسيط: as soon as it arrives.",
     "lorry", True),

    (None,
     "“If the duty rises, our landed cost ____ (go) up.”",
     "«إن ارتفع الرسم، ____ كلفتنا الواصلة».",
     ["goes", "will go"], 1, 3,
     "The result half takes will: our landed cost will go up.",
     "نصف النتيجة يأخذ «will»: our landed cost will go up.",
     "deduct", True),

    (teach("Four costs, four different people being paid, and one that is "
           "ours.",
           "أربع كلف، وأربعة أشخاص مختلفين يُدفع لهم، وواحدة لنا.",
           icon="ledger",
           note="freight → the ship · duty → the government · clearance → the "
                "agent · inland transport → the trucks · margin → us",
           noteAr="الشحن → السفينة · الرسم → الحكومة · التخليص → الوكيل · "
                  "النقل الداخلي → الشاحنات · الهامش → نحن"),
     "Which cost pays for the ship to Lattakia?",
     "أي كلفة تدفع ثمن السفينة إلى اللاذقية؟",
     ["clearance fee", "freight"], 1, 4,
     "Freight is the ship. The clearance fee pays the agent at the port.",
     "الشحن هو السفينة. وأجر التخليص يُدفع للوكيل في الميناء.",
     "cargo_ship", True),

    (None,
     "Which cost pays the trucks to the depot?",
     "أي كلفة تدفع للشاحنات إلى المستودع؟",
     ["freight", "inland transport"], 1, 4,
     "Inland transport is the trucks from Lattakia to the depot.",
     "النقل الداخلي هو الشاحنات من اللاذقية إلى المستودع.",
     "lorry", True),

    (teach("The price build-up has a fixed order. Change the order and the "
           "number is wrong.",
           "لبناء السعر ترتيب ثابت. وتغيير الترتيب يجعل الرقم خطأ.",
           icon="growth_arrow",
           note="unit price → duty → clearance → inland transport → margin → "
                "convert",
           noteAr="سعر الوحدة → الرسم → التخليص → النقل الداخلي → الهامش → "
                  "التحويل"),
     "In the price build-up, what comes LAST?",
     "في بناء السعر، ما يأتي أخيراً؟",
     ["add the margin", "convert into the selling currency"], 1, 4,
     "You convert last, after the margin is added.",
     "تحوّل أخيراً، بعد إضافة الهامش.",
     "exchange", True),

    (teach("Last, the three places people wrongly put “will”.",
           "أخيراً، المواضع الثلاثة التي يضع الناس فيها «will» خطأً.",
           icon="patch",
           note="not after if · not after when · not after until",
           noteAr="لا بعد if · لا بعد when · لا بعد until"),
     "Correct the mistake: “If you will order 2,000 t, we will give 7%.”",
     "صحّح الخطأ: «If you will order 2,000 t, we will give 7%».",
     ["If you order 2,000 t, we will give 7%.",
      "If you order 2,000 t, we give 7%."],
     0, 4,
     "No will in the if-part. The other half keeps its will.",
     "لا «will» في جزء «if». والنصف الآخر يحفظ «will» له.",
     "patch", True),

    (None,
     "Correct the mistake: “Unless you don't confirm, the offer expires.”",
     "صحّح الخطأ: «Unless you don't confirm, the offer expires».",
     ["Unless you confirm, the offer expires.",
      "Unless you will confirm, the offer expires."],
     0, 4,
     "Unless already means “if not”, so drop the second negative.",
     "«unless» تعني «إن لم» سلفاً، فاحذف النفي الثاني.",
     "no_edit", True),

    (None,
     "Correct the mistake: “If the duty rises, our cost rising too.”",
     "صحّح الخطأ: «If the duty rises, our cost rising too».",
     ["If the duty rises, our cost will rise too.",
      "If the duty will rise, our cost rises too."],
     0, 4,
     "The result half needs will + the bare verb: our cost will rise.",
     "نصف النتيجة يحتاج will + الفعل المجرّد: our cost will rise.",
     "variance", True),
])

LESSON = common.quiz(
    unit=common.UNIT[3], number="Review",
    title="Review and can-do",
    titleAr="مراجعة وقدرات",
    setting="Part 10 · the five money words, the one grammar rule, the price "
            "build-up in order, and the three sentences people still get "
            "wrong",
    settingAr="الجزء العاشر · كلمات المال الخمس، والقاعدة الواحدة، وبناء "
              "السعر بالترتيب، والجمل الثلاث التي ما زال الناس يخطئون فيها",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "Every answer here is in your Answer Key",
             "ar": "كل جواب هنا موجود في مفتاح الأجوبة", "icon": "log_list"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "If you can answer all fourteen without stopping the video, "
                  "you can read an offer, build a landed cost, and write a "
                  "counter-offer.",
            "ar": "إن أجبت الأربعة عشر كلها دون إيقاف الفيديو، فأنت تستطيع "
                  "قراءة عرض وبناء كلفة واصلة وكتابة عرض مقابل."},
    },
    vocab={
        "headline": "Can-Do check",
        "headlineAr": "فحص القدرات",
        "items": [
            {"term": "I can read and check a supplier's offer.",
             "def": "eight lines, and what each one changes",
             "ar": "أستطيع قراءة عرض مورّد وفحصه",
             "arDef": "ثمانية أسطر، وما يغيّره كل منها", "icon": "email_doc"},
            {"term": "I can make a conditional offer.",
             "def": "“If we ____, will you ____?”",
             "ar": "أستطيع تقديم عرض شرطي",
             "arDef": "«إن ____ فهل ____؟»", "icon": "handshake"},
            {"term": "I can explain how we get from cost to selling price.",
             "def": "unit price → duty → clearance → transport → margin → "
                    "convert",
             "ar": "أستطيع تفسير كيف ننتقل من الكلفة إلى سعر البيع",
             "arDef": "سعر الوحدة → الرسم → التخليص → النقل → الهامش → "
                      "التحويل", "icon": "growth_arrow"},
            {"term": "I can write a counter-offer.",
             "def": "a number of my own, with a date attached",
             "ar": "أستطيع كتابة عرض مقابل",
             "arDef": "رقم من عندي، مع تاريخ مرفق", "icon": "scale_fair"},
            {"term": "the four costs",
             "def": "freight · customs duty · clearance fee · inland transport",
             "ar": "الكلف الأربع",
             "arDef": "الشحن · الرسم الجمركي · أجر التخليص · النقل الداخلي",
             "icon": "ledger"},
            {"term": "the one rule to remember",
             "def": "no “will” after if, unless, when, as soon as or until",
             "ar": "القاعدة الوحيدة التي تُحفظ",
             "arDef": "لا «will» بعد if أو unless أو when أو as soon as أو "
                      "until", "icon": "block_rule"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Unit 3 in one line: compare landed costs, not offers — and when "
              "you answer an offer, put the present simple after if and the "
              "will in the other half.",
        "ar": "الوحدة الثالثة في سطر: قارن الكلف الواصلة لا العروض — وحين تردّ "
              "على عرض، ضع المضارع البسيط بعد «if» و«will» في النصف الآخر.",
        "icon": "scale_fair"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Work in pairs: one asks for a discount on a smaller quantity, "
              "the other concedes it with a deadline attached.",
        "ar": "اعملا ثنائياً: أحدكما يطلب خصماً على كمية أصغر، والآخر يمنحه مع "
              "موعد نهائي مرفق."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3review")
