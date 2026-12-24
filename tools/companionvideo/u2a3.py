# -*- coding: utf-8 -*-
"""Companion Unit 2, Listening 3 — Audio 3: Rami explains the trial order."""
import common
from common import cue

RAMI = {"voice": common.CAST["rami"]["voice"], "rate": common.RATE,
        "look": common.CAST["rami"]["look"]}

P = common.paras([
    ("The size of it", "حجمها", "port", [
        ("The trial order is 200 bags, not 4,000.",
         "الطلبية التجريبية مئتا كيس، لا أربعة آلاف.",
         [cue("200", "crate", "200, not 4,000", tone="key", term=True)]),
    ]),
    ("What it must do", "ما يجب أن تفعله", "port", [
        ("They don't have to be perfect. They do have to tell us if "
         "anything goes wrong.",
         "ليس عليها أن تكون مثالية. لكن عليهم أن يخبرونا إن حدث خطأ ما.",
         [cue("don't", "approve", "don't have to be perfect"),
          cue("do", "block_rule", "do have to tell us", tone="key")]),
    ]),
    ("At the gate", "عند البوابة", "port", [
        ("Count them at the gate, please, all 200.",
         "عدّوها عند البوابة من فضلكم، المئتين كلها.",
         [cue("Count", "inspect", "count at the gate")]),
        ("If 6 are damaged, I want to know on the same day.",
         "إن تلفت ستة، أريد أن أعرف في اليوم نفسه.",
         [cue("same", "clock_fast", "same day", tone="warn")]),
    ]),
    ("The real test", "الاختبار الحقيقي", "port", [
        ("A supplier who says nothing on a trial order will say nothing on "
         "a big order.",
         "المورّد الذي يصمت في طلبية تجريبية سيصمت في طلبية كبيرة.",
         [cue("nothing", "phone_off", "silence now = silence later",
              tone="bad")]),
        ("That is the real test.",
         "هذا هو الاختبار الحقيقي.",
         [cue("test", "inspect", "the real test", tone="key")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[2], number="Listening 3 · Audio 3",
    narrator=RAMI,
    title="Rami explains the trial order",
    titleAr="رامي يشرح الطلبية التجريبية",
    setting="a telephone call to the depot · what a first order is really "
            "for",
    settingAr="مكالمة إلى المستودع · ما الغرض الحقيقي من الطلبية الأولى",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How many bags, against how many were wanted",
          "كم كيساً، مقابل العدد المطلوب", "crate"),
         ("The thing they do NOT have to be",
          "الأمر الذي لا يلزم أن تكونه", "approve"),
         ("What must happen the same day",
          "ما يجب أن يحدث في اليوم نفسه", "clock_fast"),
         ("What a trial order is really testing",
          "ما الذي تختبره الطلبية التجريبية حقاً", "inspect")],
        "Two hundred bags are not a purchase. They are a question, and the "
        "answer is not about the bags at all.",
        "مئتا كيس ليست عملية شراء، بل سؤال، والجواب لا يتعلق بالأكياس "
        "إطلاقاً."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a trial order", "a small first order, to see what happens",
          "طلبية تجريبية", "طلبية أولى صغيرة لمعرفة ما سيحدث", "crate"),
         ("damaged", "broken or spoiled", "تالف", "مكسور أو فاسد",
          "bottle_bad"),
         ("to count", "to find how many there are", "يعدّ",
          "يعرف كم العدد", "inspect"),
         ("the gate", "where goods come into the depot", "البوابة",
          "حيث تدخل البضاعة إلى المستودع", "door_open"),
         ("a standard", "the level that goods must reach", "مواصفة",
          "المستوى الذي يجب أن تبلغه البضاعة", "shield")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "A trial order does not test the goods. It tests whether the "
        "supplier will telephone you on a bad day, and that is the only "
        "thing a big order needs.",
        "الطلبية التجريبية لا تختبر البضاعة، بل تختبر هل سيتصل بك المورّد في "
        "يوم سيّئ، وهذا وحده ما تحتاجه الطلبية الكبيرة.",
        "phone_call"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("How many bags are in the trial order?",
          "كم كيساً في الطلبية التجريبية؟"),
         ("What do the bags NOT have to be?",
          "ما الذي لا يلزم أن تكونه الأكياس؟"),
         ("What does Rami want to happen at the gate?",
          "ماذا يريد رامي أن يحدث عند البوابة؟"),
         ("If six bags are damaged, when does he want to know?",
          "إن تلفت ستة أكياس، متى يريد أن يعرف؟"),
         ("What is the real test of the trial order?",
          "ما الاختبار الحقيقي للطلبية التجريبية؟")]),
    discussion=common.talk(
        "Would you rather have a supplier whose goods are perfect and who "
        "never calls, or one whose goods are good and who calls at once?",
        "أيّهما تفضّل: مورّد بضاعته مثالية ولا يتصل أبداً، أم مورّد بضاعته "
        "جيدة ويتصل فوراً؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u2a3")
