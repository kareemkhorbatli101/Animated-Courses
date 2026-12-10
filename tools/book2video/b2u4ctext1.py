# -*- coding: utf-8 -*-
"""Unit 4 case pack, Text 1 — the signature that was not on the list."""
import common

P = common.paras([
    ("A small payment, signed as always", "دفعة صغيرة، موقّعة كالعادة",
     "damascus", [
        ("On Monday morning Rami signed the second instruction himself: four "
         "thousand one hundred dollars for the pre-shipment inspection.",
         "صباح الاثنين وقّع رامي التعليمة الثانية بنفسه: أربعة آلاف ومئة "
         "دولار لفحص ما قبل الشحن.",
         [{"at": "thousand", "icon": "inspect",
           "label": "$4,100 · pre-shipment inspection"}]),
        ("The deposit had gone out on Sunday with Mr. Tarek's signature, "
         "because two hundred and nineteen thousand dollars is far above "
         "anybody's approval limit.",
         "كان العربون قد خرج الأحد بتوقيع السيد طارق، لأنّ مئتين وتسعة عشر "
         "ألف دولار فوق حدّ اعتماد أيّ أحد بكثير.",
         [{"at": "limit", "icon": "block_rule", "label": "$219,000 · above the limit"}]),
        ("Rami had signed payments like the small one for three years.",
         "وكان رامي قد وقّع دفعات كالصغيرة هذه ثلاث سنوات.",
         [{"at": "three", "icon": "history_good", "label": "three years of them"}]),
    ]),
    ("Your name is not on my list", "اسمك ليس على قائمتي", "bank", [
        ("At half past eleven Mr. Haitham rang from the bank, and he was "
         "polite about it.",
         "في الحادية عشرة والنصف اتّصل السيد هيثم من البنك، وكان مؤدّباً في "
         "ذلك.",
         [{"at": "rang", "icon": "phone_call", "label": "11:30 · the bank calls"}]),
        ("“I am holding your instruction,” he said. “Your name is not on my "
         "list.”",
         "قال: «أنا محتجز تعليمتك. اسمك ليس على قائمتي».",
         [{"at": "holding", "icon": "hold_back", "label": "the instruction is held"}]),
        ("Rami was an authorised signatory. He had the letter, and he read "
         "the date on it out loud.",
         "كان رامي مُوقّعاً معتمداً. كان لديه الكتاب، وقرأ تاريخه بصوت عالٍ.",
         [{"at": "letter", "icon": "role_card", "label": "he had the letter"}]),
    ]),
    ("The letter was real", "الكتاب كان حقيقياً", "bank", [
        ("February, two years earlier, signed by Mr. Adnan, naming him as "
         "Import Manager for Bashak.",
         "شباط، قبل سنتين، موقّع من السيد عدنان، يسمّيه مدير استيراد باشاك.",
         [{"at": "February", "icon": "contract", "label": "signed two years earlier"}]),
        ("Mr. Haitham agreed that the letter existed. He also said that in "
         "April the company had sent the bank a new list.",
         "وافق السيد هيثم أنّ الكتاب موجود. وقال أيضاً إنّ الشركة أرسلت "
         "للبنك في نيسان قائمة جديدة.",
         [{"at": "April", "icon": "two_docs", "label": "a newer list, April"}]),
        ("On that list Rami appeared under Bashak only, and the inspection "
         "was being paid from the Al-Hasan account.",
         "وعلى تلك القائمة ظهر رامي تحت باشاك فقط، وكان الفحص يُدفع من حساب "
         "الحسن.",
         [{"at": "only", "icon": "no_name", "label": "Bashak only · wrong account"}]),
        ("Nobody had hidden anything. Fadi had sent the new list exactly as "
         "he was asked to.",
         "لم يخفِ أحد شيئاً. كان فادي قد أرسل القائمة الجديدة كما طُلب منه "
         "بالضبط.",
         [{"at": "hidden", "icon": "shield", "label": "nothing was hidden"}]),
    ]),
    ("Two days to register a name", "يومان لتسجيل اسم", "bank", [
        ("Mr. Adnan signed a fresh mandate on Tuesday, and the bank "
         "registered it on Wednesday.",
         "وقّع السيد عدنان تفويضاً جديداً الثلاثاء، وسجّله البنك الأربعاء.",
         [{"at": "mandate", "icon": "stamp_ok", "label": "new mandate · Tue, Wed"}]),
        ("Registration is not same-day, whatever anybody tells you.",
         "والتسجيل ليس في اليوم نفسه، قال لك من قال.",
         [{"at": "same", "icon": "two_clocks", "label": "registration is not same-day"}]),
        ("The inspection company was paid on Wednesday afternoon, and the "
         "inspection itself had been booked for Tuesday.",
         "دُفع لشركة الفحص بعد ظهر الأربعاء، وكان الفحص نفسه محجوزاً "
         "للثلاثاء.",
         [{"at": "booked", "icon": "calendar2", "label": "booked for Tuesday"}]),
        ("It moved to the following Monday, because the inspector was going "
         "to Beirut mid-week and was not coming back before the weekend.",
         "فانتقل إلى الاثنين التالي، لأنّ المفتّش كان ذاهباً إلى بيروت وسط "
         "الأسبوع ولم يكن عائداً قبل نهايته.",
         [{"at": "Beirut", "icon": "globe_scan", "label": "the inspector was away"}]),
    ]),
    ("Six days, for four thousand dollars", "ستة أيام، مقابل أربعة آلاف دولار",
     "port", [
        ("The steel was not late. The first container was loaded six days "
         "after the day in the plan.",
         "لم يتأخّر الحديد. حُمّلت الحاوية الأولى بعد ستة أيام من اليوم الذي "
         "في الخطة.",
         [{"at": "six", "icon": "clock_late", "label": "six days late"}]),
        ("The reason, written in the file, was four thousand one hundred "
         "dollars that a bank would not move for want of a name.",
         "والسبب، المكتوب في الملف، أربعة آلاف ومئة دولار لم يحرّكها بنك "
         "لافتقاد اسم.",
         [{"at": "name", "icon": "no_name", "label": "for want of a name"}]),
        ("Mr. Haitham's advice was one sentence: every time a title changes, "
         "send the bank the mandate the same week.",
         "ونصيحة السيد هيثم جملة واحدة: كل مرة يتغيّر مسمّى، أرسل للبنك "
         "التفويض في الأسبوع نفسه.",
         [{"at": "week", "icon": "reminder", "label": "the same week, every time"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Case Text 1",
    title="The signature that was not on the list",
    titleAr="التوقيع الذي لم يكن على القائمة",
    setting="Case pack · a genuine signatory, a genuine letter, and a bank "
            "that could not act",
    settingAr="حزمة الحالات · مُوقّع حقيقي، وكتاب حقيقي، وبنك لم يستطع "
              "التصرّف",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why the bank held a small payment",
             "ar": "لماذا احتجز البنك دفعة صغيرة", "icon": "hold_back"},
            {"en": "What had changed in April, and why",
             "ar": "ما تغيّر في نيسان، ولماذا", "icon": "two_docs"},
            {"en": "How long it takes to register a name",
             "ar": "كم يستغرق تسجيل اسم", "icon": "two_clocks"},
            {"en": "What four thousand dollars finally cost",
             "ar": "ما كلّفته أربعة آلاف دولار في النهاية", "icon": "clock_late"},
        ],
        "teaser": {
            "en": "The letter is real, the signature is real, the money is "
                  "there. One line is missing from one page in a drawer at "
                  "the bank. Six days later, a container is still on the "
                  "quay.",
            "ar": "الكتاب حقيقي، والتوقيع حقيقي، والمال موجود. وسطر واحد "
                  "ناقص من صفحة في درج في البنك. وبعد ستة أيام، ما زالت "
                  "حاوية على الرصيف."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "an authorised signatory",
             "def": "a person the company has told the bank may sign",
             "ar": "مُوقّع معتمد",
             "arDef": "شخص أخبرت الشركة البنك أنه قد يوقّع", "icon": "role_card"},
            {"term": "a mandate",
             "def": "the paper that tells a bank who may sign",
             "ar": "تفويض", "arDef": "الورقة التي تخبر البنك من قد يوقّع",
             "icon": "contract"},
            {"term": "to register a signature",
             "def": "to put it on the bank's official list",
             "ar": "يسجّل توقيعاً", "arDef": "يضعه على قائمة البنك الرسمية",
             "icon": "stamp_ok"},
            {"term": "to hold an instruction",
             "def": "to stop it and not carry it out yet",
             "ar": "يحتجز تعليمة", "arDef": "يوقفها ولا ينفّذها بعد",
             "icon": "hold_back"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A bank does not pay the person who is right. It pays the name "
              "on its own list. Keep that list correct the week a title "
              "changes, not the week a payment fails.",
        "ar": "البنك لا يدفع لمن هو على حق. بل يدفع للاسم على قائمته. فاحفظ "
              "تلك القائمة صحيحة في أسبوع تغيّر المسمّى، لا في أسبوع فشل "
              "الدفعة.",
        "icon": "role_card"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why did the bank hold the second instruction?",
             "ar": "لماذا احتجز البنك التعليمة الثانية؟"},
            {"en": "Was Rami's letter genuine? What had replaced it?",
             "ar": "هل كان كتاب رامي حقيقياً؟ وما الذي استبدله؟"},
            {"en": "How many days did it take to register the new mandate?",
             "ar": "كم يوماً استغرق تسجيل التفويض الجديد؟"},
            {"en": "Why did the inspection move to the following Monday?",
             "ar": "لماذا انتقل الفحص إلى الاثنين التالي؟"},
            {"en": "What was the real cost of the problem?",
             "ar": "ما الكلفة الحقيقية للمشكلة؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami did nothing wrong and the payment still failed. Whose job "
              "was it to check that the bank's list matched the way the "
              "company actually pays?",
        "ar": "لم يفعل رامي شيئاً خطأ وفشلت الدفعة مع ذلك. فمَن كانت مهمّته "
              "أن يتحقّق أنّ قائمة البنك تطابق كيف تدفع الشركة فعلاً؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4ctext1")
