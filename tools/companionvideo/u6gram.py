# -*- coding: utf-8 -*-
"""Companion Unit 6, Grammar — who, which, that, where."""
import common
from common import teach

Q = common.blocks([
    (teach("WHO joins a person to the thing that identifies him.",
           "who تربط الشخص بما يعرّفه.",
           icon="role_card",
           note="The man who signs is the man who counted.",
           noteAr="الرجل الذي يوقّع هو الرجل الذي عدّ."),
     "Which sentence identifies the man?",
     "أي جملة تعرّف الرجل؟",
     ["The man signed the note.", "The man who counted signed the note."],
     1, 4,
     "Without the WHO half you have a man. With it, you have THAT man.",
     "بدون نصف who لديك رجل. ومعه لديك ذلك الرجل بعينه.",
     "handwritten", True),

    (teach("WHICH does the same work for things.",
           "which تؤدي العمل نفسه للأشياء.",
           icon="crate",
           note="The bar which came on pallet 4.",
           noteAr="الحديد الذي جاء على المنصة الرابعة."),
     "Complete: A note ____ says bar tells me nothing.",
     "أكمل: إشعار ____ يقول «حديد تسليح» لا يخبرني بشيء.",
     ["who", "which"], 1, 4,
     "A note is a thing, so WHICH.",
     "الإشعار شيء، إذاً which.",
     "invoice", True),

    (teach("THAT can replace who or which in a defining clause, and most "
           "people say it.",
           "that تحل محل who أو which في الجملة المعرِّفة، ومعظم الناس "
           "يقولونها.",
           icon="exchange",
           note="The man that signed · the bar that came on pallet 4",
           noteAr="الرجل الذي وقّع · الحديد الذي جاء على المنصة الرابعة"),
     "Which of these is wrong?",
     "أي من هذه خاطئ؟",
     ["the pallets that say H-2220",
      "the pallets which say H-2220",
      "the pallets where say H-2220"],
     2, 5,
     "WHERE is only for places. The other two are both correct.",
     "where للأماكن فقط. أما الاثنتان الأخريان فصحيحتان.",
     "no_edit", True),

    (teach("WHERE joins a place to what happens there. Never use it for a "
           "thing or a person.",
           "where تربط المكان بما يحدث فيه، ولا تُستعمل أبداً لشيء أو شخص.",
           icon="shop",
           note="The bay where the cement is stored.",
           noteAr="الممر الذي يُخزَّن فيه الإسمنت."),
     "Complete: The depot ____ we counted them is outside Damascus.",
     "أكمل: المستودع ____ عددناها فيه خارج دمشق.",
     ["which", "where"], 1, 4,
     "A depot is a place, and the clause says what happened there.",
     "المستودع مكان، والجملة تقول ما حدث فيه.",
     "crate", True),

    (teach("The clause comes straight after the noun, with no comma.",
           "تأتي الجملة مباشرة بعد الاسم بلا فاصلة.",
           icon="match_docs",
           note="the two pallets that say H-2220",
           noteAr="المنصتان اللتان تقولان H-2220"),
     "Where does the clause go?",
     "أين تقع الجملة؟",
     ["Count the two pallets, that say H-2220, with me.",
      "Count the two pallets that say H-2220."],
     1, 4,
     "Straight after the noun it identifies, and no comma in a defining "
     "clause.",
     "مباشرة بعد الاسم الذي تعرّفه، وبلا فاصلة في الجملة المعرِّفة.",
     "ref_line", True),

    (teach("Do NOT repeat the noun inside the clause.",
           "لا تكرر الاسم داخل الجملة.",
           icon="duplicate",
           note="Not: the bar which IT came on pallet 4.",
           noteAr="خطأ: the bar which it came on pallet 4."),
     "Find the mistake.",
     "جد الخطأ.",
     ["the delivery which reached us on 14 May",
      "the delivery which it reached us on 14 May"],
     1, 4,
     "WHICH is already the subject. The IT is one word too many.",
     "which هي الفاعل أصلاً، و it كلمة زائدة.",
     "scissors", True),

    (teach("Now the business use. A relative clause turns a vague noun into "
           "a checkable one.",
           "والآن الاستعمال العملي: الجملة الموصولة تحوّل اسماً غامضاً إلى "
           "اسم قابل للتحقق.",
           icon="inspect",
           note="the steel → the 16-millimetre bar which came on pallets 3 "
                "and 4",
           noteAr="الحديد ← حديد ١٦ ملم الذي جاء على المنصتين ٣ و٤"),
     "Which noun can a supplier go and check?",
     "أي اسم يستطيع المورّد الذهاب والتحقق منه؟",
     ["some of the steel",
      "the 16-millimetre bar which came on pallets 3 and 4"],
     1, 5,
     "He can walk to pallet 3. He cannot walk to some of the steel.",
     "يستطيع المشي إلى المنصة الثالثة، ولا يستطيع المشي إلى «بعض الحديد».",
     "match_docs", True),

    (None,
     "Join these: “The driver signed the note. He counted with us.”",
     "اربط: «السائق وقّع الإشعار. هو عدّ معنا».",
     ["The driver, who counted with us, signed the note.",
      "The driver which counted with us signed the note."],
     0, 5,
     "A person takes WHO. Here the commas are right, because there is only "
     "one driver.",
     "الشخص يأخذ who. والفاصلتان هنا صحيحتان لأن السائق واحد لا غير.",
     "role_card", True),

    (teach("Two clauses can sit in one sentence, each after its own noun.",
           "يمكن أن تجتمع جملتان في عبارة واحدة، كل منهما بعد اسمها.",
           icon="split",
           note="the bar which came on pallet 4, counted by the man who "
                "signed",
           noteAr="الحديد الذي جاء على المنصة ٤، وعدّه الرجل الذي وقّع"),
     "How many nouns are identified in that sentence?",
     "كم اسماً عُرِّف في تلك الجملة؟",
     ["one", "two"], 1, 5,
     "The bar, by WHICH; the man, by WHO.",
     "الحديد بـ which، والرجل بـ who.",
     "match_docs", True),

    (None,
     "Complete: the delivery note ____ reached our depot on 14 May",
     "أكمل: إشعار التسليم ____ وصل مستودعنا في ١٤ أيار",
     ["who", "which"], 1, 4,
     "A note is a thing. WHICH, or THAT.",
     "الإشعار شيء، إذاً which أو that.",
     "invoice", True),

    (None,
     "Complete: the bay ____ the cement is stored",
     "أكمل: الممر ____ يُخزَّن فيه الإسمنت",
     ["which", "where"], 1, 4,
     "A bay is a place, and we are saying what happens in it.",
     "الممر مكان، ونحن نقول ما يحدث فيه.",
     "cement", True),

    (teach("One last test. If you take the clause away and the sentence "
           "still names the right thing, you did not need it.",
           "اختبار أخير: إن حذفت الجملة وظلت العبارة تسمّي الشيء الصحيح، فلم "
           "تكن بحاجة إليها.",
           icon="scissors",
           note="the man who signed  ·  Mr. Tarek, who signed",
           noteAr="الرجل الذي وقّع · السيد طارق الذي وقّع"),
     "Which clause is NOT needed to identify the person?",
     "أي جملة ليست ضرورية لتعريف الشخص؟",
     ["the man who signed", "Mr. Tarek, who signed"],
     1, 5,
     "A name already identifies him, so that clause only adds information — "
     "and takes commas.",
     "الاسم يعرّفه أصلاً، فتلك الجملة تضيف معلومة فقط — وتأخذ فاصلتين.",
     "role_card", True),
])

LESSON = common.quiz(
    unit=common.UNIT[6], number="Grammar",
    title="who, which, that, where",
    titleAr="who و which و that و where",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("WHO for people, WHICH for things",
          "who للأشخاص و which للأشياء", "role_card"),
         ("THAT, which replaces either",
          "that التي تحل محل أي منهما", "exchange"),
         ("WHERE, and the one thing it may never do",
          "where وما لا يجوز لها أبداً", "shop"),
         ("How a clause turns a claim into a payable one",
          "كيف تحوّل الجملة المطالبة إلى مطالبة تُدفع", "match_docs")],
        "A relative clause is not decoration. It is the difference between "
        "some of the steel and a pallet a supplier can walk to.",
        "الجملة الموصولة ليست زينة، بل الفرق بين «بعض الحديد» ومنصة يستطيع "
        "المورّد المشي إليها."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("a clause", "a group of words with a verb in it", "جملة فرعية",
          "مجموعة كلمات فيها فعل", "log_list"),
         ("to define", "to say exactly which one", "يعرّف",
          "يحدد أيها بالضبط", "match_docs"),
         ("a noun", "the word that names the thing", "اسم",
          "الكلمة التي تسمّي الشيء", "suffix_tag"),
         ("to identify", "to show which one you mean", "يحدد هوية",
          "يبيّن أيها تقصد", "role_card"),
         ("to omit", "to leave out", "يحذف", "يترك خارجاً", "scissors")]),
    quiz=Q,
    takeaway=common.takeaway(
        "WHO for a person, WHICH for a thing, THAT for either, WHERE for a "
        "place and nothing else. Put it straight after the noun, and never "
        "repeat the noun inside it.",
        "who للشخص، و which للشيء، و that لأيهما، و where للمكان لا غير. "
        "ضعها مباشرة بعد الاسم، ولا تكرر الاسم داخلها أبداً.",
        "match_docs"),
    discussion=common.talk(
        "Take one vague noun from a paper on your desk — the goods, the "
        "delivery, the problem — and add a clause that makes it checkable.",
        "خذ اسماً غامضاً من ورقة على مكتبك — البضاعة، التسليمة، المشكلة — "
        "وأضف جملة تجعله قابلاً للتحقق.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u6gram")
