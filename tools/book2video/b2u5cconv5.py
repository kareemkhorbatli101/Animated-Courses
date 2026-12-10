# -*- coding: utf-8 -*-
"""Unit 5 case pack, Conversation 5 — made where, exactly?"""
import common
import _u5spk as S

SPK = S.pair(("rami", S.RAMI_DAM), ("chen", S.CHEN))

T = common.turns([
    ("rami", "Ms. Chen, customs has asked a question in writing. What "
             "percentage of the value is added by the coating?",
     "سيدة تشن، سألت الجمارك سؤالاً كتابةً. ما نسبة القيمة التي يضيفها "
     "الطلي؟",
     "serious",
     [{"at": "writing", "icon": "question", "label": "a question, in writing"}]),
    ("chen", "Eleven per cent. I can send you the calculation within the "
             "hour.",
     "أحد عشر بالمئة. وأستطيع أن أرسل لك الحساب خلال ساعة.",
     "clear",
     [{"at": "Eleven", "icon": "variance", "label": "11%"}]),
    ("rami", "Eleven. Then the certificate is wrong.",
     "أحد عشر. فإذن الشهادة خطأ.",
     "firm",
     [{"at": "wrong", "icon": "no_stamp", "label": "“the certificate is wrong”"}]),
    ("chen", "The certificate is honest. It was issued by the chamber where "
             "the coating line is. Nobody lied to anybody.",
     "الشهادة صادقة. أصدرتها الغرفة حيث خطّ الطلي. ولم يكذب أحد على أحد.",
     "calm",
     [{"at": "honest", "icon": "shield", "label": "honest, not false"}]),
    ("rami", "Honest and wrong at the same time.",
     "صادقة وخاطئة في الوقت نفسه.",
     "thoughtful",
     [{"at": "Honest", "icon": "scale_fair", "label": "honest and wrong"}]),
    ("chen", "Yes. Origin follows the last substantial transformation, and "
             "eleven per cent is not substantial. The steel is melted "
             "somewhere else, and that is where it is from.",
     "نعم. المنشأ يتبع آخر تحويل جوهري، وأحد عشر بالمئة ليست جوهرية. "
     "والحديد يُصهر في مكان آخر، ومن هناك هو.",
     "clear",
     [{"at": "substantial", "icon": "globe_scan", "label": "the rule, in one line"}]),
    ("rami", "Which puts us two points higher on duty. About fourteen "
             "thousand dollars.",
     "وهذا يضعنا أعلى بنقطتين في الرسوم. نحو أربعة عشر ألف دولار.",
     "serious",
     [{"at": "fourteen", "icon": "deduct", "label": "+$14,000"}]),
    ("chen", "I am sorry. We have never sold you the coated product before, "
             "so nobody had asked the question.",
     "أنا آسفة. لم نبِعك المنتج المطليّ قبلاً قطّ، فلم يسأل أحد السؤال.",
     "apologetic",
     [{"at": "never", "icon": "history_good", "label": "nobody had asked"}]),
    ("rami", "I am not blaming you. I am deciding whether to argue it.",
     "أنا لا ألومك. بل أقرّر هل أجادل فيها.",
     "neutral",
     [{"at": "blaming", "icon": "question", "label": "“whether to argue it”"}]),
    ("chen", "May I say something commercial? If you argue and win, a ruling "
             "goes on file saying our coated sheet is origin coating country. "
             "Every shipment for ten years is then read against a wrong "
             "ruling.",
     "أتسمح بكلمة تجارية؟ إن جادلت وكسبت، دخل الملفَّ قرار يقول إنّ صفائحنا "
     "المطليّة منشؤها بلد الطلي. فتُقرأ كل شحنة عشر سنوات مقابل قرار خطأ.",
     "firm",
     [{"at": "ruling", "icon": "no_edit", "label": "a wrong ruling, ten years"}]),
    ("rami", "That is exactly what Samir said, in fewer words.",
     "ذلك بالضبط ما قاله سمير، بكلمات أقلّ.",
     "wry",
     [{"at": "exactly", "icon": "partnership", "label": "Samir said the same"}]),
    ("chen", "Then pay it, and let me send you the value figures for every "
             "product before you price them. That is the part I can actually "
             "fix.",
     "فادفعها، ودعني أرسل لك أرقام القيمة لكل منتج قبل أن تسعّرها. ذلك "
     "الجزء الذي أستطيع إصلاحه فعلاً.",
     "warm",
     [{"at": "figures", "icon": "ledger", "label": "value figures, in advance"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Case Conversation 5",
    title="Made where, exactly?",
    titleAr="مصنوع حيث، بالضبط؟",
    mode="phone",
    setting="Case pack · a written question from customs, eleven per cent, "
            "and a ruling nobody wants on file",
    settingAr="حزمة الحالات · سؤال كتابي من الجمارك، وأحد عشر بالمئة، "
              "وقرار لا يريده أحد في الملف",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The question, and the figure",
             "ar": "السؤال، والرقم", "icon": "variance"},
            {"en": "Honest and wrong at the same time",
             "ar": "صادقة وخاطئة في الوقت نفسه", "icon": "scale_fair"},
            {"en": "Why winning would be dangerous",
             "ar": "لماذا الكسب خطر", "icon": "no_edit"},
            {"en": "What Ms. Chen can actually fix",
             "ar": "ما تستطيع السيدة تشن إصلاحه فعلاً", "icon": "ledger"},
        ],
        "teaser": {
            "en": "He has a bill for fourteen thousand dollars and a case he "
                  "might win. Listen to a supplier explain why winning it "
                  "would cost him more for the next ten years.",
            "ar": "لديه فاتورة بأربعة عشر ألف دولار وقضية قد يكسبها. "
                  "استمع لمورّدة تشرح لماذا سيكلّفه كسبها أكثر العشر سنوات "
                  "القادمة."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Customs has asked a question in writing.",
             "def": "a question is not a rejection",
             "ar": "سألت الجمارك سؤالاً كتابةً",
             "arDef": "السؤال ليس رفضاً", "icon": "question"},
            {"term": "The certificate is honest.",
             "def": "defend the document and still correct it",
             "ar": "الشهادة صادقة",
             "arDef": "دافع عن الوثيقة وصحّحها مع ذلك", "icon": "shield"},
            {"term": "Honest and wrong at the same time.",
             "def": "two things can both be true",
             "ar": "صادقة وخاطئة في الوقت نفسه",
             "arDef": "قد يصحّ أمران معاً", "icon": "scale_fair"},
            {"term": "Origin follows the last substantial transformation.",
             "def": "the rule, in nine words",
             "ar": "المنشأ يتبع آخر تحويل جوهري",
             "arDef": "القاعدة، في تسع كلمات", "icon": "globe_scan"},
            {"term": "I am not blaming you. I am deciding whether to argue "
                     "it.",
             "def": "separate the person from the decision",
             "ar": "أنا لا ألومك. بل أقرّر هل أجادل فيها",
             "arDef": "افصل الشخص عن القرار", "icon": "partnership"},
            {"term": "That is the part I can actually fix.",
             "def": "offer what is in your power",
             "ar": "ذلك الجزء الذي أستطيع إصلاحه فعلاً",
             "arDef": "اعرض ما في طوقك", "icon": "patch"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Before you fight a customs question, ask what a win would put "
              "on file. A ruling you do not want, read by an officer for ten "
              "years, is more expensive than the amount in dispute.",
        "ar": "قبل أن تقاتل سؤال جمارك، اسأل ما سيضعه الكسب في الملف. "
              "فقرار لا تريده، يقرأه ضابط عشر سنوات، أغلى من المبلغ المتنازع "
              "عليه.",
        "icon": "no_edit"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What question had customs asked?",
             "ar": "أيّ سؤال سألته الجمارك؟"},
            {"en": "Why is the certificate honest and wrong at the same "
                   "time?",
             "ar": "لماذا الشهادة صادقة وخاطئة في الوقت نفسه؟"},
            {"en": "What is the rule about origin?",
             "ar": "ما القاعدة عن المنشأ؟"},
            {"en": "Why is winning the argument dangerous?",
             "ar": "لماذا كسب الجدال خطر؟"},
            {"en": "What does Ms. Chen offer to do in future?",
             "ar": "ماذا تعرض السيدة تشن أن تفعل مستقبلاً؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A has a bill for fourteen thousand dollars and a decision to "
              "make. B supplied the goods, did nothing wrong, and can see "
              "further ahead than A. Neither may apologise more than once; "
              "end with a decision and a standing arrangement.",
        "ar": "أ لديه فاتورة بأربعة عشر ألف دولار وقرار يتّخذه. وب ورّد "
              "البضاعة، ولم يفعل خطأً، ويرى أبعد من أ. ولا يجوز لأيٍّ منهما "
              "الاعتذار أكثر من مرة؛ واختموا بقرار وترتيب دائم."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5cconv5")
