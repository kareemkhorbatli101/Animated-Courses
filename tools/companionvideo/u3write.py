# -*- coding: utf-8 -*-
"""Companion Unit 3, Writing scaffolding — a counter-offer."""
import common
from common import teach

Q = common.blocks([
    (teach("A counter-offer is not a refusal. It is a different offer, and "
           "it has five parts.",
           "العرض المقابل ليس رفضاً، بل عرض مختلف، وله خمسة أجزاء.",
           icon="exchange",
           note="thank · say what is wrong · offer · set a deadline · "
                "promise the deposit",
           noteAr="اشكر · بيّن الخلل · اعرض · ضع موعداً · عِد بالدفعة"),
     "How does a counter-offer open?",
     "كيف يُفتتح العرض المقابل؟",
     ["By saying the price is too high.",
      "By thanking them for the offer and giving its date."],
     1, 4,
     "Name the offer you are answering, by date. Then say what is wrong.",
     "سمِّ العرض الذي تجيب عليه بتاريخه، ثم بيّن الخلل.",
     "thanks", True),

    (teach("Paragraph 1: thank, name the date, and say the problem in one "
           "sentence. No argument.",
           "الفقرة الأولى: اشكر، واذكر التاريخ، وقل المشكلة في جملة واحدة. "
           "بلا جدال.",
           icon="email_doc",
           note="Thank you for your offer of 14 March. 178 is higher than "
                "we can pay this quarter.",
           noteAr="شكراً لعرضكم في ١٤ آذار. ١٧٨ أعلى مما نستطيع دفعه هذا "
                  "الربع."),
     "Which problem sentence is better?",
     "أي جملة تصف المشكلة أفضل؟",
     ["Your price is too expensive and we are disappointed.",
      "One hundred and seventy-eight dollars a tonne is higher than we can "
      "pay this quarter."],
     1, 5,
     "A number and a period. The other sentence is a feeling, and nobody "
     "can price a feeling.",
     "رقم وفترة زمنية. أما الجملة الأخرى فشعور، ولا أحد يسعّر شعوراً.",
     "price_gap", True),

    (teach("Paragraph 2 is the offer itself, and it is a first conditional. "
           "Give them something before you ask.",
           "الفقرة الثانية هي العرض نفسه، وهي جملة شرط أول: أعطهم شيئاً قبل "
           "أن تطلب.",
           icon="split",
           note="If we take 40 instead of 20, can you hold 172?",
           noteAr="إن أخذنا أربعين بدل عشرين، هل تثبّت ١٧٢؟"),
     "Which is the right shape for the offer?",
     "ما الشكل الصحيح للعرض؟",
     ["If we will take 40 tonnes, can you hold 172 dollars?",
      "If we take 40 tonnes instead of 20, can you hold 172 dollars?"],
     1, 4,
     "Present simple after IF. And name what you are giving: twenty more "
     "tonnes.",
     "مضارع بسيط بعد if. وسمِّ ما تعطيه: عشرون طناً إضافية.",
     "handshake", True),

    (None,
     "Add the second thing you are giving. Which belongs here?",
     "أضف الشيء الثاني الذي تعطيه. ما الذي يناسب هنا؟",
     ["We will pay in 30 days, not 60.",
      "We have been a customer for a long time."],
     0, 5,
     "Thirty days instead of sixty is worth real money to him. Loyalty is "
     "not a number.",
     "ثلاثون يوماً بدل ستين تساوي مالاً حقيقياً عنده. أما الوفاء فليس رقماً.",
     "money_ready", True),

    (teach("Paragraph 3 is the deadline, and UNLESS is the cleanest way to "
           "write one.",
           "الفقرة الثالثة هي الموعد النهائي، و unless أنظف طريقة لكتابته.",
           icon="due_date",
           note="Unless the price is held until the end of March, we cannot "
                "order this quarter.",
           noteAr="ما لم يُثبَّت السعر حتى نهاية آذار، لا نستطيع الطلب هذا "
                  "الربع."),
     "Which sentence sets a real deadline?",
     "أي جملة تضع موعداً نهائياً حقيقياً؟",
     ["Please reply as soon as you can.",
      "Unless the price is held until the end of March, we cannot order "
      "this quarter."],
     1, 5,
     "A date and a consequence. The other sentence can be ignored for a "
     "month.",
     "تاريخ وعاقبة. أما الجملة الأخرى فيمكن تجاهلها شهراً.",
     "clock_late", True),

    (None,
     "Find the mistake in this deadline.",
     "جد الخطأ في هذا الموعد.",
     ["Unless you don't confirm by Thursday, we cannot order.",
      "Unless you confirm by Thursday, we cannot order."],
     0, 4,
     "Unless already means if not. The extra negative reverses the "
     "sentence.",
     "unless تعني «إن لم» أصلاً، والنفي الزائد يقلب الجملة.",
     "no_edit", True),

    (teach("Now give them a reason to move fast: say what YOU will do as "
           "soon as they confirm.",
           "والآن أعطهم سبباً للإسراع: قل ما ستفعله أنت حالما يؤكدون.",
           icon="money_part",
           note="As soon as you confirm, we will send the 30% deposit.",
           noteAr="حالما تؤكدون، سنرسل دفعة ٣٠٪."),
     "Which belongs in a counter-offer?",
     "ما الذي ينتمي إلى عرض مقابل؟",
     ["As soon as you confirm, we will send the 30% deposit.",
      "We hope you will think about our request."],
     0, 5,
     "Money moving is the strongest sentence in any letter. Hoping is the "
     "weakest.",
     "تحرك المال أقوى جملة في أي رسالة، والرجاء أضعفها.",
     "money_ready", True),

    (None,
     "Check the tense in the time clause.",
     "تحقق من الزمن في جملة الزمن.",
     ["As soon as you will confirm, we will send the deposit.",
      "As soon as you confirm, we will send the deposit."],
     1, 4,
     "The time clause stays present simple. WILL goes in the other half "
     "only.",
     "جملة الزمن تبقى بالمضارع البسيط، و will في النصف الآخر فقط.",
     "two_clocks", True),

    (teach("Paragraph 4: a reply date, with what happens after it. This is "
           "the sentence that gets answered.",
           "الفقرة الرابعة: موعد للرد وما يحدث بعده. هذه هي الجملة التي "
           "يُجاب عليها.",
           icon="calendar_fri",
           note="Please reply before Thursday. After Thursday our next order "
                "goes to April.",
           noteAr="أرجو الرد قبل الخميس. وبعده تذهب طلبيتنا التالية إلى "
                  "نيسان."),
     "Why add “After Thursday our next order goes to April”?",
     "لماذا تضيف «وبعد الخميس تذهب طلبيتنا التالية إلى نيسان»؟",
     ["To be dramatic.",
      "Because a deadline with no consequence is only a preference."],
     1, 5,
     "The consequence is what makes Thursday real for him.",
     "العاقبة هي ما يجعل الخميس حقيقياً عنده.",
     "due_date", True),

    (teach("Count what you asked for. One counter-offer should contain one "
           "ask, not four.",
           "عُدّ ما طلبته: العرض المقابل الواحد يحمل طلباً واحداً لا أربعة.",
           icon="scissors",
           note="hold 172 — and nothing else",
           noteAr="ثبّت ١٧٢ — ولا شيء غير ذلك"),
     "Your draft asks for 172 dollars, free delivery, 45 days and a sample. "
     "What do you do?",
     "مسودتك تطلب ١٧٢ دولاراً وتسليماً مجانياً و٤٥ يوماً وعيّنة. ماذا تفعل؟",
     ["Send it. He can choose.",
      "Keep the one that matters and drop the other three."],
     1, 5,
     "Four asks invite four refusals, or one answer that gives you the "
     "cheapest of them.",
     "أربعة طلبات تستدعي أربعة رفوض، أو جواباً واحداً يمنحك أرخصها.",
     "scissors", True),

    (None,
     "Check the length. The model counter-offer is about…",
     "تحقق من الطول. العرض المقابل النموذجي نحو…",
     ["70–100 words", "200 words", "one line"], 0, 4,
     "Seventy to a hundred. Five short paragraphs and nothing else.",
     "من سبعين إلى مئة. خمس فقرات قصيرة لا غير.",
     "agenda", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="a number · one IF offer · one UNLESS deadline · a reply "
                "date · the deposit promised · 70–100 words",
           noteAr="رقم · عرض بـ if · موعد بـ unless · تاريخ للرد · وعد "
                  "بالدفعة · ٧٠–١٠٠ كلمة"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I used one first conditional.",
      "I set a deadline with unless.",
      "I apologised for asking."],
     2, 5,
     "A counter-offer is ordinary business. Apologising for it weakens "
     "every sentence after it.",
     "العرض المقابل عمل تجاري عادي، والاعتذار عنه يُضعف كل جملة بعده.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[3], number="Writing",
    title="Building a counter-offer",
    titleAr="بناء عرض مقابل",
    setting="Lesson 6 of the unit · the model counter-offer assembled one "
            "paragraph at a time",
    settingAr="الدرس السادس من الوحدة · بناء العرض المقابل النموذجي فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("How to say no with a number instead of a feeling",
          "كيف تقول لا برقم لا بشعور", "price_gap"),
         ("The offer itself, as a first conditional",
          "العرض نفسه كجملة شرط أول", "split"),
         ("A deadline with UNLESS, and a consequence after it",
          "موعد بـ unless وعاقبة بعده", "due_date"),
         ("Why one ask beats four",
          "لماذا طلب واحد خير من أربعة", "scissors")],
        "You are not asking for a favour. You are offering twenty more "
        "tonnes and thirty fewer days, and asking six dollars for them.",
        "أنت لا تطلب معروفاً، بل تعرض عشرين طناً إضافية وثلاثين يوماً أقل، "
        "وتطلب ستة دولارات مقابلها."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("a counter-offer", "a different offer, in answer to one",
          "عرض مقابل", "عرض مختلف رداً على عرض", "exchange"),
         ("to hold a price", "to keep it the same until a date",
          "يثبّت السعر", "يبقيه كما هو حتى تاريخ", "freeze"),
         ("a deadline", "the day by which it must happen", "موعد نهائي",
          "اليوم الذي يجب أن يتم فيه", "due_date"),
         ("a consequence", "what follows if the deadline passes", "عاقبة",
          "ما يحدث إن مضى الموعد", "clock_late"),
         ("a quarter", "three months of the business year", "ربع سنة",
          "ثلاثة أشهر من السنة المالية", "calendar_q")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Thank, name the number, offer something, set one deadline with a "
        "consequence, and promise the money. Ask for one thing only — four "
        "asks get you the cheapest of the four.",
        "اشكر، واذكر الرقم، واعرض شيئاً، وضع موعداً واحداً بعاقبة، وعِد "
        "بالمال. واطلب أمراً واحداً فقط — أربعة طلبات تمنحك أرخصها.",
        "exchange"),
    discussion=common.talk(
        "Take a real offer somebody has sent your company. Write the "
        "counter in five sentences, and make sure one of them is a date.",
        "خذ عرضاً حقيقياً أرسله أحدهم إلى شركتك. اكتب العرض المقابل في خمس "
        "جمل، واحرص أن تكون إحداها تاريخاً.",
        headline="Now write it", headlineAr="اكتبه الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u3write")
