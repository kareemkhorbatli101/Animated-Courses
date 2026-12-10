# -*- coding: utf-8 -*-
"""Unit 7, Vocabulary — Part 1: the quotation.

Treatment B. Every answer is the Student Book's own (P1 A-H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("The paper a project customer is really asking for.",
           "الورقة التي يطلبها عميل المشروع فعلاً.",
           icon="price_tag",
           note="a QUOTATION — a written price for a customer, with what it "
                "includes and how long it lasts",
           noteAr="عرض سعر — سعر مكتوب لعميل، مع ما يشمله وكم يدوم"),
     "A written price for a customer is a ____.",
     "سعر مكتوب لعميل هو ____.",
     ["receipt", "quotation"], 1, 3,
     "A quotation. A receipt records a sale that already happened.",
     "عرض سعر. أما الإيصال فيسجّل بيعة حدثت سلفاً.",
     "price_tag", True),

    (teach("Two kinds of customer, and they want different things.",
           "نوعان من العملاء، ويريدان أشياء مختلفة.",
           icon="users_group",
           note="a TRADE customer is a business that buys to use or sell on "
                "· a RETAIL customer is a person buying for themselves",
           noteAr="عميل التجارة شركة تشتري لتستخدم أو تبيع · وعميل التجزئة "
                  "شخص يشتري لنفسه"),
     "A business that buys to use or sell on is a ____.",
     "شركة تشتري لتستخدم أو تبيع هي ____.",
     ["retail customer", "trade customer"], 1, 3,
     "A trade customer. They will want paper, credit and a price per tonne.",
     "عميل تجارة. وسيريد ورقاً وأجلاً وسعراً للطنّ.",
     "partnership", True),

    (None,
     "A person buying for themselves is a ____.",
     "شخص يشتري لنفسه هو ____.",
     ["trade customer", "retail customer"], 1, 3,
     "A retail customer. They pay cash and carry the goods themselves.",
     "عميل تجزئة. يدفع نقداً ويحمل البضاعة بنفسه.",
     "buyer", True),

    (None,
     "A customer who comes into the shop without an appointment is a ____.",
     "عميل يدخل المحلّ دون موعد هو ____.",
     ["lead", "walk-in"], 1, 3,
     "A walk-in. Two minutes, cash, and no quotation.",
     "عميل عابر. دقيقتان، ونقد، ولا عرض سعر.",
     "shop", True),

    (teach("How long the customer has to pay.",
           "كم للعميل من وقت ليدفع.",
           icon="credit_line",
           note="CREDIT TERMS — thirty days, sixty days · and credit is "
                "paying later, not now",
           noteAr="شروط الأجل — ثلاثون يوماً، ستون يوماً · والأجل هو الدفع "
                  "لاحقاً لا الآن"),
     "Our ____ are thirty days for account customers.",
     "____ لدينا ثلاثون يوماً لعملاء الحساب.",
     ["delivered prices", "credit terms"], 1, 3,
     "Credit terms. They are the sentence a customer reads first.",
     "شروط الأجل. وهي الجملة التي يقرؤها العميل أولاً.",
     "credit_line", True),

    (teach("Who pays for the lorry — and it changes the price.",
           "من يدفع أجرة الشاحنة — وهو يغيّر السعر.",
           icon="lorry",
           note="a DELIVERED price includes transport to the customer · "
                "COLLECTION means the customer takes the goods away",
           noteAr="السعر المُسلَّم يشمل النقل إلى العميل · والاستلام يعني "
                  "أنّ العميل يأخذ البضاعة"),
     "The price is ____ to your site in Homs.",
     "السعر ____ إلى موقعك في حمص.",
     ["collected", "delivered"], 1, 3,
     "Delivered — transport to the customer is inside the figure.",
     "مُسلَّم — فالنقل إلى العميل داخل الرقم.",
     "lorry", True),

    (None,
     "If you prefer ____, the price is lower — but you need your own "
     "trucks.",
     "إن فضّلت ____، كان السعر أقلّ — لكنك تحتاج شاحناتك.",
     ["delivery", "collection"], 1, 3,
     "Collection. It is cheaper because the customer carries the cost.",
     "الاستلام. وهو أرخص لأنّ العميل يحمل الكلفة.",
     "crate", True),

    (teach("The word for somebody who is not yet a customer.",
           "الكلمة لمن ليس عميلاً بعد.",
           icon="broadcast",
           note="a LEAD — a possible customer who has shown interest",
           noteAr="عميل محتمل — شخص قد يشتري وأظهر اهتماماً"),
     "A possible customer who has shown interest is a ____.",
     "شخص قد يشتري وأظهر اهتماماً هو ____.",
     ["walk-in", "lead"], 1, 3,
     "A lead. A walk-in is already standing in your shop.",
     "عميل محتمل. أما العابر فهو واقف في محلّك سلفاً.",
     "broadcast", True),

    (teach("Two things a customer always checks on a quotation.",
           "أمران يتحقّق منهما العميل دائماً في عرض السعر.",
           icon="due_date",
           note="IN STOCK — we have it now · VALID FOR — how long this "
                "price lasts",
           noteAr="متوفّر — لدينا الآن · صالح لمدة — كم يدوم هذا السعر"),
     "Yes, we have it ____ — two hundred tonnes in the depot.",
     "نعم، لدينا ____ — مئتا طن في المستودع.",
     ["out of stock", "in stock"], 1, 3,
     "In stock. It is the answer that decides the delivery date.",
     "متوفّر. وهو الجواب الذي يحدّد تاريخ التسليم.",
     "crate", True),

    (None,
     "The offer is ____ for fourteen days.",
     "العرض ____ أربعة عشر يوماً.",
     ["delivered", "valid"], 1, 3,
     "Valid for fourteen days. Every quotation needs an end date.",
     "صالح أربعة عشر يوماً. فكل عرض سعر يحتاج تاريخ انتهاء.",
     "due_date", True),

    (teach("The same tonne of steel, three different customers.",
           "الطنّ نفسه من الحديد، وثلاثة عملاء مختلفين.",
           icon="three_docs",
           note="a SITE ENGINEER wants a written quotation and credit · a "
                "WALK-IN wants twenty bags, cash, now · an ACCOUNT customer "
                "wants a monthly invoice",
           noteAr="مهندس الموقع يريد عرض سعر مكتوباً وأجلاً · والعابر يريد "
                  "عشرين كيساً نقداً الآن · وعميل الحساب يريد فاتورة شهرية"),
     "A site engineer wants ____.",
     "مهندس الموقع يريد ____.",
     ["twenty bags, cash, now", "a written quotation and credit"], 1, 3,
     "A written quotation and credit — and delivery to the site.",
     "عرض سعر مكتوباً وأجلاً — والتسليم إلى الموقع.",
     "po", True),

    (None,
     "An account customer wants ____.",
     "عميل الحساب يريد ____.",
     ["a monthly invoice, not a receipt", "to see the product before buying"],
     0, 3,
     "A monthly invoice. A receipt is for the customer who pays at the "
     "counter.",
     "فاتورة شهرية. أما الإيصال فلمن يدفع على المكتب.",
     "invoice", True),

    (teach("Four pairs that always go together.",
           "أربعة أزواج تمشي معاً دائماً.",
           icon="match_docs",
           note="CREDIT terms · a DELIVERED price · a TRADE customer · OUT "
                "OF stock · VALID for 14 days · to CLOSE the sale",
           noteAr="شروط الأجل · سعر مُسلَّم · عميل تجارة · غير متوفّر · "
                  "صالح أربعة عشر يوماً · إتمام البيعة"),
     "To finish the sale and get the order is to ____ the sale.",
     "إنهاء البيعة ونيل الطلب هو ____ البيعة.",
     ["open", "close"], 1, 3,
     "To close the sale. The quotation opens it; the order closes it.",
     "إتمام البيعة. فعرض السعر يفتحها، والطلب يتمّها.",
     "handshake", True),

    (teach("One last check: three of these are prices, and one is a place.",
           "فحص أخير: ثلاثة من هذه أسعار، وواحد مكان.",
           icon="question",
           note="quotation · offer · price list — all prices · a DEPOT is a "
                "building",
           noteAr="عرض سعر · عرض · قائمة أسعار — كلها أسعار · والمستودع "
                  "مبنى"),
     "Odd one out: quotation · offer · price list · depot.",
     "الشاذّ: عرض سعر · عرض · قائمة أسعار · مستودع.",
     ["price list", "depot"], 1, 3,
     "The other three are ways of telling a customer a price. A depot is a "
     "building.",
     "الثلاثة الأخرى طرق لإخبار عميل بسعر. والمستودع مبنى.",
     "factory", True),
])

LESSON = common.quiz(
    unit=common.UNIT[7], number="Vocabulary",
    title="The quotation",
    titleAr="عرض السعر",
    setting="Part 1 · eight lines on one page — leave one out and the "
            "customer will ask",
    settingAr="الجزء الأول · ثمانية أسطر على صفحة — اترك واحداً وسيسأل "
              "العميل",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A word, a picture, and what it really means",
             "ar": "كلمة وصورة ومعناها الحقيقي", "icon": "training"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "A quotation is eight lines long, and a customer will ask "
                  "about every line you leave out. Learn the fourteen words "
                  "and you can write one in five minutes.",
            "ar": "عرض السعر ثمانية أسطر، وسيسأل العميل عن كل سطر تتركه. "
                  "فتعلّم الكلمات الأربع عشرة وتستطيع كتابته في خمس دقائق."},
    },
    vocab={
        "headline": "The six that matter most",
        "headlineAr": "الست الأهم",
        "items": [
            {"term": "a quotation", "def": "a written price for a customer",
             "ar": "عرض سعر", "arDef": "سعر مكتوب لعميل", "icon": "price_tag"},
            {"term": "credit terms", "def": "how long the customer has to pay",
             "ar": "شروط الأجل", "arDef": "كم للعميل من وقت ليدفع",
             "icon": "credit_line"},
            {"term": "a delivered price",
             "def": "a price that includes transport to the customer",
             "ar": "سعر مُسلَّم", "arDef": "سعر يشمل النقل إلى العميل",
             "icon": "lorry"},
            {"term": "collection",
             "def": "the customer takes the goods away",
             "ar": "الاستلام", "arDef": "العميل يأخذ البضاعة", "icon": "crate"},
            {"term": "a walk-in",
             "def": "a customer who comes into the shop",
             "ar": "عميل عابر", "arDef": "عميل يدخل المحلّ", "icon": "shop"},
            {"term": "a lead",
             "def": "a possible customer who has shown interest",
             "ar": "عميل محتمل", "arDef": "شخص قد يشتري وأظهر اهتماماً",
             "icon": "broadcast"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Know which kind of customer you are talking to before you "
              "open your mouth: one wants paper, credit and a delivered "
              "price, the other wants twenty bags and a receipt. Then say "
              "what the price includes and how long it lasts.",
        "ar": "اعرف أيّ نوع من العملاء تخاطب قبل أن تفتح فمك: أحدهما يريد "
              "ورقاً وأجلاً وسعراً مُسلَّماً، والآخر يريد عشرين كيساً "
              "وإيصالاً. ثم قل ما يشمله السعر وكم يدوم.",
        "icon": "price_tag"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Describe your company's last two customers in two sentences "
              "each: what they wanted, how they paid, and whether they got a "
              "quotation or a receipt.",
        "ar": "صِف آخر عميلين لشركتك في جملتين لكلٍّ منهما: ما أرادا، وكيف "
              "دفعا، وهل نالا عرض سعر أم إيصالاً."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u7vocab")
