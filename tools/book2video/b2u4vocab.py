# -*- coding: utf-8 -*-
"""Unit 4, Vocabulary — Part 1: the purchase order, and paying across a border.

Treatment B. All fourteen answers come from the Student Book's own Answer Key
(P1 A-H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("A PURCHASE ORDER is the paper that places an order with a "
           "supplier.",
           "أمر الشراء هو الورقة التي تضع طلباً عند مورّد.",
           icon="po",
           note="One page. Every line must match the offer exactly.",
           noteAr="صفحة واحدة. وكل سطر يجب أن يطابق العرض بالضبط."),
     "The paper that places an order with a supplier is the ____.",
     "الورقة التي تضع طلباً عند مورّد هي ____.",
     ["proforma invoice", "purchase order"], 1, 3,
     "The purchase order places the order. A proforma invoice only helps "
     "arrange payment.",
     "أمر الشراء يضع الطلب. والفاتورة المبدئية تساعد في ترتيب الدفع فقط.",
     "po", True),

    (teach("The supplier answers with an ORDER CONFIRMATION — their paper "
           "saying “we accept”.",
           "يردّ المورّد بتأكيد الطلب — ورقته التي تقول «نقبل».",
           icon="email_confirm",
           note="We send the purchase order. They send the confirmation.",
           noteAr="نحن نرسل أمر الشراء. وهم يرسلون التأكيد."),
     "The supplier's paper saying “we accept” is the ____.",
     "ورقة المورّد التي تقول «نقبل» هي ____.",
     ["proforma invoice", "order confirmation"], 1, 3,
     "An order confirmation accepts the order. A proforma invoice is a price "
     "document.",
     "تأكيد الطلب يقبل الطلب. والفاتورة المبدئية وثيقة سعر.",
     "email_confirm", True),

    (None,
     "A price document used to arrange payment is a ____.",
     "وثيقة السعر المستخدمة لترتيب الدفع هي ____.",
     ["order confirmation", "proforma invoice"], 1, 3,
     "A proforma invoice is what the bank wants in order to send money.",
     "الفاتورة المبدئية هي ما يريده البنك لإرسال المال.",
     "invoice_new", True),

    (teach("The PAYMENT SCHEDULE says when and how much we will pay.",
           "جدول الدفع يقول متى وكم سندفع.",
           icon="calendar2",
           note="“Thirty per cent on order and seventy before shipment.”",
           noteAr="«ثلاثون بالمئة عند الطلب وسبعون قبل الشحن»."),
     "“Our ____ is thirty per cent on order and seventy before shipment.”",
     "«إن ____ لدينا ثلاثون بالمئة عند الطلب وسبعون قبل الشحن».",
     ["approval limit", "payment schedule"], 1, 3,
     "When and how much — that is the payment schedule.",
     "متى وكم — ذلك جدول الدفع.",
     "calendar2", True),

    (teach("Two words for the two ends of a transfer.",
           "كلمتان لطرفي الحوالة.",
           icon="bank_send",
           note="the REMITTER sends the money · the BENEFICIARY receives it",
           noteAr="المُحوِّل يرسل المال · والمستفيد يتلقّاه"),
     "The company receiving the money is the ____.",
     "الشركة التي تتلقّى المال هي ____.",
     ["remitter", "beneficiary"], 1, 3,
     "The beneficiary receives. The remitter sends.",
     "المستفيد يتلقّى. والمُحوِّل يرسل.",
     "bank_send", True),

    (None,
     "The company sending the money is the ____.",
     "الشركة التي ترسل المال هي ____.",
     ["beneficiary", "remitter"], 1, 3,
     "The remitter sends it — that is us, when we pay a supplier.",
     "المُحوِّل يرسله — وهو نحن، حين ندفع لمورّد.",
     "swift", True),

    (teach("Two more words from the instruction itself.",
           "كلمتان أخريان من التعليمات نفسها.",
           icon="ref_line",
           note="the VALUE DATE is the day the money is available · the "
                "REFERENCE says what it is for",
           noteAr="تاريخ القيمة هو يوم توفّر المال · والمرجع يقول لماذا هو"),
     "The day the money is available is the ____.",
     "اليوم الذي يتوفّر فيه المال هو ____.",
     ["reference", "value date"], 1, 3,
     "The value date is when it can be used, not when it was sent.",
     "تاريخ القيمة هو متى يمكن استخدامه، لا متى أُرسل.",
     "due_date", True),

    (None,
     "The text that says what a payment is for is the ____.",
     "النصّ الذي يقول لماذا الدفعة هو ____.",
     ["value date", "reference"], 1, 3,
     "The reference carries the purchase order number. Without it the payment "
     "waits.",
     "المرجع يحمل رقم أمر الشراء. وبدونه تنتظر الدفعة.",
     "ref_line", True),

    (teach("Two words about who is allowed to sign.",
           "كلمتان عمّن يُسمح له بالتوقيع.",
           icon="approve",
           note="an AUTHORISED SIGNATORY is a person · an APPROVAL LIMIT is "
                "an amount",
           noteAr="المُوقّع المعتمد شخص · وحدّ الاعتماد مبلغ"),
     "The largest amount one person may approve is the ____.",
     "أكبر مبلغ يستطيع شخص واحد اعتماده هو ____.",
     ["budget", "approval limit"], 1, 4,
     "The approval limit is an amount. A budget is what you planned to spend.",
     "حدّ الاعتماد مبلغ. والموازنة ما خططت لصرفه.",
     "block_rule", True),

    (None,
     "The person who is allowed to sign is the ____.",
     "الشخص المسموح له بالتوقيع هو ____.",
     ["beneficiary", "authorised signatory"], 1, 3,
     "An authorised signatory is a person; the approval limit is the amount "
     "they may sign.",
     "المُوقّع المعتمد شخص؛ وحدّ الاعتماد هو المبلغ الذي يوقّعه.",
     "role_card", True),

    (teach("Odd one out. Three of these are parts of a payment. One is a "
           "place.",
           "الكلمة الشاذة. ثلاث من هذه أجزاء من دفعة. وواحدة مكان.",
           icon="question",
           note="deposit · balance · instalment · depot",
           noteAr="العربون · الرصيد · القسط · المستودع"),
     "Which word is different: deposit · balance · instalment · depot?",
     "أي كلمة مختلفة: العربون · الرصيد · القسط · المستودع؟",
     ["instalment", "depot"], 1, 4,
     "The first three are parts of a payment. A depot is a building.",
     "الثلاث الأولى أجزاء من دفعة. والمستودع مبنى.",
     "crate", True),

    (None,
     "Which word is different: approve · authorise · sign off · deliver?",
     "أي كلمة مختلفة: يعتمد · يأذن · يصادق · يسلّم؟",
     ["authorise", "deliver"], 1, 4,
     "Three mean giving permission. Delivering is moving goods.",
     "ثلاث تعني إعطاء الإذن. والتسليم نقل بضاعة.",
     "lorry", True),

    (teach("Fixed pairs. These admin words always travel with the same "
           "partner.",
           "أزواج ثابتة. كلمات الإدارة هذه تسافر دائماً مع الشريك نفسه.",
           icon="match_docs",
           note="a purchase order · an approval limit · a bank transfer · a "
                "payment schedule · the value date · an authorised signatory",
           noteAr="أمر شراء · حدّ اعتماد · حوالة بنكية · جدول دفع · تاريخ "
                  "القيمة · مُوقّع معتمد"),
     "Complete the pair: “an authorised ____”.",
     "أكمل الزوج: «مُوقّع ____».",
     ["limit", "signatory"], 1, 3,
     "An authorised signatory — the person, not the amount.",
     "مُوقّع معتمد — الشخص، لا المبلغ.",
     "role_card", True),

    (teach("One paragraph holds the whole chain in order.",
           "فقرة واحدة تحمل السلسلة كلها بالترتيب.",
           icon="log_list",
           note="board approval → purchase order → confirmation → deposit by "
                "transfer → reference",
           noteAr="اعتماد المجلس → أمر الشراء → التأكيد → العربون بحوالة → "
                  "المرجع"),
     "“Above fifty thousand dollars we need board ____.”",
     "«فوق خمسين ألف دولار نحتاج ____ المجلس».",
     ["confirmation", "approval"], 1, 3,
     "Board approval comes first — before the order is even sent.",
     "اعتماد المجلس يأتي أولاً — قبل إرسال الطلب حتى.",
     "meeting_table", True),
])

LESSON = common.quiz(
    unit=common.UNIT[4], number="Vocabulary",
    title="The purchase order, and paying across a border",
    titleAr="أمر الشراء، والدفع عبر الحدود",
    setting="Part 1 · eight lines on one page, two ends of a transfer, and "
            "the amount that decides the signature",
    settingAr="الجزء الأول · ثمانية أسطر على صفحة، وطرفا الحوالة، والمبلغ "
              "الذي يقرّر التوقيع",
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
            "en": "Three of these words name papers, two name people, and two "
                  "name dates. Sort them that way and none of them is hard.",
            "ar": "ثلاث من هذه الكلمات تسمّي أوراقاً، واثنتان تسمّيان أشخاصاً، "
                  "واثنتان تسمّيان تواريخ. رتّبها هكذا فلا تصعب واحدة منها."},
    },
    vocab={
        "headline": "The six that matter most",
        "headlineAr": "الست الأهم",
        "items": [
            {"term": "a purchase order",
             "def": "the paper that places an order",
             "ar": "أمر شراء", "arDef": "الورقة التي تضع الطلب", "icon": "po"},
            {"term": "an order confirmation",
             "def": "the supplier's paper saying “we accept”",
             "ar": "تأكيد طلب", "arDef": "ورقة المورّد التي تقول «نقبل»",
             "icon": "email_confirm"},
            {"term": "the payment schedule",
             "def": "when and how much we will pay",
             "ar": "جدول الدفع", "arDef": "متى وكم سندفع", "icon": "calendar2"},
            {"term": "the beneficiary",
             "def": "the company receiving the money",
             "ar": "المستفيد", "arDef": "الشركة التي تتلقّى المال",
             "icon": "bank_send"},
            {"term": "the reference",
             "def": "the text that says what the payment is for",
             "ar": "المرجع", "arDef": "النصّ الذي يقول لماذا الدفعة",
             "icon": "ref_line"},
            {"term": "the approval limit",
             "def": "the largest amount one person may approve",
             "ar": "حدّ الاعتماد", "arDef": "أكبر مبلغ يعتمده شخص واحد",
             "icon": "block_rule"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Sort every word by what kind of thing it is: a paper we send, a "
              "paper they send, a person, an amount or a date. The chain then "
              "reads itself — approval, order, confirmation, transfer, "
              "reference.",
        "ar": "رتّب كل كلمة حسب نوعها: ورقة نرسلها، أو ورقة يرسلونها، أو شخص، "
              "أو مبلغ، أو تاريخ. فتقرأ السلسلة نفسها — اعتماد، فطلب، فتأكيد، "
              "فحوالة، فمرجع.",
        "icon": "log_list"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Name your company's approval limit, who signs above it, and one "
              "reference you would put on a payment this week.",
        "ar": "اذكر حدّ الاعتماد في شركتك، ومن يوقّع فوقه، ومرجعاً واحداً "
              "تضعه على دفعة هذا الأسبوع."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4vocab")
