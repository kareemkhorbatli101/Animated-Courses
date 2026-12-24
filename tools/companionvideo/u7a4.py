# -*- coding: utf-8 -*-
"""Companion Unit 7, Listening 4 — Audio 4: Two answers out of three."""
import common
from common import cue

SPK = {
    "maya": common.person("maya", "the Altintash office", "practice_office",
                          "left", placeAr="مكتب ألتنتاش"),
    "sales": common.guest(
        "The salesman", "Altintash, Damascus", "ألتنتاش، دمشق",
        "fadi", "en-US-SteffanNeural", "the Altintash office",
        "practice_office", "right", color="#5f8f6f",
        placeAr="مكتب ألتنتاش"),
}

D = [
    ("maya", "Read these two side by side. Yours, and theirs.",
     "اقرأ هاتين جنباً إلى جنب: رسالتك ورسالتهم.", "neutral",
     [cue("side", "two_docs", "two quotations, side by side", tone="key")]),
    ("sales", "Mine has the price.",
     "رسالتي فيها السعر.", "neutral",
     [cue("price", "price_tag", "mine has the price")]),
    ("maya", "He asked three questions. How many did you answer?",
     "طرح ثلاثة أسئلة. فكم أجبت منها؟", "neutral",
     [cue("three", "question", "three questions asked", tone="key")]),
    ("sales", "One.",
     "واحداً.", "concerned",
     [cue("One", "variance", "one of three", tone="bad")]),
    ("maya", "And theirs?",
     "وهم؟", "neutral",
     [cue("theirs", "question", "and theirs?")]),
    ("sales", "All three. In the first email.",
     "الثلاثة كلها، في الرسالة الأولى.", "concerned",
     [cue("All", "match_docs", "all three · first email", tone="good")]),
    ("maya", "Their price was two per cent higher than yours.",
     "وسعرهم كان أعلى من سعرك بنسبة اثنين بالمئة.", "neutral",
     [cue("higher", "price_gap", "2% higher", tone="key")]),
    ("sales", "So he paid more to stop asking.",
     "إذاً دفع أكثر ليتوقف عن السؤال.", "surprised",
     [cue("asking", "clock_late", "he paid to stop asking", tone="key")]),
    ("maya", "Exactly. From now on, write his questions at the top of the "
     "page, and answer them in order.",
     "بالضبط. من الآن فصاعداً، اكتب أسئلته في رأس الصفحة وأجبها بالترتيب.",
     "warm",
     [cue("order", "agenda", "his questions at the top, answered in order",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[7], number="Listening 4 · Audio 4",
    mode="inPerson",
    title="Two answers out of three",
    titleAr="جوابان من ثلاثة",
    setting="the Altintash office · two quotations, one lost sale",
    settingAr="مكتب ألتنتاش · عرضا سعر وصفقة ضائعة",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How many questions the customer asked",
          "كم سؤالاً طرح الزبون", "question"),
         ("How many each quotation answered",
          "كم أجاب كل عرض", "match_docs"),
         ("Which price was higher",
          "أي سعر كان أعلى", "price_gap"),
         ("The rule Ms. Maya gives at the end",
          "القاعدة التي تعطيها السيدة مايا في النهاية", "agenda")],
        "He lost the order with the lower price. The whole reason fits in "
        "one sentence, and the salesman works it out himself.",
        "خسر الطلبية وسعره أقل. والسبب كله يتسع لجملة واحدة، والبائع يستنتجه "
        "بنفسه."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a quotation", "a written price for a named quantity", "عرض سعر",
          "سعر خطي لكمية محددة", "price_tag"),
         ("an enquiry", "a question from somebody who may buy", "استفسار",
          "سؤال ممن قد يشتري", "question"),
         ("in order", "one after another, as they came", "بالترتيب",
          "واحداً تلو الآخر كما وردت", "agenda"),
         ("per cent", "in each hundred", "بالمئة", "في كل مئة", "price_gap"),
         ("to lose an order", "to have the customer buy elsewhere",
          "يخسر طلبية", "أن يشتري الزبون من مكان آخر", "empty_account")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Answering two per cent cheaper is worth less than answering every "
        "question. Write the customer's questions at the top of the page, "
        "and answer them in his order, not yours.",
        "أن تكون أرخص باثنين بالمئة أقل قيمة من أن تجيب كل سؤال. اكتب أسئلة "
        "الزبون في رأس الصفحة وأجبها بترتيبه لا بترتيبك.",
        "agenda"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("How many questions did the customer ask?",
          "كم سؤالاً طرح الزبون؟"),
         ("How many did each quotation answer?",
          "كم أجاب كل عرض سعر؟"),
         ("Whose price was higher, and by how much?",
          "سعر من كان أعلى، وبكم؟"),
         ("Why did the customer pay more?",
          "لماذا دفع الزبون أكثر؟"),
         ("What must the salesman do from now on?",
          "ماذا على البائع أن يفعل من الآن فصاعداً؟")]),
    discussion=common.talk(
        "The customer paid two per cent more to stop asking. What is "
        "answering a question worth, in your own trade?",
        "دفع الزبون اثنين بالمئة أكثر ليتوقف عن السؤال. فكم تساوي إجابة سؤال "
        "في تجارتك أنت؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u7a4")
