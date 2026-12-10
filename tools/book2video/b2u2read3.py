# -*- coding: utf-8 -*-
"""Unit 2, Reading 3 — Part 8 Consolidation: Two weeks, two problems."""
import common

P = common.paras([
    ("Three replies, and one put aside", "ثلاثة ردود، وواحد يُنحّى", "damascus", [
        ("Two weeks later, Rami has three replies on his desk.",
         "بعد أسبوعين، أصبح على مكتب رامي ثلاثة ردود.",
         [{"at": "three", "icon": "three_docs", "label": "three replies, two weeks"}]),
        ("The third supplier is the cheapest by eleven per cent. It has no "
         "certificate.",
         "المورّد الثالث هو الأرخص بأحد عشر بالمئة. وليست لديه شهادة.",
         [{"at": "cheapest", "icon": "price_gap", "label": "cheapest by 11% · no certificate"}]),
        ("Rami puts it to one side.",
         "ينحّي رامي هذا العرض جانباً.",
         [{"at": "side", "icon": "hold_back", "label": "put to one side"}]),
        ("“Eleven per cent is nothing,” he says, “if customs stops the machine "
         "at the port.”",
         "يقول: «أحد عشر بالمئة لا تعني شيئاً إن أوقفت الجمارك الآلة في "
         "الميناء».",
         [{"at": "customs", "icon": "no_stamp", "label": "stopped at the port"}]),
    ]),
    ("The partner you trust, and the stranger",
     "الشريك الذي تثق به، والغريب", "boardroom", [
        ("That leaves NorthBridge and Westgate.",
         "فيبقى نورث بريدج وويستغيت.",
         [{"at": "leaves", "icon": "two_docs", "label": "two left"}]),
        ("NorthBridge is a company the Group knows well, and Ms. Chen has been "
         "a good partner for a year.",
         "نورث بريدج شركة تعرفها المجموعة جيداً، والسيدة تشن كانت شريكة جيدة "
         "لسنة.",
         [{"at": "partner", "icon": "partnership", "label": "a good partner for a year"}]),
        ("But her machines division is new, and she cannot give a single "
         "machine reference.",
         "لكن قسم الآلات لديها جديد، ولا تستطيع أن تعطي ولو مرجعاً واحداً عن "
         "آلة.",
         [{"at": "single", "icon": "no_name", "label": "no machine reference"}]),
        ("Westgate is a company nobody knows, but it has two references, a "
         "certificate, and sixty days.",
         "وويستغيت شركة لا يعرفها أحد، لكن لديها مرجعان وشهادة وستون يوماً.",
         [{"at": "two", "icon": "stamp_ok", "label": "2 references · certificate · 60 days"}]),
    ]),
    ("Does trust count?", "هل الثقة تُحسب؟", "boardroom", [
        ("Mr. Tarek asks the hard question. “You trust Ms. Chen. Does that "
         "count?”",
         "يسأل السيد طارق السؤال الصعب: «أنت تثق بالسيدة تشن. هل هذا يُحسب؟»",
         [{"at": "count", "icon": "question", "label": "does trust count?"}]),
        ("Rami thinks about it. “It counts,” he says, “but not for machines. "
         "She has never sold us one.”",
         "يفكّر رامي. ويقول: «يُحسب، لكن ليس للآلات. فهي لم تبعنا آلة قط».",
         [{"at": "machines", "icon": "scale_fair", "label": "it counts — but not here"}]),
        ("So Westgate wins the trial order.",
         "فتفوز ويستغيت بالطلب التجريبي.",
         [{"at": "trial", "icon": "handshake", "label": "Westgate wins the trial order"}]),
        ("And Rami writes to Ms. Chen the same afternoon.",
         "ويكتب رامي إلى السيدة تشن في العصر نفسه.",
         [{"at": "writes", "icon": "email_doc", "label": "the same afternoon"}]),
        ("He tells her why, honestly, and he asks her to send a reference when "
         "she has one.",
         "يخبرها بالسبب بصدق، ويطلب منها أن ترسل مرجعاً حين يتوفر لها.",
         [{"at": "honestly", "icon": "handwritten", "label": "honestly, and an open door"}]),
    ]),
    ("One minute to sign", "دقيقة واحدة للتوقيع", "boardroom", [
        ("The order goes to the board, because two machines cost fifty-eight "
         "thousand dollars.",
         "يُرفع الطلب إلى المجلس، لأن آلتين تكلّفان ثمانية وخمسين ألف دولار.",
         [{"at": "fifty-eight", "icon": "price_tag", "label": "$58,000 · two machines"}]),
        ("Mr. Adnan reads the three replies and the check-list, and he signs in "
         "less than a minute.",
         "يقرأ السيد عدنان الردود الثلاثة وقائمة التحقق، ويوقّع في أقل من "
         "دقيقة.",
         [{"at": "signs", "icon": "approve", "label": "signed in under a minute"}]),
        ("“This is what the rule is for,” he says.",
         "ويقول: «هذا ما وُجدت القاعدة من أجله».",
         [{"at": "rule", "icon": "block_rule", "label": "this is what the rule is for"}]),
        ("“Not to slow you down. To let me sign quickly.”",
         "«ليس لإبطائك. بل ليتيح لي أن أوقّع بسرعة».",
         [{"at": "quickly", "icon": "clock_fast", "label": "not slower — faster"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Reading 3",
    title="Two weeks, two problems",
    titleAr="أسبوعان، ومشكلتان",
    setting="Consolidation · the cheapest has no certificate, the partner he "
            "trusts has no reference, and the chairman signs in under a minute",
    settingAr="تثبيت · الأرخص بلا شهادة، والشريك الموثوق بلا مرجع، ورئيس "
              "المجلس يوقّع في أقل من دقيقة",
    preview={
        "headline": "Two problems, one decision",
        "headlineAr": "مشكلتان، وقرار واحد",
        "lines": [
            {"en": "Why eleven per cent cheaper is not cheap enough",
             "ar": "لماذا الأرخص بأحد عشر بالمئة ليس رخيصاً كفاية",
             "icon": "price_gap"},
            {"en": "What NorthBridge has, and what it cannot give",
             "ar": "ما لدى نورث بريدج، وما لا تستطيع إعطاءه", "icon": "no_name"},
            {"en": "Mr. Tarek's hard question: does trust count?",
             "ar": "سؤال السيد طارق الصعب: هل الثقة تُحسب؟", "icon": "question"},
            {"en": "Why the chairman signs in less than a minute",
             "ar": "لماذا يوقّع رئيس المجلس في أقل من دقيقة", "icon": "approve"},
        ],
        "teaser": {
            "en": "Rami chooses a company nobody knows over a partner he "
                  "trusts — and then writes to the partner the same afternoon "
                  "to tell her why.",
            "ar": "يختار رامي شركة لا يعرفها أحد على شريكة يثق بها — ثم يكتب "
                  "إليها في العصر نفسه ليخبرها بالسبب."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to reject an offer", "def": "to say no to it",
             "ar": "يرفض عرضاً", "arDef": "يقول له لا", "icon": "invoice_bad"},
            {"term": "honestly", "def": "telling the truth",
             "ar": "بصدق", "arDef": "قائلاً الحقيقة", "icon": "handwritten"},
            {"term": "a division",
             "def": "one part of a large company",
             "ar": "قسم", "arDef": "جزء من شركة كبيرة", "icon": "factory"},
            {"term": "to slow somebody down",
             "def": "to make them work more slowly",
             "ar": "يُبطئ أحداً", "arDef": "يجعله يعمل أبطأ", "icon": "clock_late"},
            {"term": "a check-list",
             "def": "a list of things you must check one by one",
             "ar": "قائمة تحقّق", "arDef": "قائمة أمور عليك فحصها واحداً واحداً",
             "icon": "log_list"},
            {"term": "in less than a minute",
             "def": "in under sixty seconds",
             "ar": "في أقل من دقيقة", "arDef": "في أقل من ستين ثانية",
             "icon": "clock_fast"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Trust counts — but only for what the person has actually done. "
              "And a rule that looks slow at the enquiry stage is what lets "
              "the chairman sign fifty-eight thousand dollars in under a "
              "minute.",
        "ar": "الثقة تُحسب — لكن فيما فعله الشخص فعلاً فقط. والقاعدة التي تبدو "
              "بطيئة في مرحلة الاستفسار هي ما يتيح لرئيس المجلس أن يوقّع ثمانية "
              "وخمسين ألف دولار في أقل من دقيقة.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why does Rami reject the cheapest supplier?",
             "ar": "لماذا يرفض رامي المورّد الأرخص؟"},
            {"en": "What is the problem with NorthBridge?",
             "ar": "ما المشكلة مع نورث بريدج؟"},
            {"en": "What does Westgate have that NorthBridge does not?",
             "ar": "ما لدى ويستغيت وليس لدى نورث بريدج؟"},
            {"en": "Why does the order have to go to the board?",
             "ar": "لماذا يجب أن يُرفع الطلب إلى المجلس؟"},
            {"en": "What does Mr. Adnan say the rule is for?",
             "ar": "ما الذي يقول السيد عدنان إن القاعدة وُجدت من أجله؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Was Rami right to choose a company nobody knows over a partner "
              "he trusts? And how would you write the email to Ms. Chen?",
        "ar": "هل كان رامي محقاً في اختيار شركة لا يعرفها أحد على شريكة يثق بها؟ "
              "وكيف كنت ستكتب الرسالة إلى السيدة تشن؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2read3")
