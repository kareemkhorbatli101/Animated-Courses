# -*- coding: utf-8 -*-
"""Companion Unit 5, Grammar — the passive, and by + agent."""
import common
from common import teach

Q = common.blocks([
    (teach("In the PASSIVE we put the THING first and we do not say who did "
           "it.",
           "في المبني للمجهول نضع الشيء أولاً ولا نذكر من فعله.",
           icon="no_name",
           note="The container is inspected.  ·  The papers are submitted.",
           noteAr="تُفتَّش الحاوية. · تُقدَّم الأوراق."),
     "Which sentence is passive?",
     "أي جملة مبنية للمجهول؟",
     ["An officer inspects the container.",
      "The container is inspected."],
     1, 4,
     "The thing comes first and nobody is named.",
     "الشيء يأتي أولاً ولا يُذكر فاعل.",
     "crate", True),

    (teach("The form is am / is / are + past participle. The verb agrees "
           "with the THING, not with anybody else.",
           "الصيغة am / is / are مع التصريف الثالث. والفعل يطابق الشيء لا "
           "أحداً آخر.",
           icon="match_docs",
           note="The duty is calculated.  ·  The goods are counted.",
           noteAr="يُحتسب الرسم. · تُعدّ البضاعة."),
     "Complete: The goods ____ counted at the gate.",
     "أكمل: البضاعة ____ عند البوابة.",
     ["is", "are"], 1, 4,
     "Goods is plural, so ARE. The verb follows the thing.",
     "goods جمع، إذاً are. الفعل يتبع الشيء.",
     "inspect", True),

    (teach("The past is was / were + past participle. Only BE changes.",
           "الماضي was / were مع التصريف الثالث، ولا يتغير إلا be.",
           icon="history_good",
           note="The container was stopped.  ·  The bags were counted.",
           noteAr="أُوقفت الحاوية. · عُدّت الأكياس."),
     "Complete: The container ____ stopped at the gate on Tuesday.",
     "أكمل: الحاوية ____ عند البوابة يوم الثلاثاء.",
     ["was", "were"], 0, 4,
     "One container, and it is past. WAS stopped.",
     "حاوية واحدة، والزمن ماضٍ. was stopped.",
     "block_rule", True),

    (teach("The past participle is NOT the past simple. Stop → stopped is "
           "easy; see → seen is not.",
           "التصريف الثالث ليس الماضي البسيط. stop ← stopped سهلة، أما see ← "
           "seen فلا.",
           icon="no_edit",
           note="Not: it was stop.  Say: it was stopped.",
           noteAr="خطأ: it was stop. والصواب: it was stopped."),
     "Find the mistake.",
     "جد الخطأ.",
     ["The file was held for two days.",
      "The file was hold for two days."],
     1, 4,
     "Hold → held. The past participle, never the bare verb.",
     "hold ← held. التصريف الثالث لا الفعل المجرد.",
     "freeze", True),

    (teach("BY + AGENT names who did it, but only when it is worth naming.",
           "by + الفاعل تذكر من فعل، لكن فقط حين يستحق الذكر.",
           icon="robot",
           note="It was flagged by the system, not by an officer.",
           noteAr="رفعها النظام لا موظف."),
     "Why does the agent say “by the system, not by an officer”?",
     "لماذا يقول المخلّص «رفعها النظام لا موظف»؟",
     ["To be precise about who to argue with.",
      "Because the agent adds nothing."],
     0, 5,
     "Here it matters: you cannot persuade a system, so there is nobody to "
     "telephone.",
     "هنا يهم: لا تستطيع إقناع نظام، فلا أحد تتصل به.",
     "robot", True),

    (None,
     "Which sentence should LOSE its agent?",
     "أي جملة ينبغي أن تفقد فاعلها؟",
     ["Demurrage is charged by the line.",
      "The papers are submitted by a person."],
     1, 5,
     "Of course by a person. The agent adds nothing, so leave it out.",
     "بالطبع من شخص. الفاعل لا يضيف شيئاً، فاحذفه.",
     "scissors", True),

    (teach("Questions: put BE first. Was it opened? Has it been opened?",
           "الأسئلة: ضع be أولاً. Was it opened؟ Has it been opened؟",
           icon="question",
           note="Was the container opened?",
           noteAr="هل فُتحت الحاوية؟"),
     "Which question is right?",
     "أي سؤال صحيح؟",
     ["Did the container opened?", "Was the container opened?"],
     1, 4,
     "The passive question starts with BE, not with DID.",
     "سؤال المبني للمجهول يبدأ بـ be لا بـ did.",
     "no_edit", True),

    (teach("Negatives: is not inspected, were not counted, has not been "
           "opened.",
           "النفي: is not inspected و were not counted و has not been "
           "opened.",
           icon="no_stamp",
           note="It has not been opened yet.",
           noteAr="لم تُفتح بعد."),
     "Complete: The amendment ____ been accepted.",
     "أكمل: التعديل ____ يُقبل.",
     ["has not", "was not"], 0, 4,
     "The time is still open — it may yet be accepted. Present perfect "
     "passive.",
     "الزمن ما زال مفتوحاً، فقد يُقبل بعد. مضارع تام مبني للمجهول.",
     "clock_late", True),

    (teach("The passive continuous: is being + past participle. Something "
           "is happening now.",
           "المبني للمجهول المستمر: is being مع التصريف الثالث، أي يحدث "
           "الآن.",
           icon="clock_fast",
           note="Demurrage is being charged from today.",
           noteAr="تُحتسب غرامة التأخير من اليوم."),
     "What is the difference between these two?",
     "ما الفرق بين هاتين؟",
     ["is charged / is being charged — none",
      "is charged = always · is being charged = right now"],
     1, 5,
     "The second says the meter is running as you speak.",
     "الثانية تقول إن العدّاد يدور وأنت تتكلم.",
     "cash_tight", True),

    (teach("Now why it matters. A process written in the passive survives "
           "the people who run it.",
           "والآن لماذا يهم: العملية المكتوبة بالمبني للمجهول تنجو ممن "
           "ينفّذونها.",
           icon="shield",
           note="The steps do not care who is working today.",
           noteAr="الخطوات لا تهتم بمن يداوم اليوم."),
     "Why are all five customs steps in the passive?",
     "لماذا جاءت خطوات الجمارك الخمس كلها بالمبني للمجهول؟",
     ["Because customs officers are shy.",
      "Because the steps must work whoever is on duty."],
     1, 5,
     "Name a person in a procedure and the procedure leaves when he does.",
     "سمِّ شخصاً في إجراء، يغادر الإجراء حين يغادر هو.",
     "shield", True),

    (None,
     "Rewrite in the passive: “Somebody moved the container on Wednesday.”",
     "حوّل إلى المبني للمجهول: «نقل أحدهم الحاوية يوم الأربعاء».",
     ["The container was moved on Wednesday.",
      "The container moved on Wednesday."],
     0, 5,
     "Without BE it means the container moved itself.",
     "بدون be تعني أن الحاوية تحركت من تلقاء نفسها.",
     "crane", True),

    (teach("One last warning. The passive hides the person, and sometimes "
           "that is exactly the problem.",
           "تحذير أخير: المبني للمجهول يخفي الشخص، وأحياناً تكون تلك هي "
           "المشكلة بعينها.",
           icon="no_name",
           note="The customer was not telephoned.  (by whom?)",
           noteAr="لم يُتصل بالزبون. (من قبل من؟)"),
     "“The customer was not telephoned.” What is missing?",
     "«لم يُتصل بالزبون.» ما الناقص؟",
     ["the date", "whose job it was to telephone him"],
     1, 5,
     "Unit 9 is built on this sentence. The passive is honest about the "
     "fact and silent about the owner.",
     "الوحدة التاسعة مبنية على هذه الجملة: المبني للمجهول صادق في الواقعة "
     "وصامت عن المسؤول.",
     "phone_off", True),
])

LESSON = common.quiz(
    unit=common.UNIT[5], number="Grammar",
    title="The passive, and by + agent",
    titleAr="المبني للمجهول و by + الفاعل",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("The form, present and past",
          "الصيغة في الحاضر والماضي", "match_docs"),
         ("When to name the agent, and when not to",
          "متى تذكر الفاعل ومتى لا", "robot"),
         ("Questions and negatives",
          "الأسئلة والنفي", "question"),
         ("Why procedures are written this way",
          "لماذا تُكتب الإجراءات بهذه الطريقة", "shield")],
        "The passive is not a way of sounding formal. It is how you write "
        "something that must still work after everybody has left.",
        "المبني للمجهول ليس وسيلة للرسمية، بل طريقة كتابة ما يجب أن يظل "
        "يعمل بعد أن يغادر الجميع."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("the past participle", "the third form: held, moved, submitted",
          "التصريف الثالث", "الشكل الثالث: held، moved، submitted",
          "three_docs"),
         ("an agent", "the person or thing that did it", "الفاعل",
          "الشخص أو الشيء الذي فعل", "role_card"),
         ("a process", "steps that happen in a fixed order", "عملية",
          "خطوات تجري بترتيب ثابت", "agenda"),
         ("to submit", "to hand in officially", "يقدّم", "يسلّم رسمياً",
          "email_doc"),
         ("to release", "to let goods go", "يفرج",
          "يسمح للبضاعة بالمغادرة", "padlock_open")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Use the passive when the person does not matter, is not known, or "
        "is already obvious. Add BY only when knowing who changes what you "
        "would do next.",
        "استخدم المبني للمجهول حين لا يهم الفاعل أو لا يُعرف أو يكون بديهياً. "
        "وأضف by فقط حين تغيّر معرفة الفاعل ما ستفعله تالياً.",
        "no_name"),
    discussion=common.talk(
        "Describe one process at your work in five passive sentences, with "
        "no names in any of them. Then ask whether it would still run if "
        "you were away.",
        "صف عملية في عملك بخمس جمل مبنية للمجهول بلا أسماء. ثم اسأل: هل "
        "تستمر لو غبت أنت؟",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u5gram")
