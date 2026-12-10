# -*- coding: utf-8 -*-
"""Unit 6 case pack, Text 1 — the tolerance nobody agreed."""
import common

P = common.paras([
    ("A polite refusal", "رفض مؤدّب", "plant", [
        ("Mr. Delgado's answer came back in four days, and it was polite and "
         "it was a refusal.",
         "عاد جواب السيد دلغادو في أربعة أيام، وكان مؤدّباً وكان رفضاً.",
         [{"at": "refusal", "icon": "email_doc", "label": "polite, and a refusal"}]),
        ("The forty tonnes, he wrote, were within mill tolerance. Westgate's "
         "rolling line worked to plus or minus two tenths of a millimetre, "
         "as every mill in the region did.",
         "كتب أنّ الأربعين طناً داخل سماحية المصنع. فخطّ الدرفلة في ويستغيت "
         "يعمل بزائد أو ناقص عُشرَي مليمتر، كما تفعل كل مصانع المنطقة.",
         [{"at": "tolerance", "icon": "scale_fair", "label": "± 0.2 mm, he says"}]),
        ("The coils were therefore not defective. He would, as a gesture, "
         "credit the missing coil.",
         "فاللفّات إذاً غير معيبة. وسيصدر، كبادرة، إشعاراً دائناً عن اللفّة "
         "المفقودة.",
         [{"at": "credit", "icon": "credit_note", "label": "the coil only"}]),
    ]),
    ("The question that mattered", "السؤال المهم", "boardroom", [
        ("Rami took the letter to Mr. Tarek, who read it twice and asked the "
         "question that mattered.",
         "أخذ رامي الرسالة إلى السيد طارق، الذي قرأها مرّتين وسأل السؤال "
         "المهم.",
         [{"at": "twice", "icon": "inspect", "label": "read twice"}]),
        ("“Where does our order say what tolerance we accept?”",
         "«أين يقول طلبنا أيّ سماحية نقبل؟»",
         [{"at": "Where", "icon": "question", "label": "“where does it say?”"}]),
        ("It did not. The purchase order said 5 mm. It said the grade, the "
         "quantity, the delivery window and the price.",
         "لم يقل. فأمر الشراء قال خمسة مليمترات. وقال الدرجة والكمية ونافذة "
         "التسليم والسعر.",
         [{"at": "price", "icon": "po", "label": "grade · quantity · window · price"}]),
        ("It said nothing at all about how much difference was allowed, "
         "because for eleven years nobody had needed to say it.",
         "ولم يقل شيئاً قطّ عن مقدار الفرق المسموح، لأنّ أحداً لم يحتج قوله "
         "أحد عشر عاماً.",
         [{"at": "nothing", "icon": "no_name", "label": "no tolerance line"}]),
    ]),
    ("Silence filled by somebody else", "صمت يملؤه شخص آخر", "boardroom", [
        ("That silence had just been filled by somebody else.",
         "ذلك الصمت ملأه شخص آخر للتوّ.",
         [{"at": "filled", "icon": "block_rule", "label": "silence, filled"}]),
        ("In the absence of a number in the contract, the only number in the "
         "room was Westgate's own mill standard.",
         "في غياب رقم في العقد، كان الرقم الوحيد في الغرفة معيار مصنع "
         "ويستغيت نفسه.",
         [{"at": "only", "icon": "contract", "label": "his number, by default"}]),
        ("And Westgate had written it into its refusal as though it were a "
         "law.",
         "وقد كتبته ويستغيت في رفضها كأنه قانون.",
         [{"at": "law", "icon": "stamp_ok", "label": "quoted as a law"}]),
    ]),
    ("A builder who needs five", "بنّاء يحتاج خمسة", "plant", [
        ("Ms. Dana was not interested in the law.",
         "لم تكن السيدة دانا مهتمّة بالقانون.",
         [{"at": "interested", "icon": "inspect", "label": "not the law — the customer"}]),
        ("“My customer is a builder who needs five,” she said. “He will not "
         "buy 4.8 at any tolerance.”",
         "قالت: «عميلي بنّاءٌ يحتاج خمسة. ولن يشتري أربعة وثمانية بأيّ "
         "سماحية».",
         [{"at": "builder", "icon": "steel", "label": "he needs five"}]),
    ]),
    ("The claim changes shape", "تتغيّر هيئة المطالبة", "damascus", [
        ("So the claim changed shape. Rami stopped arguing that the steel "
         "was defective.",
         "فتغيّرت هيئة المطالبة. وتوقّف رامي عن الاحتجاج بأنّ الحديد معيب.",
         [{"at": "stopped", "icon": "swap", "label": "a different argument"}]),
        ("He started arguing that it was unusable for the purpose Westgate "
         "knew it was bought for.",
         "وبدأ يحتجّ بأنه غير قابل للاستخدام للغرض الذي كانت ويستغيت تعرف "
         "أنه اشتُري له.",
         [{"at": "purpose", "icon": "scale_fair", "label": "fit for purpose"}]),
        ("And he offered Westgate a choice: take the forty tonnes back, or "
         "discount them to the price of the lower grade.",
         "وعرض على ويستغيت خياراً: استعد الأربعين طناً، أو خصمها إلى سعر "
         "الدرجة الأدنى.",
         [{"at": "choice", "icon": "two_docs", "label": "take it back, or discount"}]),
        ("Westgate took the discount, which was eleven per cent, and the "
         "Group sold the steel to a fabricator who did not care about two "
         "tenths.",
         "أخذت ويستغيت الخصم، وكان أحد عشر بالمئة، وباعت المجموعة الحديد "
         "لمصنّع لا يهمّه عُشران.",
         [{"at": "eleven", "icon": "price_gap", "label": "11% discount"}]),
    ]),
    ("A line of its own", "سطر خاص به", "damascus", [
        ("The money was almost recovered. The lesson cost nothing and was "
         "worth more.",
         "استُرِدّ المال تقريباً. ولم يكلّف الدرس شيئاً وكان أثمن.",
         [{"at": "lesson", "icon": "training", "label": "the lesson was free"}]),
        ("From that week the purchase order carried a line of its own — "
         "gauge tolerance, plus or minus 0.05 mm, measured at the point of "
         "delivery.",
         "ومن ذلك الأسبوع حمل أمر الشراء سطراً خاصاً به — سماحية القياس، "
         "زائد أو ناقص خمسة من مئة مليمتر، تُقاس عند نقطة التسليم.",
         [{"at": "gauge", "icon": "contract",
           "label": "± 0.05 mm, at delivery"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Case Text 1",
    title="The tolerance nobody agreed",
    titleAr="السماحية التي لم يتّفق عليها أحد",
    setting="Case pack · a claim for two tenths of a millimetre against an "
            "order that never stated a tolerance",
    settingAr="حزمة الحالات · مطالبة عن عُشرَي مليمتر في مواجهة طلب لم يذكر "
              "سماحية قطّ",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Mr. Delgado's refusal actually said",
             "ar": "ما قاله رفض السيد دلغادو فعلاً", "icon": "email_doc"},
            {"en": "The question Mr. Tarek asked twice",
             "ar": "السؤال الذي سأله السيد طارق مرّتين", "icon": "question"},
            {"en": "Who fills a silence in a contract",
             "ar": "من يملأ صمتاً في عقد", "icon": "contract"},
            {"en": "How the claim was won by changing it",
             "ar": "كيف كُسبت المطالبة بتغييرها", "icon": "swap"},
        ],
        "teaser": {
            "en": "The supplier was not lying. His mill really does work to "
                  "two tenths. The Group still lost money — because the "
                  "order said five millimetre and nothing else, and somebody "
                  "else got to say what five millimetre meant.",
            "ar": "لم يكن المورّد يكذب. فمصنعه يعمل فعلاً بعُشرين. ومع ذلك "
                  "خسرت المجموعة مالاً — لأنّ الطلب قال خمسة مليمترات ولا "
                  "شيء غيرها، فنال شخص آخر أن يقول ما تعنيه خمسة مليمترات."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "within tolerance",
             "def": "inside the allowed difference, so not a fault",
             "ar": "داخل السماحية",
             "arDef": "داخل الفرق المسموح، فليس عيباً", "icon": "scale_fair"},
            {"term": "a mill standard",
             "def": "the accuracy a factory's own machines work to",
             "ar": "معيار المصنع",
             "arDef": "الدقة التي تعمل بها آلات المصنع نفسه",
             "icon": "factory"},
            {"term": "fit for purpose",
             "def": "good enough for the use the buyer bought it for",
             "ar": "صالح للغرض",
             "arDef": "جيد بما يكفي للاستخدام الذي اشتراه المشتري له",
             "icon": "steel"},
            {"term": "to discount",
             "def": "to reduce the price of goods already delivered",
             "ar": "يخصم", "arDef": "يخفّض سعر بضاعة سُلّمت سلفاً",
             "icon": "price_gap"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Anything your contract does not say, your supplier's own "
              "standard says for you. Put the number in the order — and if "
              "the goods are already here, stop arguing about the fault and "
              "start arguing about the use.",
        "ar": "كل ما لا يقوله عقدك يقوله معيار مورّدك عنك. فضع الرقم في "
              "الطلب — وإن كانت البضاعة هنا سلفاً، فتوقّف عن الجدال في "
              "العيب وابدأ الجدال في الاستخدام.",
        "icon": "contract"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What was Mr. Delgado's answer, and what did he offer?",
             "ar": "ما جواب السيد دلغادو، وما عرضه؟"},
            {"en": "What question did Mr. Tarek ask, and what was the "
                   "answer?",
             "ar": "أيّ سؤال سأله السيد طارق، وما كان الجواب؟"},
            {"en": "Why was Westgate's mill standard suddenly important?",
             "ar": "لماذا صار معيار مصنع ويستغيت مهمّاً فجأة؟"},
            {"en": "How did Rami change the argument?",
             "ar": "كيف غيّر رامي الحجّة؟"},
            {"en": "What did Westgate agree to, and what did the Group do "
                   "with the steel?",
             "ar": "على ماذا وافقت ويستغيت، وماذا فعلت المجموعة بالحديد؟"},
            {"en": "What line was added to the purchase order afterwards?",
             "ar": "أيّ سطر أُضيف إلى أمر الشراء بعد ذلك؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن الأمر",
        "en": "Westgate was not lying: its mill really does work to two "
              "tenths. The Group still lost money. Whose mistake was the "
              "bigger one — the mill's, for rolling to its own standard, or "
              "the buyer's, for never writing a number down?",
        "ar": "لم تكن ويستغيت تكذب: فمصنعها يعمل فعلاً بعُشرين. ومع ذلك "
              "خسرت المجموعة مالاً. فخطأ من كان الأكبر — خطأ المصنع، "
              "بالدرفلة على معياره، أم خطأ المشتري، بعدم كتابة رقم قطّ؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6ctext1")
