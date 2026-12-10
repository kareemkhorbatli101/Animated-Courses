# -*- coding: utf-8 -*-
"""Unit 4 case pack, Text 2 — eleven days with no name on it."""
import common

P = common.paras([
    ("Money from nobody", "مال من لا أحد", "port", [
        ("Westgate Metals received two hundred and nineteen thousand dollars "
         "on a Tuesday. They did not know it was from Al-Hasan.",
         "استلمت ويستغيت ميتالز مئتين وتسعة عشر ألف دولار يوم ثلاثاء. ولم "
         "تعرف أنها من الحسن.",
         [{"at": "Tuesday", "icon": "bank_send", "label": "$219,000 · Tuesday"}]),
        ("The beneficiary name was right, the account number was right, the "
         "amount was right to the cent.",
         "كان اسم المستفيد صحيحاً، ورقم الحساب صحيحاً، والمبلغ صحيحاً حتى "
         "السنت.",
         [{"at": "right", "icon": "match_docs", "label": "name, account, amount"}]),
        ("The reference line said PAYMENT. That was all it said.",
         "وقال سطر المرجع: دفعة. وذلك كل ما قاله.",
         [{"at": "PAYMENT", "icon": "no_name", "label": "reference: “PAYMENT”"}]),
    ]),
    ("The field left on its default", "الخانة المتروكة على قيمتها الافتراضية",
     "bank", [
        ("Mr. Haitham had told Rami to put the purchase order number in the "
         "reference, and Rami had written it on his own copy by hand.",
         "كان السيد هيثم قد أخبر رامي أن يضع رقم أمر الشراء في المرجع، "
         "وكتبه رامي بيده على نسخته.",
         [{"at": "hand", "icon": "handwritten", "label": "written by hand"}]),
        ("The clerk who keyed the instruction typed the amount, the account "
         "and the name.",
         "أمّا الكاتب الذي أدخل التعليمة فطبع المبلغ والحساب والاسم.",
         [{"at": "typed", "icon": "clerk", "label": "the clerk keyed it in"}]),
        ("He left the reference as the system's default, which was the word "
         "PAYMENT.",
         "وترك المرجع على قيمة النظام الافتراضية، وهي كلمة دفعة.",
         [{"at": "default", "icon": "no_name", "label": "the system's default"}]),
    ]),
    ("Four receipts nobody claimed", "أربع مقبوضات لم يطالب بها أحد",
     "boardroom", [
        ("In Westgate's finance office this was not unusual. They had four "
         "unidentified receipts that week.",
         "في مكتب مالية ويستغيت لم يكن هذا غريباً. كان لديهم أربع مقبوضات "
         "مجهولة ذلك الأسبوع.",
         [{"at": "four", "icon": "queue", "label": "four unidentified receipts"}]),
        ("The procedure was to hold each one in a suspense account and wait "
         "for somebody to claim it.",
         "والإجراء أن يُحتجز كلٌّ منها في حساب معلّق وتُنتظر مطالبة أحد بها.",
         [{"at": "suspense", "icon": "frozen_proj", "label": "a suspense account"}]),
        ("Nobody claimed this one, because at Al-Hasan everybody could see "
         "that the money had left.",
         "ولم يطالب أحد بهذه، لأنّ الجميع في الحسن كان يرى أنّ المال قد خرج.",
         [{"at": "left", "icon": "empty_account", "label": "“we can see it left”"}]),
    ]),
    ("The slot went on the Friday", "ذهب الموعد يوم الجمعة", "plant", [
        ("Production is scheduled against confirmed deposits, not against "
         "money in a suspense account.",
         "يُبرمج الإنتاج مقابل عرابين مؤكّدة، لا مقابل مال في حساب معلّق.",
         [{"at": "confirmed", "icon": "schedule", "label": "scheduled on confirmed deposits"}]),
        ("The slot Westgate had held for Al-Hasan — the first week of the "
         "month — went to another customer on the Friday.",
         "والموعد الذي حفظته ويستغيت للحسن — الأسبوع الأول من الشهر — ذهب "
         "لزبون آخر يوم الجمعة.",
         [{"at": "another", "icon": "buyer", "label": "the slot went elsewhere"}]),
        ("On day eleven Rami rang to ask why the confirmation had not come.",
         "وفي اليوم الحادي عشر اتّصل رامي يسأل لماذا لم يأتِ التأكيد.",
         [{"at": "eleven", "icon": "phone_call", "label": "day 11 · the call"}]),
    ]),
    ("Nineteen minutes", "تسع عشرة دقيقة", "damascus", [
        ("It took the two finance teams nineteen minutes to match the "
         "payment, using the amount and the date.",
         "استغرق فريقَي المالية تسع عشرة دقيقة لمطابقة الدفعة، بالمبلغ "
         "والتاريخ.",
         [{"at": "nineteen", "icon": "match_docs", "label": "matched in 19 minutes"}]),
        ("Westgate confirmed the order the same afternoon and were "
         "apologetic and immovable about the slot: the next one was three "
         "weeks later.",
         "أكّدت ويستغيت الطلب بعد الظهر نفسه وكانت آسفة وثابتة بشأن الموعد: "
         "التالي بعد ثلاثة أسابيع.",
         [{"at": "three", "icon": "calendar10", "label": "next slot: three weeks"}]),
        ("The deposit had been on time. The approval had been proper. One "
         "field on one screen had been left on its default.",
         "كان العربون في موعده. وكان الاعتماد سليماً. وخانة واحدة على شاشة "
         "واحدة تُركت على قيمتها الافتراضية.",
         [{"at": "field", "icon": "no_name", "label": "one field, one screen"}]),
        ("The steel arrived in Lattakia a month after the date on the plan.",
         "ووصل الحديد إلى اللاذقية بعد شهر من التاريخ الذي في الخطة.",
         [{"at": "month", "icon": "clock_late", "label": "a month late"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Case Text 2",
    title="Eleven days with no name on it",
    titleAr="أحد عشر يوماً بلا اسم عليها",
    setting="Case pack · a deposit paid on time, into a suspense account, "
            "because one field held the word PAYMENT",
    settingAr="حزمة الحالات · عربون مدفوع في موعده، إلى حساب معلّق، لأنّ "
              "خانة واحدة حملت كلمة «دفعة»",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What was right about the transfer",
             "ar": "ما كان صحيحاً في الحوالة", "icon": "match_docs"},
            {"en": "What the reference line said",
             "ar": "ما قاله سطر المرجع", "icon": "no_name"},
            {"en": "Where the money sat for eleven days",
             "ar": "أين جلس المال أحد عشر يوماً", "icon": "frozen_proj"},
            {"en": "What nineteen minutes could have saved",
             "ar": "ما كانت تسع عشرة دقيقة لتوفّره", "icon": "clock_late"},
        ],
        "teaser": {
            "en": "The money arrived. The amount was right to the cent. And "
                  "for eleven days the only company in the world that knew "
                  "whose it was had already stopped thinking about it.",
            "ar": "وصل المال. وكان المبلغ صحيحاً حتى السنت. وأحد عشر يوماً، "
                  "كانت الشركة الوحيدة في العالم التي تعرف لمن هو قد كفّت "
                  "عن التفكير فيه."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a reference",
             "def": "the text on a payment that says what it is for",
             "ar": "مرجع", "arDef": "النصّ على الدفعة الذي يقول لماذا هي",
             "icon": "ref_line"},
            {"term": "a suspense account",
             "def": "where money sits until it can be matched",
             "ar": "حساب معلّق", "arDef": "حيث يجلس المال حتى يُطابق",
             "icon": "frozen_proj"},
            {"term": "a production slot",
             "def": "the period a factory keeps free for your goods",
             "ar": "موعد إنتاج",
             "arDef": "الفترة التي يحفظها المصنع لبضاعتك", "icon": "schedule"},
            {"term": "a default",
             "def": "the value a system uses when nobody types one",
             "ar": "قيمة افتراضية",
             "arDef": "القيمة التي يستخدمها النظام حين لا يطبع أحد قيمة",
             "icon": "no_name"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A payment that cannot be matched has not arrived. Send the "
              "bank advice to the supplier on the same day you send the "
              "money, and let them find it before their own office loses it.",
        "ar": "الدفعة التي لا تُطابَق لم تصل. أرسل إشعار البنك إلى المورّد "
              "في اليوم نفسه الذي ترسل فيه المال، ودعه يجدها قبل أن يفقدها "
              "مكتبه.",
        "icon": "ref_line"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What was wrong with the transfer?",
             "ar": "ما كان الخطأ في الحوالة؟"},
            {"en": "Where did Westgate put the money, and why?",
             "ar": "أين وضعت ويستغيت المال، ولماذا؟"},
            {"en": "Why did nobody at Al-Hasan chase it earlier?",
             "ar": "لماذا لم يتابعها أحد في الحسن أبكر؟"},
            {"en": "What did Al-Hasan lose on the Friday?",
             "ar": "ما خسرته الحسن يوم الجمعة؟"},
            {"en": "How long did it take to match the payment once they "
                   "tried?",
             "ar": "كم استغرقت مطابقة الدفعة حين حاولوا؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Who should have caught this: the clerk who keyed it, the bank "
              "that sent it, or the manager who never asked whether it had "
              "been recognised?",
        "ar": "مَن كان ينبغي أن يكتشف هذا: الكاتب الذي أدخلها، أم البنك "
              "الذي أرسلها، أم المدير الذي لم يسأل قطّ إن كانت قد عُرفت؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4ctext2")
