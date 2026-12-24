# -*- coding: utf-8 -*-
"""Companion Unit 8, Grammar — should, could, may and might."""
import common
from common import teach

Q = common.blocks([
    (teach("SHOULD gives advice. It is softer than MUST: it says this is "
           "the right thing, not you have no choice.",
           "should تعطي نصيحة، وهي ألطف من must: تقول إن هذا هو الصواب لا إنك "
           "مضطر.",
           icon="approve",
           note="You should send it this week.",
           noteAr="ينبغي أن ترسلها هذا الأسبوع."),
     "Which sentence gives advice rather than an order?",
     "أي جملة تعطي نصيحة لا أمراً؟",
     ["You must send it this week.", "You should send it this week."],
     1, 4,
     "SHOULD leaves him his dignity, and he still knows what to do.",
     "should تبقي له كرامته، ويظل يعرف ما عليه فعله.",
     "handshake", True),

    (teach("COULD offers a possibility that is in OUR hands. It is also the "
           "politest way to ask.",
           "could تعرض إمكانية بأيدينا نحن، وهي أيضاً أهذب طريقة للطلب.",
           icon="scale_fair",
           note="We could say yes if the limit comes down. · Could you "
                "check?",
           noteAr="يمكننا الموافقة إن انخفض السقف. · هل يمكنك التحقق؟"),
     "Which asks most politely?",
     "أيها يطلب بألطف صورة؟",
     ["Check with your accounts office.",
      "Could you check with your accounts office?"],
     1, 4,
     "COULD turns an instruction into a request, at no cost.",
     "could تحوّل التعليمة إلى طلب بلا كلفة.",
     "phone_call", True),

    (teach("MAY and MIGHT are for things in nobody's control. At this "
           "level, treat them as the same word.",
           "may و might لما ليس بيد أحد، وعاملهما في هذا المستوى ككلمة "
           "واحدة.",
           icon="question",
           note="It might be sitting with somebody on leave.",
           noteAr="قد تكون عند شخص في إجازة."),
     "Whose hands is this in: “The payment may already be on its way”?",
     "بيد من هذا: «قد تكون الدفعة في طريقها أصلاً»؟",
     ["ours", "nobody's"], 1, 4,
     "Nobody's. That is exactly why MAY is the right word.",
     "بيد لا أحد، ولهذا بالذات كانت may هي الكلمة الصحيحة.",
     "swift", True),

    (teach("Choose by whose hands the thing is in. That is the whole "
           "lesson.",
           "اختر بحسب بيد من يقع الأمر، وهذا هو الدرس كله.",
           icon="split",
           note="you should pay — advice · we could extend — our choice · "
                "it may be on its way — nobody's",
           noteAr="ينبغي أن تدفع — نصيحة · يمكننا التمديد — خيارنا · قد تكون "
                  "في الطريق — بيد لا أحد"),
     "“We ____ extend your terms.” Whose decision is that?",
     "«____ أن نمدد أجلك.» قرار من هذا؟",
     ["may", "could"], 1, 5,
     "Ours, so COULD. MAY would make it sound like weather.",
     "قرارنا، إذاً could. أما may فتجعله يبدو كالطقس.",
     "scale_fair", True),

    (teach("None of them takes TO, and none of them changes for he, she or "
           "it.",
           "لا واحدة منها تأخذ to، ولا واحدة تتغير مع he أو she أو it.",
           icon="no_edit",
           note="Not: he should to pay. Not: he mights.",
           noteAr="خطأ: he should to pay. وخطأ: he mights."),
     "Find the mistake.",
     "جد الخطأ.",
     ["He should pay in full.", "He should to pay in full."],
     1, 4,
     "No TO after a modal, ever.",
     "لا to بعد الفعل الناقص أبداً.",
     "no_edit", True),

    (None,
     "And this one: “She mights telephone on Wednesday.”",
     "وهذه: «She mights telephone on Wednesday».",
     ["She might telephone on Wednesday.",
      "She might telephones on Wednesday."],
     0, 4,
     "A modal never takes an S, and the verb after it never does either.",
     "الفعل الناقص لا يأخذ s أبداً، ولا الفعل الذي بعده.",
     "phone_call", True),

    (teach("For the past, add HAVE. It may have been sent. It should have "
           "arrived.",
           "للماضي أضف have: قد تكون أُرسلت، كان ينبغي أن تصل.",
           icon="history_good",
           note="It may have been raised and not sent.",
           noteAr="قد تكون أُصدرت ولم تُرسل."),
     "Report a possible past event:",
     "انقل حدثاً ماضياً محتملاً:",
     ["It may was raised and not sent.",
      "It may have been raised and not sent."],
     1, 5,
     "MAY + HAVE + past participle. Three words, and no argument in any of "
     "them.",
     "may + have + التصريف الثالث. ثلاث كلمات بلا تهمة في أي منها.",
     "invoice_new", True),

    (teach("Now the business use. Offer the excuse before you ask for one.",
           "والآن الاستعمال العملي: قدّم العذر قبل أن تطلبه.",
           icon="handshake",
           note="You may have sent it already, and our two banks may simply "
                "have crossed.",
           noteAr="قد تكون أرسلتها أصلاً، وقد يكون مصرفانا تقاطعا فحسب."),
     "Why open a reminder with “You may have sent it already”?",
     "لماذا تفتتح التذكير بـ«قد تكون أرسلتها أصلاً»؟",
     ["Because it is probably true.",
      "Because it lets him answer without admitting anything."],
     1, 5,
     "A customer who need not defend himself answers the same day.",
     "الزبون الذي لا يحتاج للدفاع عن نفسه يجيب في اليوم نفسه.",
     "phone_call", True),

    (None,
     "Which reminder gets answered faster?",
     "أي تذكير يُجاب أسرع؟",
     ["You have not paid invoice 4417.",
      "You may have sent it already; if so, please send me the reference."],
     1, 5,
     "The second gives him something easy to do. The first gives him "
     "something to resent.",
     "الثانية تعطيه ما يسهل فعله، والأولى تعطيه ما يستاء منه.",
     "ref_line", True),

    (teach("SHOULDN'T advises against. It is not a refusal.",
           "shouldn’t تنصح بالامتناع، وليست رفضاً.",
           icon="hold_back",
           note="We shouldn't hold his next order over this.",
           noteAr="لا ينبغي أن نحجز طلبيته التالية بسبب هذا."),
     "Which leaves the decision open?",
     "أيهما يبقي القرار مفتوحاً؟",
     ["We will not hold his next order.",
      "We shouldn't hold his next order."],
     1, 4,
     "SHOULDN'T is a recommendation. The other is a commitment.",
     "shouldn’t توصية، أما الأخرى فالتزام.",
     "scale_fair", True),

    (None,
     "Complete: “It ____ not hold up the invoice.”",
     "أكمل: «____ ألا يعطّل الفاتورة.»",
     ["should", "could"], 0, 4,
     "SHOULD: this is how it ought to work. COULD would mean it is able "
     "not to.",
     "should: هكذا ينبغي أن يسير الأمر. أما could فتعني أنه قادر على ألا "
     "يعطّلها.",
     "split", True),

    (teach("Last one. These four words are how you chase money without "
           "making an enemy.",
           "الأخيرة: هذه الكلمات الأربع هي كيف تتابع المال دون أن تصنع "
           "عدواً.",
           icon="loyalty",
           note="should · could · may · might",
           noteAr="should · could · may · might"),
     "Which sentence would you not send to a good customer?",
     "أي جملة لا ترسلها إلى زبون جيد؟",
     ["Could you let me know by Thursday either way?",
      "You may have sent it already.",
      "You have ignored two reminders."],
     2, 5,
     "The third one is true and useless. The file is not a place for "
     "scoring points.",
     "الثالثة صحيحة وعديمة النفع. فالملف ليس مكاناً لتسجيل النقاط.",
     "shield", True),
])

LESSON = common.quiz(
    unit=common.UNIT[8], number="Grammar",
    title="should, could, may and might",
    titleAr="should و could و may و might",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("SHOULD, for advice that leaves a choice",
          "should لنصيحة تترك خياراً", "approve"),
         ("COULD, for what is in our own hands",
          "could لما هو بأيدينا", "scale_fair"),
         ("MAY and MIGHT, for what is in nobody's",
          "may و might لما ليس بيد أحد", "question"),
         ("The past form, and the excuse you offer first",
          "صيغة الماضي والعذر الذي تقدمه أولاً", "history_good")],
        "Four small words. Choose by one test: whose hands is the thing in?",
        "أربع كلمات صغيرة. اختر باختبار واحد: بيد من يقع الأمر؟"),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("advice", "what somebody thinks you ought to do", "نصيحة",
          "ما يرى أحدهم أنه ينبغي لك فعله", "approve"),
         ("a possibility", "something that may or may not be so", "احتمال",
          "ما قد يكون وقد لا يكون", "question"),
         ("polite", "careful not to offend", "مهذّب",
          "حريص على عدم الإساءة", "handshake"),
         ("a modal", "a helper verb like should or might", "فعل ناقص",
          "فعل مساعد مثل should أو might", "log_list"),
         ("to admit", "to agree that something is your fault", "يعترف",
          "يوافق على أن الأمر خطؤه", "no_name")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Ask whose hands it is in. Yours, so COULD. His, so SHOULD. "
        "Nobody's, so MAY. Add HAVE for the past, never TO after the modal, "
        "and never an S.",
        "اسأل بيد من يقع الأمر: بيدك فـ could، وبيده فـ should، وبيد لا أحد "
        "فـ may. وأضف have للماضي، ولا to بعد الفعل الناقص أبداً، ولا s.",
        "split"),
    discussion=common.talk(
        "Say three sentences about one overdue invoice at your work: one "
        "with SHOULD, one with COULD, and one with MAY. Notice which one is "
        "easiest to send.",
        "قل ثلاث جمل عن فاتورة متأخرة في عملك: واحدة بـ should، وواحدة بـ "
        "could، وواحدة بـ may. ولاحظ أيها أسهل إرسالاً.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u8gram")
