# -*- coding: utf-8 -*-
"""Companion Unit 6, Listening 4 — Audio 4: Nine times bar, once sixteen."""
import common
from common import cue

SPK = {
    "tarek": common.person("tarek", "head office, Damascus",
                           "practice_office", "left",
                           placeAr="الإدارة العامة، دمشق"),
    "bilal": common.person("bilal", "head office, Damascus",
                           "practice_office", "right",
                           placeAr="الإدارة العامة، دمشق"),
}

D = [
    ("tarek", "How did 80 lengths of the wrong size leave the depot?",
     "كيف غادر ثمانون قضيباً من القياس الخطأ المستودع؟", "concerned",
     [cue("wrong", "variance", "80 lengths, wrong size", tone="bad")]),
    ("bilal", "I read three papers. The order, the note and the picking "
     "slip.",
     "قرأت ثلاث أوراق: الطلبية وإشعار التسليم وقسيمة التجهيز.", "neutral",
     [cue("three", "three_docs", "order · note · picking slip",
          tone="key")]),
    ("tarek", "And?",
     "و؟", "neutral",
     [cue("And", "question", "and?")]),
    ("bilal", "The word bar appears nine times across the three.",
     "كلمة «حديد تسليح» ترد تسع مرات في الثلاث.", "neutral",
     [cue("nine", "log_list", "“bar” × 9", tone="warn")]),
    ("tarek", "And the sixteen?",
     "والستة عشر؟", "neutral",
     [cue("sixteen", "steel", "and the size?")]),
    ("bilal", "Once. On the order, and nowhere else.",
     "مرة واحدة. على الطلبية، ولا مكان آخر.", "concerned",
     [cue("Once", "flag_alert", "“16” × 1", tone="bad")]),
    ("tarek", "So the picker was never told.",
     "إذاً المجهّز لم يُخبَر أبداً.", "neutral",
     [cue("told", "no_name", "he was never told", tone="key")]),
    ("bilal", "He was told bar. He picked bar. He picked the nearest "
     "pallet, which is what anybody does.",
     "قيل له حديد تسليح، فجهّز حديد تسليح. أخذ أقرب منصة، وهذا ما يفعله أي "
     "أحد.", "neutral",
     [cue("which", "role_card", "the nearest pallet, WHICH is what anybody "
          "does", tone="key", term=True)]),
    ("tarek", "Then write the rule about the noun. No paper says bar again.",
     "إذاً اكتب القاعدة عن الاسم. لا ورقة تقول «حديد تسليح» بعد اليوم.",
     "neutral",
     [cue("rule", "block_rule", "the rule about the noun", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Listening 4 · Audio 4",
    mode="inPerson",
    title="Nine times bar, once sixteen",
    titleAr="تسع مرات حديد، ومرة واحدة ستة عشر",
    setting="head office · an investigation that took three papers and a "
            "pencil",
    settingAr="الإدارة العامة · تحقيق استغرق ثلاث أوراق وقلماً",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The three papers Eng. Bilal read",
          "الأوراق الثلاث التي قرأها المهندس بلال", "three_docs"),
         ("How many times each word appears",
          "كم مرة ترد كل كلمة", "log_list"),
         ("Why the picker is not blamed",
          "لماذا لا يُلام المجهّز", "no_name"),
         ("The rule that comes out of it",
          "القاعدة التي تخرج من ذلك", "block_rule")],
        "Nobody lied and nobody was lazy. A word appeared nine times and a "
        "number appeared once, and that was enough to send the wrong steel "
        "to a building site.",
        "لم يكذب أحد ولم يتكاسل أحد. كلمة وردت تسع مرات ورقم ورد مرة، وكفى "
        "ذلك لإرسال الحديد الخطأ إلى ورشة بناء."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a picking slip", "the paper that tells the store man what to "
          "collect", "قسيمة تجهيز",
          "الورقة التي تخبر أمين المستودع بما يجمعه", "log_list"),
         ("a specification", "the exact description of what we want",
          "مواصفة", "الوصف الدقيق لما نريده", "match_docs"),
         ("to appear", "to be found written there", "يرد",
          "يوجد مكتوباً هناك", "ref_line"),
         ("a noun", "the word that names the thing", "الاسم",
          "الكلمة التي تسمّي الشيء", "suffix_tag"),
         ("a rule", "something everybody must follow", "قاعدة",
          "أمر يجب أن يتبعه الجميع", "block_rule")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "If the size appears once on the first paper and never again, the "
        "size will not arrive. Make the noun carry the specification on "
        "every paper it travels on.",
        "إن ورد القياس مرة على الورقة الأولى ولم يرد بعدها، فالقياس لن يصل. "
        "اجعل الاسم يحمل المواصفة على كل ورقة يسافر عليها.",
        "suffix_tag"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("Which three papers did Eng. Bilal read?",
          "ما الأوراق الثلاث التي قرأها المهندس بلال؟"),
         ("How many times does the word bar appear?",
          "كم مرة ترد كلمة «حديد تسليح»؟"),
         ("Where does the number sixteen appear?",
          "أين يرد الرقم ستة عشر؟"),
         ("Why did the picker take the nearest pallet?",
          "لماذا أخذ المجهّز أقرب منصة؟"),
         ("What does Mr. Tarek ask Eng. Bilal to write?",
          "ماذا يطلب السيد طارق من المهندس بلال أن يكتب؟")]),
    discussion=common.talk(
        "Eng. Bilal found the cause by counting words on three papers. What "
        "could you find in your own job by counting words that way?",
        "وجد المهندس بلال السبب بعدّ الكلمات في ثلاث أوراق. ماذا يمكن أن تجد "
        "في عملك بالطريقة نفسها؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u6a4")
