# -*- coding: utf-8 -*-
"""Companion Unit 5, Writing scaffolding — a clearance update."""
import common
from common import teach

Q = common.blocks([
    (teach("An update is not a story. It is a position at a moment, and it "
           "says which moment.",
           "التحديث ليس حكاية، بل وضع في لحظة، ويقول أي لحظة.",
           icon="log_list",
           note="the position at close of business today",
           noteAr="الوضع عند إغلاق العمل اليوم"),
     "How does a clearance update open?",
     "كيف يُفتتح تحديث التخليص؟",
     ["By apologising for the delay.",
      "By naming the container and the moment the report describes."],
     1, 4,
     "The reader must know which container and how fresh the facts are.",
     "على القارئ أن يعرف أي حاوية وكم المعلومات حديثة.",
     "ref_line", True),

    (teach("Paragraph 1 is the history, in dates, in the passive. One line "
           "per event.",
           "الفقرة الأولى هي التاريخ بالتواريخ وبالمبني للمجهول، سطر لكل "
           "حدث.",
           icon="history_good",
           note="submitted 14 May · held 16 May · moved 17 May",
           noteAr="قُدِّمت ١٤ أيار · حُجزت ١٦ أيار · نُقلت ١٧ أيار"),
     "Which is right for the history?",
     "أيها صحيح للتاريخ؟",
     ["The agent submitted the papers and then somebody held the file.",
      "The papers were submitted on 14 May. The file was held on 16 May."],
     1, 5,
     "Nobody is named because naming nobody is honest: a system held it.",
     "لا يُذكر اسم لأن عدم ذكر الاسم صادق: النظام هو من حجزها.",
     "no_name", True),

    (None,
     "Add the reason, in one sentence. Which belongs?",
     "أضف السبب في جملة واحدة. أيها يناسب؟",
     ["because the description on the declaration does not match the bill "
      "of lading",
      "because of a problem with the paperwork"],
     0, 5,
     "Name the mismatch. A problem with the paperwork tells the reader "
     "nothing he can act on.",
     "سمِّ عدم التطابق. أما «مشكلة في الأوراق» فلا تعطي القارئ ما يتصرف "
     "بناءً عليه.",
     "match_docs", True),

    (teach("State what has NOT happened, as plainly as what has. This is "
           "the line readers look for.",
           "اذكر ما لم يحدث بوضوح ما حدث. فهذا هو السطر الذي يبحث عنه "
           "القارئ.",
           icon="no_stamp",
           note="It has not been opened.",
           noteAr="لم تُفتح."),
     "Why say “It has not been opened”?",
     "لماذا تقول «لم تُفتح»؟",
     ["To fill the paragraph.",
      "Because the reader is imagining the worst, and that sentence stops "
      "him."],
     1, 5,
     "An inspection is the expensive outcome. Saying it has not happened "
     "is news.",
     "التفتيش هو النتيجة المكلفة، فالقول إنه لم يحدث خبر.",
     "shield", True),

    (teach("Paragraph 2 is now. Use the passive continuous for what is "
           "happening as you write.",
           "الفقرة الثانية عن الآن: استخدم المبني للمجهول المستمر لما يجري "
           "وأنت تكتب.",
           icon="clock_fast",
           note="An amendment is being reviewed now.",
           noteAr="يُراجَع تعديل الآن."),
     "Which is right for work in progress?",
     "أيها صحيح للعمل الجاري؟",
     ["An amendment is reviewed now.",
      "An amendment is being reviewed now."],
     1, 4,
     "Is being reviewed: it started and has not finished.",
     "is being reviewed: بدأ ولم ينتهِ.",
     "inspect", True),

    (None,
     "Add the thing that makes it checkable. What is it?",
     "أضف ما يجعله قابلاً للتحقق. ما هو؟",
     ["the reference number of the amendment",
      "how annoying the delay is"],
     0, 5,
     "A reference turns a claim into something the reader can verify "
     "himself.",
     "المرجع يحوّل الادعاء إلى ما يستطيع القارئ التحقق منه بنفسه.",
     "ref_line", True),

    (teach("Paragraph 3 is the future, and it must be conditional. You do "
           "not control the office.",
           "الفقرة الثالثة عن المستقبل، ويجب أن تكون شرطية، فأنت لا تتحكم "
           "بالدائرة.",
           icon="split",
           note="The container will be released on Thursday if the "
                "amendment is accepted.",
           noteAr="يُفرج عن الحاوية الخميس إن قُبل التعديل."),
     "Which is honest?",
     "أيهما صادق؟",
     ["The container will be released on Thursday.",
      "The container will be released on Thursday if the amendment is "
      "accepted."],
     1, 5,
     "The second promises only what you can promise.",
     "الثانية لا تعد إلا بما تستطيع الوعد به.",
     "scale_fair", True),

    (None,
     "Which tense goes in the IF half?",
     "أي زمن يقع في نصف if؟",
     ["if the amendment will be accepted",
      "if the amendment is accepted"],
     1, 4,
     "Present simple after IF — here, present simple passive.",
     "مضارع بسيط بعد if — وهنا مبني للمجهول بالمضارع البسيط.",
     "two_clocks", True),

    (teach("End with what YOU will do, and how fast. That is the only part "
           "you control.",
           "اختم بما ستفعله أنت وبأي سرعة، فهذا وحده ما تتحكم به.",
           icon="phone_call",
           note="I will telephone you the same hour.",
           noteAr="سأتصل بك في الساعة نفسها."),
     "Which closing is strongest?",
     "أي خاتمة أقوى؟",
     ["I will keep you informed.",
      "I will telephone you the same hour."],
     1, 5,
     "A named speed. Keeping somebody informed is what everybody says and "
     "nobody measures.",
     "سرعة محددة. أما «سأبقيك على اطلاع» فيقولها الجميع ولا يقيسها أحد.",
     "rush", True),

    (teach("Check the voice. A clearance update is almost entirely "
           "passive, and that is correct.",
           "تحقق من الصيغة: تحديث التخليص مبني للمجهول كله تقريباً، وهذا "
           "صحيح.",
           icon="no_name",
           note="submitted · held · moved · reviewed · released",
           noteAr="قُدِّمت · حُجزت · نُقلت · يُراجَع · يُفرج"),
     "Which sentence should NOT be passive?",
     "أي جملة ينبغي ألا تكون مبنية للمجهول؟",
     ["The papers were submitted on 14 May.",
      "You will be telephoned by me the same hour."],
     1, 5,
     "When the person is you, name yourself: I will telephone you.",
     "حين يكون الفاعل أنت، فسمِّ نفسك: سأتصل بك.",
     "role_card", True),

    (None,
     "Find the mistake: “The file was hold on 16 May.”",
     "جد الخطأ: «The file was hold on 16 May».",
     ["The file was held on 16 May.", "The file was holding on 16 May."],
     0, 4,
     "Hold → held. The past participle, not the bare verb.",
     "hold ← held. التصريف الثالث لا الفعل المجرد.",
     "no_edit", True),

    (teach("Six checks before you send.",
           "ست مراجعات قبل الإرسال.",
           icon="approve",
           note="the container number · the moment · dates in order · what "
                "has not happened · a reference · what you will do",
           noteAr="رقم الحاوية · اللحظة · التواريخ بالترتيب · ما لم يحدث · "
                  "مرجع · ما ستفعله"),
     "Which check does the printed lesson NOT ask for?",
     "أي مراجعة لا يطلبها الدرس المطبوع؟",
     ["I gave the container number.",
      "I said what has not happened.",
      "I explained whose fault the delay is."],
     2, 5,
     "An update reports a position. Fault is a different letter, and "
     "usually a later one.",
     "التحديث يبلّغ عن وضع. أما اللوم فرسالة أخرى، وغالباً لاحقة.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[5], number="Writing",
    title="Building a clearance update",
    titleAr="بناء تحديث تخليص",
    setting="Lesson 6 of the unit · the model update assembled one "
            "paragraph at a time",
    settingAr="الدرس السادس من الوحدة · بناء التحديث النموذجي فقرة فقرة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("History in dates, in the passive",
          "التاريخ بالتواريخ وبالمبني للمجهول", "history_good"),
         ("Why what has NOT happened is the headline",
          "لماذا ما لم يحدث هو الخبر", "no_stamp"),
         ("The present now, and the conditional future",
          "الحاضر الآن والمستقبل الشرطي", "split"),
         ("The one sentence you are allowed to promise",
          "الجملة الوحيدة التي يُسمح لك بالوعد بها", "phone_call")],
        "Your reader is imagining a container being emptied onto a floor. "
        "One sentence stops that, and it is the one about what has not "
        "happened.",
        "قارئك يتخيّل حاوية تُفرَّغ على الأرض. جملة واحدة توقف ذلك، وهي "
        "الجملة عمّا لم يحدث."),
    vocab=common.words(
        "Five words for writing", "خمس كلمات للكتابة",
        [("the position", "how things stand at one moment", "الوضع",
          "كيف تقف الأمور في لحظة", "log_list"),
         ("close of business", "the end of the working day", "إغلاق العمل",
          "نهاية يوم العمل", "clock_late"),
         ("an amendment", "a correction filed to change a paper", "تعديل",
          "تصحيح يُقدَّم لتغيير ورقة", "no_edit"),
         ("a reference", "the number that identifies a filing", "مرجع",
          "الرقم الذي يُعرّف الإيداع", "ref_line"),
         ("to be accepted", "to be agreed by the office", "يُقبل",
          "توافق عليه الدائرة", "approve")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Dates for what happened, the passive continuous for what is "
        "happening, a conditional for what might, and one plain promise in "
        "your own name at the end.",
        "تواريخ لما حدث، ومبني للمجهول مستمر لما يجري، وشرطية لما قد يحدث، "
        "ووعد صريح باسمك في النهاية.",
        "log_list"),
    discussion=common.talk(
        "Write the update for something your company is waiting on. Then "
        "cross out every sentence that does not have a date, a reference or "
        "a named next step in it.",
        "اكتب تحديثاً لشيء تنتظره شركتك. ثم اشطب كل جملة ليس فيها تاريخ أو "
        "مرجع أو خطوة تالية محددة.",
        headline="Now write it", headlineAr="اكتبه الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u5write")
