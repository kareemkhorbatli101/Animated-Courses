# -*- coding: utf-8 -*-
"""Companion Unit 8, Listening 3 — Audio 3: Never mix two arguments."""
import common
from common import cue

LINA = {"voice": common.CAST["lina"]["voice"], "rate": common.RATE,
        "look": common.CAST["lina"]["look"]}

P = common.paras([
    ("The rule", "القاعدة", "damascus", [
        ("Never let a customer take a claim off an invoice.",
         "لا تدع زبوناً يحسم مطالبة من فاتورة أبداً.",
         [cue("claim", "split", "a claim is not a discount", tone="key")]),
    ]),
    ("What it costs him", "ماذا يكلفه ذلك", "bank", [
        ("If he does, he has two problems instead of one.",
         "إن فعل، صار لديه مشكلتان بدل واحدة.",
         [cue("two", "invoice_bad", "two problems, not one", tone="bad")]),
        ("Our system sees a late payer, and nobody in credit has heard of "
         "his pallet.",
         "يرى نظامنا دافعاً متأخراً، ولا أحد في قسم الائتمان سمع بمنصته.",
         [cue("sees", "robot", "the system sees late, not aggrieved",
              tone="key")]),
    ]),
    ("What to tell him", "ماذا تقول له", "bank", [
        ("Tell him to pay in full and claim separately.",
         "قل له أن يدفع كاملاً ويطالب منفصلاً.",
         [cue("separately", "two_docs", "pay in full · claim separately",
              tone="good")]),
    ]),
    ("Why we may ask it", "لماذا يحق لنا طلب ذلك", "damascus", [
        ("And we do the same ourselves, which is the only reason we can ask "
         "for it.",
         "ونحن نفعل الأمر نفسه، وهذا وحده سبب حقنا في طلبه.",
         [cue("same", "scale_fair", "we do it too", tone="key")]),
        ("Our last claim was settled in eleven days.",
         "آخر مطالبة لنا سُوّيت في أحد عشر يوماً.",
         [cue("eleven", "clock_fast", "settled in 11 days", tone="good")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[8], number="Listening 3 · Audio 3",
    narrator=LINA,
    title="Never mix two arguments",
    titleAr="لا تخلط جدالين أبداً",
    setting="head office · one rule, and the reason we are allowed to ask "
            "for it",
    settingAr="الإدارة العامة · قاعدة واحدة وسبب حقنا في طلبها",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What a customer must never do with a claim",
          "ما لا يجوز لزبون أن يفعله بمطالبة", "split"),
         ("Why it gives him two problems",
          "لماذا يمنحه ذلك مشكلتين", "invoice_bad"),
         ("What the credit system actually sees",
          "ماذا يرى نظام الائتمان فعلاً", "robot"),
         ("The one thing that earns us the right to ask",
          "الشيء الوحيد الذي يكسبنا حق الطلب", "scale_fair")],
        "A customer who deducts his claim thinks he has solved one problem. "
        "He has made two, and one of them is invisible to him.",
        "الزبون الذي يحسم مطالبته يظن أنه حلّ مشكلة. وقد صنع اثنتين، "
        "وإحداهما غير مرئية له."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("to deduct", "to take an amount off a bill", "يحسم",
          "يخصم مبلغاً من فاتورة", "deduct"),
         ("in full", "the whole amount, nothing held back", "كاملاً",
          "المبلغ كله دون حجز شيء", "paid"),
         ("to settle", "to pay in full and close the matter", "يسوّي",
          "يدفع كاملاً ويغلق الأمر", "handshake"),
         ("a late payer", "a customer the system shows as overdue",
          "دافع متأخر", "زبون يظهره النظام متأخراً", "invoice_due"),
         ("credit control", "the people who watch what customers owe",
          "مراقبة الائتمان", "من يراقبون ما يدين به الزبائن", "ledger")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "Pay in full, claim separately — and be the kind of company that "
        "does it too. A rule you follow yourself is the only kind you can "
        "ask of anybody else.",
        "ادفع كاملاً وطالب منفصلاً — وكن الشركة التي تفعل ذلك أيضاً. فالقاعدة "
        "التي تلتزم بها أنت هي وحدها ما يمكنك طلبه من غيرك.",
        "scale_fair"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What must a customer never do?",
          "ما الذي لا يجوز لزبون أن يفعله أبداً؟"),
         ("Why does deducting give him two problems?",
          "لماذا يمنحه الحسم مشكلتين؟"),
         ("What does the credit system see?",
          "ماذا يرى نظام الائتمان؟"),
         ("What should you tell him to do instead?",
          "ماذا ينبغي أن تطلب منه أن يفعل بدلاً من ذلك؟"),
         ("Why may Al-Hasan ask this of its customers?",
          "لماذا يحق للحسن أن تطلب هذا من زبائنها؟")]),
    discussion=common.talk(
        "Lina says the rule only works because the company follows it too. "
        "Name one rule your own company asks of others but does not keep.",
        "تقول لينا إن القاعدة لا تنجح إلا لأن الشركة تلتزم بها أيضاً. اذكر "
        "قاعدة تطلبها شركتك من غيرها ولا تلتزم بها."),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u8a3")
