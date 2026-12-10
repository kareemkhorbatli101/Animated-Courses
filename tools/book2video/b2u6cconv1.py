# -*- coding: utf-8 -*-
"""Unit 6 case pack, Conversation 1 — what tolerance does your mill work to?"""
import common
import _u6spk as S

SPK = S.pair(("rami", S.RAMI_DAM), ("delgado", S.DELGADO))

T = common.turns([
    ("rami", "Mr. Delgado, I am not going to argue about whether your line "
             "is accurate. I want to ask you something I should have asked "
             "two years ago. What tolerance does your mill actually work to?",
     "سيد دلغادو، لن أجادل في دقّة خطّك. أريد أن أسألك شيئاً كان عليّ أن "
     "أسأله قبل عامين. أيّ سماحية يعمل بها مصنعك فعلاً؟",
     "neutral",
     [{"at": "tolerance", "icon": "scale_fair", "label": "the real question"}]),
    ("delgado", "Plus or minus two tenths of a millimetre on cold rolled "
                "coil. It is in the mill certificate which goes with every "
                "shipment.",
     "زائد أو ناقص عُشرَي مليمتر على اللفائف المدرفلة على البارد. وهي في "
     "شهادة المصنع التي تُرفق بكل شحنة.",
     "neutral",
     [{"at": "certificate", "icon": "stamp_ok", "label": "± 0.2 mm · in the certificate"}]),
    ("rami", "And on your precision line? The one you quoted us for the "
             "automotive customer last year?",
     "وعلى خطّ الدقّة لديك؟ الذي سعّرته لنا لعميل السيارات العام الماضي؟",
     "neutral",
     [{"at": "precision", "icon": "question", "label": "the other line"}]),
    ("delgado", "Five hundredths. But that line is slower and it is about "
                "four per cent more expensive.",
     "خمسة من مئة. لكن ذلك الخطّ أبطأ وأغلى بنحو أربعة بالمئة.",
     "neutral",
     [{"at": "four", "icon": "price_tag", "label": "± 0.05 mm · +4%"}]),
    ("rami", "Four per cent. So the tolerance I needed was available, and it "
             "was never discussed, because my order did not ask for it.",
     "أربعة بالمئة. فالسماحية التي احتجتها كانت متاحة، ولم تُناقش قطّ، لأنّ "
     "طلبي لم يسألها.",
     "serious",
     [{"at": "available", "icon": "po", "label": "available, and never asked for"}]),
    ("delgado", "Your order said five millimetre. I sold you five "
                "millimetre, to the standard of the line that quotes that "
                "price.",
     "طلبك قال خمسة مليمترات. وبعتك خمسة مليمترات، بمعيار الخطّ الذي يسعّر "
     "بذلك السعر.",
     "firm",
     [{"at": "standard", "icon": "contract", "label": "to that line's standard"}]),
    ("rami", "I accept that. It is a fair answer and it is an expensive one "
             "for me. Now tell me what you will do about forty tonnes my "
             "customer will not take.",
     "أقبل ذلك. إنه جواب عادل وهو مكلف لي. والآن قل لي ما ستفعله بأربعين "
     "طناً لن يأخذها عميلي.",
     "firm",
     [{"at": "expensive", "icon": "cash_tight", "label": "fair, and expensive"}]),
    ("delgado", "I will not call it defective. I will discount it. What "
                "would make it sellable for you?",
     "لن أسمّيه معيباً. سأخصمه. فما الذي يجعله قابلاً للبيع عندك؟",
     "neutral",
     [{"at": "discount", "icon": "price_gap", "label": "not defective — discounted"}]),
    ("rami", "The price of the next grade down. That is eleven per cent, and "
             "I will find a fabricator who does not measure.",
     "سعر الدرجة الأدنى التالية. وهو أحد عشر بالمئة، وسأجد مصنّعاً لا يقيس.",
     "decisive",
     [{"at": "eleven", "icon": "steel", "label": "11% · the lower grade"}]),
    ("delgado", "Eleven is high. Nine, and I will carry the difference on "
                "the next order.",
     "أحد عشر مرتفع. تسعة، وسأحمل الفرق على الطلب القادم.",
     "neutral",
     [{"at": "Nine", "icon": "swap", "label": "nine, plus a carry-over"}]),
    ("rami", "Eleven on this one, and no credit on the next. I would rather "
             "close it than carry it. And from the next purchase order there "
             "will be a line about tolerance, with a number in it.",
     "أحد عشر على هذه، ولا إشعار دائن على القادمة. أفضّل إغلاقها على حملها. "
     "ومن أمر الشراء القادم سيكون هناك سطر عن السماحية، فيه رقم.",
     "decisive",
     [{"at": "close", "icon": "no_edit", "label": "close it, don't carry it"}]),
    ("delgado", "Put the number in and I will tell you honestly which line "
                "can hold it and what it costs. That is a better "
                "conversation than this one.",
     "ضع الرقم وسأقول لك بصراحة أيّ خطّ يستطيع الحفاظ عليه وكم يكلّف. تلك "
     "محادثة أفضل من هذه.",
     "warm",
     [{"at": "better", "icon": "handshake", "label": "a better conversation"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Case Conversation 1",
    title="What tolerance does your mill work to?",
    titleAr="أيّ سماحية يعمل بها مصنعك؟",
    mode="phone",
    setting="Case pack · the morning after the refusal letter · a claim that "
            "cannot be won, traded for a settlement that can",
    settingAr="حزمة الحالات · صباح اليوم التالي لرسالة الرفض · مطالبة لا "
              "تُكسب، تُبادَل بتسوية تُكسب",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The question Rami should have asked two years ago",
             "ar": "السؤال الذي كان على رامي أن يسأله قبل عامين",
             "icon": "question"},
            {"en": "Two mill lines, two tolerances, four per cent",
             "ar": "خطّا مصنع، وسماحيتان، وأربعة بالمئة", "icon": "factory"},
            {"en": "Conceding the argument and still getting paid",
             "ar": "التسليم بالحجّة والحصول على المال مع ذلك",
             "icon": "handshake"},
            {"en": "Why Rami refuses a credit on the next order",
             "ar": "لماذا يرفض رامي إشعاراً دائناً على الطلب القادم",
             "icon": "no_edit"},
        ],
        "teaser": {
            "en": "Rami opens by giving up the only argument he has. Listen "
                  "to what he gets for it — and to the moment the supplier "
                  "starts helping him write a better order.",
            "ar": "يبدأ رامي بالتنازل عن الحجّة الوحيدة التي يملكها. "
                  "فاستمع ما يناله مقابلها — وللحظة التي يبدأ فيها المورّد "
                  "بمساعدته على كتابة طلب أفضل."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I want to ask you something I should have asked two "
                     "years ago.",
             "def": "admit the gap before you ask about it",
             "ar": "أريد أن أسألك شيئاً كان عليّ أن أسأله قبل عامين",
             "arDef": "أقرّ بالثغرة قبل أن تسأل عنها", "icon": "question"},
            {"term": "What tolerance does your mill actually work to?",
             "def": "ask for the number, not the reassurance",
             "ar": "أيّ سماحية يعمل بها مصنعك فعلاً؟",
             "arDef": "اسأل عن الرقم، لا عن الطمأنة", "icon": "scale_fair"},
            {"term": "It is a fair answer and it is an expensive one for me.",
             "def": "concede the point and keep the problem",
             "ar": "إنه جواب عادل وهو مكلف لي",
             "arDef": "سلّم بالنقطة واحتفظ بالمشكلة", "icon": "cash_tight"},
            {"term": "What would make it sellable for you?",
             "def": "ask the other side to name the remedy",
             "ar": "ما الذي يجعله قابلاً للبيع عندك؟",
             "arDef": "اطلب من الطرف الآخر أن يسمّي الحلّ", "icon": "price_gap"},
            {"term": "I would rather close it than carry it.",
             "def": "refuse a benefit that keeps the file open",
             "ar": "أفضّل إغلاقها على حملها",
             "arDef": "ارفض منفعة تُبقي الملف مفتوحاً", "icon": "no_edit"},
            {"term": "Put the number in and I will tell you what it costs.",
             "def": "turn a dispute into a specification",
             "ar": "ضع الرقم وسأقول لك كم يكلّف",
             "arDef": "حوّل الخلاف إلى مواصفة", "icon": "contract"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When the supplier is technically right, stop fighting about "
              "the fault and start negotiating the remedy. Then put the "
              "missing number into the next order, and ask the supplier "
              "himself what it will cost.",
        "ar": "حين يكون المورّد محقاً تقنياً، توقّف عن القتال على العيب "
              "وابدأ التفاوض على الحلّ. ثم ضع الرقم الناقص في الطلب القادم، "
              "واسأل المورّد نفسه كم سيكلّف.",
        "icon": "handshake"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Rami say he is not going to argue about?",
             "ar": "في ماذا يقول رامي إنه لن يجادل؟"},
            {"en": "What two tolerances does the mill offer, and at what "
                   "difference in price?",
             "ar": "أيّ سماحيتين يقدّمهما المصنع، وبأيّ فرق في السعر؟"},
            {"en": "What does Rami conclude about his own order?",
             "ar": "ما يستنتجه رامي عن طلبه؟"},
            {"en": "What does Mr. Delgado refuse to do, and what does he "
                   "offer instead?",
             "ar": "ما يرفض السيد دلغادو فعله، وما يعرضه بدلاً منه؟"},
            {"en": "How is the discount settled in the end?",
             "ar": "كيف يُسوَّى الخصم في النهاية؟"},
            {"en": "Find two relative clauses — one with “which” and one "
                   "with “who”.",
             "ar": "اعثر على جملتين وصليتين — واحدة بـ«which» وأخرى "
                   "بـ«who»."},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has been refused a quality claim and accepts that the "
              "refusal is technically correct. B is the supplier and will "
              "not admit a fault, but will trade. A must get a commercial "
              "settlement without calling anybody a liar, and both must "
              "leave the call with one change to how future orders are "
              "written.",
        "ar": "أ رُفضت مطالبته بالجودة ويقبل أنّ الرفض صحيح تقنياً. وب "
              "المورّد ولن يُقرّ بعيب، لكنه سيُقايض. على أ أن ينال تسوية "
              "تجارية دون أن يسمّي أحداً كاذباً، وعلى كليهما أن يخرجا من "
              "المكالمة بتغيير واحد في كيفية كتابة الطلبات القادمة."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6cconv1")
