# -*- coding: utf-8 -*-
"""Companion Unit 8, Vocabulary practice — invoices, credit and chasing."""
import common
from common import teach

Q = common.blocks([
    (teach("An INVOICE is the bill we send after we deliver. OVERDUE means "
           "not paid by the day it was due.",
           "الفاتورة هي الحساب الذي نرسله بعد التسليم، و«متأخرة» تعني لم "
           "تُدفع في يوم استحقاقها.",
           icon="invoice_due",
           note="raised · sent · due · overdue",
           noteAr="أُصدرت · أُرسلت · استُحقت · تأخرت"),
     "An invoice was raised but never sent. Is it overdue?",
     "فاتورة أُصدرت ولم تُرسل قط. هل هي متأخرة؟",
     ["Yes, the date has passed.",
      "In our system yes — and that is why we telephone."],
     1, 5,
     "The system does not know it was never sent. Only a call finds that "
     "out.",
     "النظام لا يعرف أنها لم تُرسل، ولا يكتشف ذلك إلا اتصال.",
     "phone_call", True),

    (teach("CREDIT is goods now, money later. A TERM is the agreed "
           "condition, such as 30 days.",
           "الائتمان بضاعة الآن ومال لاحقاً، وشرط الأجل هو الشرط المتفق "
           "عليه، كثلاثين يوماً.",
           icon="credit_line",
           note="30 days from the invoice, not from the delivery",
           noteAr="ثلاثون يوماً من الفاتورة لا من التسليم"),
     "Thirty-day terms. Thirty days from which day?",
     "أجل ثلاثين يوماً. ثلاثون يوماً من أي يوم؟",
     ["from the delivery", "from the invoice"], 1, 4,
     "From the invoice. Say so, or you will lose the days in between.",
     "من الفاتورة. قل ذلك وإلا خسرت الأيام الواقعة بينهما.",
     "calendar2", True),

    (teach("A LIMIT is the most we will let one customer owe. It is not a "
           "target.",
           "السقف أقصى ما نسمح لزبون أن يدين به، وليس هدفاً.",
           icon="scale_fair",
           note="4,800 owed against a 5,000 limit",
           noteAr="٤٨٠٠ مستحقة مقابل سقف ٥٠٠٠"),
     "A customer owes 4,800 of a 5,000 limit. His next order is 400. You…",
     "زبون يدين بـ٤٨٠٠ من سقف ٥٠٠٠، وطلبيته التالية ٤٠٠. أنت…",
     ["send it; he is inside the limit",
      "telephone him before you load anything"],
     1, 5,
     "Inside by 200 is not inside. One more invoice and the lorry stops "
     "itself.",
     "داخل السقف بمئتين ليس داخلاً. فاتورة أخرى وتتوقف الشاحنة من تلقائها.",
     "lorry", True),

    (teach("A STATEMENT is a list of everything a customer owes, sorted by "
           "age.",
           "كشف الحساب قائمة بكل ما يدين به الزبون، مرتبة بحسب العمر.",
           icon="statement",
           note="current · 30 days · 60 days · 90+",
           noteAr="جارٍ · ٣٠ يوماً · ٦٠ يوماً · ٩٠+"),
     "Why does a statement sort debts by age?",
     "لماذا يرتب الكشف الديون بحسب العمر؟",
     ["Because the oldest are the least likely to be paid.",
      "Because it looks tidy."],
     0, 5,
     "Age is the warning. An old small debt matters more than a new large "
     "one.",
     "العمر هو التحذير. فالدين القديم الصغير أهم من الجديد الكبير.",
     "calendar10", True),

    (None,
     "An invoice dated 28 March sits in the 30-day column on 31 May. That "
     "is…",
     "فاتورة بتاريخ ٢٨ آذار تقبع في عمود الثلاثين يوماً في ٣١ أيار. هذا…",
     ["a small amount, so no matter", "an old debt hiding"], 1, 5,
     "The column is everything. In the wrong column, nobody ever "
     "telephones.",
     "العمود هو كل شيء. ففي العمود الخطأ لا يتصل أحد أبداً.",
     "ledger", True),

    (teach("A REMINDER is a letter asking again, politely. The first one "
           "offers an excuse.",
           "التذكير رسالة تسأل ثانية بأدب، وأولها يقدّم عذراً.",
           icon="reminder",
           note="you may have sent it already",
           noteAr="قد تكون أرسلتها أصلاً"),
     "What should the first reminder contain?",
     "ماذا ينبغي أن يحتوي التذكير الأول؟",
     ["a warning about the next order",
      "a possible reason why it has not arrived"],
     1, 4,
     "Give him a way to answer that costs him nothing.",
     "أعطه طريقة للرد لا تكلفه شيئاً.",
     "handshake", True),

    (teach("To SETTLE is to pay in full and close the matter. A BALANCE is "
           "what is still owed.",
           "to settle الدفع كاملاً وإغلاق الأمر، والرصيد ما زال مستحقاً.",
           icon="handshake",
           note="settled = closed · a balance = still open",
           noteAr="مسوّى = مغلق · رصيد = ما زال مفتوحاً"),
     "He pays 500 of a 688 invoice. The invoice is…",
     "دفع ٥٠٠ من فاتورة ٦٨٨. الفاتورة…",
     ["settled", "still carrying a balance"], 1, 4,
     "A part payment does not close anything. 188 stays on the statement.",
     "الدفعة الجزئية لا تغلق شيئاً، فيبقى ١٨٨ على الكشف.",
     "net_balance", True),

    (teach("Never let a claim come off an invoice. Pay in full, claim "
           "separately.",
           "لا تدع مطالبة تُحسم من فاتورة. ادفع كاملاً وطالب منفصلاً.",
           icon="split",
           note="one argument at a time",
           noteAr="جدال واحد في كل مرة"),
     "A customer deducts 310 for a damaged pallet. What does our system "
     "see?",
     "يحسم زبون ٣١٠ عن منصة تالفة. ماذا يرى نظامنا؟",
     ["a customer with a claim", "a late payer"], 1, 5,
     "A late payer. Credit control has never heard of the pallet.",
     "دافعاً متأخراً. فقسم الائتمان لم يسمع بالمنصة قط.",
     "robot", True),

    (teach("A RISK is the chance something goes wrong. Late is not "
           "automatically a risk.",
           "المخاطرة احتمال أن يسوء شيء، والتأخير ليس مخاطرة تلقائياً.",
           icon="flag_alert",
           note="late six times, always paid = a habit",
           noteAr="تأخر ست مرات ودفع دائماً = عادة"),
     "Late six times this year, paid every time. That is…",
     "تأخر ست مرات هذا العام ودفع في كل مرة. هذا…",
     ["a risk", "a habit"], 1, 4,
     "A habit. The risk is when the money stops, not when it is slow.",
     "عادة. فالمخاطرة حين يتوقف المال لا حين يبطئ.",
     "cashflow", True),

    (teach("To APPROVE is to agree officially. Approving credit means "
           "choosing the time OR the amount.",
           "to approve الموافقة الرسمية، وإقرار الائتمان يعني اختيار الوقت "
           "أو المبلغ.",
           icon="approve",
           note="more time or more money, never both",
           noteAr="وقت أطول أو مال أكثر، لا كلاهما"),
     "A customer who never pays late wants ninety days. You…",
     "زبون لم يتأخر قط يريد تسعين يوماً. أنت…",
     ["give ninety days and keep the limit",
      "give ninety days and bring the limit down"],
     1, 5,
     "One or the other. Ninety days at the same limit is twice the "
     "exposure.",
     "أحدهما لا كلاهما. فتسعون يوماً بالسقف نفسه ضِعف التعرض.",
     "scale_fair", True),

    (None,
     "And a customer with no record at all?",
     "وزبون لا سجل له إطلاقاً؟",
     ["refuse until he has one",
      "thirty days on half, cash on the rest"],
     1, 5,
     "Three months later you have a record, and it cost almost nothing.",
     "وبعد ثلاثة أشهر يصير لديك سجل، وقد كلّف لا شيء تقريباً.",
     "money_part", True),

    (teach("One last habit: telephone about the oldest invoice first.",
           "عادة أخيرة: اتصل عن أقدم فاتورة أولاً.",
           icon="queue",
           note="oldest first, every time",
           noteAr="الأقدم أولاً في كل مرة"),
     "Why the oldest first?",
     "لماذا الأقدم أولاً؟",
     ["Because it is usually the largest.",
      "Because every week it ages it becomes harder to collect."],
     1, 5,
     "Age, not size, is what kills a debt.",
     "العمر لا الحجم هو ما يقتل الدين.",
     "calendar10", True),
])

LESSON = common.quiz(
    unit=common.UNIT[8], number="Vocabulary practice",
    title="Invoices, credit and chasing",
    titleAr="الفواتير والائتمان والمتابعة",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Invoice, overdue, settled and balance",
          "الفاتورة والتأخر والتسوية والرصيد", "invoice_due"),
         ("Credit, terms and limits — and the rule about both",
          "الائتمان والأجل والسقف وقاعدة كليهما", "scale_fair"),
         ("How a statement ages a debt",
          "كيف يقادم الكشف الدين", "statement"),
         ("Why late is not the same as risky",
          "لماذا التأخير ليس كالمخاطرة", "cashflow")],
        "The money is not lost when a customer is slow. It is lost when a "
        "line sits in the wrong column and nobody telephones.",
        "لا يضيع المال حين يبطئ الزبون، بل حين يقبع سطر في العمود الخطأ ولا "
        "يتصل أحد."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("an invoice", "the bill we send after we deliver", "فاتورة",
          "الحساب الذي نرسله بعد التسليم", "invoice"),
         ("overdue", "not paid by the day it was due", "متأخرة",
          "لم تُدفع في يوم استحقاقها", "invoice_due"),
         ("credit", "goods now, money later", "ائتمان",
          "بضاعة الآن ومال لاحقاً", "credit_line"),
         ("a reminder", "a letter asking again, politely", "تذكير",
          "رسالة تسأل ثانية بأدب", "reminder"),
         ("a statement", "a list of everything a customer owes", "كشف حساب",
          "قائمة بكل ما يدين به الزبون", "statement"),
         ("a limit", "the most we will let one customer owe", "سقف",
          "أقصى ما نسمح لزبون أن يدين به", "scale_fair"),
         ("to settle", "to pay in full and close the matter", "يسوّي",
          "يدفع كاملاً ويغلق الأمر", "handshake"),
         ("a term", "an agreed condition, such as 30 days", "شرط أجل",
          "شرط متفق عليه، كثلاثين يوماً", "calendar2")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Chase by age, not by amount. Give more time or more money, never "
        "both. And keep claims off invoices, so that one argument never "
        "becomes two.",
        "تابع بحسب العمر لا المبلغ. وامنح وقتاً أطول أو مالاً أكثر لا "
        "كليهما. وأبقِ المطالبات بعيدة عن الفواتير، فلا يصير الجدال الواحد "
        "اثنين.",
        "queue"),
    discussion=common.talk(
        "Open your own statement for one customer. Find the oldest line on "
        "it, and say out loud why nobody has telephoned about it yet.",
        "افتح كشف حساب زبون واحد. جد أقدم سطر فيه، وقل بصوت مسموع لماذا لم "
        "يتصل أحد بشأنه بعد.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u8vocab")
