# -*- coding: utf-8 -*-
"""Companion Unit 5, Listening 2 — Audio 2: How a container is cleared."""
import common
from common import cue

SPK = {
    "officer": common.guest(
        "The officer", "Customs hall, Lattakia", "صالة الجمارك، اللاذقية",
        "delgado", "en-US-AndrewNeural", "the customs hall", "reception",
        "left", color="#8fa5c9", placeAr="صالة الجمارك"),
    "colleague": common.guest(
        "The new colleague", "First week on the desk", "الأسبوع الأول",
        "fadi", "en-US-SteffanNeural", "the customs hall", "reception",
        "right", color="#6fbf73", placeAr="صالة الجمارك"),
}

D = [
    ("officer", "Five steps. Learn them in order and you will never be "
     "lost.",
     "خمس خطوات. احفظها بالترتيب فلن تضيع أبداً.", "neutral",
     [cue("Five", "agenda", "five steps, in order", tone="key",
          term=True)]),
    ("colleague", "What is step one?",
     "ما الخطوة الأولى؟", "neutral",
     [cue("one", "question", "step one?")]),
    ("officer", "The papers are submitted. Usually by the clearing agent, "
     "sometimes by the importer.",
     "تُقدَّم الأوراق. عادةً من المخلّص، وأحياناً من المستورد.", "neutral",
     [cue("submitted", "three_docs", "1 · papers are submitted",
          tone="key")]),
    ("colleague", "And step two?",
     "والخطوة الثانية؟", "neutral",
     [cue("two", "question", "step two?")]),
    ("officer", "The declaration is checked against the bill of lading. Six "
     "fields must match.",
     "يُقابَل البيان الجمركي ببوليصة الشحن. ويجب تطابق ستة حقول.", "neutral",
     [cue("checked", "match_docs", "2 · six fields must match",
          tone="key")]),
    ("colleague", "What happens if one does not?",
     "ماذا يحدث إن لم يتطابق أحدها؟", "concerned",
     [cue("not", "flag_alert", "and if one does not?")]),
    ("officer", "The file is held. That is not step three. That is outside "
     "the five steps.",
     "يُحجز الملف. وهذه ليست الخطوة الثالثة، بل خارج الخطوات الخمس.",
     "neutral",
     [cue("held", "freeze", "held · outside the five", tone="bad")]),
    ("colleague", "So step three is for the ones that match.",
     "إذاً الخطوة الثالثة لما يتطابق.", "neutral",
     [cue("match", "approve", "three is for the matching ones")]),
    ("officer", "Step three is the duty. It is calculated and it is paid. "
     "Nothing moves before it is paid.",
     "الخطوة الثالثة هي الرسم الجمركي: يُحتسب ويُدفع. ولا شيء يتحرك قبل "
     "دفعه.", "neutral",
     [cue("duty", "money_ready", "3 · duty calculated and paid",
          tone="key")]),
    ("colleague", "Step four?",
     "والخطوة الرابعة؟", "neutral",
     [cue("four", "question", "step four?")]),
    ("officer", "The container is released and a release note is issued.",
     "يُفرج عن الحاوية ويصدر إشعار إفراج.", "neutral",
     [cue("released", "padlock_open", "4 · released, note issued",
          tone="key")]),
    ("colleague", "And step five is the truck.",
     "والخطوة الخامسة هي الشاحنة.", "neutral",
     [cue("truck", "lorry", "step five = the truck?")]),
    ("officer", "Step five is the gate. The goods are counted and the count "
     "is recorded. Notice something about all five steps.",
     "الخطوة الخامسة هي البوابة: تُعدّ البضاعة ويُسجَّل العدد. ولاحظ شيئاً في "
     "الخطوات الخمس كلها.", "neutral",
     [cue("counted", "inspect", "5 · counted and recorded", tone="key")]),
    ("colleague", "Nobody is named in any of them.",
     "لا يُذكر اسم أحد في أي منها.", "surprised",
     [cue("named", "no_name", "no names anywhere", tone="key",
          term=True)]),
    ("officer", "Good. That is the whole idea. The steps do not care who is "
     "working today.",
     "جيد. هذه هي الفكرة كلها. الخطوات لا تهتم بمن يداوم اليوم.", "warm",
     [cue("care", "shield", "the steps outlive the people", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Listening 2 · Audio 2",
    mode="inPerson",
    title="How a container is cleared",
    titleAr="كيف تُخلَّص الحاوية",
    setting="the customs hall at Lattakia · five steps, taught on a first "
            "week",
    settingAr="صالة الجمارك في اللاذقية · خمس خطوات تُعلَّم في أسبوع أول",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The five steps, in order",
          "الخطوات الخمس بالترتيب", "agenda"),
         ("How many fields must match, and between which papers",
          "كم حقلاً يجب أن يتطابق، وبين أي ورقتين", "match_docs"),
         ("Why being held is not one of the steps",
          "لماذا الحجز ليس إحدى الخطوات", "freeze"),
         ("What all five steps have in common",
          "ما يجمع الخطوات الخمس", "no_name")],
        "Five steps, and not one of them names a person. That is not an "
        "accident of grammar — it is the design.",
        "خمس خطوات، ولا واحدة منها تذكر شخصاً. وهذا ليس مصادفة نحوية، بل "
        "تصميم."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("clearance", "getting goods through customs", "تخليص",
          "إخراج البضاعة من الجمارك", "stamp_ok"),
         ("a duty", "the tax paid when goods enter a country", "رسم جمركي",
          "ضريبة تُدفع عند دخول البضاعة البلد", "money_ready"),
         ("to submit", "to hand in officially", "يقدّم",
          "يسلّم رسمياً", "three_docs"),
         ("a release note", "the paper that lets the container go",
          "إشعار إفراج", "الورقة التي تسمح للحاوية بالمغادرة", "padlock_open"),
         ("a process", "steps that happen in a fixed order", "عملية",
          "خطوات تجري بترتيب ثابت", "agenda")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A procedure written without names outlives the people who run it. "
        "That is why the passive is the natural voice of customs, and of "
        "every process that must survive a change of staff.",
        "الإجراء المكتوب بلا أسماء يعيش أطول ممن ينفّذونه. ولهذا كان المبني "
        "للمجهول صوت الجمارك الطبيعي، وصوت كل عملية يجب أن تنجو من تغيّر "
        "الموظفين.",
        "shield"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What are the five steps?", "ما الخطوات الخمس؟"),
         ("How many fields must match, and between which two documents?",
          "كم حقلاً يجب أن يتطابق، وبين أي وثيقتين؟"),
         ("Why does the officer say being held is outside the five steps?",
          "لماذا يقول الموظف إن الحجز خارج الخطوات الخمس؟"),
         ("What must happen before anything moves?",
          "ماذا يجب أن يحدث قبل أن يتحرك أي شيء؟"),
         ("What does the new colleague notice about all five steps?",
          "ماذا يلاحظ الزميل الجديد على الخطوات الخمس؟")]),
    discussion=common.talk(
        "The officer says the steps do not care who is working today. Is "
        "there anything in your own job that only works because of who you "
        "are?",
        "يقول الموظف إن الخطوات لا تهتم بمن يداوم اليوم. هل في عملك ما لا "
        "ينجح إلا لأنك أنت من يؤديه؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u5a2")
