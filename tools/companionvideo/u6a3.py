# -*- coding: utf-8 -*-
"""Companion Unit 6, Listening 3 — Audio 3: The two claims."""
import common
from common import cue

DANA = {"voice": common.CAST["dana"]["voice"], "rate": common.RATE,
        "look": common.CAST["dana"]["look"]}

P = common.paras([
    ("Two letters on the desk", "رسالتان على المكتب", "plant", [
        ("Read them both. Do not ask me which one was paid.",
         "اقرأهما كلتيهما. ولا تسألني أيهما دُفعت.",
         [cue("both", "two_docs", "two claims, one desk", tone="key")]),
    ]),
    ("What each one says", "ماذا تقول كل منهما", "plant", [
        ("One of them says some of the steel was damaged.",
         "إحداهما تقول إن بعض الحديد كان تالفاً.",
         [cue("damaged", "invoice_bad", "“some of the steel”", tone="bad")]),
        ("The other names the size, the pallet, the batch and the count.",
         "والأخرى تسمّي القياس والمنصة والدفعة والعدد.",
         [cue("names", "match_docs", "size · pallet · batch · count",
              tone="good")]),
    ]),
    ("The only question that matters", "السؤال الوحيد المهم", "plant", [
        ("Now tell me which one a supplier can check.",
         "والآن قل لي أيهما يستطيع المورّد التحقق منها.",
         [cue("check", "inspect", "which one can be checked?",
              tone="key")]),
        ("That is the whole lesson, and it took you one minute.",
         "هذا هو الدرس كله، وقد استغرق منك دقيقة واحدة.",
         [cue("lesson", "approve", "one minute")]),
    ]),
    ("What it cost", "ما كلفته", "plant", [
        ("The first claim was argued about for two months. The second was "
         "paid in a week.",
         "المطالبة الأولى جرى الجدال حولها شهرين. والثانية دُفعت في أسبوع.",
         [cue("months", "clock_late", "2 months vs 1 week", tone="key")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[6], number="Listening 3 · Audio 3",
    narrator=DANA,
    title="The two claims",
    titleAr="المطالبتان",
    setting="the depot office · two letters, and the one difference between "
            "them",
    settingAr="مكتب المستودع · رسالتان، والفرق الوحيد بينهما",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What the first claim says about the steel",
          "ماذا تقول المطالبة الأولى عن الحديد", "invoice_bad"),
         ("The four things the second one names",
          "الأمور الأربعة التي تسمّيها الثانية", "match_docs"),
         ("The test Ms. Dana applies",
          "الاختبار الذي تطبقه السيدة دانا", "inspect"),
         ("How long each one took to settle",
          "كم استغرقت تسوية كل منهما", "clock_late")],
        "Both claims were honest and both were about the same delivery. One "
        "took two months and the other took a week.",
        "كلتا المطالبتين صادقة وكلتاهما عن التسليمة نفسها. استغرقت إحداهما "
        "شهرين والأخرى أسبوعاً."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a claim", "a written demand for what is missing or wrong",
          "مطالبة", "طلب خطي بما ينقص أو بما هو خاطئ", "credit_note"),
         ("damaged", "broken, bent or torn", "تالف", "مكسور أو مثني أو ممزق",
          "invoice_bad"),
         ("to check", "to look and find out whether it is true", "يتحقق",
          "ينظر ليعرف هل هو صحيح", "inspect"),
         ("to settle", "to agree and finish", "يسوّي", "يتفق وينهي",
          "handshake"),
         ("to argue", "to disagree in writing or in talk", "يجادل",
          "يختلف كتابةً أو كلاماً", "price_gap")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "A claim is not strong because it is angry. It is strong because "
        "the person reading it can go and check every number in it without "
        "telephoning you.",
        "المطالبة ليست قوية لأنها غاضبة، بل لأن قارئها يستطيع التحقق من كل "
        "رقم فيها دون أن يتصل بك.",
        "match_docs"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What does the first claim say?", "ماذا تقول المطالبة الأولى؟"),
         ("What four things does the second one name?",
          "ما الأمور الأربعة التي تسمّيها الثانية؟"),
         ("What question does Ms. Dana ask the clerk?",
          "ما السؤال الذي تطرحه السيدة دانا على الموظف؟"),
         ("How long did each claim take?",
          "كم استغرقت كل مطالبة؟"),
         ("Why can a supplier not check the first one?",
          "لماذا لا يستطيع المورّد التحقق من الأولى؟")]),
    discussion=common.talk(
        "Ms. Dana does not say which claim was right. Why does she think "
        "that is not the interesting question?",
        "لا تقول السيدة دانا أي المطالبتين كانت محقة. لماذا ترى أن هذا ليس "
        "السؤال المهم؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u6a3")
