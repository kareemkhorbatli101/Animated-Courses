# -*- coding: utf-8 -*-
"""Companion Unit 8, Writing scaffolding — a second reminder."""
import common
from common import teach

Q = common.blocks([
    (teach("A second reminder opens with the first one. Date, invoice, "
           "amount, due date.",
           "التذكير الثاني يفتتح بالأول: التاريخ والفاتورة والمبلغ وتاريخ "
           "الاستحقاق.",
           icon="reminder",
           note="I wrote to you on 2 June about invoice 4417, for 688.50, "
                "due on 14 May.",
           noteAr="كتبت إليكم في ٢ حزيران بشأن الفاتورة ٤٤١٧ بمبلغ ٦٨٨٫٥٠، "
                  "المستحقة في ١٤ أيار."),
     "Why name the first letter?",
     "لماذا تسمّي الرسالة الأولى؟",
     ["To make him feel guilty.",
      "Because it shows this is the second time, without saying so."],
     1, 5,
     "A date does the accusing for you, and does it politely.",
     "التاريخ يتولى الاتهام عنك، ويفعله بأدب.",
     "ref_line", True),

    (teach("Then one short sentence of fact, in the passive.",
           "ثم جملة واقعية قصيرة بالمبني للمجهول.",
           icon="no_name",
           note="The payment has not reached us.",
           noteAr="لم تصلنا الدفعة."),
     "Which is better?",
     "أيهما أفضل؟",
     ["You have not paid it.", "The payment has not reached us."],
     1, 4,
     "The second states the same fact and accuses nobody.",
     "الثانية تذكر الواقعة نفسها ولا تتهم أحداً.",
     "empty_account", True),

    (teach("Paragraph 2 offers the excuse, with MAY. Give him a way out "
           "that costs him nothing.",
           "الفقرة الثانية تقدّم العذر بـ may، وتعطيه مخرجاً لا يكلفه شيئاً.",
           icon="question",
           note="You may have sent it already, and our two banks may simply "
                "have crossed.",
           noteAr="قد تكون أرسلتها أصلاً، وقد يكون مصرفانا تقاطعا فحسب."),
     "Which sentence belongs in paragraph 2?",
     "أي جملة تنتمي إلى الفقرة الثانية؟",
     ["You may have sent it already.",
      "We have waited long enough for this."],
     0, 4,
     "MAY have sent — nobody's fault, and he can answer in one line.",
     "may have sent — لا ذنب لأحد، ويستطيع الرد بسطر واحد.",
     "swift", True),

    (None,
     "Then tell him exactly how to close it. Which?",
     "ثم قل له بالضبط كيف يُغلقها. أيها؟",
     ["Please send me the transfer reference and I will close the matter "
      "today.",
      "Please confirm the position."],
     0, 5,
     "A reference is one line for him and an answer for you.",
     "المرجع سطر واحد له وجواب لك.",
     "ref_line", True),

    (teach("Paragraph 3 is the advice, with SHOULD, and one fact about the "
           "limit.",
           "الفقرة الثالثة هي النصيحة بـ should، وواقعة واحدة عن السقف.",
           icon="scale_fair",
           note="If it has not gone, it should be sent this week.",
           noteAr="إن لم تكن قد أُرسلت، فينبغي إرسالها هذا الأسبوع."),
     "Which gives advice without an order?",
     "أيها ينصح بلا أمر؟",
     ["It must be sent this week.", "It should be sent this week."],
     1, 4,
     "SHOULD keeps him a customer while it asks for the money.",
     "should تبقيه زبوناً وهي تطلب المال.",
     "handshake", True),

    (teach("Name the limit as a fact, and the consequence as a preference.",
           "اذكر السقف واقعةً والنتيجة تفضيلاً.",
           icon="hold_back",
           note="Your account is within 200 of its limit, and I would "
                "rather not hold your next order.",
           noteAr="حسابكم ضمن مئتين من سقفه، وأفضّل ألا أحجز طلبيتكم "
                  "التالية."),
     "Which version is stronger?",
     "أي صيغة أقوى؟",
     ["We will stop your next order.",
      "I would rather not hold your next order."],
     1, 5,
     "A threat invites a fight. A preference invites a payment.",
     "التهديد يدعو إلى عراك، والتفضيل يدعو إلى دفع.",
     "lorry", True),

    (None,
     "Why give the figure — within 200 — instead of saying near the limit?",
     "لماذا تعطي الرقم — ضمن مئتين — بدل قول «قرب السقف»؟",
     ["Because he can do the arithmetic and see it himself.",
      "Because figures look serious."],
     0, 5,
     "He can work out that one more invoice stops the lorry. You never have "
     "to say it.",
     "يستطيع أن يحسب أن فاتورة أخرى توقف الشاحنة، فلا تضطر أنت لقولها.",
     "money_part", True),

    (teach("Paragraph 4 asks for an answer by a named day, EITHER WAY.",
           "الفقرة الرابعة تطلب جواباً في يوم محدد، في الحالتين.",
           icon="due_date",
           note="Could you let me know by Thursday either way?",
           noteAr="هل يمكنكم إعلامي بحلول الخميس في الحالتين؟"),
     "Why add “either way”?",
     "لماذا تضيف «في الحالتين»؟",
     ["To be polite.",
      "Because a no is also an answer, and silence is not."],
     1, 5,
     "You are asking for information, not only for money.",
     "أنت تطلب معلومة لا مالاً فحسب.",
     "phone_call", True),

    (teach("Close by separating the claim. One line, and it protects both "
           "files.",
           "اختم بفصل المطالبة: سطر واحد يحمي الملفين.",
           icon="split",
           note="The damaged pallet is a separate matter and I am still "
                "chasing it.",
           noteAr="المنصة التالفة أمر منفصل وما زلت أتابعه."),
     "Why mention the pallet at all?",
     "لماذا تذكر المنصة أصلاً؟",
     ["To show you have not forgotten it, and that it is not a reason to "
      "hold the invoice.",
      "To fill the letter."],
     0, 5,
     "If you leave it out, he will put it in — as a deduction.",
     "إن أغفلتها وضعها هو — حسماً.",
     "deduct", True),

    (None,
     "Find the mistake: “It should to be sent this week.”",
     "جد الخطأ: «It should to be sent this week».",
     ["It should be sent this week.", "It should sent this week."],
     0, 4,
     "No TO after a modal, and BE is needed for the passive.",
     "لا to بعد الفعل الناقص، و be لازمة للمبني للمجهول.",
     "no_edit", True),

    (None,
     "And: “You may sent it already.”",
     "و: «You may sent it already».",
     ["You may have sent it already.", "You may sending it already."],
     0, 4,
     "MAY + HAVE + past participle for the past.",
     "may + have + التصريف الثالث للماضي.",
     "history_good", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="the first letter's date · the invoice and amount · an "
                "excuse offered · one fact about the limit · a day for the "
                "answer · the claim kept separate",
           noteAr="تاريخ الرسالة الأولى · الفاتورة والمبلغ · عذر مقدَّم · "
                  "واقعة عن السقف · يوم للجواب · المطالبة منفصلة"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I offered a possible reason.",
      "I asked for an answer by a named day.",
      "I listed every late payment of the last two years."],
     2, 5,
     "A history lesson is not a reminder. One invoice, one letter.",
     "درس التاريخ ليس تذكيراً. فاتورة واحدة ورسالة واحدة.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[8], number="Writing",
    title="Building a second reminder",
    titleAr="بناء تذكير ثانٍ",
    setting="Lesson 6 of the unit · the model reminder assembled one "
            "paragraph at a time",
    settingAr="الدرس السادس من الوحدة · بناء التذكير النموذجي فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("How the first letter's date does the accusing",
          "كيف يتولى تاريخ الرسالة الأولى الاتهام", "ref_line"),
         ("The excuse you offer before he looks for one",
          "العذر الذي تقدمه قبل أن يبحث عنه", "question"),
         ("Naming the limit as a fact, not a threat",
          "ذكر السقف واقعةً لا تهديداً", "scale_fair"),
         ("Why you ask for an answer either way",
          "لماذا تطلب جواباً في الحالتين", "due_date")],
        "A second reminder has to be firmer than the first and still keep "
        "the customer. Every sentence here does both.",
        "التذكير الثاني يجب أن يكون أحزم من الأول وأن يبقي الزبون. وكل جملة "
        "هنا تفعل الأمرين."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("a reminder", "a letter asking again, politely", "تذكير",
          "رسالة تسأل ثانية بأدب", "reminder"),
         ("a transfer reference", "the number that proves money was sent",
          "مرجع الحوالة", "الرقم الذي يثبت إرسال المال", "ref_line"),
         ("to hold an order", "to stop it until the account is clear",
          "يحجز طلبية", "يوقفها حتى يُسوّى الحساب", "hold_back"),
         ("either way", "whether the answer is yes or no", "في الحالتين",
          "سواء كان الجواب نعم أو لا", "split"),
         ("a separate matter", "a different problem, in a different letter",
          "أمر منفصل", "مشكلة أخرى في رسالة أخرى", "two_docs")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Name the first letter, state the fact without blame, offer the "
        "excuse, give one figure about the limit, ask for an answer by a "
        "day — either way — and keep the claim in its own letter.",
        "سمِّ الرسالة الأولى، واذكر الواقعة بلا لوم، وقدّم العذر، وأعطِ رقماً "
        "واحداً عن السقف، واطلب جواباً في يوم محدد — في الحالتين — وأبقِ "
        "المطالبة في رسالتها.",
        "reminder"),
    discussion=common.talk(
        "Write the second reminder for the oldest line on your statement. "
        "Then read it and ask: does it still sound like a letter to "
        "somebody you want to keep selling to?",
        "اكتب التذكير الثاني لأقدم سطر في كشفك. ثم اقرأه واسأل: هل ما زال "
        "يبدو رسالة إلى شخص تريد الاستمرار في البيع له؟",
        headline="Now write it", headlineAr="اكتبه الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u8write")
