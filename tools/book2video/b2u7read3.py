# -*- coding: utf-8 -*-
"""Unit 7, Reading 3 — Part 8: two hundred tonnes and eleven questions."""
import common

P = common.paras([
    ("The largest sale of the quarter",
     "أكبر بيعة في الربع", "boardroom", [
        ("Eng. Bilal confirms on Thursday. Two hundred tonnes leave the "
         "depot on Monday, delivered to Homs, sixty days to pay.",
         "يؤكّد المهندس بلال الخميس. وتخرج مئتا طن من المستودع الاثنين، "
         "مُسلَّمة إلى حمص، بستين يوماً للدفع.",
         [{"at": "confirms", "icon": "email_confirm",
           "label": "confirmed Thursday · out Monday"}]),
        ("It is the largest single sale of the quarter, and everyone is "
         "pleased.",
         "إنها أكبر بيعة منفردة في الربع، والجميع مسرور.",
         [{"at": "largest", "icon": "growth_arrow", "label": "the quarter's biggest"}]),
    ]),
    ("No record of a single request",
     "لا سجلّ لطلب واحد", "damascus", [
        ("Lina is pleased too, but she keeps thinking about Maya's telephone "
         "call.",
         "لينا مسرورة أيضاً، لكنها تواصل التفكير في مكالمة مايا.",
         [{"at": "thinking", "icon": "phone_call", "label": "Maya's call"}]),
        ("She goes back through the quarter and finds no record of a single "
         "request for bar — not because nobody asked, but because nobody "
         "wrote it down.",
         "تعود في الربع فلا تجد سجلاً لطلب واحد على القضيب — لا لأنّ أحداً "
         "لم يسأل، بل لأنّ أحداً لم يكتبه.",
         [{"at": "record", "icon": "no_name", "label": "nobody wrote it down"}]),
        ("Eleven in a week, in one shop, for one size.",
         "أحد عشر في أسبوع، في محلّ واحد، لمقاس واحد.",
         [{"at": "Eleven", "icon": "question", "label": "11 · one week · one size"}]),
    ]),
    ("Both numbers on the table",
     "الرقمان على الطاولة", "boardroom", [
        ("At the Monday meeting she puts both numbers on the table.",
         "في اجتماع الاثنين تضع الرقمين على الطاولة.",
         [{"at": "both", "icon": "meeting_table", "label": "both numbers"}]),
        ("“We sold two hundred tonnes of coil to one customer,” she says, "
         "“and we turned away at least fifteen people who wanted bar, in one "
         "shop, in one week.",
         "تقول: «بعنا مئتي طن من اللفائف لعميل واحد، ورددنا خمسة عشر شخصاً "
         "على الأقل أرادوا قضيباً، في محلّ واحد، في أسبوع واحد.",
         [{"at": "fifteen", "icon": "price_gap",
           "label": "200 t sold · 15 turned away"}]),
        ("We do not know how many in the other two shops, because nobody is "
         "counting.”",
         "ولا نعرف كم في المحلّين الآخرين، لأنّ أحداً لا يعدّ».",
         [{"at": "counting", "icon": "empty_account",
           "label": "nobody is counting"}]),
    ]),
    ("“Unit Two all over again”",
     "«الوحدة الثانية من جديد»", "boardroom", [
        ("Mr. Tarek asks whether the Group could import bar.",
         "يسأل السيد طارق إن كانت المجموعة تستطيع استيراد القضيب.",
         [{"at": "import", "icon": "question", "label": "could we import bar?"}]),
        ("Rami says it would be a new product line, a new specification and "
         "probably a new supplier, which is Unit Two all over again.",
         "يقول رامي إنه سيكون خطّ منتج جديداً، ومواصفة جديدة، ومورّداً "
         "جديداً على الأرجح، وهو الوحدة الثانية من جديد.",
         [{"at": "supplier", "icon": "contract",
           "label": "new line · new spec · new supplier"}]),
        ("“Then we start with the question, not the order,” says Mr. Tarek. "
         "“Maya keeps the sheet for a month, in all three shops.",
         "يقول السيد طارق: «فنبدأ بالسؤال، لا بالطلب. تحفظ مايا الورقة "
         "شهراً، في المحال الثلاثة كلها.",
         [{"at": "question", "icon": "log_list",
           "label": "start with the question"}]),
        ("If the number is real, Rami writes three enquiries.”",
         "وإن كان الرقم حقيقياً، كتب رامي ثلاثة استفسارات».",
         [{"at": "enquiries", "icon": "email_doc",
           "label": "then three enquiries"}]),
    ]),
    ("The line that will matter next year",
     "السطر الذي سيهمّ العام القادم", "damascus", [
        ("Lina writes one more line in her notes, and it is the line that "
         "will matter next year.",
         "تكتب لينا سطراً آخر في ملاحظاتها، وهو السطر الذي سيهمّ العام "
         "القادم.",
         [{"at": "notes", "icon": "handwritten", "label": "one more line"}]),
        ("The biggest sale of the quarter came from a customer who "
         "telephoned us, and the biggest decision of the year came from a "
         "customer who walked out.",
         "أكبر بيعة في الربع جاءت من عميل هاتفنا، وأكبر قرار في السنة جاء "
         "من عميل خرج.",
         [{"at": "decision", "icon": "scale_fair",
           "label": "the one who telephoned, and the one who left"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[7], number="Reading 3",
    title="Two hundred tonnes and eleven questions",
    titleAr="مئتا طن وأحد عشر سؤالاً",
    setting="Part 8 · one sale earned the money, and the other told them "
            "what to buy next",
    settingAr="الجزء الثامن · بيعة جلبت المال، والأخرى قالت لهم ما يشترون "
              "تالياً",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The quarter's largest single sale",
             "ar": "أكبر بيعة منفردة في الربع", "icon": "growth_arrow"},
            {"en": "What Lina finds when she looks back",
             "ar": "ما تجده لينا حين تعود بالنظر", "icon": "no_name"},
            {"en": "Why Rami calls it “Unit Two all over again”",
             "ar": "لماذا يسمّيها رامي «الوحدة الثانية من جديد»",
             "icon": "contract"},
            {"en": "Starting with the question, not the order",
             "ar": "البدء بالسؤال، لا بالطلب", "icon": "log_list"},
        ],
        "teaser": {
            "en": "Two numbers go on the table at the Monday meeting. One is "
                  "two hundred tonnes and everybody is pleased about it. The "
                  "other is fifteen people who bought nothing, and it is the "
                  "one that changes the year.",
            "ar": "رقمان يُوضعان على الطاولة في اجتماع الاثنين. أحدهما مئتا "
                  "طن والجميع مسرور به. والآخر خمسة عشر شخصاً لم يشتروا "
                  "شيئاً، وهو الذي يغيّر السنة."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a product line",
             "def": "one kind of product a company sells",
             "ar": "خطّ منتج", "arDef": "نوع واحد من المنتج تبيعه الشركة",
             "icon": "log_list"},
            {"term": "turned away",
             "def": "sent away without buying",
             "ar": "مردود", "arDef": "مُرسَل بعيداً دون شراء",
             "icon": "hold_back"},
            {"term": "to confirm",
             "def": "to say yes to an order formally",
             "ar": "يؤكّد", "arDef": "يقول نعم لطلب رسمياً",
             "icon": "email_confirm"},
            {"term": "an enquiry",
             "def": "a letter asking a supplier what they can offer",
             "ar": "استفسار",
             "arDef": "رسالة تسأل مورّداً عمّا يستطيع تقديمه",
             "icon": "email_doc"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A sale tells you what you did. A refused request tells you "
              "what to do next. Start with the question — count it for a "
              "month, in every shop — and only then write the enquiry.",
        "ar": "البيعة تقول لك ما فعلتَه. والطلب المردود يقول لك ما تفعله "
              "تالياً. فابدأ بالسؤال — عُدّه شهراً، في كل محلّ — وحينها "
              "فقط اكتب الاستفسار.",
        "icon": "log_list"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is the largest single sale of the quarter?",
             "ar": "ما أكبر بيعة منفردة في الربع؟"},
            {"en": "What does Lina find when she goes back through the "
                   "quarter?",
             "ar": "ما تجده لينا حين تعود في الربع؟"},
            {"en": "What two numbers does she put on the table?",
             "ar": "أيّ رقمين تضعهما على الطاولة؟"},
            {"en": "Why does Rami say importing bar is “Unit Two all over "
                   "again”?",
             "ar": "لماذا يقول رامي إنّ استيراد القضيب «الوحدة الثانية من "
                   "جديد»؟"},
            {"en": "What does Mr. Tarek decide to do first?",
             "ar": "ماذا يقرّر السيد طارق أن يفعل أولاً؟"},
            {"en": "What is the line Lina writes in her notes?",
             "ar": "ما السطر الذي تكتبه لينا في ملاحظاتها؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "Which is the more important number — the two hundred tonnes "
              "or the eleven questions? And what would you need to see "
              "before you imported a new product?",
        "ar": "أيّ الرقمين أهمّ — المئتا طن أم الأحد عشر سؤالاً؟ وما ستحتاج "
              "أن تراه قبل أن تستورد منتجاً جديداً؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u7read3")
