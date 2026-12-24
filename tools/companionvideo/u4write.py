# -*- coding: utf-8 -*-
"""Companion Unit 4, Writing scaffolding — an instruction to the bank."""
import common
from common import teach

Q = common.blocks([
    (teach("An instruction to a bank is not a request. It says what to do, "
           "what it is for, and when it must land.",
           "التعليمات إلى المصرف ليست رجاءً: تقول ماذا يُفعل، ولماذا، ومتى "
           "يجب أن يصل.",
           icon="bank_send",
           note="attached · what it is · when it must arrive · how to reach "
                "you",
           noteAr="مرفق · ما هو · متى يجب أن يصل · كيف يصلون إليك"),
     "How does it open?",
     "كيف تُفتتح؟",
     ["By explaining why the order was placed.",
      "By naming the amount and the order it belongs to."],
     1, 4,
     "The clerk needs the number and the reference before anything else.",
     "يحتاج الموظف الرقم والمرجع قبل أي شيء آخر.",
     "ref_line", True),

    (teach("Paragraph 1: the amount, in words and figures, and the "
           "reference it belongs to.",
           "الفقرة الأولى: المبلغ كتابةً ورقماً، والمرجع الذي يخصه.",
           icon="money_ready",
           note="forty-two thousand US dollars · the balance on BK-2291",
           noteAr="اثنان وأربعون ألف دولار · رصيد الطلبية BK-2291"),
     "Which opening is better?",
     "أي افتتاح أفضل؟",
     ["Please find attached our transfer instruction for forty-two thousand "
      "US dollars. This is the balance on order BK-2291.",
      "Please find attached a transfer we would like you to make for us."],
     0, 5,
     "An amount and a reference. The second sentence makes the clerk "
     "telephone you.",
     "مبلغ ومرجع. أما الجملة الثانية فتجعل الموظف يتصل بك.",
     "ref_line", True),

    (teach("Paragraph 2: why the date matters. Give the bank the reason, "
           "not only the deadline.",
           "الفقرة الثانية: لماذا يهم التاريخ. أعطِ المصرف السبب لا الموعد "
           "وحده.",
           icon="crane",
           note="He is loading on Tuesday, so it must reach him on Monday.",
           noteAr="هو يحمّل يوم الثلاثاء، فيجب أن يصله يوم الاثنين."),
     "Which gives the bank something it can act on?",
     "أيهما يعطي المصرف ما يستطيع التصرف بناءً عليه؟",
     ["Please treat this as urgent.",
      "He is loading on Tuesday, so the payment must reach him on Monday "
      "at the latest."],
     1, 5,
     "Urgent means nothing. A loading date and a Monday mean something.",
     "«عاجل» لا تعني شيئاً. أما تاريخ التحميل ويوم الاثنين فيعنيان شيئاً.",
     "due_date", True),

    (None,
     "Which future form does the supplier's half take?",
     "أي صيغة مستقبل يأخذها نصف المورّد؟",
     ["The supplier will release the goods when he feels able.",
      "The supplier is going to release the goods as soon as the money "
      "arrives."],
     1, 5,
     "GOING TO: it was agreed before this letter was written.",
     "going to: اتُّفق عليه قبل كتابة هذه الرسالة.",
     "padlock_open", True),

    (teach("Paragraph 3: your own arrangement. The present continuous, "
           "because the branch is expecting you.",
           "الفقرة الثالثة: ترتيبك أنت، بالمضارع المستمر لأن الفرع ينتظرك.",
           icon="schedule",
           note="I am bringing the signed original on Wednesday at eleven.",
           noteAr="أحضر الأصل الموقّع يوم الأربعاء في الحادية عشرة."),
     "Which is right for a visit that is already arranged?",
     "أيها صحيح لزيارة مرتَّبة أصلاً؟",
     ["I will bring the signed original on Wednesday at eleven.",
      "I am bringing the signed original on Wednesday at eleven."],
     1, 4,
     "Somebody at the branch expects him. Present continuous.",
     "أحدهم في الفرع ينتظره. فالمضارع المستمر.",
     "meeting_table", True),

    (None,
     "And the next sentence: “I ____ ask for you at the counter.”",
     "والجملة التالية: «____ أسأل عنك عند الشباك.»",
     ["will", "am"], 0, 4,
     "A promise made in the letter itself — WILL.",
     "وعد يُقطع في الرسالة نفسها — will.",
     "handshake", True),

    (teach("Paragraph 4: what to do if something is wrong. Choose the fast "
           "route and say so.",
           "الفقرة الرابعة: ماذا يفعلون إن كان هناك خطأ. اختر الطريق الأسرع "
           "وقله.",
           icon="phone_call",
           note="telephone me rather than send it back · I will correct it "
                "the same hour",
           noteAr="اتصلوا بي بدل إعادتها · سأصححها في الساعة نفسها"),
     "Why ask them to telephone instead of returning the form?",
     "لماذا تطلب منهم الاتصال بدل إعادة الاستمارة؟",
     ["Because returning it costs two days you do not have.",
      "Because telephoning is more polite."],
     0, 5,
     "A returned form goes back into a tray. A telephone call is answered "
     "in a minute.",
     "الاستمارة المعادة تعود إلى درج. أما المكالمة فيُجاب عليها في دقيقة.",
     "clock_fast", True),

    (None,
     "Which promise makes the telephone call worth making?",
     "أي وعد يجعل المكالمة تستحق؟",
     ["I will look at it when I can.",
      "I will correct it the same hour."],
     1, 5,
     "A named speed. The clerk now knows what calling buys her.",
     "سرعة محددة. فيعرف الموظف ماذا يجني من الاتصال.",
     "rush", True),

    (teach("Put a telephone number in the letter itself, not only in the "
           "signature.",
           "ضع رقم الهاتف في متن الرسالة لا في التوقيع وحده.",
           icon="role_card",
           note="please telephone me on 0944 112 330",
           noteAr="أرجو الاتصال بي على ٣٣٠ ١١٢ ٠٩٤٤"),
     "Why repeat the number inside the paragraph?",
     "لماذا تكرر الرقم داخل الفقرة؟",
     ["To fill space.",
      "Because the person reading that line is the person who must dial "
      "it."],
     1, 4,
     "Put the number where the instruction is, not at the bottom of the "
     "page.",
     "ضع الرقم حيث التعليمة، لا في أسفل الصفحة.",
     "phone_call", True),

    (teach("Check the three futures before you send. Each paragraph uses a "
           "different one, and each is right.",
           "تحقق من الأزمنة الثلاثة قبل الإرسال: كل فقرة تستخدم واحداً، وكلها "
           "صحيحة.",
           icon="two_clocks",
           note="is going to release · am bringing · will correct",
           noteAr="is going to release · am bringing · will correct"),
     "Which pairing is wrong?",
     "أي اقتران خاطئ؟",
     ["an arrangement → present continuous",
      "a decision made as you write → going to",
      "something agreed earlier → going to"],
     1, 5,
     "A decision made as you write takes WILL, not going to.",
     "القرار الذي يُتخذ أثناء الكتابة يأخذ will لا going to.",
     "no_edit", True),

    (None,
     "Find the mistake: “I come to your branch on Wednesday at eleven.”",
     "جد الخطأ: «I come to your branch on Wednesday at eleven».",
     ["I am coming to your branch on Wednesday at eleven.",
      "I came to your branch on Wednesday at eleven."],
     0, 4,
     "The present simple is only for timetables, never for your own plans.",
     "المضارع البسيط للجداول فقط، لا لخططك أنت.",
     "no_edit", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="amount in words · a reference · the date it must land · "
                "the reason · a telephone number · 70–100 words",
           noteAr="المبلغ كتابةً · مرجع · تاريخ الوصول · السبب · رقم هاتف · "
                  "٧٠–١٠٠ كلمة"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I gave the amount in words and figures.",
      "I said when the money must arrive.",
      "I apologised for the short notice."],
     2, 5,
     "The bank is being instructed, not asked for a favour.",
     "المصرف يتلقى تعليمات لا يُطلب منه معروف.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[4], number="Writing",
    title="Building an instruction to the bank",
    titleAr="بناء تعليمات إلى المصرف",
    setting="Lesson 6 of the unit · the model instruction assembled one "
            "paragraph at a time",
    settingAr="الدرس السادس من الوحدة · بناء التعليمات النموذجية فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("The amount and the reference, before anything else",
          "المبلغ والمرجع قبل أي شيء", "ref_line"),
         ("Why the bank needs the loading date",
          "لماذا يحتاج المصرف تاريخ التحميل", "crane"),
         ("All three futures, one per paragraph",
          "الأزمنة المستقبلية الثلاثة، واحد لكل فقرة", "two_clocks"),
         ("The sentence that saves two days",
          "الجملة التي توفّر يومين", "phone_call")],
        "The bank does not know why Monday matters. Four lines, and it does.",
        "المصرف لا يعرف لماذا يهم الاثنين. أربعة أسطر، فيعرف."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("an instruction", "a letter telling somebody what to do",
          "تعليمات", "رسالة تخبر أحدهم بما يفعل", "log_list"),
         ("a reference", "the number that identifies the order", "مرجع",
          "الرقم الذي يُعرّف الطلبية", "ref_line"),
         ("the original", "the signed paper, not a copy", "الأصل",
          "الورقة الموقّعة لا نسخة عنها", "handwritten"),
         ("a branch", "one office of a bank", "فرع",
          "مكتب واحد من مكاتب المصرف", "bank_send"),
         ("at the latest", "not after this day", "على أبعد تقدير",
          "ليس بعد هذا اليوم", "due_date")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Give the amount, the reference, the day it must land and the "
        "reason it must land then. Then tell them how to reach you when "
        "something is wrong — because something will be.",
        "أعطِ المبلغ والمرجع ويوم الوصول وسببه. ثم قل لهم كيف يصلون إليك حين "
        "يقع خطأ ما — فالخطأ سيقع.",
        "bank_send"),
    discussion=common.talk(
        "Write the instruction for a payment your company is making this "
        "week. Then read only your second paragraph aloud and ask: could a "
        "stranger tell why the date matters?",
        "اكتب تعليمات دفعة تسددها شركتك هذا الأسبوع. ثم اقرأ فقرتك الثانية "
        "وحدها بصوت عالٍ واسأل: هل يفهم غريب لماذا يهم التاريخ؟",
        headline="Now write it", headlineAr="اكتبها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u4write")
