# -*- coding: utf-8 -*-
"""Companion Unit 9, Grammar — the past continuous, because, so, although."""
import common
from common import teach

Q = common.blocks([
    (teach("The PAST CONTINUOUS describes what was already happening. It "
           "has no end point in it.",
           "الماضي المستمر يصف ما كان يحدث أصلاً، ولا نهاية فيه.",
           icon="two_clocks",
           note="The line was running. The yard was loading.",
           noteAr="كان الخط ينتج. وكانت الساحة تحمّل."),
     "Which sentence sets the scene?",
     "أي جملة ترسم المشهد؟",
     ["The generator stopped.", "The line was running a 300-tonne batch."],
     1, 4,
     "WAS RUNNING is the scene. STOPPED is the blow.",
     "was running هي المشهد، و stopped هي الضربة.",
     "factory", True),

    (teach("The PAST SIMPLE is the thing that struck. One finished action, "
           "at one moment.",
           "الماضي البسيط هو ما وقع: فعل واحد منتهٍ في لحظة واحدة.",
           icon="freeze",
           note="The generator stopped at twenty past eleven.",
           noteAr="توقف المولّد في الحادية عشرة وعشرين دقيقة."),
     "Put them together: “The line ____ when the generator ____.”",
     "اجمعهما: «كان الخط ____ حين ____ المولّد.»",
     ["was running / stopped", "ran / was stopping"], 0, 5,
     "The long thing takes the continuous; the sudden thing takes the "
     "simple.",
     "الطويل يأخذ المستمر، والمفاجئ يأخذ البسيط.",
     "split", True),

    (teach("WHEN and WHILE join the two. WHILE usually goes with the long "
           "half.",
           "when و while تربطان بينهما، و while عادةً مع النصف الطويل.",
           icon="exchange",
           note="while the line was running · when the generator stopped",
           noteAr="بينما كان الخط ينتج · حين توقف المولّد"),
     "Which is right?",
     "أيها صحيح؟",
     ["The generator failed while the line was running.",
      "The generator was failing while the line ran."],
     0, 4,
     "The failing was sudden; the running was long.",
     "العطل كان مفاجئاً، والإنتاج كان طويلاً.",
     "factory", True),

    (teach("BECAUSE OF is followed by a NOUN. BECAUSE is followed by a "
           "whole clause.",
           "because of يتبعها اسم، و because تتبعها جملة كاملة.",
           icon="split",
           note="because of the breakdown · because the lorry broke down",
           noteAr="بسبب العطل · لأن الشاحنة تعطّلت"),
     "Find the mistake.",
     "جد الخطأ.",
     ["Because of the breakdown, the site lost a day.",
      "Because of the lorry broke down, the site lost a day."],
     1, 4,
     "After BECAUSE OF you need a noun, not a sentence.",
     "بعد because of تحتاج اسماً لا جملة.",
     "no_edit", True),

    (None,
     "Complete: “____ a missing spare part, the line was down until "
     "Thursday.”",
     "أكمل: «____ قطعة غيار مفقودة، توقف الخط حتى الخميس.»",
     ["Because", "Because of"], 1, 4,
     "A missing spare part is a noun phrase, so BECAUSE OF.",
     "«قطعة غيار مفقودة» عبارة اسمية، إذاً because of.",
     "patch", True),

    (teach("SO introduces a RESULT. It comes after the cause.",
           "so تقدّم نتيجة، وتأتي بعد السبب.",
           icon="growth_arrow",
           note="The part was in Aleppo, so the line was down for a day.",
           noteAr="كانت القطعة في حلب، فتوقف الخط يوماً."),
     "Which half is the result?",
     "أي نصف هو النتيجة؟",
     ["the part was in Aleppo", "the line was down for a day"],
     1, 4,
     "The result follows SO. The cause comes before it.",
     "النتيجة تتبع so، والسبب يسبقها.",
     "freeze", True),

    (teach("ALTHOUGH introduces something that works AGAINST the result.",
           "although تقدّم ما يعمل ضد النتيجة.",
           icon="hold_back",
           note="Although the yard worked through Wednesday, the order went "
                "out late.",
           noteAr="مع أن الساحة عملت طوال الأربعاء، خرجت الطلبية متأخرة."),
     "Why ALTHOUGH and not SO here?",
     "لماذا although لا so هنا؟",
     ["Because working through Wednesday should have prevented the delay.",
      "Because it sounds better."],
     0, 5,
     "ALTHOUGH marks the effort that did not save you. It is how you give "
     "credit and still report a failure.",
     "although تشير إلى الجهد الذي لم ينقذك، وهي كيف تنصف وتبلّغ عن إخفاق "
     "في آن.",
     "crane", True),

    (None,
     "Complete: “____ we had two spares last year, we used both of them.”",
     "أكمل: «____ كان لدينا احتياطيان العام الماضي، استعملناهما كليهما.»",
     ["So", "Although"], 1, 4,
     "Having two spares should have helped. It did not, so ALTHOUGH.",
     "وجود احتياطيين كان ينبغي أن يفيد، ولم يفد، إذاً although.",
     "patch", True),

    (teach("Do NOT use BUT and ALTHOUGH in the same sentence. One of them "
           "is enough.",
           "لا تستخدم but و although في الجملة نفسها، فإحداهما تكفي.",
           icon="scissors",
           note="Not: although it rained, but we worked.",
           noteAr="خطأ: although it rained, but we worked."),
     "Find the mistake.",
     "جد الخطأ.",
     ["Although the yard worked late, the order went out late.",
      "Although the yard worked late, but the order went out late."],
     1, 4,
     "One contrast word per sentence.",
     "كلمة تضاد واحدة لكل جملة.",
     "no_edit", True),

    (teach("Now the business use. The scene is where the prevention lives.",
           "والآن الاستعمال العملي: المشهد هو حيث تسكن الوقاية.",
           icon="shield",
           note="the engineer was on leave · the shelf was empty · nobody "
                "was telephoning",
           noteAr="كان المهندس في إجازة · وكان الرف فارغاً · ولم يكن أحد "
                  "يتصل"),
     "Which sentence could have been prevented?",
     "أي جملة كان يمكن منعها؟",
     ["The generator stopped at twenty past eleven.",
      "Nobody was telephoning the customer."],
     1, 5,
     "You cannot stop a generator failing. You can put a name beside the "
     "call.",
     "لا تستطيع منع عطل مولّد، لكنك تستطيع وضع اسم إلى جانب المكالمة.",
     "role_card", True),

    (None,
     "Why does Mr. Tarek call it a scene and not an accident?",
     "لماذا يسمّيه السيد طارق مشهداً لا حادثاً؟",
     ["Because nothing was decided in a second.",
      "Because several things were already wrong before it happened."],
     1, 5,
     "An accident is one moment. A scene is everything standing round it.",
     "الحادث لحظة واحدة، والمشهد كل ما يحيط بها.",
     "city", True),

    (teach("Last one: how to count the scene in a report you have already "
           "written.",
           "الأخيرة: كيف تعدّ المشهد في تقرير كتبته أصلاً.",
           icon="log_list",
           note="count the sentences with WAS or WERE in them",
           noteAr="عُدّ الجمل التي فيها was أو were"),
     "A report has no WAS or WERE sentences at all. That means…",
     "تقرير لا يحوي جملة بـ was أو were إطلاقاً. هذا يعني…",
     ["it is short and clear", "it has only half a story in it"],
     1, 5,
     "Half a report: the blow, without the room it landed in.",
     "نصف تقرير: الضربة بلا الغرفة التي وقعت فيها.",
     "two_clocks", True),
])

LESSON = common.quiz(
    unit=common.UNIT[9], number="Grammar",
    title="The past continuous, because, so, although",
    titleAr="الماضي المستمر و because و so و although",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("The scene and the blow, and which tense each takes",
          "المشهد والضربة وأي زمن لكل منهما", "two_clocks"),
         ("BECAUSE and BECAUSE OF, and what follows each",
          "because و because of وما يتبع كلاً منهما", "split"),
         ("SO for a result, ALTHOUGH for what worked against it",
          "so للنتيجة و although لما عاكسها", "hold_back"),
         ("Why the scene is where prevention lives",
          "لماذا المشهد هو حيث تسكن الوقاية", "shield")],
        "These are the words a report is built from. Get them right and the "
        "report finds its own cause.",
        "هذه هي الكلمات التي يُبنى منها التقرير. أتقنها فيجد التقرير سببه "
        "بنفسه."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("a scene", "everything that was already happening", "مشهد",
          "كل ما كان يحدث أصلاً", "city"),
         ("a cause", "the thing that made it happen", "سبب",
          "ما جعله يحدث", "audit_trail"),
         ("a result", "what followed from it", "نتيجة",
          "ما ترتب عليه", "growth_arrow"),
         ("a contrast", "something that works the other way", "تضاد",
          "ما يعمل في الاتجاه المعاكس", "hold_back"),
         ("to prevent", "to stop something happening at all", "يمنع",
          "يحول دون حدوثه أصلاً", "shield")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Long things take WAS and WERE; sudden things take the past simple. "
        "BECAUSE OF takes a noun, BECAUSE takes a clause, SO gives the "
        "result and ALTHOUGH gives the effort that did not save you.",
        "الأمور الطويلة تأخذ was و were، والمفاجئة تأخذ الماضي البسيط. و "
        "because of تأخذ اسماً، و because تأخذ جملة، و so تعطي النتيجة، و "
        "although تعطي الجهد الذي لم ينقذك.",
        "two_clocks"),
    discussion=common.talk(
        "Describe the last thing that went wrong at your work in five "
        "sentences — four of them with WAS or WERE, and only one with the "
        "past simple.",
        "صف آخر ما ساء في عملك بخمس جمل، أربع منها بـ was أو were وواحدة فقط "
        "بالماضي البسيط.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u9gram")
