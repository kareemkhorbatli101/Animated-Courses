# -*- coding: utf-8 -*-
"""Unit 4, Review — Part 10: the whole unit in one page.

Treatment B. Every answer is the Student Book's own (P10 A/B/C/D/G/H/I).
"""
import common
from common import teach

Q = common.blocks([
    (teach("Six words to put back into a paragraph.",
           "ست كلمات لإعادتها إلى فقرة.",
           icon="log_list",
           note="purchase order · beneficiary · approval limit · reference · "
                "order confirmation",
           noteAr="أمر الشراء · المستفيد · حدّ الاعتماد · المرجع · تأكيد "
                  "الطلب"),
     "“We sent the ____ on Tuesday.” (the paper that places the order)",
     "«أرسلنا ____ الثلاثاء». (الورقة التي تضع الطلب)",
     ["proforma invoice", "purchase order"], 1, 3,
     "The purchase order places the order.",
     "أمر الشراء يضع الطلب.",
     "po", True),

    (None,
     "“The ____ is Westgate Metals.” (the company receiving the money)",
     "«____ هو ويستغيت ميتالز». (الشركة التي تتلقّى المال)",
     ["remitter", "beneficiary"], 1, 3,
     "The beneficiary receives; we are the remitter.",
     "المستفيد يتلقّى؛ ونحن المُحوِّل.",
     "bank_send", True),

    (None,
     "“Above fifty thousand dollars, one signature is not enough — that is "
     "our ____.”",
     "«فوق خمسين ألف دولار، توقيع واحد لا يكفي — ذاك ____ لدينا».",
     ["payment schedule", "approval limit"], 1, 4,
     "The approval limit is the largest amount one person may approve.",
     "حدّ الاعتماد هو أكبر مبلغ يعتمده شخص واحد.",
     "block_rule", True),

    (teach("Six verbs, three tenses, one paragraph.",
           "ستة أفعال، ثلاثة أزمنة، فقرة واحدة.",
           icon="three_docs",
           note="is leaving · will ask · are going to order · is meeting · "
                "will move · are not going to start",
           noteAr="is leaving · will ask · are going to order · is meeting · "
                  "will move · are not going to start"),
     "“The deposit ____ on Sunday.” (the bank has the instruction)",
     "«____ العربون الأحد». (التعليمات عند البنك)",
     ["will leave", "is leaving"], 1, 3,
     "A fixed arrangement — present continuous.",
     "ترتيب مثبّت — المضارع المستمر.",
     "bank_send", True),

    (None,
     "“I ____ the bank about the charges.” (he decides as he speaks)",
     "«____ البنك عن الرسوم». (يقرّر وهو يتكلّم)",
     ["am asking", "will ask"], 1, 3,
     "Decided at the moment of speaking — WILL.",
     "قُرّر لحظة الكلام — will.",
     "phone_call", True),

    (None,
     "“They ____ production until the deposit clears.”",
     "«____ الإنتاج حتى يُصفّى العربون».",
     ["will not start", "are not going to start"], 1, 4,
     "Their plan, already decided — ARE NOT GOING TO START.",
     "خطّتهم، مُقرّرة سابقاً — are not going to start.",
     "factory", True),

    (teach("Three numbers from the reading.",
           "ثلاثة أرقام من النصّ.",
           icon="statement",
           note="1,200 t · thirty per cent on order · a fifty-thousand-dollar "
                "limit",
           noteAr="1,200 طن · ثلاثون بالمئة عند الطلب · حدّ خمسين ألف دولار"),
     "The order came to USD 729,600. How much was the deposit?",
     "بلغ الطلب 729,600 دولاراً. فكم كان العربون؟",
     ["USD 72,960", "USD 219,000"], 1, 4,
     "Thirty per cent of 729,600 is about 219,000 — the figure in the "
     "passage.",
     "ثلاثون بالمئة من 729,600 نحو 219,000 — الرقم في النصّ.",
     "money_ready", True),

    (None,
     "Why did the deposit need the board, not just Rami?",
     "لماذا احتاج العربون المجلس، لا رامي وحده؟",
     ["because the supplier asked for it",
      "because it was above fifty thousand dollars"], 1, 4,
     "The approval limit is fifty thousand dollars; the deposit was far above "
     "it.",
     "حدّ الاعتماد خمسون ألف دولار؛ والعربون كان فوقه بكثير.",
     "meeting_table", True),

    (teach("What the bank was told to do, in two instructions.",
           "ما طُلب من البنك فعله، في تعليمتين.",
           icon="ref_line",
           note="put the order number in the reference · pay all the bank "
                "charges",
           noteAr="ضع رقم الطلب في المرجع · ادفع كل رسوم البنك"),
     "What went into the reference line?",
     "ماذا وُضع في سطر المرجع؟",
     ["the supplier's name", "the purchase order number"], 1, 3,
     "The purchase order number — so the supplier can match the money to the "
     "order.",
     "رقم أمر الشراء — ليطابق المورّد المال بالطلب.",
     "ref_line", True),

    (teach("Two clocks: the day it leaves and the day it is available.",
           "ساعتان: يوم خروجه ويوم توفّره.",
           icon="two_clocks",
           note="sent Sunday · value date two working days later",
           noteAr="أُرسل الأحد · وتاريخ القيمة بعد يومي عمل"),
     "The transfer left on Sunday. When was the money available?",
     "خرجت الحوالة الأحد. فمتى توفّر المال؟",
     ["the same day", "two working days later"], 1, 4,
     "The value date was two working days later — that is the day production "
     "could start.",
     "كان تاريخ القيمة بعد يومي عمل — وذاك يوم إمكان بدء الإنتاج.",
     "due_date", True),

    (None,
     "What did the supplier send on the day the money was available?",
     "ماذا أرسل المورّد يوم توفّر المال؟",
     ["a proforma invoice", "the confirmation"], 1, 3,
     "The order confirmation came on the day the deposit landed.",
     "جاء تأكيد الطلب يوم وصول العربون.",
     "email_confirm", True),

    (teach("Four sentences to correct. Each one uses the wrong future.",
           "أربع جمل لتصحيحها. كلٌّ تستخدم مستقبلاً خاطئاً.",
           icon="alert_mail",
           note="✗ What time will you meet the bank?  ✓ What time are you "
                "meeting the bank?",
           noteAr="✗ What time will you meet the bank؟  ✓ What time are you "
                  "meeting the bank؟"),
     "The meeting is already in the diary. Which is right?",
     "الاجتماع في المفكّرة أصلاً. فما الصحيح؟",
     ["What time will you meet the bank?",
      "What time are you meeting the bank?"], 1, 4,
     "An arrangement with a time and other people — present continuous.",
     "ترتيب بوقت وأشخاص آخرين — المضارع المستمر.",
     "calendar_fri", True),

    (None,
     "“I ____ the auditors at three.” (it is in the diary)",
     "«____ المدقّقين في الثالثة». (إنه في المفكّرة)",
     ["will see", "am seeing"], 1, 3,
     "Fixed, with a time — present continuous.",
     "مثبّت، بوقت — المضارع المستمر.",
     "audit_trail", True),

    (teach("The whole unit is one chain. Put it in order.",
           "الوحدة كلها سلسلة واحدة. رتّبها.",
           icon="batch_pay",
           note="board approves → purchase order → bank instruction → "
                "transfer → supplier confirms → production starts",
           noteAr="يعتمد المجلس → أمر الشراء → تعليمات البنك → الحوالة → "
                  "يؤكّد المورّد → يبدأ الإنتاج"),
     "What comes first in the chain?",
     "ما الذي يأتي أولاً في السلسلة؟",
     ["we send the purchase order", "the board approves the file"], 1, 4,
     "Approval first. Everything after it waits on the signature.",
     "الاعتماد أولاً. وكل ما بعده ينتظر التوقيع.",
     "approve", True),
])

LESSON = common.quiz(
    unit=common.UNIT[4], number="Review",
    title="The whole unit in one chain",
    titleAr="الوحدة كلها في سلسلة واحدة",
    setting="Part 10 · the words, the three futures, and the six steps from "
            "a signature to a running machine",
    settingAr="الجزء العاشر · الكلمات، والمستقبلات الثلاثة، والخطوات الست "
              "من توقيع إلى آلة تعمل",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A reminder, then a question",
             "ar": "تذكير، ثم سؤال", "icon": "training"},
            {"en": "The video waits while you answer",
             "ar": "ينتظر الفيديو بينما تجيب", "icon": "question"},
            {"en": "Before the ring closes",
             "ar": "قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, and why",
             "ar": "ثم الجواب، ولماذا", "icon": "approve"},
        ],
        "teaser": {
            "en": "Fourteen questions across the words, the grammar and the "
                  "two readings. If you can put the six steps in order at the "
                  "end, the unit is yours.",
            "ar": "أربعة عشر سؤالاً في الكلمات والقواعد والنصّين. فإن رتّبت "
                  "الخطوات الست في النهاية، فالوحدة لك."},
    },
    vocab={
        "headline": "Everything this review tests",
        "headlineAr": "كل ما يختبره هذا المراجعة",
        "items": [
            {"term": "the papers",
             "def": "purchase order · order confirmation · proforma invoice",
             "ar": "الأوراق",
             "arDef": "أمر الشراء · تأكيد الطلب · الفاتورة المبدئية",
             "icon": "three_docs"},
            {"term": "the two ends",
             "def": "the remitter sends · the beneficiary receives",
             "ar": "الطرفان",
             "arDef": "المُحوِّل يرسل · والمستفيد يتلقّى", "icon": "bank_send"},
            {"term": "the two numbers",
             "def": "the approval limit · the value date",
             "ar": "الرقمان",
             "arDef": "حدّ الاعتماد · تاريخ القيمة", "icon": "two_clocks"},
            {"term": "the reference",
             "def": "the purchase order number, every time",
             "ar": "المرجع", "arDef": "رقم أمر الشراء، في كل مرة",
             "icon": "ref_line"},
            {"term": "three futures",
             "def": "will · going to · present continuous",
             "ar": "ثلاثة مستقبلات",
             "arDef": "will · going to · المضارع المستمر",
             "icon": "calendar2"},
            {"term": "the chain",
             "def": "approval, order, instruction, transfer, confirmation, "
                    "production",
             "ar": "السلسلة",
             "arDef": "اعتماد، طلب، تعليمات، حوالة، تأكيد، إنتاج",
             "icon": "batch_pay"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "A price becomes money through six steps, and every step has a "
              "paper. Know the paper, know the person who signs, and know the "
              "day the money is really available — and nothing in this unit "
              "can surprise you.",
        "ar": "يصبح السعر مالاً عبر ست خطوات، ولكل خطوة ورقة. اعرف الورقة، "
              "واعرف من يوقّع، واعرف يوم توفّر المال حقاً — فلا يفاجئك شيء في "
              "هذه الوحدة.",
        "icon": "batch_pay"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Walk through the six steps for one real order of your own, and "
              "say at which step your company usually loses a day.",
        "ar": "امشِ في الخطوات الست لطلب حقيقي لديك، وقل في أي خطوة تخسر "
              "شركتك يوماً عادةً."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4review")
