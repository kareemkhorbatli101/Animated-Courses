# -*- coding: utf-8 -*-
"""Unit 2 case pack, Text 2 — a rule satisfied in form and not in substance."""
import common

P = common.paras([
    ("Everything the rule asks", "كل ما تطلبه القاعدة", "damascus", [
        ("In March, Bashak needed forty rolls of waterproof sheet.",
         "في آذار احتاجت باشاك أربعين لفة من الشادر المانع للماء.",
         [{"at": "forty", "icon": "crate", "label": "40 rolls, March"}]),
        ("Rami wrote three enquiries, the same four lines to each, on the same "
         "Tuesday.",
         "كتب رامي ثلاثة استفسارات، الأسطر الأربعة نفسها لكل منها، في الثلاثاء "
         "نفسه.",
         [{"at": "three", "icon": "three_docs", "label": "3 enquiries, same words"}]),
        ("Two weeks later he had three replies, and he chose the middle one.",
         "وبعد أسبوعين كانت لديه ثلاثة ردود، فاختار الأوسط.",
         [{"at": "middle", "icon": "match_docs", "label": "3 replies · chose the middle"}]),
        ("Everything the rule asks for was done.",
         "وقد أُنجز كل ما تطلبه القاعدة.",
         [{"at": "done", "icon": "approve", "label": "rule satisfied"}]),
    ]),
    ("One question in April", "سؤال واحد في نيسان", "boardroom", [
        ("Lina read the file in April and asked him one question.",
         "قرأت لينا الملف في نيسان وسألته سؤالاً واحداً.",
         [{"at": "question", "icon": "question", "label": "one question"}]),
        ("“When you sent the third enquiry, did you believe that company could "
         "win?”",
         "«حين أرسلت الاستفسار الثالث، هل كنت تعتقد أن تلك الشركة قادرة على "
         "الفوز؟»",
         [{"at": "believe", "icon": "inspect", "label": "could they have won?"}]),
        ("Rami said no. He had used them two years ago, their sheet had arrived "
         "torn, and he would not buy from them again at any price.",
         "قال رامي لا. فقد تعامل معهم قبل عامين، ووصل شادرهم ممزّقاً، ولن يشتري "
         "منهم مرة أخرى بأي سعر.",
         [{"at": "torn", "icon": "bottle_bad", "label": "their sheet arrived torn"}]),
    ]),
    ("Two enquiries and a courtesy", "استفساران ومجاملة", "boardroom", [
        ("“Then you sent two enquiries and a courtesy,” Lina said.",
         "قالت لينا: «إذاً أرسلت استفسارين ومجاملة».",
         [{"at": "courtesy", "icon": "two_docs", "label": "two and a courtesy"}]),
        ("“The file says three. The decision had two.”",
         "«الملف يقول ثلاثة. والقرار كان له اثنان».",
         [{"at": "decision", "icon": "variance", "label": "file 3 · decision 2"}]),
        ("She was not accusing him of anything.",
         "لم تكن تتهمه بشيء.",
         [{"at": "accusing", "icon": "handshake", "label": "not an accusation"}]),
    ]),
    ("Worse than an accusation", "أسوأ من التهمة", "damascus", [
        ("The point is narrower and worse than an accusation.",
         "فالمسألة أضيق وأسوأ من التهمة.",
         [{"at": "worse", "icon": "flag_alert", "label": "narrower and worse"}]),
        ("A rule that counts enquiries can be satisfied without being obeyed.",
         "القاعدة التي تعدّ الاستفسارات يمكن إرضاؤها دون أن تُطاع.",
         [{"at": "counts", "icon": "log_list", "label": "satisfied ≠ obeyed"}]),
        ("And the person satisfying it need not intend any harm.",
         "ومن يرضيها لا يلزم أن ينوي أي ضرر.",
         [{"at": "harm", "icon": "approve", "label": "no bad intent"}]),
        ("Rami sent the third enquiry precisely because the rule asked for "
         "three — the most honest possible reason for sending a letter you "
         "expect nothing from.",
         "أرسل رامي الاستفسار الثالث تحديداً لأن القاعدة طلبت ثلاثة — وهو أصدق "
         "سبب ممكن لإرسال رسالة لا تتوقع منها شيئاً.",
         [{"at": "honest", "icon": "scale_fair", "label": "the most honest reason"}]),
    ]),
    ("What it costs, and the fix", "كلفتها، والإصلاح", "boardroom", [
        ("What it costs is comparison. Two real quotations tell you less than "
         "three do.",
         "الكلفة هي المقارنة. فعرضان حقيقيان يخبرانك أقل مما تخبرك به ثلاثة.",
         [{"at": "comparison", "icon": "price_gap", "label": "you lose comparison"}]),
        ("And the file no longer shows that.",
         "ولم يعد الملف يُظهر ذلك.",
         [{"at": "shows", "icon": "no_edit", "label": "the file hides it"}]),
        ("Rami's fix was one sentence long, and he wrote it into the file "
         "himself.",
         "كان إصلاح رامي بطول جملة واحدة، وكتبها في الملف بنفسه.",
         [{"at": "sentence", "icon": "handwritten", "label": "one sentence"}]),
        ("Where a buyer sends an enquiry to a company he would not buy from, he "
         "must say so in the file, and send a fourth.",
         "حين يرسل المشتري استفساراً إلى شركة لن يشتري منها، عليه أن يقول ذلك في "
         "الملف، وأن يرسل رابعاً.",
         [{"at": "fourth", "icon": "duplicate", "label": "say so, and send a fourth"}]),
        ("The rule still says three. The file now says which three counted.",
         "القاعدة لا تزال تقول ثلاثة. والملف يقول الآن أي ثلاثة كانت تُحسب.",
         [{"at": "counted", "icon": "stamp_ok", "label": "which three counted"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Case Text 2",
    title="Three enquiries, one of them a courtesy",
    titleAr="ثلاثة استفسارات، أحدها مجاملة",
    setting="March and April · the rule followed exactly, and not followed at "
            "all",
    settingAr="آذار ونيسان · القاعدة مُتَّبعة تماماً، وغير مُتَّبعة إطلاقاً",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Exactly what Rami did in March",
             "ar": "ما فعله رامي في آذار بالضبط", "icon": "three_docs"},
            {"en": "The one question Lina asked in April",
             "ar": "السؤال الوحيد الذي سألته لينا في نيسان", "icon": "question"},
            {"en": "Why nobody did anything wrong",
             "ar": "لماذا لم يخطئ أحد", "icon": "scale_fair"},
            {"en": "The one sentence Rami added to the file",
             "ar": "الجملة الواحدة التي أضافها رامي إلى الملف",
             "icon": "handwritten"},
        ],
        "teaser": {
            "en": "Rami sent the third letter for the most honest reason there "
                  "is: the rule asked for three. That is the whole problem.",
            "ar": "أرسل رامي الرسالة الثالثة لأصدق سبب ممكن: القاعدة طلبت "
                  "ثلاثة. وهذه هي المشكلة كلها."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "an enquiry",
             "def": "a letter asking a supplier for information",
             "ar": "استفسار", "arDef": "رسالة تطلب من مورّد معلومات",
             "icon": "email_doc"},
            {"term": "a courtesy", "def": "something done only to be polite",
             "ar": "مجاملة", "arDef": "ما يُفعل للتأدب فقط", "icon": "thanks"},
            {"term": "to satisfy a rule", "def": "to do what a rule asks",
             "ar": "يرضي القاعدة", "arDef": "يفعل ما تطلبه القاعدة",
             "icon": "stamp_ok"},
            {"term": "to compare",
             "def": "to look at offers side by side",
             "ar": "يقارن", "arDef": "ينظر إلى العروض جنباً إلى جنب",
             "icon": "match_docs"},
            {"term": "a quotation", "def": "a written price from a supplier",
             "ar": "عرض سعر", "arDef": "سعر مكتوب من مورّد", "icon": "price_tag"},
            {"term": "torn", "def": "pulled apart, damaged",
             "ar": "ممزّق", "arDef": "مشقوق، متضرر", "icon": "bottle_bad"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A rule that counts things can be met without being kept. If you "
              "write rules, count the ones that mattered — not the ones that "
              "were sent.",
        "ar": "القاعدة التي تعدّ الأشياء يمكن تلبيتها دون الالتزام بها. فإن "
              "كتبت القواعد، فعُدّ ما كان له أثر، لا ما أُرسل.",
        "icon": "log_list"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Rami need in March, and what exactly did he do?",
             "ar": "ما احتاجته باشاك في آذار، وما فعله رامي بالضبط؟"},
            {"en": "What one question did Lina ask him?",
             "ar": "أي سؤال واحد سألته لينا؟"},
            {"en": "Explain “you sent two enquiries and a courtesy”.",
             "ar": "اشرح «أرسلت استفسارين ومجاملة»."},
            {"en": "Why is the problem worse than an accusation?",
             "ar": "لماذا المشكلة أسوأ من التهمة؟"},
            {"en": "What fix did Rami write into the file?",
             "ar": "أي إصلاح كتبه رامي في الملف؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Has your organisation a rule that can be satisfied without being "
              "obeyed? What would it cost to fix — and who would resent the fix?",
        "ar": "هل في مؤسستك قاعدة يمكن إرضاؤها دون طاعتها؟ ما كلفة إصلاحها، ومن "
              "سيستاء من الإصلاح؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2ctext2")
