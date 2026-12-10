# -*- coding: utf-8 -*-
"""Unit 2 case pack, Text 5 — an approved-supplier list with no expiry date."""
import common

P = common.paras([
    ("The reasoning is sound", "المنطق سليم", "boardroom", [
        ("The reasoning is sound, and the book states it plainly.",
         "المنطق سليم، والكتاب يقوله بصراحة.",
         [{"at": "sound", "icon": "approve", "label": "the reasoning is sound"}]),
        ("Three enquiries are slow, and they are slow every time unless you "
         "write down what you learned.",
         "الاستفسارات الثلاثة بطيئة، وهي بطيئة كل مرة إلا إذا كتبت ما تعلّمته.",
         [{"at": "slow", "icon": "clock_late", "label": "slow every time"}]),
        ("So you keep a list of suppliers you have already checked, and the "
         "second purchase takes an afternoon instead of two weeks.",
         "فتحتفظ بقائمة مورّدين تحققت منهم سابقاً، فيستغرق الشراء الثاني عصراً "
         "واحداً بدل أسبوعين.",
         [{"at": "afternoon", "icon": "clock_fast", "label": "an afternoon, not two weeks"}]),
    ]),
    ("Nineteen suppliers", "تسعة عشر مورّداً", "datacenter", [
        ("Al-Hasan built that list in February.",
         "بنت الحسن تلك القائمة في شباط.",
         [{"at": "February", "icon": "log_list", "label": "built in February"}]),
        ("Nineteen suppliers, each with a licence, bank details, a certificate "
         "and references on file.",
         "تسعة عشر مورّداً، لكل منهم رخصة وتفاصيل مصرفية وشهادة ومراجع في "
         "الملف.",
         [{"at": "Nineteen", "icon": "three_docs", "label": "19 suppliers · 4 papers each"}]),
        ("Each checked by a named person on a named date.",
         "تحقّق من كل منهم شخص مسمّى في تاريخ مسمّى.",
         [{"at": "named", "icon": "role_card", "label": "named person · named date"}]),
        ("For a year it worked exactly as promised.",
         "ولعام كامل عملت كما وُعد تماماً.",
         [{"at": "promised", "icon": "history_good", "label": "a year of working well"}]),
    ]),
    ("Then nothing arrived", "ثم لم يصل شيء", "plant", [
        ("Then in January, Bashak ordered valves from a company on the list and "
         "nothing arrived.",
         "ثم في كانون الثاني طلبت باشاك صمامات من شركة على القائمة فلم يصل شيء.",
         [{"at": "nothing", "icon": "empty_account", "label": "nothing arrived"}]),
        ("The company had been sold in August.",
         "كانت الشركة قد بيعت في آب.",
         [{"at": "sold", "icon": "exchange", "label": "sold in August"}]),
        ("The new owner kept the name, the website and the bank account, and had "
         "let the certificate lapse in October.",
         "أبقى المالك الجديد على الاسم والموقع والحساب المصرفي، وترك الشهادة "
         "تنتهي في تشرين الأول.",
         [{"at": "lapse", "icon": "frozen_proj", "label": "certificate lapsed in October"}]),
        ("Nothing on Al-Hasan's list was wrong when it was written. All of it "
         "was wrong when it was used.",
         "لم يكن شيء في قائمة الحسن خاطئاً حين كُتب. وكان كله خاطئاً حين "
         "استُخدم.",
         [{"at": "used", "icon": "variance", "label": "right then · wrong now"}]),
    ]),
    ("A photograph does not know", "الصورة لا تعرف", "damascus", [
        ("An approved list is not a record of what a supplier is.",
         "قائمة المعتمدين ليست سجلاً لما هو عليه المورّد.",
         [{"at": "record", "icon": "log_list", "label": "not what a supplier is"}]),
        ("It is a photograph of what a supplier was on the day somebody "
         "checked.",
         "بل صورة لما كان عليه المورّد في اليوم الذي تحقّق فيه أحدهم.",
         [{"at": "photograph", "icon": "history_good", "label": "a photograph of that day"}]),
        ("And a photograph does not know that it is old.",
         "والصورة لا تعرف أنها قديمة.",
         [{"at": "old", "icon": "clock_late", "label": "it does not know it is old"}]),
        ("The list had a column for the date of the check, and no column for "
         "the date the check stops counting.",
         "كان في القائمة عمود لتاريخ التحقق، ولا عمود لتاريخ توقف التحقق عن "
         "الاحتساب.",
         [{"at": "column", "icon": "two_docs", "label": "one column missing"}]),
        ("So nobody looked at the date at all.",
         "فلم ينظر أحد إلى التاريخ إطلاقاً.",
         [{"at": "nobody", "icon": "no_edit", "label": "so nobody read it"}]),
    ]),
    ("One morning's work", "عمل صباح واحد", "datacenter", [
        ("The repair was clerical and it took Fadi one morning.",
         "كان الإصلاح كتابياً واستغرق من فادي صباحاً واحداً.",
         [{"at": "clerical", "icon": "clerk", "label": "clerical · one morning"}]),
        ("Every line on the list now carries an expiry: twelve months for the "
         "licence and the references.",
         "كل سطر في القائمة يحمل الآن تاريخ انتهاء: اثنا عشر شهراً للرخصة "
         "والمراجع.",
         [{"at": "expiry", "icon": "due_date", "label": "12 months · licence and refs"}]),
        ("And for the certificate, whatever date the certificate itself says.",
         "وللشهادة، أي تاريخ تقوله الشهادة نفسها.",
         [{"at": "says", "icon": "stamp_ok", "label": "the certificate’s own date"}]),
        ("An expired line does not remove the supplier. It moves them back to "
         "the slow road.",
         "السطر المنتهي لا يحذف المورّد. بل يعيده إلى الطريق البطيء.",
         [{"at": "slow", "icon": "restart", "label": "back to the slow road"}]),
        ("Which is where an unchecked supplier belongs.",
         "وهو المكان الذي ينتمي إليه مورّد لم يُتحقق منه.",
         [{"at": "belongs", "icon": "scale_fair", "label": "where unchecked belongs"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Case Text 5",
    title="The list that never expired",
    titleAr="القائمة التي لم تنتهِ أبداً",
    setting="February to January · nineteen suppliers, four papers each, and "
            "one missing column",
    settingAr="من شباط إلى كانون الثاني · تسعة عشر مورّداً، وأربع أوراق لكل "
              "منهم، وعمود واحد ناقص",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Why a company keeps an approved-supplier list",
             "ar": "لماذا تحتفظ شركة بقائمة مورّدين معتمدين", "icon": "clock_fast"},
            {"en": "What happened to the valve supplier, and when",
             "ar": "ما حدث لمورّد الصمامات، ومتى", "icon": "exchange"},
            {"en": "The comparison between a list and a photograph",
             "ar": "المقارنة بين القائمة والصورة", "icon": "history_good"},
            {"en": "What happens now when a line expires",
             "ar": "ما يحدث الآن عند انتهاء سطر", "icon": "restart"},
        ],
        "teaser": {
            "en": "Everything on the list was true in February and false in "
                  "January, and the list had no way of telling anybody which.",
            "ar": "كان كل ما في القائمة صحيحاً في شباط وخاطئاً في كانون "
                  "الثاني، ولم يكن للقائمة طريقة لتخبر أحداً بأيّهما."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "approved", "def": "checked and accepted in advance",
             "ar": "معتمد", "arDef": "تم التحقق منه وقبوله مسبقاً", "icon": "stamp_ok"},
            {"term": "to lapse", "def": "to stop being valid",
             "ar": "ينتهي", "arDef": "يتوقف عن الصلاحية", "icon": "frozen_proj"},
            {"term": "an expiry date",
             "def": "the date after which something is no longer valid",
             "ar": "تاريخ الانتهاء",
             "arDef": "التاريخ الذي لا يصلح الشيء بعده", "icon": "due_date"},
            {"term": "clerical", "def": "to do with office records",
             "ar": "كتابي", "arDef": "متعلق بسجلات المكتب", "icon": "clerk"},
            {"term": "a valve", "def": "a part that controls the flow in a pipe",
             "ar": "صمام", "arDef": "جزء يتحكم بالجريان في أنبوب", "icon": "valve"},
            {"term": "a column", "def": "one vertical part of a table",
             "ar": "عمود", "arDef": "جزء عمودي من جدول", "icon": "two_docs"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Every record of a check needs two dates: when it was done, and "
              "when it stops counting. Without the second one, the first is "
              "decoration.",
        "ar": "كل سجل تحقق يحتاج تاريخين: متى أُنجز، ومتى يتوقف عن الاحتساب. "
              "وبدون الثاني يكون الأول زينة.",
        "icon": "due_date"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why does a company keep a list of approved suppliers?",
             "ar": "لماذا تحتفظ الشركة بقائمة مورّدين معتمدين؟"},
            {"en": "What was on Al-Hasan’s list, and how long did it work well?",
             "ar": "ما كان في قائمة الحسن، وكم عملت جيداً؟"},
            {"en": "What had happened to the valve supplier, and when?",
             "ar": "ما حدث لمورّد الصمامات، ومتى؟"},
            {"en": "Explain the comparison between the list and a photograph.",
             "ar": "اشرح المقارنة بين القائمة والصورة."},
            {"en": "What happens now when a line on the list expires?",
             "ar": "ما يحدث الآن عند انتهاء سطر في القائمة؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "What else in your organisation is a photograph that nobody has "
              "dated — a list, a contact sheet, a price file? What would the "
              "expiry column say?",
        "ar": "ما غير ذلك في مؤسستك صورة لم يؤرّخها أحد — قائمة، أو ورقة جهات "
              "اتصال، أو ملف أسعار؟ وماذا سيقول عمود الانتهاء؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2ctext5")
