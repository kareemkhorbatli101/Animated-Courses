# -*- coding: utf-8 -*-
"""Companion Unit 4, Grammar — will, going to, present continuous."""
import common
from common import teach

Q = common.blocks([
    (teach("WILL is for a decision you make WHILE you are speaking. Also "
           "for offers and promises.",
           "will لقرار تتخذه وأنت تتكلم، وكذلك للعروض والوعود.",
           icon="rush",
           note="Monday is too late — I will telephone him.",
           noteAr="الاثنين متأخر — سأتصل به."),
     "Karim hears bad news and decides on the spot. Which does he say?",
     "يسمع كريم خبراً سيئاً فيقرر فوراً. ماذا يقول؟",
     ["I am going to telephone him.", "I will telephone him."],
     1, 4,
     "The decision was made in that second, so WILL.",
     "القرار اتُّخذ في تلك اللحظة، إذاً will.",
     "phone_call", True),

    (teach("GOING TO is for a decision you made BEFORE you spoke, and for "
           "what you can already see coming.",
           "going to لقرار اتخذته قبل أن تتكلم، ولما ترى قدومه أصلاً.",
           icon="calendar2",
           note="It is going to arrive on Monday.",
           noteAr="ستصل يوم الاثنين."),
     "The bank already knows the answer. Which does the clerk say?",
     "المصرف يعرف الجواب أصلاً. ماذا يقول الموظف؟",
     ["It will arrive on Monday.", "It is going to arrive on Monday."],
     1, 4,
     "Nothing was decided in the conversation. The Monday was fixed before "
     "the call.",
     "لم يُقرَّر شيء في المكالمة. فالاثنين كان محسوماً قبلها.",
     "bank_send", True),

    (teach("The PRESENT CONTINUOUS is for arrangements: a time, a place, "
           "and usually another person who expects you.",
           "المضارع المستمر للترتيبات: وقت ومكان وغالباً شخص آخر ينتظرك.",
           icon="schedule",
           note="The auditor is coming at nine.",
           noteAr="يأتي المدقق في التاسعة."),
     "It is in the diary and somebody else knows. Which is right?",
     "الأمر في المفكرة ويعرفه شخص آخر. أيها صحيح؟",
     ["The auditor will come at nine.",
      "The auditor is coming at nine."],
     1, 4,
     "An arrangement, not a decision. Present continuous.",
     "ترتيب لا قرار. فالمضارع المستمر.",
     "meeting_table", True),

    (None,
     "Which of these is an arrangement?",
     "أي من هذه ترتيب؟",
     ["Two containers are arriving at Lattakia on Monday.",
      "I think it will rain on Monday."],
     0, 4,
     "A ship, a port and a day. The other is only an opinion about the "
     "future.",
     "سفينة وميناء ويوم. أما الأخرى فرأي في المستقبل لا غير.",
     "cargo_ship", True),

    (teach("All three are correct English. They are not the same sentence.",
           "الصيغ الثلاث إنكليزية صحيحة، لكنها ليست الجملة نفسها.",
           icon="split",
           note="I will come at eleven · I am going to come at eleven · I "
                "am coming at eleven",
           noteAr="سآتي في الحادية عشرة · سأكون آتياً · أنا آتٍ"),
     "Which one means it is in the diary and somebody expects you?",
     "أيها يعني أن الأمر في المفكرة وأن أحداً ينتظرك؟",
     ["I will come at eleven.", "I am coming at eleven."],
     1, 5,
     "The present continuous carries the other person in it.",
     "المضارع المستمر يحمل الشخص الآخر في داخله.",
     "schedule", True),

    (teach("Do NOT use the present simple for the future. It is only for "
           "timetables.",
           "لا تستخدم المضارع البسيط للمستقبل، فهو للجداول الزمنية فقط.",
           icon="no_edit",
           note="Not: I come at eleven.  Say: I am coming at eleven.",
           noteAr="خطأ: I come at eleven. والصواب: I am coming at eleven."),
     "Find the mistake.",
     "جد الخطأ.",
     ["I come to your branch on Wednesday at eleven.",
      "I am coming to your branch on Wednesday at eleven."],
     0, 4,
     "The present simple is for timetables: the ship sails at six.",
     "المضارع البسيط للجداول: السفينة تبحر في السادسة.",
     "no_edit", True),

    (None,
     "Which sentence is a timetable, and therefore correct?",
     "أي جملة جدول زمني، ولذلك صحيحة؟",
     ["The ship sails at six.", "I go to the bank at eleven."],
     0, 4,
     "A published timetable. Your own plans are not timetables.",
     "جدول منشور. أما خططك الشخصية فليست جداول.",
     "cargo_ship", True),

    (teach("Negatives: won't · am not going to · am not coming.",
           "النفي: won’t · am not going to · am not coming.",
           icon="no_stamp",
           note="I am not here at eleven. Ask for Nour.",
           noteAr="لن أكون هنا في الحادية عشرة. اسأل عن نور."),
     "Which is the negative of “I am coming on Wednesday”?",
     "ما نفي «I am coming on Wednesday»؟",
     ["I won't coming on Wednesday.", "I am not coming on Wednesday."],
     1, 4,
     "Keep the same form and negate the verb inside it.",
     "أبقِ الصيغة نفسها وانفِ الفعل داخلها.",
     "no_stamp", True),

    (teach("Now the test. Ask: was this decided before I started speaking?",
           "والآن الاختبار: اسأل هل قُرّر هذا قبل أن أبدأ الكلام؟",
           icon="question",
           note="decided now → will · decided before → going to · in the "
                "diary → -ing",
           noteAr="قُرّر الآن ← will · قُرّر سابقاً ← going to · في المفكرة "
                  "← -ing"),
     "“We are closing at one on Wednesday.” Why not WILL?",
     "«نغلق عند الواحدة يوم الأربعاء.» لماذا ليست will؟",
     ["Because it is a rule.",
      "Because it is already arranged — there is a staff meeting."],
     1, 5,
     "An arrangement with a reason behind it. Nobody decided it in the "
     "call.",
     "ترتيب وراءه سبب، ولم يقرره أحد أثناء المكالمة.",
     "meeting_table", True),

    (None,
     "“I will bring the whole tray.” Why WILL?",
     "«سأحضر الدرج كله.» لماذا will؟",
     ["Because Fadi decided it as he spoke.",
      "Because it is in the diary."],
     0, 5,
     "An offer made on the spot is the purest use of WILL.",
     "العرض الذي يُقدَّم على الفور هو أنقى استعمالات will.",
     "approve", True),

    (None,
     "Complete: “How much ____ it going to be?”",
     "أكمل: «كم ____ ستكون؟»",
     ["will", "is"], 1, 4,
     "GOING TO needs the verb BE: is it going to be.",
     "going to تحتاج الفعل be: is it going to be.",
     "money_ready", True),

    (teach("One sentence can hold two futures, and often should.",
           "قد تحمل الجملة الواحدة مستقبلين، وغالباً ينبغي لها ذلك.",
           icon="two_clocks",
           note="He is loading on Tuesday, so the payment must reach him on "
                "Monday.",
           noteAr="هو يحمّل يوم الثلاثاء، فيجب أن يصله المال يوم الاثنين."),
     "Why is “He is loading on Tuesday” in the present continuous?",
     "لماذا جاءت «هو يحمّل يوم الثلاثاء» بالمضارع المستمر؟",
     ["Because it is happening now.",
      "Because it is an arrangement the supplier has already made."],
     1, 5,
     "The lorry is booked and the men are told. That is an arrangement, not "
     "a prediction.",
     "الشاحنة محجوزة والعمال مبلَّغون. هذا ترتيب لا توقّع.",
     "crane", True),
])

LESSON = common.quiz(
    unit=common.UNIT[4], number="Grammar",
    title="will, going to, present continuous",
    titleAr="will و going to والمضارع المستمر",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("WILL, for what you decide as you speak",
          "will لما تقرره وأنت تتكلم", "rush"),
         ("GOING TO, for what was decided before",
          "going to لما قُرّر من قبل", "calendar2"),
         ("The present continuous, for what is in the diary",
          "المضارع المستمر لما في المفكرة", "schedule"),
         ("The one mistake that marks a learner",
          "الخطأ الواحد الذي يفضح المتعلم", "no_edit")],
        "Three ways to say the future, all correct, none of them "
        "interchangeable. The question is who decided, and when.",
        "ثلاث طرق للتعبير عن المستقبل، كلها صحيحة ولا تتبادل المواقع. "
        "والسؤال: من قرر، ومتى."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("a decision", "choosing to do something", "قرار",
          "اختيار فعل شيء", "approve"),
         ("an arrangement", "a plan with a time and another person",
          "ترتيب", "خطة بوقت وشخص آخر", "meeting_table"),
         ("a prediction", "what you think will happen", "توقّع",
          "ما تظن أنه سيحدث", "growth_arrow"),
         ("a promise", "something you say you will certainly do", "وعد",
          "أمر تقول إنك ستفعله حتماً", "handshake"),
         ("a timetable", "published times that nobody can change",
          "جدول زمني", "أوقات منشورة لا يغيّرها أحد", "schedule")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Ask one question before you choose: was this decided before I "
        "opened my mouth? If yes, going to, or the present continuous if "
        "somebody else is expecting me. If no, will.",
        "اسأل سؤالاً واحداً قبل أن تختار: هل قُرّر هذا قبل أن أفتح فمي؟ إن "
        "نعم فـ going to، أو المضارع المستمر إن كان أحد ينتظرني. وإن لا "
        "فـ will.",
        "question"),
    discussion=common.talk(
        "Say three things about your own next week: one you decide right "
        "now, one you decided yesterday, and one that is in somebody else's "
        "diary too.",
        "قل ثلاثة أمور عن أسبوعك القادم: أمراً تقرره الآن، وأمراً قررته "
        "أمس، وأمراً موجوداً في مفكرة شخص آخر أيضاً.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u4gram")
