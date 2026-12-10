# -*- coding: utf-8 -*-
"""Unit 4, Reading 3 — Part 8 Consolidation: eight days, two clocks."""
import common

P = common.paras([
    ("Nine to two on Thursday", "من التاسعة إلى الثانية يوم الخميس",
     "damascus", [
        ("Ms. Rania signs on Thursday at nine.",
         "توقّع السيدة رانيا يوم الخميس في التاسعة.",
         [{"at": "signs", "icon": "approve", "label": "signed at nine"}]),
        ("By ten, Fadi has scanned the file to the bank. By two, Rami has the "
         "instruction stamped.",
         "وبالعاشرة، يكون فادي قد أرسل الملف ممسوحاً إلى البنك. وبالثانية، "
         "يكون رامي قد ختم التعليمات.",
         [{"at": "stamped", "icon": "stamp_ok", "label": "ten · file to bank. two · stamped"}]),
        ("The transfer leaves on Sunday with “PO-4417, 30% deposit” in the "
         "reference, and all charges for Bashak's account.",
         "وتخرج الحوالة الأحد وفي مرجعها «أمر الشراء ٤٤١٧، عربون ثلاثين "
         "بالمئة»، وكل الرسوم على حساب بشاك.",
         [{"at": "reference", "icon": "ref_line", "label": "PO-4417 · 30% deposit · all charges ours"}]),
    ]),
    ("Four words", "أربع كلمات", "port", [
        ("On Tuesday afternoon Mr. Delgado writes four words: “Deposit "
         "received. Production starts.”",
         "وبعد ظهر الثلاثاء يكتب السيد دلغادو أربع كلمات: «العربون وصل. "
         "الإنتاج يبدأ».",
         [{"at": "four", "icon": "email_confirm", "label": "“Deposit received. Production starts.”"}]),
        ("Rami prints the email and puts it in the file,",
         "يطبع رامي الرسالة ويضعها في الملف،",
         [{"at": "prints", "icon": "log_list", "label": "printed, into the file"}]),
        ("because in December somebody will ask when production started, and a "
         "printed line is worth an hour of remembering.",
         "لأن أحداً في كانون الأول سيسأل متى بدأ الإنتاج، والسطر المطبوع يساوي "
         "ساعة من التذكّر.",
         [{"at": "remembering", "icon": "audit_trail", "label": "a line beats an hour of memory"}]),
    ]),
    ("Eight days, counted", "ثمانية أيام، محسوبة", "boardroom", [
        ("Then he counts. Eight days have passed since the price was agreed.",
         "ثم يحسب. ثمانية أيام مرّت منذ الاتفاق على السعر.",
         [{"at": "Eight", "icon": "calendar2", "label": "eight days"}]),
        ("Three of them were the board waiting for Thursday. One was Ms. "
         "Rania's question.",
         "ثلاثة منها كانت المجلس ينتظر الخميس. وواحد كان سؤال السيدة رانيا.",
         [{"at": "Three", "icon": "meeting_table", "label": "3 board · 1 question"}]),
        ("Two were the bank. Two were his own.",
         "واثنان كانا البنك. واثنان كانا له.",
         [{"at": "own", "icon": "role_card", "label": "2 bank · 2 his own"}]),
        ("The price was firm until the 30th, so eight days was safe — but only "
         "just.",
         "كان السعر ثابتاً حتى الثلاثين، فكانت الثمانية أيام آمنة — لكن "
         "بالكاد.",
         [{"at": "safe", "icon": "clock_late", "label": "safe — but only just"}]),
    ]),
    ("Which days can we remove?", "أي الأيام نستطيع إزالتها؟", "boardroom", [
        ("At the review, Mr. Tarek asks the useful question. “Which of those "
         "eight days can we remove?”",
         "في المراجعة، يسأل السيد طارق السؤال النافع: «أي من تلك الأيام "
         "الثمانية نستطيع إزالته؟»",
         [{"at": "remove", "icon": "question", "label": "which days can we remove?"}]),
        ("Not the bank: two days is what banks take. Not Thursday: the board "
         "meets when it meets.",
         "ليس البنك: فيومان هما ما تأخذه البنوك. وليس الخميس: فالمجلس يجتمع "
         "حين يجتمع.",
         [{"at": "banks", "icon": "bank_chain", "label": "not the bank, not Thursday"}]),
        ("But Ms. Rania's question could have been answered in the file, "
         "because it was the obvious question.",
         "لكن سؤال السيدة رانيا كان يمكن أن يُجاب في الملف، لأنه كان السؤال "
         "البديهي.",
         [{"at": "obvious", "icon": "log_list", "label": "the obvious question"}]),
        ("And Fadi's copy to the bank, sent a day early, had already saved "
         "one.",
         "ونسخة فادي إلى البنك، المرسلة يوماً مبكراً، كانت قد وفّرت يوماً سلفاً.",
         [{"at": "saved", "icon": "clock_fast", "label": "Fadi had already saved one"}]),
    ]),
    ("A rule about guessing", "قاعدة عن التخمين", "boardroom", [
        ("“So next time,” says Mr. Tarek, “the file answers the currency "
         "question before she asks it.”",
         "يقول السيد طارق: «إذاً في المرة القادمة، يجيب الملف سؤال العملة قبل "
         "أن تسأله».",
         [{"at": "before", "icon": "approve", "label": "answer it before she asks"}]),
        ("He writes it on the board.",
         "ويكتبها على اللوح.",
         [{"at": "writes", "icon": "handwritten", "label": "written on the board"}]),
        ("It is not a rule about money. It is a rule about guessing what the "
         "other person will need.",
         "وهي ليست قاعدة عن المال. بل قاعدة عن تخمين ما سيحتاجه الشخص الآخر.",
         [{"at": "guessing", "icon": "training", "label": "guess what they will need"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Reading 3",
    title="Eight days, two clocks",
    titleAr="ثمانية أيام، وساعتان",
    setting="Consolidation · eight days accounted for one by one, and the only "
            "two that could have been removed",
    settingAr="تثبيت · ثمانية أيام محسوبة واحداً واحداً، والاثنان الوحيدان "
              "اللذان كان يمكن إزالتهما",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What happens between nine and two on Thursday",
             "ar": "ما يحدث بين التاسعة والثانية يوم الخميس", "icon": "stamp_ok"},
            {"en": "Mr. Delgado's four words, and why Rami prints them",
             "ar": "كلمات السيد دلغادو الأربع، ولماذا يطبعها رامي",
             "icon": "audit_trail"},
            {"en": "How the eight days divide up",
             "ar": "كيف تتوزّع الأيام الثمانية", "icon": "calendar2"},
            {"en": "Mr. Tarek's rule, which is not about money",
             "ar": "قاعدة السيد طارق، التي ليست عن المال", "icon": "training"},
        ],
        "teaser": {
            "en": "Eight days between an agreed price and a started factory. "
                  "Mr. Tarek asks which of them can be removed — and only two "
                  "can.",
            "ar": "ثمانية أيام بين سعر متّفق عليه ومصنع بدأ. يسأل السيد طارق "
                  "أيّها يمكن إزالته — واثنان فقط يمكن."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to scan a file",
             "def": "to send a paper document as an image",
             "ar": "يمسح ملفاً", "arDef": "يرسل وثيقة ورقية كصورة",
             "icon": "email_doc"},
            {"term": "to stamp an instruction",
             "def": "to mark it officially so the bank accepts it",
             "ar": "يختم تعليمات", "arDef": "يعلّمها رسمياً ليقبلها البنك",
             "icon": "stamp_ok"},
            {"term": "a review",
             "def": "a meeting that looks back at what happened",
             "ar": "مراجعة", "arDef": "اجتماع ينظر إلى ما حدث",
             "icon": "meeting_table"},
            {"term": "the obvious question",
             "def": "the one anybody would ask",
             "ar": "السؤال البديهي", "arDef": "الذي يسأله أي أحد",
             "icon": "question"},
            {"term": "but only just",
             "def": "we managed, with nothing to spare",
             "ar": "لكن بالكاد", "arDef": "نجحنا، بلا فسحة", "icon": "clock_late"},
            {"term": "to save a day",
             "def": "to remove a day from how long something takes",
             "ar": "يوفّر يوماً", "arDef": "يحذف يوماً من مدة شيء",
             "icon": "clock_fast"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "You cannot shorten the bank or the board. You can answer the "
              "obvious question before it is asked, and send the file one day "
              "early — which is the whole difference between eight days and "
              "six.",
        "ar": "لا تستطيع تقصير البنك ولا المجلس. لكنك تستطيع إجابة السؤال "
              "البديهي قبل أن يُسأل، وإرسال الملف يوماً مبكراً — وهذا كل الفرق "
              "بين ثمانية أيام وستة.",
        "icon": "training"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What four words does Mr. Delgado write, and when?",
             "ar": "أي أربع كلمات يكتبها السيد دلغادو، ومتى؟"},
            {"en": "Why does Rami print the email?",
             "ar": "لماذا يطبع رامي الرسالة؟"},
            {"en": "How are the eight days divided?",
             "ar": "كيف تتوزّع الأيام الثمانية؟"},
            {"en": "Which days could not be removed, and why?",
             "ar": "أي الأيام لم يكن يمكن إزالتها، ولماذا؟"},
            {"en": "What rule does Mr. Tarek write on the board, and what is "
                   "it really about?",
             "ar": "أي قاعدة يكتبها السيد طارق على اللوح، وعمّا هي فعلاً؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Think of the last approval you waited for. Which days could "
              "have been removed, and what question could the file have "
              "answered in advance?",
        "ar": "فكّر في آخر اعتماد انتظرته. أي الأيام كان يمكن إزالتها، وأي "
              "سؤال كان يمكن للملف أن يجيبه مسبقاً؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4read3")
