# -*- coding: utf-8 -*-
"""Unit 4 case pack, Text 6 — we paid first and read later."""
import common

P = common.paras([
    ("The offer was expiring", "كان العرض ينتهي", "damascus", [
        ("The board approved the file on Wednesday, and the purchase order "
         "went out on Wednesday evening.",
         "اعتمد المجلس الملف الأربعاء، وخرج أمر الشراء مساء الأربعاء.",
         [{"at": "approved", "icon": "approve", "label": "approved Wednesday"}]),
        ("On Thursday morning Rami sent the deposit, because the offer was "
         "firm until Thursday.",
         "وصباح الخميس أرسل رامي العربون، لأنّ العرض كان ثابتاً حتى الخميس.",
         [{"at": "firm", "icon": "due_date", "label": "firm until Thursday"}]),
        ("The deposit was what made the order real.",
         "وكان العربون هو ما يجعل الطلب حقيقياً.",
         [{"at": "real", "icon": "money_ready", "label": "the deposit made it real"}]),
    ]),
    ("It confirmed almost everything", "أكّد كل شيء تقريباً", "port", [
        ("The order confirmation arrived on Friday. It confirmed twelve "
         "hundred tonnes. It confirmed the payment schedule.",
         "وصل تأكيد الطلب الجمعة. أكّد ألفاً ومئتي طن. وأكّد جدول الدفع.",
         [{"at": "confirmed", "icon": "email_confirm", "label": "tonnage · schedule"}]),
        ("It did not confirm the price in the purchase order.",
         "ولم يؤكّد السعر الذي في أمر الشراء.",
         [{"at": "not", "icon": "no_stamp", "label": "but not the price"}]),
        ("It carried a price eleven dollars a tonne higher, with a short "
         "line under it: price adjusted per mill surcharge effective first.",
         "بل حمل سعراً أعلى بأحد عشر دولاراً للطن، وتحته سطر قصير: السعر "
         "معدّل حسب رسم المصنع السارية من الأول.",
         [{"at": "eleven", "icon": "price_gap", "label": "+$11 a tonne"}]),
    ]),
    ("Thirteen thousand two hundred", "ثلاثة عشر ألفاً ومئتان", "damascus", [
        ("Eleven dollars a tonne on twelve hundred tonnes is thirteen "
         "thousand two hundred dollars.",
         "أحد عشر دولاراً للطن على ألف ومئتي طن هي ثلاثة عشر ألفاً ومئتا "
         "دولار.",
         [{"at": "thirteen", "icon": "deduct", "label": "$13,200"}]),
        ("Al-Hasan's margin on the contract with Maham was fifty-one "
         "thousand.",
         "وكان هامش الحسن على العقد مع مهام واحداً وخمسين ألفاً.",
         [{"at": "margin", "icon": "profit_loss", "label": "margin $51,000"}]),
        ("Rami's position was simple and weak. He had the offer, the offer "
         "was firm until Thursday, and he had ordered on Wednesday.",
         "كان موقف رامي بسيطاً وضعيفاً. كان لديه العرض، والعرض ثابت حتى "
         "الخميس، وقد طلب الأربعاء.",
         [{"at": "weak", "icon": "scale_fair", "label": "simple and weak"}]),
    ]),
    ("Counting from different ends", "العدّ من طرفين مختلفين", "port", [
        ("Westgate's position was simple and strong: they had not confirmed, "
         "and a surcharge applied from the first of the month to all orders "
         "confirmed after it.",
         "وكان موقف ويستغيت بسيطاً وقوياً: لم يكونوا قد أكّدوا، والرسم يسري "
         "من أول الشهر على كل الطلبات المؤكّدة بعده.",
         [{"at": "strong", "icon": "contract", "label": "simple and strong"}]),
        ("Both were reading the same two dates and counting from different "
         "ends.",
         "وكان الطرفان يقرآن التاريخين نفسهما ويعدّان من طرفين مختلفين.",
         [{"at": "ends", "icon": "two_clocks", "label": "the same two dates"}]),
        ("What made it worse was the deposit. Two hundred and nineteen "
         "thousand dollars was already in Westgate's account against an "
         "order whose price was now in dispute.",
         "وما زاد الأمر سوءاً العربون. فمئتان وتسعة عشر ألف دولار في حساب "
         "ويستغيت أصلاً مقابل طلب سعره الآن محلّ خلاف.",
         [{"at": "dispute", "icon": "empty_account", "label": "the deposit is theirs"}]),
    ]),
    ("Eleven minutes, six dollars", "أحد عشر دقيقة، ستة دولارات", "damascus", [
        ("Asking for it back would have ended a relationship that Al-Hasan "
         "needed more than it needed thirteen thousand dollars.",
         "وطلب استعادته كان سينهي علاقة تحتاجها الحسن أكثر من حاجتها لثلاثة "
         "عشر ألف دولار.",
         [{"at": "relationship", "icon": "partnership", "label": "the relationship"}]),
        ("They settled at six dollars a tonne — seven thousand two hundred — "
         "in a phone call that lasted eleven minutes.",
         "واتّفقا على ستة دولارات للطن — سبعة آلاف ومئتين — في مكالمة دامت "
         "أحد عشر دقيقة.",
         [{"at": "settled", "icon": "handshake", "label": "settled at $6 a tonne"}]),
        ("It cost Rami, by his own account, more than the money.",
         "وكلّف ذلك رامي، بشهادته، أكثر من المال.",
         [{"at": "cost", "icon": "cash_tight", "label": "more than the money"}]),
        ("Mr. Tarek added one line to the ordering procedure that week, and "
         "it is the shortest line in the document: no deposit before "
         "confirmation.",
         "وأضاف السيد طارق سطراً واحداً إلى إجراء الطلب ذلك الأسبوع، وهو "
         "أقصر سطر في الوثيقة: لا عربون قبل التأكيد.",
         [{"at": "shortest", "icon": "handwritten",
           "label": "“no deposit before confirmation”"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Case Text 6",
    title="We paid first and read later",
    titleAr="دفعنا أولاً وقرأنا لاحقاً",
    setting="Case pack · a deposit sent to beat a deadline, into a price "
            "that had already changed",
    settingAr="حزمة الحالات · عربون أُرسل لسبق موعد نهائي، إلى سعر كان قد "
              "تغيّر أصلاً",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why Rami paid on Thursday morning",
             "ar": "لماذا دفع رامي صباح الخميس", "icon": "due_date"},
            {"en": "What the confirmation did not confirm",
             "ar": "ما لم يؤكّده التأكيد", "icon": "no_stamp"},
            {"en": "Why both sides were right",
             "ar": "لماذا كان الطرفان على حق", "icon": "two_clocks"},
            {"en": "The shortest line in the procedure",
             "ar": "أقصر سطر في الإجراء", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "He beat the deadline by one day and lost his whole "
                  "bargaining position by one morning. Listen for the moment "
                  "the money stopped being his.",
            "ar": "سبق الموعد النهائي بيوم وخسر موقفه التفاوضي كله بصباح. "
                  "استمع للحظة التي كفّ فيها المال عن أن يكون له."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a surcharge", "def": "an extra amount added to a price",
             "ar": "رسم إضافي", "arDef": "مبلغ إضافي يُضاف إلى سعر",
             "icon": "price_gap"},
            {"term": "firm until",
             "def": "a price that cannot change before that date",
             "ar": "ثابت حتى", "arDef": "سعر لا يتغيّر قبل ذلك التاريخ",
             "icon": "due_date"},
            {"term": "in dispute",
             "def": "not agreed — two sides say different things",
             "ar": "محلّ خلاف", "arDef": "غير متّفق — كل طرف يقول شيئاً",
             "icon": "scale_fair"},
            {"term": "to settle",
             "def": "to agree an amount in the middle and close it",
             "ar": "يتّفق على تسوية",
             "arDef": "يتّفق على مبلغ في المنتصف ويغلق الأمر",
             "icon": "handshake"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Money you have sent is not a position you can argue from. "
              "Wait for the confirmation, read the price on it, and only "
              "then pay — even when the offer expires tomorrow.",
        "ar": "المال الذي أرسلته ليس موقفاً تجادل منه. انتظر التأكيد، "
              "واقرأ السعر عليه، وادفع بعد ذلك فقط — ولو انتهى العرض غداً.",
        "icon": "email_confirm"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why did Rami send the deposit on Thursday morning?",
             "ar": "لماذا أرسل رامي العربون صباح الخميس؟"},
            {"en": "What did the order confirmation not confirm?",
             "ar": "ما الذي لم يؤكّده تأكيد الطلب؟"},
            {"en": "How much was the surcharge worth on this order?",
             "ar": "كم كانت قيمة الرسم الإضافي على هذا الطلب؟"},
            {"en": "Why did Al-Hasan not ask for the deposit back?",
             "ar": "لماذا لم تطلب الحسن استعادة العربون؟"},
            {"en": "What line did Mr. Tarek add to the procedure?",
             "ar": "أيّ سطر أضافه السيد طارق إلى الإجراء؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami had a real deadline and the procedure now forbids what he "
              "did. What should the company do the next time an offer expires "
              "before a supplier confirms?",
        "ar": "كان لرامي موعد نهائي حقيقي والإجراء يحرّم الآن ما فعله. فما "
              "ينبغي أن تفعله الشركة المرة القادمة حين ينتهي عرض قبل أن "
              "يؤكّد مورّد؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4ctext6")
