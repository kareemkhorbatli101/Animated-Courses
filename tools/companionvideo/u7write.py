# -*- coding: utf-8 -*-
"""Companion Unit 7, Writing scaffolding — a quotation that answers."""
import common
from common import teach

Q = common.blocks([
    (teach("A quotation answers questions. Open by repeating what was "
           "asked, in reported speech.",
           "عرض السعر يجيب أسئلة. افتتح بتكرار ما سُئل بالكلام المنقول.",
           icon="agenda",
           note="You asked for 40 lengths… You also asked whether…",
           noteAr="طلبتم أربعين قضيباً… وسألتم أيضاً إن كان…"),
     "Why repeat the customer's own request back to him?",
     "لماذا تكرر طلب الزبون عليه؟",
     ["To fill the first paragraph.",
      "Because it is a read-back in writing — he can see at once if you "
      "misheard."],
     1, 5,
     "The same habit as the counter, moved onto paper.",
     "العادة نفسها التي عند الشباك، منقولة إلى الورق.",
     "log_list", True),

    (teach("Use reported speech for the asking, not quotation marks.",
           "استخدم الكلام المنقول للسؤال لا علامات الاقتباس.",
           icon="two_clocks",
           note="You asked whether delivery was included and how long the "
                "price would hold.",
           noteAr="سألتم إن كان التسليم مشمولاً وكم يصمد السعر."),
     "Which is right?",
     "أيها صحيح؟",
     ["You asked whether delivery was included.",
      "You asked “is delivery included?”"],
     0, 4,
     "WHETHER, the verb stepped back, and no question mark.",
     "whether والفعل متراجع وبلا علامة استفهام.",
     "question", True),

    (None,
     "And the second question: “How long will the price hold?”",
     "والسؤال الثاني: «كم سيصمد السعر؟»",
     ["You asked how long the price would hold.",
      "You asked how long will the price hold."],
     0, 4,
     "WILL becomes WOULD, and the word order becomes a statement.",
     "will تصير would، ويصير ترتيب الكلمات ترتيب جملة خبرية.",
     "due_date", True),

    (teach("Paragraph 2 is the price: a rate for each item, and then the "
           "total.",
           "الفقرة الثانية هي السعر: سعر لكل صنف ثم المجموع.",
           icon="price_tag",
           note="11.40 a length · 4.65 a bag · 688.50 in all",
           noteAr="١١٫٤٠ للقضيب · ٤٫٦٥ للكيس · ٦٨٨٫٥٠ إجمالاً"),
     "Why give the rate as well as the total?",
     "لماذا تعطي السعر الإفرادي مع المجموع؟",
     ["Because he will change the quantity, and then he can do the sum "
      "himself.",
      "Because totals look large."],
     0, 5,
     "Customers always change the quantity. A rate survives that; a total "
     "does not.",
     "الزبائن يغيّرون الكمية دائماً. السعر الإفرادي ينجو من ذلك، والمجموع لا.",
     "money_part", True),

    (None,
     "Give the quotation a number. Why?",
     "أعطِ عرض السعر رقماً. لماذا؟",
     ["So both of you can name this exact price later.",
      "So it looks official."],
     0, 4,
     "QT-3318 is how he confirms, and how you find it in three weeks.",
     "QT-3318 هي كيف يؤكد، وكيف تجده أنت بعد ثلاثة أسابيع.",
     "ref_line", True),

    (teach("Paragraph 3 answers the two questions directly, and names what "
           "is NOT included.",
           "الفقرة الثالثة تجيب السؤالين مباشرة وتسمّي ما ليس مشمولاً.",
           icon="approve",
           note="Delivery is included. Unloading is not. Valid until 31 "
                "May.",
           noteAr="التسليم مشمول. والتفريغ ليس مشمولاً. صالح حتى ٣١ أيار."),
     "Which line prevents an argument at the site?",
     "أي سطر يمنع الجدال في الورشة؟",
     ["Delivery is included.", "Unloading is not."],
     1, 5,
     "Nobody argues about what you promised. They argue about what you left "
     "out.",
     "لا أحد يجادل فيما وعدت به، بل فيما أغفلته.",
     "crane", True),

    (None,
     "How should the price limit be written?",
     "كيف يُكتب حد صلاحية السعر؟",
     ["The price is valid until 31 May.",
      "The price is valid for a short period."],
     0, 4,
     "A date. A short period is a quarrel waiting for a calendar.",
     "تاريخ. أما «فترة قصيرة» فخصام ينتظر رزنامة.",
     "due_date", True),

    (teach("Paragraph 4 says what happens next, and what you need from him.",
           "الفقرة الرابعة تقول ماذا يحدث تالياً وما تحتاجه منه.",
           icon="handshake",
           note="Please confirm in writing and we will deliver two working "
                "days later.",
           noteAr="أرجو التأكيد كتابةً وسنسلّم بعد يومي عمل."),
     "Why ask for confirmation IN WRITING?",
     "لماذا تطلب التأكيد كتابةً؟",
     ["Because a telephone yes cannot be found again in June.",
      "Because it is the rule."],
     0, 5,
     "The lead time starts from a document, not from a conversation.",
     "مهلة التوريد تبدأ من وثيقة لا من محادثة.",
     "email_confirm", True),

    (None,
     "From which day do the two working days count?",
     "من أي يوم يُعدّ يوما العمل؟",
     ["from today", "from his written confirmation"], 1, 5,
     "From the confirmation. Say so, or he will count from the enquiry.",
     "من التأكيد. قل ذلك، وإلا عدّ هو من الاستفسار.",
     "calendar2", True),

    (teach("Check it against his questions, one by one, before you send.",
           "راجعه أمام أسئلته واحداً واحداً قبل الإرسال.",
           icon="match_docs",
           note="three questions asked → three answers found",
           noteAr="ثلاثة أسئلة طُرحت ← ثلاثة أجوبة وُجدت"),
     "He asked three questions and you answered two. What do you do?",
     "طرح ثلاثة أسئلة وأجبت اثنين. ماذا تفعل؟",
     ["Send it; he will ask again.",
      "Find the third question and answer it before you send."],
     1, 5,
     "The salesman in Audio 4 lost an order over exactly this.",
     "خسر البائع في التسجيل الرابع طلبية بسبب هذا بالضبط.",
     "agenda", True),

    (None,
     "Find the mistake: “You asked me where is the site.”",
     "جد الخطأ: «You asked me where is the site».",
     ["You asked me where the site was.",
      "You asked me where was the site."],
     0, 4,
     "No inversion in a reported question.",
     "لا قلب في السؤال المنقول.",
     "no_edit", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="his request repeated · a quotation number · a rate and a "
                "total · what is included · what is not · a valid-until "
                "date",
           noteAr="طلبه مكرراً · رقم عرض · سعر ومجموع · ما هو مشمول · وما "
                  "ليس · وتاريخ الصلاحية"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I answered every question he asked.",
      "I named what is not included.",
      "I said we are the cheapest in Damascus."],
     2, 5,
     "Audio 4 settles that one: the dearer quotation won.",
     "التسجيل الرابع يحسم ذلك: العرض الأغلى هو من فاز.",
     "price_gap", True),
])

LESSON = common.quiz(
    unit=common.UNIT[7], number="Writing",
    title="Building a quotation that answers",
    titleAr="بناء عرض سعر يجيب",
    setting="Lesson 6 of the unit · the model quotation assembled one "
            "paragraph at a time",
    settingAr="الدرس السادس من الوحدة · بناء عرض السعر النموذجي فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("The read-back, moved onto paper",
          "إعادة القراءة منقولة إلى الورق", "log_list"),
         ("A rate and a total, and why you need both",
          "سعر ومجموع ولماذا تحتاج كليهما", "price_tag"),
         ("What is included, and the line about what is not",
          "ما هو مشمول والسطر عمّا ليس مشمولاً", "approve"),
         ("Confirmation in writing, and the day the clock starts",
          "التأكيد كتابةً واليوم الذي يبدأ منه العدّ", "calendar2")],
        "A quotation is not a price. It is an answer to every question he "
        "asked, with a price inside it.",
        "عرض السعر ليس سعراً، بل جواب على كل سؤال طرحه، وفي داخله سعر."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("a quotation", "a written price for a named quantity", "عرض سعر",
          "سعر خطي لكمية محددة", "price_tag"),
         ("a rate", "the price of one unit", "سعر إفرادي",
          "سعر الوحدة الواحدة", "money_part"),
         ("valid until", "the last day this price stands", "صالح حتى",
          "آخر يوم يصمد فيه هذا السعر", "due_date"),
         ("to confirm", "to say in writing that it is agreed", "يؤكد",
          "يقول كتابةً إنه متفق عليه", "email_confirm"),
         ("unloading", "taking the goods off the lorry", "تفريغ",
          "إنزال البضاعة عن الشاحنة", "crane")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Repeat what he asked, give a rate and a total, name what is "
        "included and what is not, put a date on the price, and ask for "
        "written confirmation. Then count his questions against your "
        "answers.",
        "كرر ما سأل، وأعطِ سعراً إفرادياً ومجموعاً، وسمِّ ما هو مشمول وما "
        "ليس، وضع تاريخاً على السعر، واطلب تأكيداً كتابياً. ثم عُدّ أسئلته "
        "مقابل أجوبتك.",
        "match_docs"),
    discussion=common.talk(
        "Write the quotation for the last enquiry you took. Then count: how "
        "many questions did he ask, and how many did you answer?",
        "اكتب عرض السعر لآخر استفسار تلقيته. ثم عُدّ: كم سؤالاً طرح، وكم "
        "أجبت؟",
        headline="Now write it", headlineAr="اكتبه الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u7write")
