# -*- coding: utf-8 -*-
"""Book 1, Unit 9, Text 7 — nine days inside the group, and no invoice.

Written at low B1 from the start: short sentences, past simple, no
passives, no figurative language. Narration speed 0.64.
"""
import common

NARR9 = {"voice": "en-US-AndrewNeural", "rate": "-8%", "look": "narrator_m"}

P = common.paras([
    ("The container waits", "الحاوية تنتظر", "port", [
        ("A container of industrial cleaner reached Lattakia on the 3rd of "
         "the month.",
         "وصلت حاوية منظّف صناعي إلى اللاذقية في الثالث من الشهر.",
         [{"at": "Lattakia", "icon": "cargo_ship", "label": "Lattakia · the 3rd"}]),
        ("Komosh clears a container in three days. This one took nine.",
         "تُخلّص كوموش الحاوية في ثلاثة أيام. وهذه أخذت تسعة.",
         [{"at": "nine", "icon": "clock_late", "label": "3 days → 9 days",
           "tone": "bad", "big": True}]),
        ("Two of Mr. Samir's staff were on leave that week. The customs "
         "office also changed one form on the 5th.",
         "كان اثنان من موظفي السيد سمير في إجازة ذلك الأسبوع. كما غيّر مكتب "
         "الجمارك استمارة واحدة في الخامس.",
         [{"at": "leave", "icon": "users_group", "label": "two staff on leave"}]),
        ("Nobody was lazy. The work was simply slower than usual.",
         "لم يكن أحد كسولاً. كان العمل أبطأ من المعتاد فحسب.",
         [{"at": "slower", "icon": "two_clocks", "label": "slower, not careless"}]),
    ]),
    ("The empty shelf", "الرفّ الفارغ", "plant", [
        ("Chemco sells this cleaner to the Alten IL shops. The depot ran out "
         "on the 8th.",
         "تبيع كيمكو هذا المنظّف لمتاجر ألتِن. ونفد المخزون من المستودع في "
         "الثامن.",
         [{"at": "out", "icon": "empty_account", "label": "depot empty · the 8th",
           "tone": "bad"}]),
        ("Ms. Maya asked for sixty cases. She got twenty.",
         "طلبت السيدة مايا ستين صندوقاً. فحصلت على عشرين.",
         [{"at": "sixty", "icon": "crate", "label": "60 asked · 20 sent",
           "tone": "bad", "big": True}]),
        ("Three shops had nothing to sell for four days.",
         "ثلاثة متاجر لم يكن لديها ما تبيعه أربعة أيام.",
         [{"at": "Three", "icon": "shop", "label": "3 shops · 4 days"}]),
        ("Customers went to another shop and bought another brand.",
         "ذهب الزبائن إلى متجر آخر واشتروا علامة أخرى.",
         [{"at": "Customers", "icon": "queue", "label": "customers went elsewhere",
           "tone": "bad"}]),
    ]),
    ("Nobody sends a bill", "لا أحد يرسل فاتورة", "bank", [
        ("Huda looked for the cost of the nine days. She did not find one.",
         "بحثت هدى عن تكلفة الأيام التسعة. فلم تجد أي تكلفة.",
         [{"at": "cost", "icon": "ledger", "label": "where is the cost?"}]),
        ("Komosh is part of the group. So Chemco never sends Komosh a bill.",
         "كوموش جزء من المجموعة. لذلك لا ترسل كيمكو لكوموش فاتورة أبداً.",
         [{"at": "bill", "icon": "invoice", "label": "no invoice inside the group",
           "term": True}]),
        ("So Huda counted the lost sales herself. The nine days cost the "
         "group about one million four hundred thousand lira.",
         "لذلك حسبت هدى المبيعات الضائعة بنفسها. كلّفت الأيام التسعة "
         "المجموعة نحو مليون وأربعمئة ألف ليرة.",
         [{"at": "million", "icon": "profit_loss",
           "label": "≈ 1,400,000 lira lost", "tone": "bad", "big": True}]),
        ("No company wrote that number in its accounts.",
         "لم تكتب أي شركة ذلك الرقم في حساباتها.",
         [{"at": "accounts", "icon": "statement", "label": "in nobody's accounts"}]),
    ]),
    ("One line in the report", "سطر واحد في التقرير", "office_damascus", [
        ("Karim added one line to the monthly report. Days late, and sales "
         "lost.",
         "أضاف كريم سطراً واحداً إلى التقرير الشهري. أيام التأخير، "
         "والمبيعات الضائعة.",
         [{"at": "line", "icon": "log_list", "label": "days late · sales lost",
           "tone": "good"}]),
        ("Komosh still does not pay Chemco. Nothing changed in the accounts.",
         "ما زالت كوموش لا تدفع لكيمكو. ولم يتغيّر شيء في الحسابات.",
         [{"at": "pay", "icon": "money_part", "label": "still no payment"}]),
        ("But now every manager sees the number every month.",
         "لكن الآن يرى كل مدير الرقم كل شهر.",
         [{"at": "number", "icon": "approve", "label": "everyone can see it",
           "tone": "good", "big": True}]),
        ("In the next three months, Komosh cleared every container in four "
         "days or less.",
         "في الأشهر الثلاثة التالية، خلّصت كوموش كل حاوية في أربعة أيام أو "
         "أقل.",
         [{"at": "four", "icon": "clock_fast", "label": "9 days → 4 days",
           "tone": "good", "big": True}]),
    ]),
])

LESSON = common.reading(
    unit="Unit 9 · Problems", number="Text 7",
    title="Nine days", titleAr="تسعة أيام",
    speechScale=0.64,
    setting="A delay between two companies of the same group — and the cost "
            "that nobody wrote down",
    settingAr="تأخير بين شركتين من المجموعة نفسها — والتكلفة التي لم يكتبها "
              "أحد",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "A container that took nine days instead of three",
             "ar": "حاوية أخذت تسعة أيام بدل ثلاثة", "icon": "clock_late"},
            {"en": "Three shops with nothing to sell",
             "ar": "ثلاثة متاجر بلا شيء تبيعه", "icon": "shop"},
            {"en": "Why nobody sent anybody a bill",
             "ar": "لماذا لم يرسل أحد فاتورة لأحد", "icon": "invoice"},
            {"en": "The one line that changed it",
             "ar": "السطر الواحد الذي غيّر الأمر", "icon": "log_list"},
        ],
        "teaser": {
            "en": "One company of the group was late. Another company of the "
                  "group lost the sales. Nobody paid anything, so it kept "
                  "happening.",
            "ar": "تأخّرت شركة من المجموعة. وخسرت شركة أخرى من المجموعة "
                  "المبيعات. ولم يدفع أحد شيئاً، فاستمر الأمر."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "to clear goods",
             "def": "to take goods out of customs legally",
             "ar": "تخليص البضاعة",
             "arDef": "إخراج البضاعة من الجمارك بشكل قانوني",
             "icon": "match_docs"},
            {"term": "a delay", "def": "when something happens later than planned",
             "ar": "تأخير", "arDef": "حين يحدث شيء بعد الوقت المخطط",
             "icon": "clock_late"},
            {"term": "lost sales",
             "def": "money the company did not earn because it had no goods",
             "ar": "مبيعات ضائعة",
             "arDef": "مال لم تكسبه الشركة لأنها لم تملك بضاعة",
             "icon": "profit_loss"},
            {"term": "to charge a company",
             "def": "to ask another company to pay for something",
             "ar": "مطالبة شركة بالدفع",
             "arDef": "أن تطلب من شركة أخرى أن تدفع ثمن شيء",
             "icon": "invoice"},
            {"term": "a monthly report",
             "def": "a paper that shows each month's numbers",
             "ar": "تقرير شهري", "arDef": "ورقة تُظهر أرقام كل شهر",
             "icon": "log_list"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Write down what a delay costs, even when it happens inside "
              "your own group. A cost that nobody writes down is a cost that "
              "nobody fixes.",
        "ar": "اكتب ما يكلّفه التأخير، حتى حين يحدث داخل مجموعتك. فالتكلفة "
              "التي لا يكتبها أحد هي تكلفة لا يصلحها أحد.",
        "icon": "log_list"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "When did the container reach Lattakia, and how long did "
                   "Komosh take to clear it?",
             "ar": "متى وصلت الحاوية إلى اللاذقية، وكم أخذت كوموش لتخليصها؟"},
            {"en": "Give two reasons why Komosh was slow that week.",
             "ar": "اذكر سببين لبطء كوموش ذلك الأسبوع."},
            {"en": "What happened in the three Alten IL shops?",
             "ar": "ماذا حدث في متاجر ألتِن الثلاثة؟"},
            {"en": "Why did Huda find no cost for the nine days?",
             "ar": "لماذا لم تجد هدى أي تكلفة للأيام التسعة؟"},
            {"en": "How much did the delay cost the group?",
             "ar": "كم كلّف التأخير المجموعة؟"},
            {"en": "What did Karim change, and what happened in the next "
                   "three months?",
             "ar": "ماذا غيّر كريم، وماذا حدث في الأشهر الثلاثة التالية؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "Komosh never pays Chemco for a late container. Is that right? "
              "In your company, does one department pay another when it "
              "causes a delay?",
        "ar": "كوموش لا تدفع لكيمكو أبداً ثمن حاوية متأخرة. هل هذا صحيح؟ وفي "
              "شركتك، هل يدفع قسم لقسم آخر حين يسبّب تأخيراً؟"},
)

# The Unit 9 set uses its own narrator voice, and reading() hardcodes the
# Book 2 one, so it is set here instead of passed in.
LESSON["narrator"] = NARR9

if __name__ == "__main__":
    common.write(LESSON, "u9text7")
