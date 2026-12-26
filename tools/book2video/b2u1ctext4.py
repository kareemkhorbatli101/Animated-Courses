# -*- coding: utf-8 -*-
"""Case pack, Text 4 — a customer becomes a supplier, and leverage changes hands."""
import common

P = common.paras([
    ("One year, one direction", "عام واحد، واتجاه واحد", "shanghai", [
        ("For one year the relationship has been simple.",
         "طوال عام كانت العلاقة بسيطة.",
         [{"at": "simple", "icon": "handshake", "label": "one simple year"}]),
        ("NorthBridge buys cement from Al-Hasan, pays on time, and Ms. Chen "
         "telephones Rami when there is news.",
         "تشتري نورثبريدج الإسمنت من الحسن، وتدفع في موعدها، وتتصل السيدة تشن "
         "برامي حين يكون هناك خبر.",
         [{"at": "pays", "icon": "paid", "label": "buys · pays on time"}]),
        ("Rami has placed eleven orders with her group since January, and nine "
         "have shipped.",
         "قدّم رامي أحد عشر طلباً لمجموعتها منذ كانون الثاني، وشُحن تسعة.",
         [{"at": "eleven", "icon": "po", "label": "11 placed · 9 shipped"}]),
    ]),
    ("A machines division", "قسم للآلات", "shanghai", [
        ("Now NorthBridge has opened a machines division, and Ms. Chen would like "
         "to sell packing machines to Al-Hasan.",
         "الآن افتتحت نورثبريدج قسماً للآلات، وتريد السيدة تشن أن تبيع آلات تعبئة "
         "للحسن.",
         [{"at": "division", "icon": "factory", "label": "a machines division"}]),
        ("Chemac has asked for two, so the timing is good.",
         "وقد طلبت شيماك آلتين، فالتوقيت مناسب.",
         [{"at": "two", "icon": "valve", "label": "Chemac wants two"}]),
        ("At the review Mr. Adnan smiled and said, “So now they are our customer "
         "and our supplier. Good. That is how a group grows.”",
         "في المراجعة ابتسم السيد عدنان وقال: «إذاً هم الآن زبوننا ومورّدنا. "
         "جيد. هكذا تنمو المجموعة».",
         [{"at": "customer", "icon": "swap", "label": "customer and supplier"}]),
    ]),
    ("What it changes", "ما يتغيّر", "damascus", [
        ("Rami agrees that it is good, and he can also see what it changes.",
         "يوافق رامي على أنه أمر جيد، ويرى في الوقت نفسه ما يتغيّر.",
         [{"at": "changes", "icon": "exchange", "label": "what it changes"}]),
        ("Today, when a shipment is late, he can telephone Ms. Chen and complain, "
         "and she will apologise and fix it.",
         "اليوم، حين تتأخر شحنة، يستطيع أن يتصل بالسيدة تشن ويشكو، فتعتذر "
         "وتصلح الأمر.",
         [{"at": "complain", "icon": "phone_call", "label": "complain · she fixes it"}]),
        ("She wants to keep selling cement to her own customers.",
         "فهي تريد أن تستمر في بيع الإسمنت لزبائنها.",
         [{"at": "wants", "icon": "loyalty", "label": "she needs the cement"}]),
        ("Tomorrow, when a shipment is late, he will be complaining to a company "
         "that he also owes money to.",
         "وغداً، حين تتأخر شحنة، سيكون يشكو إلى شركة يدين لها بالمال أيضاً.",
         [{"at": "owes", "icon": "invoice_unpaid", "label": "and he owes them money"}]),
    ]),
    ("The word is leverage", "الكلمة هي القوة التفاوضية", "boardroom", [
        ("There is a word for this in trade, and the word is leverage.",
         "لهذا كلمة في التجارة، وهي القوة التفاوضية.",
         [{"at": "leverage", "icon": "scale_fair", "label": "leverage"}]),
        ("Rami has had it for a year without noticing, because the money only "
         "moved one way.",
         "كانت لرامي طوال عام دون أن يلاحظ، لأن المال كان يتحرك في اتجاه واحد.",
         [{"at": "noticing", "icon": "cashflow", "label": "money moved one way"}]),
        ("When money moves both ways, a complaint about a late ship can be "
         "answered with a question about an unpaid invoice.",
         "وحين يتحرك المال في الاتجاهين، تُقابَل الشكوى من سفينة متأخرة بسؤال عن "
         "فاتورة غير مدفوعة.",
         [{"at": "both", "icon": "net_balance", "label": "both ways now"}]),
    ]),
    ("Write it down first", "اكتبها أولاً", "boardroom", [
        ("None of this is a reason to refuse.",
         "ليس شيء من هذا سبباً للرفض.",
         [{"at": "refuse", "icon": "approve", "label": "not a reason to refuse"}]),
        ("It is a reason to write things down before the first problem instead of "
         "after it.",
         "بل سبب لكتابة الأمور قبل المشكلة الأولى لا بعدها.",
         [{"at": "before", "icon": "contract", "label": "write it before, not after"}]),
        ("Which contract covers what, who pays whom first, and what happens if "
         "one side is late.",
         "أي عقد يغطّي ماذا، ومن يدفع لمن أولاً، وما يحدث إن تأخر أحد الطرفين.",
         [{"at": "covers", "icon": "three_docs", "label": "three things to agree"}]),
        ("Mr. Adnan agreed, and asked Karim to draft it. “A good partner,” he "
         "said, “is one you have agreed with while you still like each other.”",
         "وافق السيد عدنان وطلب من كريم أن يصوغها. وقال: «الشريك الجيد هو من "
         "اتفقت معه وأنتما لا تزالان على وفاق».",
         [{"at": "partner", "icon": "partnership", "label": "agree while you still get on"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Case Text 4",
    title="The supplier who wants to be a seller",
    titleAr="المورّد الذي يريد أن يصبح بائعاً",
    setting="Damascus and Shanghai · a customer becomes a supplier, and one "
            "quiet advantage disappears",
    settingAr="دمشق وشانغهاي · زبون يصبح مورّداً، وميزة هادئة تتبدّد",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "How the relationship has worked for a year",
             "ar": "كيف سارت العلاقة طوال عام", "icon": "handshake"},
            {"en": "What NorthBridge has opened, and what it wants to sell",
             "ar": "ما افتتحته نورثبريدج، وما تريد بيعه", "icon": "factory"},
            {"en": "What leverage is, and why Rami has had it",
             "ar": "ما القوة التفاوضية، ولماذا كانت لرامي", "icon": "scale_fair"},
            {"en": "The three things Mr. Adnan wants written down",
             "ar": "الأمور الثلاثة التي يريد السيد عدنان كتابتها", "icon": "three_docs"},
        ],
        "teaser": {
            "en": "Rami has had an advantage all year without knowing it. He is "
                  "about to lose it to good news.",
            "ar": "كانت لرامي ميزة طوال العام دون أن يدري. وهو على وشك أن "
                  "يفقدها بسبب خبر جيد."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a division", "def": "one part of a larger company",
             "ar": "قسم", "arDef": "جزء من شركة أكبر", "icon": "factory"},
            {"term": "leverage", "def": "the power you have in a negotiation",
             "ar": "القوة التفاوضية", "arDef": "القوة التي تملكها في التفاوض",
             "icon": "scale_fair"},
            {"term": "an unpaid invoice", "def": "a bill that has not been paid",
             "ar": "فاتورة غير مدفوعة", "arDef": "فاتورة لم تُسدَّد",
             "icon": "invoice_unpaid"},
            {"term": "to draft", "def": "to write a first version of a document",
             "ar": "يصوغ", "arDef": "يكتب النسخة الأولى من مستند", "icon": "contract"},
            {"term": "to owe money", "def": "to have to pay somebody",
             "ar": "يدين بمال", "arDef": "عليه أن يدفع لأحد", "icon": "invoice_due"},
            {"term": "a shipment", "def": "goods sent together on one journey",
             "ar": "شحنة", "arDef": "بضائع تُرسل معاً في رحلة واحدة",
             "icon": "cargo_ship"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Every good partnership changes the balance of power, usually "
              "without a meeting. Write the terms while both sides are still "
              "pleased with each other.",
        "ar": "كل شراكة جيدة تغيّر توازن القوة، وغالباً دون اجتماع. فاكتب "
              "الشروط وكلا الطرفين لا يزال راضياً عن الآخر.",
        "icon": "contract"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How has the relationship with NorthBridge worked for the "
                   "last year?",
             "ar": "كيف سارت العلاقة مع نورثبريدج في العام الماضي؟"},
            {"en": "What has NorthBridge now opened, and what does it want to sell?",
             "ar": "ما الذي افتتحته نورثبريدج، وما تريد بيعه؟"},
            {"en": "In your own words, what is leverage?",
             "ar": "بكلماتك، ما القوة التفاوضية؟"},
            {"en": "What can go wrong when money moves in both directions?",
             "ar": "ما الذي قد يختل حين يتحرك المال في الاتجاهين؟"},
            {"en": "What did Mr. Adnan ask Karim to do, and why now?",
             "ar": "ماذا طلب السيد عدنان من كريم، ولماذا الآن؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Mr. Adnan says a good partner is one you have agreed with while "
              "you still like each other. Is it rude to ask for a written "
              "agreement from somebody who has never let you down?",
        "ar": "يقول السيد عدنان إن الشريك الجيد من اتفقت معه وأنتما على وفاق. "
              "هل من الوقاحة أن تطلب اتفاقاً مكتوباً من شخص لم يخذلك يوماً؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1ctext4")
