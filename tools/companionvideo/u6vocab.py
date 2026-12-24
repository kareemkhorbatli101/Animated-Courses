# -*- coding: utf-8 -*-
"""Companion Unit 6, Vocabulary practice — goods, counts and claims."""
import common
from common import teach

Q = common.blocks([
    (teach("A DELIVERY NOTE is the paper the driver brings, and wants "
           "signed. Your signature is the whole point of his visit.",
           "إشعار التسليم ورقة يحضرها السائق ويريد توقيعها، وتوقيعك هو غاية "
           "زيارته كلها.",
           icon="invoice",
           note="sign it and the count becomes agreed",
           noteAr="وقّعه فيصبح العدد متفقاً عليه"),
     "What does your signature on a delivery note mean?",
     "ماذا يعني توقيعك على إشعار التسليم؟",
     ["that the lorry arrived",
      "that you agree the count written on it"],
     1, 5,
     "You are agreeing the number, which is why the number must be yours.",
     "أنت توافق على الرقم، ولهذا يجب أن يكون الرقم رقمك أنت.",
     "handwritten", True),

    (teach("A BATCH is all the goods made at one time, with one number. It "
           "is the only thing that truly identifies steel.",
           "الدفعة كل البضاعة المصنوعة في وقت واحد برقم واحد، وهي الشيء "
           "الوحيد الذي يعرّف الحديد حقاً.",
           icon="suffix_tag",
           note="H-2219 and H-2220 look identical and are not",
           noteAr="H-2219 و H-2220 تبدوان متطابقتين وليستا كذلك"),
     "Two pallets of bar look the same. How do you tell them apart?",
     "منصتا حديد تبدوان متطابقتين. كيف تميّزهما؟",
     ["by looking carefully", "by the batch number on the label"],
     1, 4,
     "Steel does not announce its size. The label does.",
     "الحديد لا يعلن قياسه، بل البطاقة.",
     "steel", True),

    (teach("A SPECIFICATION is the exact description of what we want. A "
           "noun alone is not a specification.",
           "المواصفة هي الوصف الدقيق لما نريد، والاسم وحده ليس مواصفة.",
           icon="match_docs",
           note="bar → 16-millimetre bar, batch H-2220",
           noteAr="حديد ← حديد ١٦ ملم، دفعة H-2220"),
     "Which of these is a specification?",
     "أي من هذه مواصفة؟",
     ["steel bar", "16-millimetre bar, batch H-2220"], 1, 4,
     "A size and a batch. The first one describes half a depot.",
     "قياس ودفعة. أما الأولى فتصف نصف المستودع.",
     "steel", True),

    (teach("A SHORTAGE is fewer goods than the paper says. DAMAGED is "
           "broken, bent or torn. They are different claims.",
           "النقص بضاعة أقل مما تقوله الورقة، والتالف هو المكسور أو المثني "
           "أو الممزق، وهما مطالبتان مختلفتان.",
           icon="variance",
           note="38 instead of 40 → shortage · bent bar → damaged",
           noteAr="٣٨ بدل ٤٠ ← نقص · حديد مثني ← تالف"),
     "Forty were ordered and thirty-eight arrived, all in good condition. "
     "That is…",
     "طُلب أربعون ووصل ثمانية وثلاثون، كلها سليمة. هذا…",
     ["damage", "a shortage"], 1, 4,
     "A shortage. Nothing is broken; two are simply not there.",
     "نقص. لا شيء مكسور، بل اثنان غير موجودين ببساطة.",
     "variance", True),

    (teach("To REJECT is to refuse goods and send them back. It is not the "
           "same as making a claim.",
           "to reject أن ترفض البضاعة وتعيدها، وليس هذا كتقديم مطالبة.",
           icon="hold_back",
           note="reject at the gate · claim afterwards",
           noteAr="الرفض عند البوابة · والمطالبة بعد ذلك"),
     "Wrong size, and the lorry is still at the gate. The strongest action "
     "is…",
     "القياس خطأ والشاحنة ما زالت عند البوابة. أقوى إجراء هو…",
     ["sign it and claim later", "reject it now"], 1, 5,
     "Once you sign and unload, you are arguing. While the lorry is there, "
     "you are deciding.",
     "ما إن توقّع وتفرّغ حتى تصير تجادل. وما دامت الشاحنة هناك فأنت تقرر.",
     "lorry", True),

    (teach("A DIFFERENCE is a number that does not agree, yet. A LOSS is a "
           "thing you have stopped looking for.",
           "الفرق رقم لا يتطابق بعد، والخسارة شيء توقفت عن البحث عنه.",
           icon="ledger",
           note="six bags: a difference on Monday, a loss in June",
           noteAr="ستة أكياس: فرق يوم الاثنين، وخسارة في حزيران"),
     "Six bags of cement are unaccounted for today. Record it as…",
     "ستة أكياس إسمنت غير محسوبة اليوم. سجّلها…",
     ["a loss", "a difference"], 1, 4,
     "A difference. Calling it a loss closes the search.",
     "فرقاً. فتسميتها خسارة تغلق البحث.",
     "variance", True),

    (teach("To INSPECT is to look at carefully and officially. To RECORD is "
           "to write down so it can be found again.",
           "to inspect الفحص الدقيق الرسمي، و to record الكتابة ليُعثر على "
           "الأمر لاحقاً.",
           icon="inspect",
           note="an inspection nobody recorded did not happen",
           noteAr="تفتيش لم يسجّله أحد لم يحدث"),
     "You counted carefully but wrote nothing. In three weeks you have…",
     "عددت بدقة ولم تكتب شيئاً. بعد ثلاثة أسابيع لديك…",
     ["a strong claim", "a memory"], 1, 5,
     "A memory, against a paper. The paper wins.",
     "ذكرى في مواجهة ورقة. والورقة تفوز.",
     "ledger", True),

    (teach("STOCK is the goods a company is holding. A QUANTITY is how many "
           "or how much.",
           "المخزون هو البضاعة التي تحتفظ بها الشركة، والكمية هي كم عدداً أو "
           "كم مقداراً.",
           icon="crate",
           note="stock on the floor · quantity on the screen",
           noteAr="المخزون على الأرض · والكمية على الشاشة"),
     "The screen says 406 and the floor says 400. Which is the stock?",
     "الشاشة تقول ٤٠٦ والأرض تقول ٤٠٠. أيهما المخزون؟",
     ["406, because the system knows", "400, because that is what is there"],
     1, 5,
     "Stock is what you can touch. The other number is a claim about it.",
     "المخزون ما تستطيع لمسه. أما الرقم الآخر فادعاء عنه.",
     "ledger", True),

    (teach("Now the claim itself. A CLAIM is a written demand for what is "
           "missing or wrong.",
           "والآن المطالبة نفسها: طلب خطي بما ينقص أو بما هو خاطئ.",
           icon="credit_note",
           note="the size, the pallet, the batch, the count, the signature",
           noteAr="القياس والمنصة والدفعة والعدد والتوقيع"),
     "Which claim gets paid faster?",
     "أي مطالبة تُدفع أسرع؟",
     ["Some of the steel was damaged.",
      "The 16-millimetre bar on pallets 3 and 4, batch H-2220: 38 received "
      "against 40 ordered."],
     1, 5,
     "Five facts a supplier can check without telephoning you.",
     "خمس حقائق يستطيع المورّد التحقق منها دون أن يتصل بك.",
     "match_docs", True),

    (None,
     "How long did the vague claim take to settle?",
     "كم استغرقت تسوية المطالبة الغامضة؟",
     ["one week", "two months"], 1, 5,
     "Two months of argument, against one week for the precise one.",
     "شهران من الجدال، مقابل أسبوع للمطالبة الدقيقة.",
     "clock_late", True),

    (teach("A PICKING SLIP tells the store man what to collect. If the size "
           "is not on it, the size will not arrive.",
           "قسيمة التجهيز تخبر أمين المستودع بما يجمعه. وإن لم يكن القياس "
           "عليها فلن يصل القياس.",
           icon="log_list",
           note="order → picking slip → delivery note: the size must be on "
                "all three",
           noteAr="طلبية ← قسيمة تجهيز ← إشعار تسليم: القياس على الثلاث"),
     "The size is on the order only. What will the picker take?",
     "القياس على الطلبية وحدها. ماذا سيأخذ المجهّز؟",
     ["the right pallet", "the nearest pallet"], 1, 5,
     "The nearest, which is what anybody does when nobody told him "
     "otherwise.",
     "الأقرب، وهو ما يفعله أي أحد حين لا يخبره أحد بغير ذلك.",
     "crate", True),

    (teach("One rule to take away: make the noun carry the specification.",
           "قاعدة واحدة تأخذها معك: اجعل الاسم يحمل المواصفة.",
           icon="suffix_tag",
           note="never write bar · always write 16 mm bar, batch H-2220",
           noteAr="لا تكتب «حديد» أبداً · اكتب دائماً حديد ١٦ ملم، دفعة "
                  "H-2220"),
     "Where should the specification appear?",
     "أين ينبغي أن تظهر المواصفة؟",
     ["on the order, because that is where it is decided",
      "on every paper the goods travel on"],
     1, 5,
     "Nine times bar and once sixteen is how 80 wrong lengths leave a "
     "depot.",
     "تسع مرات «حديد» ومرة «ستة عشر» هي كيف يغادر ثمانون قضيباً خاطئاً "
     "مستودعاً.",
     "three_docs", True),
])

LESSON = common.quiz(
    unit=common.UNIT[6], number="Vocabulary practice",
    title="Goods, counts and claims",
    titleAr="البضاعة والعدّ والمطالبات",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Delivery notes, batches and specifications",
          "إشعارات التسليم والدفعات والمواصفات", "invoice"),
         ("Shortage, damage and rejection — three different letters",
          "النقص والتلف والرفض: ثلاث رسائل مختلفة", "variance"),
         ("Difference and loss, and why the word matters",
          "الفرق والخسارة ولماذا تهم الكلمة", "ledger"),
         ("What makes a claim get paid in a week",
          "ما يجعل المطالبة تُدفع في أسبوع", "match_docs")],
        "Every word in this lesson is something you write on a paper at a "
        "gate, with a driver waiting and an engine running.",
        "كل كلمة في هذه الحصة شيء تكتبه على ورقة عند بوابة، وسائق ينتظر "
        "ومحرك يدور."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("a delivery note", "the paper the driver brings, and wants signed",
          "إشعار تسليم", "الورقة التي يحضرها السائق ويريد توقيعها",
          "invoice"),
         ("a batch", "all the goods made at one time, with one number",
          "دفعة", "كل البضاعة المصنوعة في وقت واحد برقم واحد", "suffix_tag"),
         ("a specification", "the exact description of what we want",
          "مواصفة", "الوصف الدقيق لما نريده", "match_docs"),
         ("a shortage", "fewer goods than the paper says", "نقص",
          "بضاعة أقل مما تقوله الورقة", "variance"),
         ("damaged", "broken, bent or torn", "تالف",
          "مكسور أو مثني أو ممزق", "invoice_bad"),
         ("to reject", "to refuse goods and send them back", "يرفض",
          "يرفض البضاعة ويعيدها", "hold_back"),
         ("a claim", "a written demand for what is missing or wrong",
          "مطالبة", "طلب خطي بما ينقص أو بما هو خاطئ", "credit_note"),
         ("stock", "the goods a company is holding", "مخزون",
          "البضاعة التي تحتفظ بها الشركة", "crate")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Never write a bare noun on a paper that goods travel on. Size, "
        "batch, pallet and count, on every sheet, and your claims get paid "
        "in a week instead of two months.",
        "لا تكتب اسماً مجرداً أبداً على ورقة تسافر عليها البضاعة. القياس "
        "والدفعة والمنصة والعدد على كل ورقة، فتُدفع مطالباتك في أسبوع بدل "
        "شهرين.",
        "suffix_tag"),
    discussion=common.talk(
        "Find a delivery note signed at your depot last week. Count how "
        "many times the bare noun appears on it, and how many times the "
        "specification does.",
        "جد إشعار تسليم وُقّع في مستودعك الأسبوع الماضي. عُدّ كم مرة يرد فيه "
        "الاسم المجرد وكم مرة ترد المواصفة.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u6vocab")
