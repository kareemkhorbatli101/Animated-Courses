# -*- coding: utf-8 -*-
"""Unit 3, Reading 2 — Part 5 Extended Reading: why the port price is never the price."""
import common

P = common.paras([
    ("The mistake every buyer makes once", "الخطأ الذي يقع فيه كل مشترٍ مرة",
     "damascus", [
        ("Every buyer learns this lesson once, and usually the hard way.",
         "كل مشترٍ يتعلّم هذا الدرس مرة، وعادةً بالطريقة الصعبة.",
         [{"at": "once", "icon": "training", "label": "learned once, the hard way"}]),
        ("A supplier sends an offer. The number looks good.",
         "يرسل مورّد عرضاً. والرقم يبدو جيداً.",
         [{"at": "good", "icon": "price_tag", "label": "the number looks good"}]),
        ("The buyer compares it with last year's number, says yes, and only "
         "later discovers that the goods cost eleven per cent more than the "
         "offer said.",
         "يقارنه المشتري برقم العام الماضي، ويقول نعم، ولا يكتشف إلا لاحقاً أن "
         "البضاعة كلّفت أحد عشر بالمئة أكثر مما قال العرض.",
         [{"at": "eleven", "icon": "price_gap", "label": "11% more than the offer said"}]),
        ("Nothing was dishonest. The buyer simply looked at the wrong number.",
         "لم يكن هناك غشّ. بل نظر المشتري إلى الرقم الخطأ ببساطة.",
         [{"at": "wrong", "icon": "variance", "label": "the wrong number"}]),
    ]),
    ("One place, one day, one set of rules",
     "مكان واحد، ويوم واحد، ومجموعة قواعد واحدة", "port", [
        ("The price in an offer is a price at one place, on one day, under one "
         "set of rules.",
         "السعر في العرض سعر في مكان واحد، في يوم واحد، تحت مجموعة قواعد "
         "واحدة.",
         [{"at": "place", "icon": "cargo_ship", "label": "one place, one day"}]),
        ("CFR Lattakia means the supplier pays for the ship to Lattakia.",
         "CFR اللاذقية تعني أن المورّد يدفع ثمن السفينة إلى اللاذقية.",
         [{"at": "ship", "icon": "cargo_ship", "label": "the ship: theirs"}]),
        ("It does not mean the supplier pays the Syrian customs duty.",
         "ولا تعني أن المورّد يدفع الرسم الجمركي السوري.",
         [{"at": "duty", "icon": "deduct", "label": "the duty: not theirs"}]),
        ("It does not mean the supplier pays the clearance agent, or the "
         "trucks to Damascus, or the men who unload them.",
         "ولا تعني أنه يدفع لوكيل التخليص، ولا للشاحنات إلى دمشق، ولا للرجال "
         "الذين يفرّغونها.",
         [{"at": "trucks", "icon": "lorry", "label": "clearance · trucks · unloading"}]),
        ("Each of those is somebody's bill, and each of them lands on the "
         "buyer.",
         "كل واحدة من تلك فاتورة أحدهم، وكلها تهبط على المشتري.",
         [{"at": "lands", "icon": "invoice_due", "label": "every bill lands on the buyer"}]),
    ]),
    ("Never compare offers", "لا تقارن العروض أبداً", "bank", [
        ("So a careful buyer never compares offers. A careful buyer compares "
         "landed costs.",
         "فالمشتري الحذر لا يقارن العروض أبداً. بل يقارن الكلف الواصلة.",
         [{"at": "landed", "icon": "crate", "label": "compare landed costs"}]),
        ("The landed cost is what one tonne costs when it is standing in your "
         "own warehouse, with every bill paid.",
         "الكلفة الواصلة هي ما يكلّفه طن واحد وهو واقف في مخزنك، وكل فاتورة "
         "مدفوعة.",
         [{"at": "warehouse", "icon": "crate", "label": "in your own warehouse, all bills paid"}]),
        ("It is the only number that can be compared fairly, because it is the "
         "only number that includes everything.",
         "وهو الرقم الوحيد الذي يمكن مقارنته بإنصاف، لأنه الرقم الوحيد الذي "
         "يشمل كل شيء.",
         [{"at": "fairly", "icon": "scale_fair", "label": "the only fair comparison"}]),
    ]),
    ("Two offers from two places", "عرضان من مكانين", "port", [
        ("This matters most when two offers come from different places.",
         "وهذا يهمّ أكثر ما يهمّ حين يأتي عرضان من مكانين مختلفين.",
         [{"at": "different", "icon": "globe_scan", "label": "two different places"}]),
        ("Imagine a supplier whose price is thirty dollars higher but whose "
         "port is four days closer. The higher offer may land cheaper.",
         "تصوّر مورّداً سعره أعلى بثلاثين دولاراً لكن ميناءه أقرب بأربعة أيام. "
         "فالعرض الأعلى قد يصل أرخص.",
         [{"at": "cheaper", "icon": "swap", "label": "the dearer offer lands cheaper"}]),
        ("Or imagine two identical prices, where one supplier's goods carry a "
         "certificate and the other's do not.",
         "أو تصوّر سعرين متماثلين، حيث بضاعة أحد المورّدين تحمل شهادة والآخر "
         "لا.",
         [{"at": "certificate", "icon": "stamp_ok", "label": "one has a certificate"}]),
        ("If the goods without a certificate wait three weeks at customs, the "
         "cheaper offer is the expensive one.",
         "وإن انتظرت البضاعة بلا شهادة ثلاثة أسابيع في الجمارك، فالعرض الأرخص "
         "هو الأغلى.",
         [{"at": "expensive", "icon": "clock_late", "label": "three weeks at customs"}]),
    ]),
    ("And then there is the currency", "ثم هناك العملة", "bank", [
        ("The offer is in dollars; the shelf price is in Syrian pounds.",
         "العرض بالدولار، وسعر الرفّ بالليرة السورية.",
         [{"at": "pounds", "icon": "exchange", "label": "dollars in, pounds out"}]),
        ("Between the day the price is agreed and the day the money is paid, "
         "the exchange rate can move.",
         "وبين يوم الاتفاق على السعر ويوم دفع المال، قد يتحرّك سعر الصرف.",
         [{"at": "move", "icon": "variance", "label": "the rate can move"}]),
        ("A buyer who agrees a price in a foreign currency has quietly agreed "
         "to a risk as well.",
         "والمشتري الذي يوافق على سعر بعملة أجنبية قد وافق بهدوء على مخاطرة "
         "أيضاً.",
         [{"at": "risk", "icon": "flag_alert", "label": "a quiet agreement to a risk"}]),
        ("That is why a good offer says “valid until” — and why a good buyer "
         "asks how long the price will hold.",
         "ولهذا يقول العرض الجيد «ساري حتى» — ولهذا يسأل المشتري الجيد كم يثبت "
         "السعر.",
         [{"at": "valid", "icon": "due_date", "label": "“valid until”"}]),
    ]),
    ("The lesson is short", "الدرس قصير", "boardroom", [
        ("The offer tells you what the supplier will charge.",
         "العرض يخبرك بما سيتقاضاه المورّد.",
         [{"at": "charge", "icon": "price_tag", "label": "what they will charge"}]),
        ("The landed cost tells you what you will pay.",
         "والكلفة الواصلة تخبرك بما ستدفعه.",
         [{"at": "pay", "icon": "crate", "label": "what you will pay"}]),
        ("Only one of those two numbers belongs in your decision.",
         "وواحد فقط من هذين الرقمين ينتمي إلى قرارك.",
         [{"at": "decision", "icon": "scale_fair", "label": "only one belongs in the decision"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[3], number="Reading 2",
    title="Why the price at the port is never the price",
    titleAr="لماذا السعر في الميناء ليس السعر أبداً",
    setting="Extended Reading · four costs between their price and ours, two "
            "offers that swap places, and a risk you accept without signing "
            "for it",
    settingAr="قراءة موسّعة · أربع كلف بين سعرهم وسعرنا، وعرضان يتبادلان "
              "المكانين، ومخاطرة تقبلها دون أن توقّع عليها",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What CFR pays for, and the four bills it does not",
             "ar": "ما يدفعه CFR، والفواتير الأربع التي لا يدفعها",
             "icon": "deduct"},
            {"en": "Why a careful buyer never compares offers",
             "ar": "لماذا لا يقارن المشتري الحذر العروض أبداً", "icon": "crate"},
            {"en": "How a dearer offer can land cheaper",
             "ar": "كيف يصل عرض أغلى أرخص", "icon": "swap"},
            {"en": "The risk hidden in a foreign-currency price",
             "ar": "المخاطرة المخفية في سعر بعملة أجنبية", "icon": "exchange"},
        ],
        "teaser": {
            "en": "Nobody lied to the buyer in the first paragraph. He just "
                  "read the wrong number — and it cost him eleven per cent.",
            "ar": "لم يكذب أحد على المشتري في الفقرة الأولى. بل قرأ الرقم "
                  "الخطأ فقط — وكلّفه ذلك أحد عشر بالمئة."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "dishonest", "def": "not telling the truth",
             "ar": "غير صادق", "arDef": "لا يقول الحقيقة", "icon": "invoice_bad"},
            {"term": "the landed cost",
             "def": "the cost of one tonne in your own warehouse",
             "ar": "الكلفة الواصلة", "arDef": "كلفة طن واحد في مخزنك",
             "icon": "crate"},
            {"term": "the exchange rate",
             "def": "the price of one currency in another",
             "ar": "سعر الصرف", "arDef": "سعر عملة بعملة أخرى", "icon": "exchange"},
            {"term": "a risk",
             "def": "the chance that something bad will happen",
             "ar": "مخاطرة", "arDef": "احتمال أن يحدث شيء سيء", "icon": "flag_alert"},
            {"term": "a clearance agent",
             "def": "the person you pay to get goods out of customs",
             "ar": "وكيل تخليص", "arDef": "من تدفع له لإخراج البضاعة من الجمارك",
             "icon": "stamp_ok"},
            {"term": "valid until",
             "def": "the last day the price is good",
             "ar": "ساري حتى", "arDef": "آخر يوم يكون السعر فيه سارياً",
             "icon": "due_date"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "The offer tells you what the supplier will charge; the landed "
              "cost tells you what you will pay. Compare the second, never the "
              "first — and ask how long the price will hold.",
        "ar": "العرض يخبرك بما سيتقاضاه المورّد، والكلفة الواصلة تخبرك بما "
              "ستدفعه. قارن الثانية لا الأول — واسأل كم يثبت السعر.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does CFR Lattakia pay for, and what does it not pay "
                   "for?",
             "ar": "ما يدفعه CFR اللاذقية، وما لا يدفعه؟"},
            {"en": "What is the landed cost?",
             "ar": "ما الكلفة الواصلة؟"},
            {"en": "Why may a higher offer from a closer port land cheaper?",
             "ar": "لماذا قد يصل عرض أعلى من ميناء أقرب أرخص؟"},
            {"en": "How can a missing certificate make a cheap offer "
                   "expensive?",
             "ar": "كيف تجعل شهادة ناقصة عرضاً رخيصاً غالياً؟"},
            {"en": "What risk does a buyer accept by agreeing a price in a "
                   "foreign currency?",
             "ar": "أي مخاطرة يقبلها المشتري بالموافقة على سعر بعملة أجنبية؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Does your company calculate landed cost, and who does it? How "
              "does it protect itself against a moving exchange rate?",
        "ar": "هل تحسب شركتك الكلفة الواصلة، ومن يفعل ذلك؟ وكيف تحمي نفسها من "
              "تحرّك سعر الصرف؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3read2")
