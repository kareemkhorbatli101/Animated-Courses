# -*- coding: utf-8 -*-
"""Unit 4 case pack, Text 5 — one order, two transfers."""
import common

P = common.paras([
    ("Twenty minutes", "عشرون دقيقة", "boardroom", [
        ("Ms. Rania, the external auditor, found it in twenty minutes.",
         "وجدتها السيدة رانيا، المدقّقة الخارجية، في عشرين دقيقة.",
         [{"at": "twenty", "icon": "auditor", "label": "found in 20 minutes"}]),
        ("Two transfers to the same beneficiary, two days apart, forty-nine "
         "thousand dollars each, both signed by one person.",
         "حوالتان للمستفيد نفسه، بفارق يومين، تسعة وأربعون ألف دولار لكلٍّ، "
         "موقّعتان من شخص واحد.",
         [{"at": "Two", "icon": "duplicate", "label": "2 × $49,000"}]),
        ("Both with the same purchase order number in the reference.",
         "وكلتاهما برقم أمر الشراء نفسه في المرجع.",
         [{"at": "same", "icon": "ref_line", "label": "the same order number"}]),
    ]),
    ("One payment or two?", "دفعة واحدة أم اثنتان؟", "boardroom", [
        ("She did not say the word fraud. She asked a question: is this one "
         "payment or two?",
         "لم تقل كلمة غشّ. بل سألت سؤالاً: هل هذه دفعة واحدة أم اثنتان؟",
         [{"at": "question", "icon": "question", "label": "one payment or two?"}]),
        ("The answer was that it was one payment of ninety-eight thousand "
         "dollars for tooling, and that the approval limit for a single "
         "signature was fifty thousand.",
         "وكان الجواب أنها دفعة واحدة من ثمانية وتسعين ألف دولار للعُدد، "
         "وأنّ حدّ الاعتماد لتوقيع واحد خمسون ألفاً.",
         [{"at": "ninety", "icon": "money_ready", "label": "$98,000 · limit $50,000"}]),
        ("Mr. Tarek was travelling. The tooling supplier needed the money "
         "before Friday or the cutting dies would not be ready for the first "
         "production run.",
         "كان السيد طارق مسافراً. ومورّد العُدد يحتاج المال قبل الجمعة وإلا "
         "لم تكن قوالب القطع جاهزة للدورة الأولى.",
         [{"at": "Friday", "icon": "rush", "label": "needed before Friday"}]),
    ]),
    ("He wrote it down", "كتبه", "damascus", [
        ("Karim had split it, and had written down that he had split it, in "
         "an email to Lina.",
         "كان كريم قد قسّمها، وكتب أنه قسّمها، في بريد إلى لينا.",
         [{"at": "email", "icon": "email_doc", "label": "he wrote it down"}]),
        ("Lina had read it and answered with one word: noted.",
         "وقرأته لينا وأجابت بكلمة واحدة: عُلم.",
         [{"at": "noted", "icon": "approve", "label": "“noted”"}]),
        ("Everything about it was visible. Nothing about it was hidden.",
         "كان كل شيء فيها مرئياً. ولم يُخفَ شيء منها.",
         [{"at": "visible", "icon": "shield", "label": "nothing hidden"}]),
    ]),
    ("A limit that can be split", "حدّ يمكن تقسيمه", "boardroom", [
        ("And it was still, Ms. Rania said, the single most dangerous line "
         "in the file.",
         "ومع ذلك كان، كما قالت السيدة رانيا، أخطر سطر في الملف.",
         [{"at": "dangerous", "icon": "alert_mail", "label": "the most dangerous line"}]),
        ("Not because of what Karim had done, but because of what it proved: "
         "that the control could be stepped around by anybody who found it "
         "inconvenient.",
         "لا بسبب ما فعله كريم، بل بسبب ما أثبته: أنّ الرقابة يمكن تجاوزها "
         "من أيّ أحد يجدها مزعجة.",
         [{"at": "proved", "icon": "padlock_open", "label": "the control was open"}]),
        ("And that the stepping around would be recorded as normal.",
         "وأنّ التجاوز سيُسجَّل كأمر عادي.",
         [{"at": "normal", "icon": "log_list", "label": "recorded as normal"}]),
        ("A limit that can be split is not a limit. It is a form.",
         "الحدّ الذي يمكن تقسيمه ليس حدّاً. بل استمارة.",
         [{"at": "form", "icon": "split", "label": "a limit, or a form"}]),
    ]),
    ("Two things changed", "تغيّر أمران", "bank", [
        ("The bank was instructed to treat payments to the same beneficiary "
         "within five working days as one amount for approval purposes.",
         "أُعطي البنك تعليمات أن يعامل الدفعات للمستفيد نفسه خلال خمسة أيام "
         "عمل كمبلغ واحد لأغراض الاعتماد.",
         [{"at": "five", "icon": "batch_pay", "label": "one beneficiary, 5 days"}]),
        ("It was a rule the bank already had and had never been asked to "
         "apply.",
         "وكانت قاعدة عند البنك أصلاً ولم يُطلب منه تطبيقها قطّ.",
         [{"at": "already", "icon": "patch", "label": "a rule they already had"}]),
        ("And a second signatory was registered for exactly this case, so "
         "that a travelling General Manager is no longer the reason a "
         "control fails.",
         "وسُجّل مُوقّع ثانٍ لهذه الحالة بالضبط، حتى لا يكون مدير عام مسافر "
         "سبب فشل رقابة بعد اليوم.",
         [{"at": "registered", "icon": "delegate", "label": "a second signatory"}]),
        ("Karim kept the email. He says it is the most useful thing he has "
         "ever written, because it is the only reason the conversation was "
         "about a rule and not about him.",
         "واحتفظ كريم بالبريد. يقول إنه أنفع شيء كتبه قطّ، لأنه السبب "
         "الوحيد في أنّ الحديث كان عن قاعدة لا عنه.",
         [{"at": "useful", "icon": "history_good", "label": "why he kept it"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Case Text 5",
    title="One order, two transfers",
    titleAr="طلب واحد، حوالتان",
    setting="Case pack · ninety-eight thousand dollars paid as two "
            "forty-nines, written down, answered, and still the worst line "
            "in the file",
    settingAr="حزمة الحالات · ثمانية وتسعون ألف دولار دُفعت كتسعتين "
              "وأربعين، مكتوبة، ومُجابة، وما زالت أسوأ سطر في الملف",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the auditor found, and how fast",
             "ar": "ما وجدته المدقّقة، وبأيّ سرعة", "icon": "auditor"},
            {"en": "Why Karim split the payment",
             "ar": "لماذا قسّم كريم الدفعة", "icon": "rush"},
            {"en": "What the email saved him from",
             "ar": "مما أنقذه البريد", "icon": "email_doc"},
            {"en": "The two things the company changed",
             "ar": "الأمران اللذان غيّرتهما الشركة", "icon": "patch"},
        ],
        "teaser": {
            "en": "He solved a real problem, broke a real rule, and wrote "
                  "down that he was doing it. Three facts — and the order "
                  "they come in decides everything.",
            "ar": "حلّ مشكلة حقيقية، وخرق قاعدة حقيقية، وكتب أنه يفعل ذلك. "
                  "ثلاث حقائق — وترتيب ورودها يقرّر كل شيء."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "an external auditor",
             "def": "someone from outside who checks the accounts",
             "ar": "مدقّق خارجي", "arDef": "شخص من الخارج يراجع الحسابات",
             "icon": "auditor"},
            {"term": "to split a payment",
             "def": "to pay one amount in two or more parts",
             "ar": "يقسّم دفعة", "arDef": "يدفع مبلغاً واحداً في جزأين أو أكثر",
             "icon": "split"},
            {"term": "a control",
             "def": "a rule that stops a mistake or a theft",
             "ar": "رقابة", "arDef": "قاعدة تمنع خطأً أو سرقة", "icon": "shield"},
            {"term": "a second signatory",
             "def": "a second person registered to sign with the first",
             "ar": "مُوقّع ثانٍ",
             "arDef": "شخص ثانٍ مسجّل ليوقّع مع الأول", "icon": "delegate"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "If you have to step around a control, write down that you are "
              "doing it, and to whom. That one email is the difference "
              "between a finding about a rule and a finding about you.",
        "ar": "إن كان عليك تجاوز رقابة، فاكتب أنك تفعل ذلك، ولمن. فذلك "
              "البريد الواحد هو الفرق بين استنتاج عن قاعدة واستنتاج عنك.",
        "icon": "email_doc"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Ms. Rania find?",
             "ar": "ما وجدته السيدة رانيا؟"},
            {"en": "What was the real amount and the real purpose?",
             "ar": "ما المبلغ الحقيقي والغرض الحقيقي؟"},
            {"en": "Why had Karim split the payment?",
             "ar": "لماذا قسّم كريم الدفعة؟"},
            {"en": "Why did she call it the most dangerous line in the file?",
             "ar": "لماذا سمّته أخطر سطر في الملف؟"},
            {"en": "What rule did the bank already have?",
             "ar": "أيّ قاعدة كانت عند البنك أصلاً؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Karim solved a real problem and broke a real rule. What should "
              "he have done instead, at four o'clock on a Wednesday with Mr. "
              "Tarek on a plane?",
        "ar": "حلّ كريم مشكلة حقيقية وخرق قاعدة حقيقية. فما كان عليه أن "
              "يفعل بدلاً من ذلك، في الرابعة من يوم أربعاء والسيد طارق على "
              "طائرة؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4ctext5")
