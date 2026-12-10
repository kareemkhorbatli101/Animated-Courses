# -*- coding: utf-8 -*-
"""Unit 6, Reading 1 — the Read passage: forty-seven twelves and one eleven."""
import common

P = common.paras([
    ("A rule everybody at the depot knows",
     "قاعدة يعرفها كلّ من في المستودع", "damascus", [
        ("Ms. Dana runs the depot which Chemco keeps outside Damascus.",
         "تدير السيدة دانا المستودع الذي تحتفظ به كيمكو خارج دمشق.",
         [{"at": "depot", "icon": "factory", "label": "the depot outside Damascus"}]),
        ("She has a rule that everybody there knows: nothing goes on a shelf "
         "until it has been counted and measured.",
         "ولها قاعدة يعرفها كلّ من هناك: لا يُوضع شيء على رفّ حتى يُعدّ "
         "ويُقاس.",
         [{"at": "nothing", "icon": "block_rule",
           "label": "counted and measured first"}]),
    ]),
    ("Forty-seven twelves and one eleven",
     "سبعة وأربعون اثنتا عشرة وواحدة إحدى عشرة", "damascus", [
        ("Forty-eight containers arrive over three days. The packing list "
         "says twelve coils in each one.",
         "تصل ثمانٍ وأربعون حاوية على مدى ثلاثة أيام. وتقول قائمة التعبئة "
         "اثنتي عشرة لفّة في كلّ واحدة.",
         [{"at": "Forty", "icon": "crate", "label": "48 containers · 12 coils each"}]),
        ("Forty-seven containers hold twelve. One holds eleven.",
         "سبعة وأربعون حاوية تحمل اثنتي عشرة. وواحدة تحمل إحدى عشرة.",
         [{"at": "eleven", "icon": "variance", "label": "one short · container 17"}]),
    ]),
    ("The second problem, quieter and worse",
     "المشكلة الثانية، أهدأ وأسوأ", "damascus", [
        ("Then there is the second problem, which is quieter and worse.",
         "ثم هناك المشكلة الثانية، التي هي أهدأ وأسوأ.",
         [{"at": "quieter", "icon": "flag_alert", "label": "quieter, and worse"}]),
        ("Ms. Dana measures one coil from every fourth container, because "
         "that is the rule. Most measure 5 mm.",
         "تقيس السيدة دانا لفّة واحدة من كل حاوية رابعة، لأنّ تلك هي "
         "القاعدة. ومعظمها يقيس خمسة مليمترات.",
         [{"at": "measures", "icon": "inspect", "label": "one coil in every four"}]),
        ("But the coils which came out of containers 31 to 34 measure 4.8.",
         "لكنّ اللفّات التي خرجت من الحاويات الحادية والثلاثين إلى الرابعة "
         "والثلاثين تقيس أربعة وثمانية من عشرة.",
         [{"at": "4.8", "icon": "price_gap", "label": "4.8 mm · containers 31–34"}]),
        ("The order says five millimetre, and the customer who is waiting "
         "for this steel is a builder who needs five.",
         "والطلب يقول خمسة مليمترات، والعميل الذي ينتظر هذا الحديد بنّاءٌ "
         "يحتاج خمسة.",
         [{"at": "builder", "icon": "steel", "label": "the builder needs 5"}]),
    ]),
    ("“It is only two tenths”", "«إنها عُشران فقط»", "damascus", [
        ("“It is only two tenths,” says the driver, who wants to go home.",
         "«إنها عُشران فقط»، يقول السائق، الذي يريد الذهاب إلى بيته.",
         [{"at": "driver", "icon": "lorry", "label": "“only two tenths”"}]),
        ("“It is a different product,” says Ms. Dana.",
         "«إنه منتج مختلف»، تقول السيدة دانا.",
         [{"at": "different", "icon": "scale_fair",
           "label": "“a different product”"}]),
        ("She photographs the gauge, the coil and the container number in "
         "one picture, and writes the batch numbers on the goods-received "
         "note.",
         "تصوّر المقياس واللفّة ورقم الحاوية في صورة واحدة، وتكتب أرقام "
         "الدفعات على إشعار استلام البضاعة.",
         [{"at": "photographs", "icon": "audit_trail",
           "label": "gauge + coil + number, one picture"}]),
        ("And she puts those forty tonnes in the corner of the yard where "
         "rejected stock goes.",
         "وتضع تلك الأربعين طناً في زاوية الساحة حيث يُوضع المخزون "
         "المرفوض.",
         [{"at": "corner", "icon": "hold_back", "label": "the rejected corner"}]),
    ]),
    ("Two things asked of Westgate", "أمران يُطلبان من ويستغيت", "damascus", [
        ("Rami raises a claim with Westgate the same day: one coil short, "
         "and forty tonnes below specification.",
         "يرفع رامي مطالبة مع ويستغيت اليوم نفسه: لفّة واحدة ناقصة، "
         "وأربعون طناً دون المواصفة.",
         [{"at": "claim", "icon": "alert_mail", "label": "the claim, the same day"}]),
        ("He asks for a credit note for the missing coil and a replacement "
         "for the under-size steel.",
         "ويطلب إشعاراً دائناً للّفّة المفقودة وبديلاً للحديد الناقص "
         "القياس.",
         [{"at": "credit", "icon": "credit_note",
           "label": "a credit note · and a replacement"}]),
    ]),
    ("Something nobody ordered", "شيء لم يطلبه أحد", "damascus", [
        ("Meanwhile Karim is reading the stock count, and he finds something "
         "nobody ordered.",
         "وفي الوقت نفسه يقرأ كريم جرد المخزون، فيجد شيئاً لم يطلبه أحد.",
         [{"at": "count", "icon": "ledger", "label": "the stock count"}]),
        ("The depot now holds 6,400 tonnes of steel, which is four months of "
         "sales.",
         "يحتفظ المستودع الآن بستة آلاف وأربعمئة طن من الحديد، وهي أربعة "
         "أشهر من البيع.",
         [{"at": "6,400", "icon": "steel", "label": "6,400 t · four months"}]),
        ("It holds eleven tonnes of cement, which is nine days.",
         "ويحتفظ بأحد عشر طناً من الإسمنت، وهي تسعة أيام.",
         [{"at": "eleven", "icon": "cement", "label": "11 t · nine days"}]),
        ("The shops which sell cement are emptying while the yard which "
         "holds steel is full. It is the same problem as last year, in a new "
         "month.",
         "المحال التي تبيع الإسمنت تفرغ بينما الساحة التي تحمل الحديد "
         "مملوءة. إنها المشكلة نفسها كالعام الماضي، في شهر جديد.",
         [{"at": "shops", "icon": "shop", "label": "empty shops, a full yard"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Reading 1",
    title="Forty-seven twelves and one eleven",
    titleAr="سبعة وأربعون اثنتا عشرة وواحدة إحدى عشرة",
    setting="The Read passage · one container short, forty tonnes two tenths "
            "of a millimetre wrong, and a yard full of the wrong thing",
    settingAr="نصّ القراءة · حاوية ناقصة، وأربعون طناً خاطئة بعُشرَي "
              "مليمتر، وساحة مملوءة بالشيء الخطأ",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Ms. Dana's rule at the depot gate",
             "ar": "قاعدة السيدة دانا على بوّابة المستودع",
             "icon": "block_rule"},
            {"en": "What forty-eight containers were supposed to hold",
             "ar": "ما كان يُفترض أن تحمله ثمانٍ وأربعون حاوية",
             "icon": "crate"},
            {"en": "The two tenths of a millimetre that stopped forty tonnes",
             "ar": "عُشرا المليمتر الذي أوقف أربعين طناً",
             "icon": "price_gap"},
            {"en": "And the problem nobody delivered",
             "ar": "والمشكلة التي لم يسلّمها أحد", "icon": "ledger"},
        ],
        "teaser": {
            "en": "One number on a packing list was wrong by one. One "
                  "measurement was wrong by two tenths. Nobody argued about "
                  "the first. Listen to who argued about the second, and why "
                  "she won.",
            "ar": "رقم واحد على قائمة تعبئة كان خاطئاً بواحد. وقياس واحد كان "
                  "خاطئاً بعُشرين. ولم يجادل أحد في الأول. فاستمع من جادل في "
                  "الثاني، ولماذا كسبت."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a shortage",
             "def": "less than the agreed quantity arrived",
             "ar": "نقص", "arDef": "وصل أقلّ من الكمية المتّفق عليها",
             "icon": "variance"},
            {"term": "the specification",
             "def": "the exact details the goods must meet",
             "ar": "المواصفة", "arDef": "التفاصيل الدقيقة التي يجب أن "
                                         "تستوفيها البضاعة",
             "icon": "contract"},
            {"term": "rejected stock",
             "def": "goods that do not meet the specification",
             "ar": "المخزون المرفوض",
             "arDef": "بضاعة لا تستوفي المواصفة", "icon": "hold_back"},
            {"term": "a credit note",
             "def": "a paper that gives money back for goods not received",
             "ar": "إشعار دائن",
             "arDef": "ورقة تعيد المال عن بضاعة لم تُستلم",
             "icon": "credit_note"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Count before you shelve, and measure before you count it "
              "good. A shortage is arithmetic and anybody can see it; two "
              "tenths of a millimetre is a different product, and only "
              "somebody holding a gauge will ever find it.",
        "ar": "عُدّ قبل أن ترفّ، وقِس قبل أن تحسبه سليماً. فالنقص حساب "
              "يراه أي أحد؛ وعُشرا المليمتر منتج مختلف، ولن يجده أبداً إلا "
              "من يحمل مقياساً.",
        "icon": "inspect"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What is Ms. Dana's rule?",
             "ar": "ما قاعدة السيدة دانا؟"},
            {"en": "What is the first problem with the delivery?",
             "ar": "ما المشكلة الأولى في التسليم؟"},
            {"en": "What is the second problem, and why is it worse?",
             "ar": "ما المشكلة الثانية، ولماذا هي أسوأ؟"},
            {"en": "What does Ms. Dana do with the forty tonnes?",
             "ar": "ماذا تفعل السيدة دانا بالأربعين طناً؟"},
            {"en": "What two things does Rami ask Westgate for?",
             "ar": "أيّ أمرين يطلبهما رامي من ويستغيت؟"},
            {"en": "What does Karim find in the stock count?",
             "ar": "ماذا يجد كريم في جرد المخزون؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "What does your company check when goods arrive? Where do you "
              "put goods which are not accepted? How many weeks of stock "
              "does your company normally hold?",
        "ar": "ما تتحقّق منه شركتك حين تصل البضاعة؟ وأين تضعون البضاعة التي "
              "لا تُقبل؟ وكم أسبوعاً من المخزون تحتفظ شركتك به عادةً؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6read1")
