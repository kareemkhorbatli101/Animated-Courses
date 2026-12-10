# -*- coding: utf-8 -*-
"""Unit 3 case pack, Text 1 — the margin that the rate ate."""
import common

P = common.paras([
    ("A good sale, and it was", "بيعة جيدة، وكانت كذلك", "damascus", [
        ("In November, Maya sold two hundred tonnes of the Westgate steel to "
         "a builder in Homs.",
         "في تشرين الثاني، باعت مايا مئتي طن من حديد ويستغيت لبنّاء في حمص.",
         [{"at": "hundred", "icon": "steel", "label": "200 t to a builder in Homs"}]),
        ("Lina had priced it from a landed cost of 712 dollars a tonne, and "
         "the selling price gave a margin of nine per cent.",
         "كانت لينا قد سعّرته من كلفة واصلة سبعمئة واثني عشر دولاراً للطن، "
         "وأعطى سعر البيع هامشاً تسعة بالمئة.",
         [{"at": "nine", "icon": "growth_arrow", "label": "margin 9%"}]),
        ("Everybody who saw the sheet agreed it was a good sale, and it was.",
         "وكل من رأى الورقة وافق أنها بيعة جيدة، وكانت كذلك.",
         [{"at": "good", "icon": "approve", "label": "a good sale"}]),
    ]),
    ("Two currencies, one invoice", "عملتان، فاتورة واحدة", "bank", [
        ("The builder asked for sixty days to pay, which is normal in "
         "construction, and Maya agreed.",
         "طلب البنّاء ستين يوماً للدفع، وهذا معتاد في البناء، فوافقت مايا.",
         [{"at": "sixty", "icon": "calendar2", "label": "sixty days to pay"}]),
        ("The invoice went out in Syrian pounds, because that is the only "
         "currency a Syrian builder has.",
         "خرجت الفاتورة بالليرة السورية، لأنها العملة الوحيدة التي يملكها بنّاء "
         "سوري.",
         [{"at": "pounds", "icon": "invoice_send", "label": "invoiced in pounds"}]),
        ("The cost behind it was in dollars, because that is the only currency "
         "Westgate accepts.",
         "وكانت الكلفة خلفها بالدولار، لأنه العملة الوحيدة التي تقبلها "
         "ويستغيت.",
         [{"at": "dollars", "icon": "exchange", "label": "costed in dollars"}]),
        ("Nobody thought about the gap between those two sentences.",
         "ولم يفكّر أحد في الفجوة بين هاتين الجملتين.",
         [{"at": "gap", "icon": "price_gap", "label": "the gap between them"}]),
    ]),
    ("Paid on day fifty-eight", "مدفوع في اليوم الثامن والخمسين", "bank", [
        ("The builder paid on day fifty-eight, in full, without being chased.",
         "دفع البنّاء في اليوم الثامن والخمسين، كاملاً، دون أن يُطالب.",
         [{"at": "full", "icon": "paid", "label": "day 58, in full"}]),
        ("In the sixty days between the invoice and the payment, the pound "
         "moved against the dollar.",
         "وفي الستين يوماً بين الفاتورة والدفع، تحرّكت الليرة أمام الدولار.",
         [{"at": "moved", "icon": "variance", "label": "the rate moved"}]),
        ("When Karim converted what had arrived back into dollars to close the "
         "file, the nine per cent margin had become four.",
         "وحين حوّل كريم ما وصل إلى الدولار ليغلق الملف، كان الهامش التسعة "
         "بالمئة قد صار أربعة.",
         [{"at": "four", "icon": "profit_loss", "label": "9% → 4%"}]),
    ]),
    ("The arithmetic was right", "الحساب كان صحيحاً", "bank", [
        ("Karim took it to Lina, expecting to be told he had made an error. He "
         "had not.",
         "أخذها كريم إلى لينا، متوقّعاً أن يُقال له إنه أخطأ. ولم يكن قد أخطأ.",
         [{"at": "error", "icon": "inspect", "label": "no error"}]),
        ("“The margin was real,” she said. “The arithmetic was right on the "
         "day.",
         "قالت: «كان الهامش حقيقياً. والحساب كان صحيحاً في ذلك اليوم.",
         [{"at": "real", "icon": "ledger", "label": "the margin was real"}]),
        ("We just priced in one currency and were paid in another, and we gave "
         "the customer sixty days to do it in.”",
         "فقط سعّرنا بعملة وقُبضنا بأخرى، وأعطينا الزبون ستين يوماً ليفعل ذلك "
         "فيها».",
         [{"at": "another", "icon": "exchange", "label": "priced in one, paid in another"}]),
        ("She wrote one sentence at the bottom of his sheet: if we sell in "
         "pounds and buy in dollars, every day of credit is a small bet.",
         "وكتبت جملة واحدة في أسفل ورقته: إن بعنا بالليرة واشترينا بالدولار، "
         "فكل يوم من الأجل مقامرة صغيرة.",
         [{"at": "bet", "icon": "handwritten", "label": "every day of credit is a small bet"}]),
    ]),
    ("Two numbers on the card", "رقمان على البطاقة", "damascus", [
        ("The next price card carried two numbers instead of one:",
         "حملت بطاقة السعر التالية رقمين بدل رقم واحد:",
         [{"at": "two", "icon": "two_docs", "label": "two prices, not one"}]),
        ("the price for payment on delivery, and a higher price for sixty "
         "days.",
         "سعر للدفع عند التسليم، وسعر أعلى لستين يوماً.",
         [{"at": "higher", "icon": "price_gap", "label": "on delivery · 60 days"}]),
        ("Maya did not like it, and said so, and used it anyway.",
         "لم يعجب ذلك مايا، وقالت ذلك، واستخدمته على أي حال.",
         [{"at": "anyway", "icon": "role_card", "label": "she used it anyway"}]),
        ("“Tell them the credit has a price,” Lina said. “It always had one. "
         "We were just paying it ourselves.”",
         "قالت لينا: «أخبريهم أن للأجل سعراً. كان له سعر دائماً. فقط كنا نحن من "
         "يدفعه».",
         [{"at": "ourselves", "icon": "cash_tight", "label": "we were paying it ourselves"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Case Text 1",
    title="The margin that the rate ate",
    titleAr="الهامش الذي أكله سعر الصرف",
    setting="Case pack · nine per cent on the sheet, four per cent in the "
            "bank, and a customer who did nothing wrong",
    settingAr="حزمة الحالات · تسعة بالمئة على الورقة، وأربعة في البنك، وزبون "
              "لم يفعل شيئاً خطأ",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The margin Lina's sheet showed",
             "ar": "الهامش الذي أظهرته ورقة لينا", "icon": "growth_arrow"},
            {"en": "Why the invoice and the cost were in two currencies",
             "ar": "لماذا كانت الفاتورة والكلفة بعملتين", "icon": "exchange"},
            {"en": "What the nine per cent had become, and why",
             "ar": "ما صار إليه التسعة بالمئة، ولماذا", "icon": "profit_loss"},
            {"en": "The sentence Lina wrote at the bottom of the sheet",
             "ar": "الجملة التي كتبتها لينا في أسفل الورقة", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "A sale is agreed at a good margin, the goods are "
                  "delivered, and the customer pays sixty days later. Nothing "
                  "goes wrong. Where does the profit go?",
            "ar": "تُتفق بيعة بهامش جيد، وتُسلّم البضاعة، ويدفع الزبون بعد "
                  "ستين يوماً. ولا يحدث خطأ. فإلى أين يذهب الربح؟"},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a margin", "def": "the money we add on top of our cost",
             "ar": "هامش", "arDef": "المال الذي نضيفه فوق كلفتنا",
             "icon": "growth_arrow"},
            {"term": "the exchange rate",
             "def": "the price of one currency in another",
             "ar": "سعر الصرف", "arDef": "سعر عملة بعملة أخرى", "icon": "exchange"},
            {"term": "credit", "def": "time allowed to pay after delivery",
             "ar": "أجل", "arDef": "وقت مسموح للدفع بعد التسليم",
             "icon": "credit_line"},
            {"term": "to convert",
             "def": "to change one currency into another",
             "ar": "يحوّل", "arDef": "يغيّر عملة إلى أخرى", "icon": "exchange"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "If you sell in one currency and buy in another, the days "
              "between the invoice and the payment belong to the exchange "
              "rate, not to you. Price them, or pay for them quietly.",
        "ar": "إن بعت بعملة واشتريت بأخرى، فالأيام بين الفاتورة والدفع تخصّ "
              "سعر الصرف لا تخصّك. سعّرها، أو ادفع ثمنها بهدوء.",
        "icon": "exchange"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What margin did Lina's sheet show, and what was the "
                   "landed cost behind it?",
             "ar": "أي هامش أظهرت ورقة لينا، وما الكلفة الواصلة خلفه؟"},
            {"en": "Did the customer do anything wrong?",
             "ar": "هل فعل الزبون شيئاً خطأ؟"},
            {"en": "What had the nine per cent become by the time the file "
                   "closed, and why?",
             "ar": "ما صار إليه التسعة بالمئة حين أُغلق الملف، ولماذا؟"},
            {"en": "What sentence did Lina write at the bottom of Karim's "
                   "sheet?",
             "ar": "أي جملة كتبتها لينا في أسفل ورقة كريم؟"},
            {"en": "What changed on the next price card, and how did Maya "
                   "react?",
             "ar": "ما تغيّر في بطاقة السعر التالية، وكيف كان ردّ مايا؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Lina says every day of credit is a small bet. Should a company "
              "refuse credit in a weak currency, or price it in and carry on "
              "selling?",
        "ar": "تقول لينا إن كل يوم من الأجل مقامرة صغيرة. هل ترفض الشركة الأجل "
              "بعملة ضعيفة، أم تسعّره وتستمر في البيع؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3ctext1")
