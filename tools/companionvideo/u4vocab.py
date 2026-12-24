# -*- coding: utf-8 -*-
"""Companion Unit 4, Vocabulary practice — the words of ordering and paying."""
import common
from common import teach

Q = common.blocks([
    (teach("An ORDER is the document that asks a supplier to send goods. A "
           "PROFORMA is his document, saying what he will sell and on what "
           "terms.",
           "الطلبية وثيقة تطلب من المورّد إرسال بضاعة، والفاتورة الأولية "
           "وثيقته هو، تبيّن ما سيبيعه وبأي شروط.",
           icon="po",
           note="ours: the order · theirs: the proforma",
           noteAr="لنا: الطلبية · لهم: الفاتورة الأولية"),
     "Which document does the SUPPLIER write?",
     "أي وثيقة يكتبها المورّد؟",
     ["the order", "the proforma"], 1, 4,
     "The proforma. The order is ours.",
     "الفاتورة الأولية. أما الطلبية فلنا.",
     "contract", True),

    (teach("A TRANSFER is money sent from one bank to another. The "
           "BENEFICIARY is who receives it.",
           "الحوالة مال يُرسل من مصرف إلى آخر، والمستفيد هو من يستلمه.",
           icon="bank_send",
           note="we send · the beneficiary receives",
           noteAr="نحن نرسل · والمستفيد يستلم"),
     "On the form, the supplier's name goes in the box marked…",
     "في الاستمارة، يوضع اسم المورّد في خانة…",
     ["sender", "beneficiary"], 1, 4,
     "Beneficiary: the one who benefits from the money arriving.",
     "المستفيد: من يستفيد من وصول المال.",
     "role_card", True),

    (teach("The DEPOSIT is the first part, paid before loading. The BALANCE "
           "is the rest.",
           "الدفعة المقدمة أول جزء يُدفع قبل التحميل، والرصيد هو الباقي.",
           icon="money_part",
           note="30% deposit · 70% balance",
           noteAr="٣٠٪ دفعة · ٧٠٪ رصيد"),
     "The order is 60,000 and the deposit was 30%. The balance is…",
     "الطلبية ستون ألفاً والدفعة ثلاثون بالمئة. الرصيد هو…",
     ["18,000", "42,000"], 1, 5,
     "Forty-two thousand, which is exactly what Karim is transferring.",
     "اثنان وأربعون ألفاً، وهو بالضبط ما يحوّله كريم.",
     "money_ready", True),

    (teach("To RELEASE is to let the goods go. It happens when the money "
           "arrives, not when it is sent.",
           "to release أن تُطلق البضاعة، ويحدث ذلك حين يصل المال لا حين "
           "يُرسل.",
           icon="padlock_open",
           note="sent ≠ arrived ≠ cleared",
           noteAr="أُرسل ≠ وصل ≠ حُصّل"),
     "You sent the money on Thursday. When does the supplier release?",
     "أرسلت المال يوم الخميس. متى يفرج المورّد عن البضاعة؟",
     ["On Thursday, when you sent it.",
      "When it reaches his account."],
     1, 5,
     "Sending is your action. Releasing waits for his bank.",
     "الإرسال فعلك أنت. أما الإفراج فينتظر مصرفه هو.",
     "paid", True),

    (teach("A DEADLINE is the last day something can be done. Count "
           "backwards to find out whether it is still possible.",
           "الموعد النهائي آخر يوم يمكن إنجاز الأمر فيه. عُدّ إلى الوراء "
           "لتعرف هل ما زال ممكناً.",
           icon="due_date",
           note="six working days, counted back",
           noteAr="ستة أيام عمل تُعدّ إلى الوراء"),
     "Clearance 2, transfer 2, release 1, approval 1. The total is…",
     "التخليص ٢، والحوالة ٢، والإفراج ١، والموافقة ١. المجموع…",
     ["four days", "six working days"], 1, 5,
     "Six working days, and weekends are not working days.",
     "ستة أيام عمل، وعطلة الأسبوع ليست أيام عمل.",
     "calendar2", True),

    (teach("To CONFIRM is to say that something is certain. To AUTHORISE is "
           "to give official permission.",
           "to confirm أن تقول إن الأمر مؤكد، و to authorise أن تمنح إذناً "
           "رسمياً.",
           icon="approve",
           note="confirm the price · authorise the payment",
           noteAr="تؤكد السعر · وتفوّض بالدفع"),
     "Mr. Tarek signs a form for 31,000 dollars. He is…",
     "يوقّع السيد طارق استمارة بواحد وثلاثين ألف دولار. هو…",
     ["confirming it", "authorising it"], 1, 4,
     "Authorising. Confirming is saying a fact is true.",
     "يفوّض. أما التأكيد فهو القول إن معلومة صحيحة.",
     "handwritten", True),

    (teach("A PROCEDURE is the steps a company follows every time. It does "
           "not change because today is busy.",
           "الإجراء هو الخطوات التي تتبعها الشركة في كل مرة، ولا يتغير لأن "
           "اليوم مزدحم.",
           icon="log_list",
           note="the same six steps, every order",
           noteAr="الخطوات الست نفسها في كل طلبية"),
     "Which is a procedure?",
     "أيها إجراء؟",
     ["Ask Rana if she has time today.",
      "Every payment over 50,000 needs two signatures."],
     1, 5,
     "A rule that applies every time, to everybody.",
     "قاعدة تنطبق في كل مرة وعلى الجميع.",
     "block_rule", True),

    (teach("Now the order of events. Money moves before goods do.",
           "والآن ترتيب الأحداث: المال يتحرك قبل البضاعة.",
           icon="exchange",
           note="order → proforma → deposit → loading → balance → release",
           noteAr="طلبية ← فاتورة أولية ← دفعة ← تحميل ← رصيد ← إفراج"),
     "What comes straight after the order?",
     "ما الذي يأتي مباشرة بعد الطلبية؟",
     ["the deposit", "the proforma", "the loading"], 1, 5,
     "He answers with a proforma, and only then is there something to pay "
     "a deposit against.",
     "يجيب بفاتورة أولية، وعندئذ فقط يصبح هناك ما تُدفع عليه دفعة.",
     "contract", True),

    (None,
     "And what is the last step of all?",
     "وما آخر الخطوات جميعاً؟",
     ["the balance", "the release"], 1, 5,
     "Release. The goods move last, after the money is in.",
     "الإفراج. فالبضاعة تتحرك أخيراً بعد وصول المال.",
     "padlock_open", True),

    (teach("Two words people confuse: SEND and CLEAR. A transfer is sent in "
           "a minute and clears in days.",
           "كلمتان يخلط بينهما الناس: الإرسال والتحصيل. الحوالة تُرسل في "
           "دقيقة وتُحصَّل في أيام.",
           icon="swift",
           note="sent Thursday · clears Monday",
           noteAr="أُرسلت الخميس · تُحصَّل الاثنين"),
     "“We sent it on Thursday” tells the supplier…",
     "«أرسلناها يوم الخميس» تخبر المورّد…",
     ["that he has the money", "almost nothing useful"], 1, 5,
     "He cannot release against a sending. He releases against an arrival.",
     "لا يفرج مقابل إرسال، بل مقابل وصول.",
     "clock_late", True),

    (None,
     "Which sentence would actually move the goods?",
     "أي جملة تحرّك البضاعة فعلاً؟",
     ["The transfer left us on Thursday evening.",
      "The money is in your account — here is the reference."],
     1, 5,
     "An arrival, with a reference he can check.",
     "وصول مع مرجع يستطيع التحقق منه.",
     "ref_line", True),

    (teach("One last word: AVOID THURSDAY. Not grammar, but the most useful "
           "sentence in the unit.",
           "كلمة أخيرة: تجنّب الخميس. ليست قاعدة نحوية، لكنها أنفع جملة في "
           "الوحدة.",
           icon="flag_alert",
           note="Thursday evening always means Monday",
           noteAr="مساء الخميس يعني الاثنين دائماً"),
     "Why does a Thursday transfer cost you days?",
     "لماذا تكلّفك حوالة الخميس أياماً؟",
     ["Because banks charge more on Thursdays.",
      "Because the weekend sits between the sending and the arrival."],
     1, 5,
     "Nothing is wrong with Thursday. The two days after it are the "
     "problem.",
     "لا عيب في الخميس، بل المشكلة في اليومين اللذين يليانه.",
     "calendar_fri", True),
])

LESSON = common.quiz(
    unit=common.UNIT[4], number="Vocabulary practice",
    title="The words of ordering and paying",
    titleAr="مفردات الطلب والدفع",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Order and proforma, and who writes which",
          "الطلبية والفاتورة الأولية ومن يكتب كلاً منهما", "po"),
         ("Deposit, balance and beneficiary",
          "الدفعة والرصيد والمستفيد", "money_part"),
         ("Why sent and cleared are different days",
          "لماذا الإرسال والتحصيل يومان مختلفان", "swift"),
         ("The six steps, in the only order that works",
          "الخطوات الست بالترتيب الوحيد الذي ينجح", "exchange")],
        "Money moves first and goods move last. Every word in this lesson "
        "is one step of that journey.",
        "المال يتحرك أولاً والبضاعة أخيراً. وكل كلمة في هذه الحصة خطوة من "
        "تلك الرحلة."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("an order", "the document that asks a supplier to send goods",
          "طلبية", "الوثيقة التي تطلب من المورّد إرسال بضاعة", "po"),
         ("a proforma", "the supplier's document: what he sells, on what "
          "terms", "فاتورة أولية",
          "وثيقة المورّد: ما يبيعه وبأي شروط", "contract"),
         ("a transfer", "money sent from one bank to another", "حوالة",
          "مال يُرسل من مصرف إلى آخر", "bank_send"),
         ("a deposit", "the first part of the money, paid before loading",
          "دفعة مقدمة", "أول جزء من المال يُدفع قبل التحميل", "money_part"),
         ("the balance", "the rest of the money", "الرصيد", "بقية المبلغ",
          "money_ready"),
         ("a beneficiary", "the person or company that receives the money",
          "مستفيد", "من يستلم المال", "role_card"),
         ("to release", "to let the goods go", "يفرج",
          "يسمح للبضاعة بالمغادرة", "padlock_open"),
         ("a deadline", "the last day something can be done", "موعد نهائي",
          "آخر يوم يمكن إنجاز الأمر فيه", "due_date")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Sent, arrived and cleared are three different days, and only the "
        "third one releases anything. Count backwards from the day the "
        "lorry loads.",
        "الإرسال والوصول والتحصيل ثلاثة أيام مختلفة، والثالث وحده يُفرج عن "
        "شيء. عُدّ إلى الوراء من يوم تحميل الشاحنة.",
        "swift"),
    discussion=common.talk(
        "Take one payment your company made this month. Say out loud which "
        "day it was sent and which day it cleared — and whether anybody "
        "knew the difference in advance.",
        "خذ دفعة سدّدتها شركتك هذا الشهر. قل بصوت مسموع أي يوم أُرسلت وأي "
        "يوم حُصّلت — وهل كان أحد يعرف الفرق سلفاً.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u4vocab")
