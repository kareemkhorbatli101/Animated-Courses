# -*- coding: utf-8 -*-
"""Companion Unit 6, Writing scaffolding — a claim for a shortage."""
import common
from common import teach

Q = common.blocks([
    (teach("A claim is a demand, not a complaint. Open by naming what you "
           "are claiming for and on which paper.",
           "المطالبة طلب لا شكوى. افتتح بتسمية ما تطالب به وعلى أي ورقة.",
           icon="credit_note",
           note="We are claiming for a shortage on delivery note DN-7730.",
           noteAr="نطالب بنقص على إشعار التسليم DN-7730."),
     "Which opening is right?",
     "أي افتتاح صحيح؟",
     ["We were disappointed with your last delivery.",
      "We are claiming for a shortage on delivery note DN-7730."],
     1, 4,
     "Name the claim and the document. Disappointment is not a claim.",
     "سمِّ المطالبة والوثيقة. أما خيبة الأمل فليست مطالبة.",
     "ref_line", True),

    (teach("Attach the note to the order with a relative clause.",
           "اربط الإشعار بالطلبية بجملة موصولة.",
           icon="match_docs",
           note="DN-7730, which reached our depot on 14 May against order "
                "AL-2291",
           noteAr="DN-7730 الذي وصل مستودعنا في ١٤ أيار مقابل الطلبية "
                  "AL-2291"),
     "Which version lets the supplier find both papers?",
     "أي صيغة تمكّن المورّد من إيجاد الورقتين؟",
     ["note DN-7730, which reached our depot on 14 May against order "
      "AL-2291",
      "your delivery note from last month"],
     0, 5,
     "Two references and a date. He can pull both files before he reads "
     "paragraph two.",
     "مرجعان وتاريخ. يستطيع سحب الملفين قبل أن يقرأ الفقرة الثانية.",
     "two_docs", True),

    (teach("Paragraph 2 identifies the item. Size, pallet, batch — one "
           "clause each.",
           "الفقرة الثانية تعرّف الصنف: القياس والمنصة والدفعة، جملة لكل "
           "منها.",
           icon="steel",
           note="the 16-millimetre bar which came on pallets 3 and 4, batch "
                "H-2220",
           noteAr="حديد ١٦ ملم الذي جاء على المنصتين ٣ و٤، دفعة H-2220"),
     "Which identifies the item?",
     "أيها يعرّف الصنف؟",
     ["some of the bar",
      "the 16-millimetre bar which came on pallets 3 and 4, batch H-2220"],
     1, 4,
     "He can walk to pallet 3 and read the label. That is the test.",
     "يستطيع المشي إلى المنصة ٣ وقراءة البطاقة. هذا هو الاختبار.",
     "suffix_tag", True),

    (teach("Then the two numbers, in two short sentences.",
           "ثم الرقمان في جملتين قصيرتين.",
           icon="variance",
           note="Forty lengths were ordered. Thirty-eight were received.",
           noteAr="طُلب أربعون قضيباً. واستُلم ثمانية وثلاثون."),
     "Which is clearer?",
     "أيهما أوضح؟",
     ["There is a difference of two lengths between what we ordered and "
      "what came.",
      "Forty lengths were ordered. Thirty-eight were received."],
     1, 5,
     "Two short sentences, and the reader does the subtraction himself.",
     "جملتان قصيرتان، والقارئ يطرح بنفسه.",
     "ledger", True),

    (None,
     "Which voice do those two sentences use?",
     "أي صيغة تستخدمها هاتان الجملتان؟",
     ["the active", "the passive"], 1, 4,
     "Were ordered, were received. Nobody needs naming — Unit 5's lesson, "
     "used here.",
     "were ordered و were received. لا حاجة لتسمية أحد — درس الوحدة الخامسة "
     "مستعملاً هنا.",
     "no_name", True),

    (teach("Now the strongest sentence in the letter: who counted, and who "
           "signed.",
           "والآن أقوى جملة في الرسالة: من عدّ ومن وقّع.",
           icon="handwritten",
           note="counted at the gate, by the person who signed",
           noteAr="عُدّت عند البوابة، ممن وقّع"),
     "Why does it matter that the counter and the signer are the same "
     "person?",
     "لماذا يهم أن يكون العادّ والموقّع الشخص نفسه؟",
     ["Because it saves time.",
      "Because then nobody can say the count was somebody else's word."],
     1, 5,
     "One person saw it and signed it. There is no gap to argue in.",
     "شخص واحد رآه ووقّعه، فلا فجوة للجدال فيها.",
     "shield", True),

    (None,
     "Add the driver. Which is right?",
     "أضف السائق. أيها صحيح؟",
     ["Your driver, which counted with us, signed the note at 38.",
      "Your driver, who counted with us, signed the note at 38."],
     1, 4,
     "A person takes WHO, and the commas are right because there is one "
     "driver.",
     "الشخص يأخذ who، والفاصلتان صحيحتان لأن السائق واحد.",
     "role_card", True),

    (teach("Paragraph 3 is the remedy, and you offer two.",
           "الفقرة الثالثة هي الحل، وتعرض اثنين.",
           icon="split",
           note="send the two missing lengths · or credit us for two",
           noteAr="أرسلوا القضيبين الناقصين · أو قيّدوا لنا قيمتهما"),
     "Why offer two remedies?",
     "لماذا تعرض حلّين؟",
     ["To seem reasonable.",
      "Because either one closes the file, and he will choose the easier."],
     1, 5,
     "A claim with one demand invites a negotiation. A claim with two "
     "invites a decision.",
     "المطالبة بطلب واحد تدعو إلى تفاوض، وبطلبين تدعو إلى قرار.",
     "handshake", True),

    (None,
     "Attach the remedy to a date. Which?",
     "اربط الحل بتاريخ. أيهما؟",
     ["with your next delivery, which we expect on 28 May",
      "as soon as you can"],
     0, 5,
     "A named delivery he already has in his diary.",
     "تسليمة محددة موجودة في مفكرته أصلاً.",
     "calendar2", True),

    (teach("Never mix a shortage with damage. Two claims, two letters.",
           "لا تخلط النقص بالتلف أبداً: مطالبتان ورسالتان.",
           icon="split",
           note="38 instead of 40 is a shortage · a bent bar is damage",
           noteAr="٣٨ بدل ٤٠ نقص · والحديد المثني تلف"),
     "Two lengths short and one bent. How many letters?",
     "قضيبان ناقصان وواحد مثني. كم رسالة؟",
     ["one, to save time", "two, because they are settled differently"],
     1, 5,
     "A shortage is counted; damage is inspected. Mixing them delays both.",
     "النقص يُعدّ والتلف يُفحص، وخلطهما يؤخر كليهما.",
     "two_docs", True),

    (None,
     "Find the mistake: “the pallets where say H-2220”",
     "جد الخطأ: «the pallets where say H-2220»",
     ["the pallets that say H-2220", "the pallets who say H-2220"],
     0, 4,
     "WHERE is only for places, and pallets are things.",
     "where للأماكن فقط، والمنصات أشياء.",
     "no_edit", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="the note number · the order number · size and batch · both "
                "counts · who signed · the remedy and its date",
           noteAr="رقم الإشعار · رقم الطلبية · القياس والدفعة · العددان · من "
                  "وقّع · الحل وتاريخه"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I named the batch.",
      "I said who counted and signed.",
      "I said how long we have been a customer."],
     2, 5,
     "Loyalty is not evidence. Numbers are.",
     "الولاء ليس دليلاً، بل الأرقام.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[6], number="Writing",
    title="Building a claim for a shortage",
    titleAr="بناء مطالبة بنقص",
    setting="Lesson 6 of the unit · the model claim assembled one paragraph "
            "at a time",
    settingAr="الدرس السادس من الوحدة · بناء المطالبة النموذجية فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("How to name the paper and the order together",
          "كيف تسمّي الورقة والطلبية معاً", "two_docs"),
         ("Identifying the item so it can be walked to",
          "تعريف الصنف بحيث يمكن المشي إليه", "suffix_tag"),
         ("The sentence about who counted and signed",
          "الجملة عمّن عدّ ووقّع", "handwritten"),
         ("Why you offer two remedies, not one",
          "لماذا تعرض حلّين لا حلاً واحداً", "split")],
        "This is the claim Ms. Dana said was paid in a week. Here is every "
        "sentence of it, and why each one is there.",
        "هذه هي المطالبة التي قالت السيدة دانا إنها دُفعت في أسبوع. وإليك كل "
        "جملة فيها ولماذا هي هناك."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("to claim for", "to demand payment or replacement for", "يطالب بـ",
          "يطلب دفعاً أو استبدالاً عن", "credit_note"),
         ("a remedy", "what you want done about it", "حل",
          "ما تريد فعله بشأنه", "approve"),
         ("to credit", "to put money back on the account", "يقيّد لصالح",
          "يعيد المال إلى الحساب", "credit_note"),
         ("to receive", "to take delivery of", "يستلم",
          "يتسلّم البضاعة", "crate"),
         ("against", "matched to, in the sense of under", "مقابل",
          "مقابلاً لـ، بمعنى بموجب", "match_docs")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Reference, item, two numbers, the person who counted, and two ways "
        "to close it. Five parts, under a hundred words, paid in a week.",
        "مرجع وصنف ورقمان ومن عدّ وطريقتان لإغلاقها. خمسة أجزاء في أقل من "
        "مئة كلمة، تُدفع في أسبوع.",
        "match_docs"),
    discussion=common.talk(
        "Write the claim for the last shortage at your depot. Then ask one "
        "question of it: could the supplier check every number without "
        "telephoning you?",
        "اكتب مطالبة آخر نقص في مستودعك. ثم اسألها سؤالاً واحداً: هل يستطيع "
        "المورّد التحقق من كل رقم دون أن يتصل بك؟",
        headline="Now write it", headlineAr="اكتبها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u6write")
