# -*- coding: utf-8 -*-
"""Companion Unit 3, Grammar — first conditional, unless, time clauses."""
import common
from common import teach

Q = common.blocks([
    (teach("The FIRST CONDITIONAL is for a real future. The IF half takes "
           "the present simple. The other half takes WILL.",
           "الشرط الأول لمستقبل حقيقي: نصف if بالمضارع البسيط، والنصف الآخر "
           "بـ will.",
           icon="split",
           note="If you take forty tonnes, I will hold the price.",
           noteAr="إن أخذتم أربعين طناً، سأثبّت السعر."),
     "Which is correct?",
     "أيها صحيح؟",
     ["If you will take forty, I will hold the price.",
      "If you take forty, I will hold the price."],
     1, 4,
     "Never put WILL in the if half. The future lives in the other half.",
     "لا تضع will في نصف if أبداً. المستقبل يسكن النصف الآخر.",
     "no_edit", True),

    (None,
     "Complete: If the deposit ____ this week, we will load on Sunday.",
     "أكمل: إن ____ الدفعة هذا الأسبوع، سنحمّل يوم الأحد.",
     ["will arrive", "arrives"], 1, 4,
     "Present simple after IF, every time.",
     "المضارع البسيط بعد if في كل مرة.",
     "money_part", True),

    (teach("Either half can come first. Use a comma only when the IF half "
           "comes first.",
           "يمكن أن يتقدم أي من النصفين. وتُستخدم الفاصلة فقط حين يتقدم نصف "
           "if.",
           icon="agenda",
           note="If it arrives, we will load.  ·  We will load if it "
                "arrives.",
           noteAr="إن وصلت، سنحمّل. · سنحمّل إن وصلت."),
     "Which needs a comma?",
     "أيهما يحتاج فاصلة؟",
     ["We will load on Sunday if the deposit arrives.",
      "If the deposit arrives, we will load on Sunday."],
     1, 4,
     "The IF half comes first, so it takes a comma after it.",
     "نصف if متقدم، فتأتي بعده فاصلة.",
     "no_edit", True),

    (teach("UNLESS means IF NOT. It already contains the negative, so never "
           "put another one with it.",
           "unless تعني «إن لم»، وهي تحمل النفي أصلاً، فلا تضع معها نفياً "
           "آخر.",
           icon="flag_alert",
           note="Unless fuel stays flat, my cost will move.",
           noteAr="ما لم يبقَ الوقود ثابتاً، ستتحرك كلفتي."),
     "“Unless fuel stays flat…” means the same as…",
     "«ما لم يبقَ الوقود ثابتاً…» تعادل…",
     ["If fuel stays flat…", "If fuel does not stay flat…"], 1, 4,
     "Unless = if not. The condition is the failure, not the success.",
     "unless = if not. الشرط هو عدم الحدوث لا حدوثه.",
     "split", True),

    (None,
     "Find the mistake.",
     "جد الخطأ.",
     ["Unless you pay the deposit, we cannot load.",
      "Unless you don't pay the deposit, we cannot load."],
     1, 4,
     "Unless already means if not. Two negatives cancel the sense.",
     "unless تعني «إن لم» أصلاً، والنفيان يلغيان المعنى.",
     "no_edit", True),

    (teach("TIME CLAUSES work the same way: when, as soon as, before, "
           "after, until take the present simple, never will.",
           "جمل الزمن تعمل بالطريقة نفسها: when و as soon as و before و after "
           "و until تأخذ المضارع البسيط لا will.",
           icon="two_clocks",
           note="As soon as it arrives, the container is yours.",
           noteAr="حالما تصل، تصبح الحاوية لكم."),
     "Complete: We will wait until the money ____ .",
     "أكمل: سننتظر حتى ____ المبلغ.",
     ["will clear", "clears"], 1, 4,
     "The future is already in WILL WAIT. The time clause stays present.",
     "المستقبل موجود في will wait أصلاً، وتبقى جملة الزمن بالمضارع.",
     "clock_fast", True),

    (None,
     "Which is right?",
     "أيها صحيح؟",
     ["Before the list will expire, confirm the order.",
      "Before the list expires, confirm the order."],
     1, 4,
     "Before takes the present simple, like if.",
     "before تأخذ المضارع البسيط مثل if.",
     "due_date", True),

    (teach("The present simple in these halves is not a present meaning. It "
           "is a future one, wearing present clothes.",
           "المضارع البسيط في هذه الأنصاف ليس بمعنى الحاضر، بل مستقبل يرتدي "
           "ثوب الحاضر.",
           icon="exchange",
           note="If the deposit arrives on Thursday… (= it has not arrived "
                "yet)",
           noteAr="إن وصلت الدفعة يوم الخميس… (أي لم تصل بعد)"),
     "“If it arrives on Thursday” — has it arrived?",
     "«إن وصلت يوم الخميس» — هل وصلت؟",
     ["Yes, on Thursday.", "No, not yet. Thursday is still ahead."],
     1, 5,
     "The present simple here points forward. The tense and the time do not "
     "match, and that is normal.",
     "المضارع هنا يشير إلى الأمام. الزمن النحوي والزمن الحقيقي لا يتطابقان، "
     "وهذا طبيعي.",
     "calendar2", True),

    (teach("Now use it to negotiate. Every offer in Unit 3 is a first "
           "conditional.",
           "والآن استخدمها في التفاوض، فكل عرض في الوحدة الثالثة شرط أول.",
           icon="handshake",
           note="If we take 40 at 30 days, will you hold 172?",
           noteAr="إن أخذنا أربعين بثلاثين يوماً، هل تثبّت ١٧٢؟"),
     "Make it a question. Which is right?",
     "اجعلها سؤالاً. أيها صحيح؟",
     ["If we take forty, will you hold the price?",
      "If we will take forty, do you hold the price?"],
     0, 5,
     "The question goes in the WILL half, and the if half stays present.",
     "السؤال يقع في نصف will، ويبقى نصف if بالمضارع.",
     "question", True),

    (None,
     "Which sentence sets a deadline?",
     "أي جملة تضع موعداً نهائياً؟",
     ["Unless the price is held until the end of March, we cannot order "
      "this quarter.",
      "We would like a better price if that is possible."],
     0, 5,
     "Unless plus a date is a deadline. The other sentence asks for nothing "
     "in particular.",
     "unless مع تاريخ تعني موعداً نهائياً. أما الجملة الأخرى فلا تطلب شيئاً "
     "محدداً.",
     "due_date", True),

    (None,
     "Join these: the deposit arrives + we load on Sunday.  (as soon as)",
     "اربط: تصل الدفعة + نحمّل يوم الأحد.  (as soon as)",
     ["As soon as the deposit arrives, we will load on Sunday.",
      "As soon as the deposit will arrive, we load on Sunday."],
     0, 5,
     "Present simple in the time clause, will in the other half.",
     "مضارع بسيط في جملة الزمن، و will في النصف الآخر.",
     "clock_fast", True),

    (teach("One last check. Three words, three jobs: IF, UNLESS and UNTIL "
           "are not interchangeable.",
           "تدقيق أخير: ثلاث كلمات بثلاث وظائف. if و unless و until لا "
           "تتبادل المواقع.",
           icon="split",
           note="if = this happens · unless = this does not · until = up to "
                "the moment it does",
           noteAr="if = إن حدث · unless = إن لم يحدث · until = إلى لحظة حدوثه"),
     "“We cannot load ____ the deposit arrives.” (We are waiting for it.)",
     "«لا نستطيع التحميل ____ تصل الدفعة.» (نحن ننتظرها.)",
     ["unless", "until", "if"], 1, 5,
     "Until: we wait up to the moment it comes. Unless would also work, "
     "with a different feeling.",
     "until: ننتظر إلى لحظة وصولها. و unless تصح أيضاً لكن بإحساس مختلف.",
     "clock_late", False),
])

LESSON = common.quiz(
    unit=common.UNIT[3], number="Grammar",
    title="First conditional, unless, time clauses",
    titleAr="الشرط الأول و unless وجمل الزمن",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Where WILL goes, and where it must never go",
          "أين تقع will وأين يُمنع وقوعها", "split"),
         ("UNLESS, and the negative it already contains",
          "unless والنفي الذي تحمله أصلاً", "flag_alert"),
         ("Time clauses, which behave exactly like IF",
          "جمل الزمن التي تتصرف تماماً مثل if", "two_clocks"),
         ("How to turn all of it into an offer",
          "كيف تحوّل ذلك كله إلى عرض", "handshake")],
        "Every price in this unit is a conditional sentence. Get the halves "
        "the wrong way round and you have promised something else.",
        "كل سعر في هذه الوحدة جملة شرطية. اعكس النصفين وتكون قد وعدت بشيء "
        "آخر."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("a condition", "something that must be true first", "شرط",
          "أمر يجب أن يتحقق أولاً", "block_rule"),
         ("a result", "what follows if the condition is true", "نتيجة",
          "ما يلي إن تحقق الشرط", "growth_arrow"),
         ("a time clause", "a half beginning when, until, as soon as",
          "جملة زمن", "نصف يبدأ بـ when أو until أو as soon as", "two_clocks"),
         ("a deadline", "the day by which it must happen", "موعد نهائي",
          "اليوم الذي يجب أن يتم فيه", "due_date"),
         ("to counter", "to answer an offer with a different offer",
          "يقابل العرض بعرض", "يجيب على عرض بعرض آخر", "exchange")]),
    quiz=Q,
    takeaway=common.takeaway(
        "WILL belongs in one half only. If, unless, when, before, after and "
        "until all take the present simple, however clearly they are "
        "talking about next month.",
        "will تنتمي إلى نصف واحد فقط. أما if و unless و when و before و after "
        "و until فتأخذ المضارع البسيط مهما كان حديثها عن الشهر القادم واضحاً.",
        "split"),
    discussion=common.talk(
        "Make your supplier an offer in one sentence, using IF. Then make "
        "the same offer with a deadline in it, using UNLESS.",
        "قدّم لمورّدك عرضاً في جملة واحدة باستخدام if. ثم قدّم العرض نفسه "
        "بموعد نهائي باستخدام unless.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u3gram")
