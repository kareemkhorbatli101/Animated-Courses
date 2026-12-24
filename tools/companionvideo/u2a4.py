# -*- coding: utf-8 -*-
"""Companion Unit 2, Listening 4 — Audio 4: Is the new supplier ready?"""
import common
from common import cue

SPK = {
    "tarek": common.person("tarek", "head office, Damascus",
                           "practice_office", "left",
                           placeAr="المكتب الرئيسي، دمشق"),
    "rami": common.person("rami", "head office, Damascus", "practice_office",
                          "right", placeAr="المكتب الرئيسي، دمشق"),
}

D = [
    ("tarek", "Rami, is Delta ready for a first order?",
     "رامي، هل دلتا جاهزة لطلبية أولى؟", "neutral",
     [cue("ready", "question", "ready or not?")]),
    ("rami", "Four of the five checks are finished.",
     "أربعة من التدقيقات الخمسة أُنجزت.", "neutral",
     [cue("Four", "match_docs", "4 of 5 done", tone="good")]),
    ("tarek", "Which one is missing?",
     "أيها الناقص؟", "neutral",
     [cue("missing", "no_name", "which one?")]),
    ("rami", "The reference. I called Qasioun Mills twice. Nobody has "
     "called me back.",
     "المرجع. اتصلت بمطاحن قاسيون مرتين. ولم يعاود أحد الاتصال بي.",
     "concerned",
     [cue("twice", "phone_off", "called twice · no answer", tone="bad")]),
    ("tarek", "Then we wait. Can you use the week?",
     "إذاً ننتظر. هل يمكنك الاستفادة من الأسبوع؟", "neutral",
     [cue("Can", "question", "Can you …? · asking", tone="key")]),
    ("rami", "I can send the enquiry for the next item.",
     "أستطيع إرسال طلب العرض للصنف التالي.", "neutral",
     [cue("can", "email_doc", "can · ability", tone="good")]),
    ("tarek", "Do that. And call the reference once more on Thursday.",
     "افعل ذلك. واتصل بالمرجع مرة أخرى يوم الخميس.", "neutral",
     [cue("Thursday", "calendar_fri", "one more call · Thursday")]),
    ("rami", "And if they never answer?",
     "وإن لم يجيبوا أبداً؟", "concerned",
     [cue("never", "question", "and if nobody answers?")]),
    ("tarek", "Then ask Delta for a different customer. That is an answer "
     "too.",
     "عندئذ اطلب من دلتا زبوناً آخر. هذا جواب أيضاً.", "neutral",
     [cue("answer", "approve", "silence is an answer", tone="key",
          term=True)]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Listening 4 · Audio 4",
    mode="inPerson",
    title="Is the new supplier ready?",
    titleAr="هل المورّد الجديد جاهز؟",
    setting="head office · four checks done, one still open, and a week to "
            "use",
    settingAr="المكتب الرئيسي · أربعة تدقيقات منجزة، وواحد مفتوح، وأسبوع "
              "يمكن استثماره",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How many checks are finished",
          "كم تدقيقاً أُنجز", "match_docs"),
         ("Which check is missing, and why",
          "أي تدقيق ناقص، ولماذا", "no_name"),
         ("What Rami can do with the waiting week",
          "ماذا يمكن لرامي أن يفعل في أسبوع الانتظار", "clock_fast"),
         ("What Mr. Tarek says silence means",
          "ماذا يقول السيد طارق إن الصمت يعني", "phone_off")],
        "Four out of five is not four out of five. It is a no, until the "
        "fifth one answers.",
        "أربعة من خمسة ليست أربعة من خمسة، بل هي «لا» حتى يجيب الخامس."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a check", "one step of making sure", "تدقيق",
          "خطوة من خطوات التأكد", "inspect"),
         ("an enquiry", "a letter asking what a company can supply",
          "طلب عرض", "رسالة تسأل عمّا تستطيع الشركة توريده", "email_doc"),
         ("to call back", "to telephone somebody who called you", "يعاود الاتصال",
          "يتصل بمن اتصل بك", "phone_call"),
         ("a condition", "something that must be true first", "شرط",
          "أمر يجب أن يتحقق أولاً", "block_rule"),
         ("to approve", "to say officially that something may happen",
          "يعتمد", "يقول رسمياً إن الأمر مسموح", "approve")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A reference who never calls back has told you something. Mr. Tarek "
        "does not treat silence as a missing answer — he treats it as an "
        "answer he has already received.",
        "المرجع الذي لا يعاود الاتصال قال لك شيئاً. السيد طارق لا يعدّ الصمت "
        "إجابة ناقصة، بل إجابة وصلته فعلاً.",
        "phone_off"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("How many of the five checks are finished?",
          "كم تدقيقاً من الخمسة أُنجز؟"),
         ("Which check is missing, and what has Rami already done about it?",
          "أي تدقيق ناقص، وماذا فعل رامي بشأنه؟"),
         ("What will Rami do with the waiting week?",
          "ماذا سيفعل رامي في أسبوع الانتظار؟"),
         ("When must he call the reference again?",
          "متى يجب أن يتصل بالمرجع مرة أخرى؟"),
         ("What does Mr. Tarek say if the reference never answers?",
          "ماذا يقول السيد طارق إن لم يجب المرجع أبداً؟")]),
    discussion=common.talk(
        "A customer who will not speak about a supplier may be busy, or may "
        "be being kind. How would you tell the difference?",
        "الزبون الذي يرفض الحديث عن مورّد قد يكون مشغولاً وقد يكون مجاملاً. "
        "كيف تفرّق بين الأمرين؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u2a4")
