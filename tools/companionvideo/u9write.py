# -*- coding: utf-8 -*-
"""Companion Unit 9, Writing scaffolding — a letter about a delay."""
import common
from common import teach

Q = common.blocks([
    (teach("Open with the apology and the ownership. Once, in two "
           "sentences.",
           "افتتح بالاعتذار وتحمّل المسؤولية، مرة واحدة في جملتين.",
           icon="handshake",
           note="I am sorry that your order will reach you four days late. "
                "The delay is our fault.",
           noteAr="آسف لأن طلبيتكم ستصلكم متأخرة أربعة أيام. والتأخير "
                  "خطؤنا."),
     "Which opening is right?",
     "أي افتتاح صحيح؟",
     ["Due to circumstances beyond our control, there has been a delay.",
      "I am sorry that your order will reach you four days late. The delay "
      "is our fault and I will not pretend otherwise."],
     1, 5,
     "Own it in the first two lines, and the rest of the letter is "
     "believed.",
     "تحمّلها في أول سطرين، فيُصدَّق باقي الرسالة.",
     "approve", True),

    (None,
     "How many times should you apologise in the whole letter?",
     "كم مرة ينبغي أن تعتذر في الرسالة كلها؟",
     ["once", "at the start and at the end"], 0, 4,
     "Twice makes the first one sound like a formula.",
     "مرتان تجعلان الأولى تبدو صيغة جاهزة.",
     "no_edit", True),

    (teach("Paragraph 2 is the cause, written as a scene. Past continuous "
           "for what was happening.",
           "الفقرة الثانية هي السبب مكتوباً مشهداً، بالماضي المستمر لما كان "
           "يحدث.",
           icon="two_clocks",
           note="Our generator failed on Tuesday night while the line was "
                "running your batch.",
           noteAr="تعطّل مولّدنا ليلة الثلاثاء بينما كان الخط ينتج دفعتكم."),
     "Which version tells him the most?",
     "أي صيغة تخبره أكثر؟",
     ["Our generator failed on Tuesday night.",
      "Our generator failed on Tuesday night while the line was running "
      "your batch."],
     1, 5,
     "WHILE THE LINE WAS RUNNING YOUR BATCH says it was his order on the "
     "machine.",
     "«بينما كان الخط ينتج دفعتكم» تقول إن طلبيته كانت على الآلة.",
     "factory", True),

    (None,
     "Add the reason the line stayed down. Which?",
     "أضف سبب بقاء الخط متوقفاً. أيها؟",
     ["Because of a missing spare part, the line was down until Thursday.",
      "Because of the spare part was missing, the line was down until "
      "Thursday."],
     0, 4,
     "BECAUSE OF takes a noun phrase: a missing spare part.",
     "because of تأخذ عبارة اسمية: «قطعة غيار مفقودة».",
     "patch", True),

    (teach("Give credit where it is due, with ALTHOUGH — and still report "
           "the loss.",
           "أنصف من يستحق بـ although — وأبلغ عن الخسارة رغم ذلك.",
           icon="hold_back",
           note="Although the yard worked through Wednesday, we lost a day "
                "and a half.",
           noteAr="مع أن الساحة عملت طوال الأربعاء، خسرنا يوماً ونصفاً."),
     "Why put that sentence in a letter to a customer?",
     "لماذا تضع تلك الجملة في رسالة إلى زبون؟",
     ["To make an excuse.",
      "Because it shows the loss was measured, not estimated."],
     1, 5,
     "A day and a half is a number somebody counted. It makes the four days "
     "believable.",
     "يوم ونصف رقم عدّه أحدهم، وهو ما يجعل الأيام الأربعة قابلة للتصديق.",
     "ledger", True),

    (teach("Paragraph 3 is the action plan: what, how much, which day.",
           "الفقرة الثالثة خطة العمل: ماذا وكم وأي يوم.",
           icon="log_list",
           note="120 tonnes leave tomorrow · 180 on Monday · two lorries",
           noteAr="١٢٠ طناً تغادر غداً · و١٨٠ الاثنين · في شاحنتين"),
     "Which version can he plan against?",
     "أي صيغة يستطيع التخطيط بناءً عليها؟",
     ["We are doing everything we can to catch up.",
      "The 120 tonnes already made leave tomorrow, Friday 16 May."],
     1, 5,
     "A quantity and a dated day. He can telephone his own foreman with "
     "that.",
     "كمية ويوم بتاريخه. يستطيع أن يتصل برئيس عماله بذلك.",
     "lorry", True),

    (None,
     "Say who pays for the second lorry. Why does it matter?",
     "قل من يدفع ثمن الشاحنة الثانية. ولماذا يهم؟",
     ["Because the cost is the only apology he can bank.",
      "Because it is a small amount."],
     0, 5,
     "An apology with a number in it is worth more than a paragraph of "
     "regret.",
     "الاعتذار الذي فيه رقم أثمن من فقرة من الأسف.",
     "money_part", True),

    (teach("Paragraph 4 is the one promise you can keep: the next call.",
           "الفقرة الرابعة هي الوعد الوحيد الذي تستطيع الوفاء به: المكالمة "
           "التالية.",
           icon="reminder",
           note="I will telephone you on Saturday morning with or without "
                "news.",
           noteAr="سأتصل بكم صباح السبت سواء كان هناك خبر أم لا."),
     "Why “with or without news”?",
     "لماذا «سواء كان هناك خبر أم لا»؟",
     ["Because silence is what he is really afraid of.",
      "To fill the sentence."],
     0, 5,
     "He is not afraid of Monday. He is afraid of hearing nothing until "
     "Tuesday.",
     "لا يخاف الاثنين، بل يخاف ألا يسمع شيئاً حتى الثلاثاء.",
     "phone_off", True),

    (None,
     "Which promise is safe to make?",
     "أي وعد آمن؟",
     ["Monday will not slip.", "I will telephone on Saturday either way."],
     1, 5,
     "Promise only what is entirely in your own hands.",
     "لا تعد إلا بما هو بيدك وحدك.",
     "shield", True),

    (teach("Never put BUT and ALTHOUGH in the same sentence, and never "
           "blame a supplier in a customer's letter.",
           "لا تضع but و although في الجملة نفسها أبداً، ولا تلم مورّداً في "
           "رسالة إلى زبون.",
           icon="scissors",
           note="his contract is with you, not with Aleppo",
           noteAr="عقده معك لا مع حلب"),
     "Which sentence does not belong in this letter?",
     "أي جملة لا تنتمي إلى هذه الرسالة؟",
     ["The spare part came from Aleppo.",
      "Our supplier in Aleppo let us down badly."],
     1, 5,
     "Where the part came from is a fact. Whose fault it was is your "
     "problem, not his.",
     "من أين جاءت القطعة واقعة، أما خطأ من فمشكلتك لا مشكلته.",
     "shield", True),

    (None,
     "Find the mistake: “Although the yard worked late, but we lost a "
     "day.”",
     "جد الخطأ: «Although the yard worked late, but we lost a day».",
     ["Although the yard worked late, we lost a day.",
      "Although the yard worked late, so we lost a day."],
     0, 4,
     "One contrast word per sentence. ALTHOUGH is enough.",
     "كلمة تضاد واحدة لكل جملة، و although تكفي.",
     "no_edit", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="one apology · the scene in the past continuous · the "
                "consequence for him · quantities and dates · who pays · "
                "the next call",
           noteAr="اعتذار واحد · المشهد بالماضي المستمر · النتيجة عليه · "
                  "الكميات والتواريخ · من يدفع · المكالمة التالية"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I apologised once.",
      "I said who pays for the extra lorry.",
      "I explained which member of staff was responsible."],
     2, 5,
     "Names belong in the internal report, never in the customer's letter.",
     "الأسماء مكانها التقرير الداخلي لا رسالة الزبون أبداً.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[9], number="Writing",
    title="Building a letter about a delay",
    titleAr="بناء رسالة عن تأخير",
    setting="Lesson 6 of the unit · the model letter assembled one "
            "paragraph at a time",
    settingAr="الدرس السادس من الوحدة · بناء الرسالة النموذجية فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("How to apologise once and be believed",
          "كيف تعتذر مرة وتُصدَّق", "handshake"),
         ("Writing the cause as a scene, not an excuse",
          "كتابة السبب مشهداً لا عذراً", "two_clocks"),
         ("Quantities and dates he can plan against",
          "كميات وتواريخ يخطط بناءً عليها", "lorry"),
         ("The one promise that is safe to make",
          "الوعد الوحيد الآمن", "reminder")],
        "This letter has to do two jobs at once: tell the truth about a "
        "failure, and leave the customer willing to order again.",
        "على هذه الرسالة أن تؤدي عملين معاً: أن تقول الحقيقة عن إخفاق، وأن "
        "تترك الزبون راغباً في الطلب ثانية."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("a delay", "time lost against the plan", "تأخير",
          "وقت ضائع مقابل الخطة", "clock_late"),
         ("to pretend", "to say something you know is not so", "يتظاهر",
          "يقول ما يعرف أنه غير صحيح", "no_name"),
         ("at our cost", "we pay for it, not you", "على حسابنا",
          "نحن ندفع لا أنتم", "money_part"),
         ("the remainder", "what is left of the order", "الباقي",
          "ما تبقى من الطلبية", "money_part"),
         ("with or without news", "whether or not anything has changed",
          "بخبر أو بلا خبر", "سواء تغيّر شيء أم لا", "reminder")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Apologise once and own it. Write the cause as a scene. Give "
        "quantities, dates and who pays. Then promise one telephone call "
        "you can certainly make, and nothing else.",
        "اعتذر مرة وتحمّلها. واكتب السبب مشهداً. وأعطِ كميات وتواريخ ومن "
        "يدفع. ثم عِد بمكالمة واحدة تستطيع الوفاء بها قطعاً، ولا شيء سواها.",
        "handshake"),
    discussion=common.talk(
        "Write the letter for the last delay your company caused. Then read "
        "it once and cross out every sentence that is about you rather than "
        "about the customer's week.",
        "اكتب رسالة آخر تأخير سببته شركتك. ثم اقرأها مرة واشطب كل جملة تتكلم "
        "عنك لا عن أسبوع الزبون.",
        headline="Now write it", headlineAr="اكتبها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u9write")
