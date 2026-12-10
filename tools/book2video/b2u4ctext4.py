# -*- coding: utf-8 -*-
"""Unit 4 case pack, Text 4 — the value date and the weekend."""
import common

P = common.paras([
    ("It went that day", "خرج ذلك اليوم", "damascus", [
        ("Rami gave the bank the instruction on a Thursday afternoon and "
         "told Westgate the money was going that day.",
         "أعطى رامي البنك التعليمة بعد ظهر خميس وأخبر ويستغيت أنّ المال "
         "خارج ذلك اليوم.",
         [{"at": "Thursday", "icon": "bank_send", "label": "Thursday afternoon"}]),
        ("It was true. The money went that day.",
         "وكان ذلك صحيحاً. خرج المال ذلك اليوم.",
         [{"at": "true", "icon": "approve", "label": "it was true"}]),
        ("What he did not say, because he did not know it mattered, was the "
         "value date.",
         "أمّا ما لم يقله، لأنه لم يعرف أنه يهمّ، فتاريخ القيمة.",
         [{"at": "value", "icon": "due_date", "label": "the value date"}]),
    ]),
    ("Two dates, not one", "تاريخان، لا تاريخ واحد", "bank", [
        ("A transfer leaves on one date and becomes available on another.",
         "تخرج الحوالة في تاريخ وتتوفّر في آخر.",
         [{"at": "another", "icon": "two_clocks", "label": "leaves · becomes available"}]),
        ("The second date is the one a factory cares about.",
         "والتاريخ الثاني هو الذي يهمّ المصنع.",
         [{"at": "factory", "icon": "factory", "label": "the factory's date"}]),
        ("Mr. Haitham's note on the advice said: value two working days.",
         "وقالت ملاحظة السيد هيثم على الإشعار: القيمة بعد يومي عمل.",
         [{"at": "note", "icon": "handwritten", "label": "“value two working days”"}]),
    ]),
    ("Two weekends and a holiday", "نهايتا أسبوع وعطلة", "bank", [
        ("Thursday plus two working days was Monday, because Friday and "
         "Saturday are not working days in Damascus.",
         "الخميس زائد يومي عمل هو الاثنين، لأنّ الجمعة والسبت ليسا يومي عمل "
         "في دمشق.",
         [{"at": "Monday", "icon": "calendar_fri", "label": "Thu + 2 = Mon"}]),
        ("In Westgate's country the weekend was Saturday and Sunday, and the "
         "following Monday was a public holiday.",
         "وفي بلد ويستغيت كانت نهاية الأسبوع السبت والأحد، والاثنين التالي "
         "عطلة رسمية.",
         [{"at": "holiday", "icon": "globe_scan", "label": "a public holiday there"}]),
        ("The money became available on the Tuesday — five calendar days "
         "after it left.",
         "وتوفّر المال يوم الثلاثاء — بعد خمسة أيام تقويمية من خروجه.",
         [{"at": "Tuesday", "icon": "due_date", "label": "available: Tuesday"}]),
    ]),
    ("The slot that moved quietly", "الموعد الذي انتقل بهدوء", "plant", [
        ("Westgate had promised a production slot beginning on the Monday, "
         "on the condition that the deposit had cleared.",
         "كانت ويستغيت قد وعدت بموعد إنتاج يبدأ الاثنين، بشرط أن يكون "
         "العربون قد صُفّي.",
         [{"at": "condition", "icon": "contract", "label": "if the deposit cleared"}]),
        ("On Monday morning it had not cleared. Their planner moved the slot "
         "to the end of the week and told nobody.",
         "وصباح الاثنين لم يكن قد صُفّي. فنقل مبرمجهم الموعد إلى آخر الأسبوع "
         "ولم يخبر أحداً.",
         [{"at": "moved", "icon": "schedule", "label": "the slot moved"}]),
        ("The notification was automatic and went to the address that had "
         "sent the purchase order, which was Fadi's, and Fadi was on leave.",
         "كان الإشعار تلقائياً وذهب إلى العنوان الذي أرسل أمر الشراء، وهو "
         "عنوان فادي، وكان فادي في إجازة.",
         [{"at": "automatic", "icon": "email_doc", "label": "to Fadi, who was away"}]),
    ]),
    ("Two true sentences", "جملتان صحيحتان", "damascus", [
        ("Nobody lied and nobody was careless. Rami said the money was going "
         "on Thursday, and it went on Thursday.",
         "لم يكذب أحد ولم يتهاون أحد. قال رامي إنّ المال خارج الخميس، وخرج "
         "الخميس.",
         [{"at": "lied", "icon": "shield", "label": "nobody lied"}]),
        ("Westgate said production would start when the deposit cleared, and "
         "it started when the deposit cleared.",
         "وقالت ويستغيت إنّ الإنتاج يبدأ حين يُصفّى العربون، وبدأ حين صُفّي "
         "العربون.",
         [{"at": "cleared", "icon": "factory", "label": "both were true"}]),
        ("The two sentences were both true and the plan still slipped by "
         "four days.",
         "كانت الجملتان صحيحتين وانزلقت الخطة أربعة أيام مع ذلك.",
         [{"at": "four", "icon": "clock_late", "label": "four days"}]),
        ("Lina now asks one question of her own bank first: not when does it "
         "leave, but when can they use it.",
         "والآن تسأل لينا بنكها سؤالاً واحداً أولاً: لا متى يخرج، بل متى "
         "يستطيعون استخدامه.",
         [{"at": "use", "icon": "question", "label": "“when can they use it?”"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Case Text 4",
    title="The value date and the weekend",
    titleAr="تاريخ القيمة ونهاية الأسبوع",
    setting="Case pack · a transfer that left on Thursday and arrived on "
            "Tuesday, through two different weekends",
    settingAr="حزمة الحالات · حوالة خرجت الخميس ووصلت الثلاثاء، عبر نهايتي "
              "أسبوع مختلفتين",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What a value date is",
             "ar": "ما هو تاريخ القيمة", "icon": "due_date"},
            {"en": "Why two working days took five",
             "ar": "لماذا استغرق يوما عمل خمسة", "icon": "calendar_fri"},
            {"en": "The condition on the production slot",
             "ar": "الشرط على موعد الإنتاج", "icon": "contract"},
            {"en": "The question Lina asks now",
             "ar": "السؤال الذي تسأله لينا الآن", "icon": "question"},
        ],
        "teaser": {
            "en": "Nobody lied. Nobody was careless. Two perfectly true "
                  "sentences, spoken on the same afternoon, cost four days "
                  "of production.",
            "ar": "لم يكذب أحد. ولم يتهاون أحد. جملتان صحيحتان تماماً، "
                  "قيلتا بعد ظهر اليوم نفسه، كلّفتا أربعة أيام من الإنتاج."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a value date",
             "def": "the day the money becomes available",
             "ar": "تاريخ القيمة", "arDef": "اليوم الذي يتوفّر فيه المال",
             "icon": "due_date"},
            {"term": "a working day", "def": "a day the banks are open",
             "ar": "يوم عمل", "arDef": "يوم تكون البنوك فيه مفتوحة",
             "icon": "calendar_fri"},
            {"term": "to clear", "def": "to arrive and become usable",
             "ar": "يُصفّى", "arDef": "يصل ويصبح قابلاً للاستخدام",
             "icon": "paid"},
            {"term": "an advice",
             "def": "the bank's note confirming what it has done",
             "ar": "إشعار", "arDef": "ملاحظة البنك تؤكّد ما فعله",
             "icon": "statement"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Never tell a supplier when the money leaves. Tell them the "
              "value date, and ask your own bank for it before you promise "
              "anything. The first date is a fact about you; the second is a "
              "fact about them.",
        "ar": "لا تخبر مورّداً متى يخرج المال أبداً. أخبره بتاريخ القيمة، "
              "واسأل بنكك عنه قبل أن تعد بشيء. فالتاريخ الأول حقيقة عنك؛ "
              "والثاني حقيقة عنهم.",
        "icon": "two_clocks"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is a value date?",
             "ar": "ما هو تاريخ القيمة؟"},
            {"en": "Why was Thursday plus two working days a Monday in "
                   "Damascus?",
             "ar": "لماذا كان الخميس زائد يومي عمل اثنيناً في دمشق؟"},
            {"en": "Why did the money only become available on Tuesday?",
             "ar": "لماذا لم يتوفّر المال إلا الثلاثاء؟"},
            {"en": "Why did nobody at Al-Hasan see the notification?",
             "ar": "لماذا لم يرَ أحد في الحسن الإشعار؟"},
            {"en": "What question does Lina ask now?",
             "ar": "ما السؤال الذي تسأله لينا الآن؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Two true sentences produced a four-day delay. What one "
              "sentence should Rami have said on the Thursday instead?",
        "ar": "جملتان صحيحتان أنتجتا تأخيراً أربعة أيام. فأيّ جملة واحدة كان "
              "على رامي أن يقولها يوم الخميس بدلاً منهما؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4ctext4")
