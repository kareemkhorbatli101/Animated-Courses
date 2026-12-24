# -*- coding: utf-8 -*-
"""Companion Unit 1, Grammar — present perfect vs past simple.

Teach, ask, pause, reveal. Every item is taken from Lesson 3 of the printed
unit, so the pause is the learner's chance to answer before the book does.
"""
import common
from common import teach

Q = common.blocks([
    (teach("The PRESENT PERFECT is for a past action when we do not say "
           "exactly when it happened — or when it is still true now.",
           "المضارع التام لفعل ماضٍ لا نذكر متى حدث بالضبط، أو ما زال صحيحاً "
           "الآن.",
           icon="two_clocks",
           note="have / has + past participle",
           noteAr="have / has + التصريف الثالث"),
     "Which sentence does NOT say exactly when?",
     "أي جملة لا تذكر الزمن بالضبط؟",
     ["We opened two accounts in May.", "We have opened two new accounts."],
     1, 4,
     "No time is given, so the action still belongs to now — present perfect.",
     "لا يُذكر زمن، فالفعل ما زال ينتمي إلى الآن — المضارع التام.",
     "two_clocks", True),

    (teach("FOR goes with a LENGTH of time. SINCE goes with a POINT in time.",
           "for مع مدة زمنية، و since مع نقطة زمنية.",
           icon="calendar2",
           note="for nine years · since 2019",
           noteAr="for تسع سنوات · since عام ٢٠١٩"),
     "Mr. Tarek has worked here ____ nine years.",
     "السيد طارق يعمل هنا ____ تسع سنوات.",
     ["for", "since"], 0, 4,
     "Nine years is a length of time, so it takes FOR.",
     "تسع سنوات مدة زمنية، لذلك تأخذ for.",
     "clock_fast", True),

    (None,
     "Rana has been with us ____ three weeks.",
     "رنا معنا ____ ثلاثة أسابيع.",
     ["for", "since"], 0, 4,
     "Three weeks is a length, not a point. FOR again.",
     "ثلاثة أسابيع مدة لا نقطة، فنستخدم for مجدداً.",
     "calendar2", True),

    (None,
     "Nobody has ordered the bags ____ March.",
     "لم يطلب أحد الأكياس ____ آذار.",
     ["for", "since"], 1, 4,
     "March is a point in time, so it takes SINCE.",
     "آذار نقطة زمنية، لذلك تأخذ since.",
     "history_good", True),

    (teach("ALREADY means earlier than we expected. It goes BEFORE the main "
           "verb.",
           "already تعني أبكر مما توقّعنا، وتأتي قبل الفعل الرئيسي.",
           icon="rush",
           note="We have already run out.",
           noteAr="لقد نفدت لدينا فعلاً."),
     "Where does ALREADY go?",
     "أين تأتي already؟",
     ["We have already run out.", "We have run out already not."],
     0, 4,
     "Already sits between HAVE and the past participle.",
     "already تقع بين have والتصريف الثالث.",
     "approve", True),

    (teach("YET means not until now. It goes at the END, in negatives and "
           "questions.",
           "yet تعني «ليس حتى الآن»، وتأتي في النهاية في النفي والسؤال.",
           icon="clock_late",
           note="I have not checked Aleppo yet.",
           noteAr="لم أتحقق من حلب بعد."),
     "Complete: I have not checked Aleppo ____ .",
     "أكمل: لم أتحقق من حلب ____ .",
     ["already", "yet"], 1, 4,
     "The sentence is negative, so YET, and it goes at the end.",
     "الجملة منفية، فنستخدم yet وتأتي في النهاية.",
     "clock_late", True),

    (teach("JUST means a very short time ago. It also goes before the main "
           "verb.",
           "just تعني «قبل قليل جداً»، وتأتي أيضاً قبل الفعل الرئيسي.",
           icon="clock_fast",
           note="She has just joined head office.",
           noteAr="انضمّت للتو إلى المكتب الرئيسي."),
     "Which one means a very short time ago?",
     "أي كلمة تعني «قبل قليل جداً»؟",
     ["yet", "just", "since"], 1, 4,
     "JUST. It goes between has and the past participle, like already.",
     "just، وتقع بين has والتصريف الثالث مثل already.",
     "clock_fast", True),

    (teach("Use the PAST SIMPLE when the time is OVER: last year, in May, "
           "two days ago. The time word decides, not the action.",
           "استخدم الماضي البسيط حين ينتهي الزمن: العام الماضي، في أيار، قبل "
           "يومين. الكلمة الزمنية هي التي تقرر، لا الفعل.",
           icon="split",
           note="We stopped in March.  ·  We have stopped.",
           noteAr="توقفنا في آذار. · لقد توقفنا."),
     "We ____ the supplier in May.",
     "____ المورّد في أيار.",
     ["have changed", "changed"], 1, 4,
     "In May is a finished time, so the past simple.",
     "«في أيار» زمن منتهٍ، لذلك الماضي البسيط.",
     "history_good", True),

    (None,
     "The depot ____ them. Not once, not ever.",
     "المستودع ____ يطلبها. ولا مرة واحدة أبداً.",
     ["has never ordered", "never ordered"], 0, 4,
     "Not ever means the time is still open — present perfect with NEVER.",
     "«أبداً» تعني أن الزمن ما زال مفتوحاً — مضارع تام مع never.",
     "no_stamp", True),

    (teach("Two facts can both be true and still leave a hole. That is what "
           "happened to the bags.",
           "قد تكون حقيقتان صحيحتين معاً وتتركان ثغرة. هذا ما حدث مع الأكياس.",
           icon="variance",
           note="We have never ordered them.  +  We stopped in March.",
           noteAr="لم نطلبها قط. + توقفنا في آذار."),
     "So who has ordered the bags since March?",
     "إذاً من طلب الأكياس منذ آذار؟",
     ["the depot", "Bashak", "nobody"], 2, 5,
     "Nobody. Each company was describing itself correctly, and between "
     "them the order fell out.",
     "لا أحد. كل شركة كانت تصف نفسها بدقة، وبينهما سقطت الطلبية.",
     "variance", True),

    (None,
     "Choose: “How long ____ you been with us?”",
     "اختر: «كم مضى على ____ معنا؟»",
     ["did", "have"], 1, 4,
     "The time is still open — she is still here — so HAVE.",
     "الزمن ما زال مفتوحاً، فهي ما زالت هنا، لذلك have.",
     "two_clocks", True),

    (None,
     "Correct the mistake: “I have seen him last week.”",
     "صحّح الخطأ: «I have seen him last week».",
     ["I have seen him last week is correct.",
      "I saw him last week.",
      "I have seen him since last week."],
     1, 5,
     "Last week is a finished time, so it cannot take the present perfect.",
     "«الأسبوع الماضي» زمن منتهٍ، فلا يصح معه المضارع التام.",
     "no_edit", True),
])

LESSON = common.quiz(
    unit=common.UNIT[1], number="Grammar",
    title="Present perfect, past simple",
    titleAr="المضارع التام والماضي البسيط",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("When to use the present perfect, and when not to",
          "متى تستخدم المضارع التام، ومتى لا", "two_clocks"),
         ("FOR with a length, SINCE with a point",
          "for مع المدة، و since مع النقطة", "calendar2"),
         ("Where already, yet and just sit in the sentence",
          "أين تقع already و yet و just في الجملة", "rush"),
         ("The one question that decides the tense",
          "السؤال الوحيد الذي يحدد الزمن", "split")],
        "Stop asking which tense sounds right. There is one question, and "
        "it is about the time word, not the verb.",
        "كفّ عن السؤال أي زمن يبدو صحيحاً. هناك سؤال واحد، وهو عن الكلمة "
        "الزمنية لا عن الفعل."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("the past participle", "the third form: gone, seen, ordered",
          "التصريف الثالث", "الشكل الثالث: gone، seen، ordered", "three_docs"),
         ("a finished time", "last year, in May, two days ago", "زمن منتهٍ",
          "العام الماضي، في أيار، قبل يومين", "history_good"),
         ("an open time", "this year, this month, so far", "زمن مفتوح",
          "هذا العام، هذا الشهر، حتى الآن", "clock_fast"),
         ("a length of time", "nine years, three weeks — takes FOR",
          "مدة زمنية", "تسع سنوات، ثلاثة أسابيع — تأخذ for", "two_clocks"),
         ("a point in time", "March, 2019, Sunday — takes SINCE",
          "نقطة زمنية", "آذار، ٢٠١٩، الأحد — تأخذ since", "calendar2")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Do not ask which tense sounds right. Ask one question: is the time "
        "finished? If it is, past simple. If it is not, present perfect.",
        "لا تسأل أي زمن يبدو صحيحاً. اسأل سؤالاً واحداً: هل انتهى الزمن؟ إن "
        "انتهى فالماضي البسيط، وإن لم ينتهِ فالمضارع التام.",
        "split"),
    discussion=common.talk(
        "Report your own year in two sentences: one with “I have … since …” "
        "and one with “Last year I …”.",
        "اعرض عامك في جملتين: واحدة بـ «I have … since …» وأخرى بـ "
        "«Last year I …».",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u1gram")
