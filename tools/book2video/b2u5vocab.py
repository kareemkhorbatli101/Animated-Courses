# -*- coding: utf-8 -*-
"""Unit 5, Vocabulary — Part 1: the documents that travel.

Treatment B. Every answer is the Student Book's own (P1 A-H).
"""
import common
from common import teach

Q = common.blocks([
    (teach("The two ends of a shipment, and the company told when it "
           "arrives.",
           "طرفا الشحنة، والشركة التي تُخبَر حين تصل.",
           icon="cargo_ship",
           note="the SHIPPER sends · the CONSIGNEE receives · the NOTIFY "
                "PARTY is told",
           noteAr="الشاحن يرسل · والمرسل إليه يتلقّى · ويُخبَر طرف الإخبار"),
     "The company the goods are sent to is the ____.",
     "الشركة التي تُرسل إليها البضاعة هي ____.",
     ["shipper", "consignee"], 1, 3,
     "The consignee receives. The shipper sends.",
     "المرسل إليه يتلقّى. والشاحن يرسل.",
     "buyer", True),

    (None,
     "The company told when the ship arrives is the ____.",
     "الشركة التي تُخبَر حين تصل السفينة هي ____.",
     ["consignee", "notify party"], 1, 3,
     "The notify party is told. It is not always the owner.",
     "طرف الإخبار يُخبَر. وليس المالك دائماً.",
     "broadcast", True),

    (teach("The paper that proves the goods were put on board.",
           "الورقة التي تثبت أنّ البضاعة وُضعت على المتن.",
           icon="bill_lading",
           note="the BILL OF LADING — and it names the owner",
           noteAr="سند الشحن — وهو يسمّي المالك"),
     "The ____ proves that the goods were put on board.",
     "____ يثبت أنّ البضاعة وُضعت على المتن.",
     ["packing list", "bill of lading"], 1, 3,
     "Only the bill of lading proves loading, and it names the owner.",
     "سند الشحن وحده يثبت التحميل، وهو يسمّي المالك.",
     "bill_lading", True),

    (teach("Two more papers: what is inside, and what it is worth.",
           "ورقتان أخريان: ما في الداخل، وكم يساوي.",
           icon="two_docs",
           note="the PACKING LIST says what is in each container · the "
                "COMMERCIAL INVOICE says what the goods are worth",
           noteAr="قائمة التعبئة تقول ما في كل حاوية · والفاتورة التجارية "
                  "تقول كم تساوي البضاعة"),
     "Open the ____ to see what is in container number twelve.",
     "افتح ____ لترى ما في الحاوية رقم اثني عشر.",
     ["commercial invoice", "packing list"], 1, 3,
     "The packing list answers “what is in each container?”",
     "قائمة التعبئة تجيب «ما في كل حاوية؟»",
     "log_list", True),

    (None,
     "Which document answers “what are the goods worth?”",
     "أيّ وثيقة تجيب «كم تساوي البضاعة؟»",
     ["the packing list", "the commercial invoice"], 1, 3,
     "The commercial invoice carries the value, and the duty is calculated "
     "from it.",
     "الفاتورة التجارية تحمل القيمة، وتُحسب الرسوم منها.",
     "invoice_due", True),

    (teach("The paper that says where the goods were made.",
           "الورقة التي تقول حيث صُنعت البضاعة.",
           icon="stamp_ok",
           note="the CERTIFICATE OF ORIGIN — and different origins pay "
                "different rates",
           noteAr="شهادة المنشأ — والمناشئ المختلفة تدفع نسباً مختلفة"),
     "Customs asked for the ____, because the duty depends on it.",
     "طلبت الجمارك ____، لأنّ الرسوم تتوقّف عليها.",
     ["packing list", "certificate of origin"], 1, 3,
     "Origin changes the rate of duty, so customs always asks for it.",
     "المنشأ يغيّر نسبة الرسوم، فتطلبه الجمارك دائماً.",
     "stamp_ok", True),

    (teach("Two kinds of money charged for waiting.",
           "نوعان من المال يُفرضان على الانتظار.",
           icon="two_clocks",
           note="STORAGE is charged by the port · DEMURRAGE is charged by "
                "the line for its own container",
           noteAr="التخزين يفرضه الميناء · والأرضيات يفرضها الخط على حاويته"),
     "After five days at the port, we start paying ____.",
     "بعد خمسة أيام في الميناء، نبدأ بدفع ____.",
     ["duty", "demurrage"], 1, 3,
     "Demurrage is for the container itself. Duty is the tax on the goods.",
     "الأرضيات على الحاوية نفسها. والرسوم ضريبة على البضاعة.",
     "two_clocks", True),

    (teach("Two words about dates and places.",
           "كلمتان عن التواريخ والأماكن.",
           icon="globe_scan",
           note="the ETA is the expected day of arrival · the PORT OF "
                "DISCHARGE is where the goods are unloaded",
           noteAr="الوصول المتوقّع هو يوم الوصول المرتقب · وميناء التفريغ "
                  "حيث تُنزَّل البضاعة"),
     "“The ____ is the twenty-fifth, but ships are often a day late.”",
     "«إنّ ____ هو الخامس والعشرون، لكن السفن تتأخّر يوماً كثيراً».",
     ["port of discharge", "ETA"], 1, 3,
     "ETA = estimated time of arrival. It is expected, not promised.",
     "ETA = وقت الوصول المتوقّع. متوقّع، لا موعود.",
     "due_date", True),

    (teach("Odd one out. Three belong to shipping. One belongs to pricing.",
           "الكلمة الشاذة. ثلاث تنتمي إلى الشحن. وواحدة إلى التسعير.",
           icon="question",
           note="vessel · voyage · container · margin",
           noteAr="السفينة · الرحلة البحرية · الحاوية · الهامش"),
     "Which word is different: vessel · voyage · container · margin?",
     "أي كلمة مختلفة: السفينة · الرحلة البحرية · الحاوية · الهامش؟",
     ["container", "margin"], 1, 4,
     "The first three are shipping. A margin is money.",
     "الثلاث الأولى شحن. والهامش مال.",
     "growth_arrow", True),

    (None,
     "Which word is different: shipper · consignee · notify party · "
     "demurrage?",
     "أي كلمة مختلفة: الشاحن · المرسل إليه · طرف الإخبار · الأرضيات؟",
     ["notify party", "demurrage"], 1, 4,
     "Three are parties to a shipment. Demurrage is a charge.",
     "ثلاث أطراف في شحنة. والأرضيات أجر.",
     "two_clocks", True),

    (None,
     "Which word is different: discharge · unload · release · invoice?",
     "أي كلمة مختلفة: التفريغ · الإنزال · الإفراج · الفاتورة؟",
     ["release", "invoice"], 1, 4,
     "Three are things done at a port. An invoice is a document.",
     "ثلاث أفعال تُفعل في ميناء. والفاتورة وثيقة.",
     "invoice_new", True),

    (teach("Classify: at sea, at customs, or on the road.",
           "صنّف: في البحر، أو في الجمارك، أو على الطريق.",
           icon="three_docs",
           note="at sea: vessel, container · at customs: declaration, "
                "inspection, release order · on the road: haulage",
           noteAr="في البحر: السفينة، الحاوية · في الجمارك: البيان، الفحص، "
                  "أمر الإفراج · على الطريق: النقل البري"),
     "Where does the word HAULAGE belong?",
     "إلى أين تنتمي كلمة «النقل البري»؟",
     ["at customs", "on the road"], 1, 3,
     "Haulage is road transport, after release.",
     "النقل البري نقل على الطريق، بعد الإفراج.",
     "lorry", True),

    (teach("Fixed pairs. These shipping words always travel together.",
           "أزواج ثابتة. كلمات الشحن هذه تسافر معاً دائماً.",
           icon="match_docs",
           note="bill of lading · port of discharge · certificate of origin "
                "· packing list · notify party · customs declaration",
           noteAr="سند الشحن · ميناء التفريغ · شهادة المنشأ · قائمة التعبئة "
                  "· طرف الإخبار · البيان الجمركي"),
     "Complete the pair: “port of ____”.",
     "أكمل الزوج: «ميناء ____».",
     ["lading", "discharge"], 1, 3,
     "Port of discharge — where the goods are unloaded.",
     "ميناء التفريغ — حيث تُنزَّل البضاعة.",
     "crane", True),

    (teach("One paragraph holds the whole clearance in order.",
           "فقرة واحدة تحمل التخليص كله بالترتيب.",
           icon="log_list",
           note="discharged → declaration submitted → inspected → consignee "
                "matched → cleared → released",
           noteAr="مُفرَّغة → البيان مُقدَّم → مفحوصة → المرسل إليه مطابق → "
                  "مخلَّصة → مُفرَج عنها"),
     "“The containers are ____ on the twenty-sixth.” (taken off the ship)",
     "«تُ____ الحاويات في السادس والعشرين». (تُنزَّل من السفينة)",
     ["released", "discharged"], 1, 3,
     "Discharged means taken off the ship. Released comes later, from "
     "customs.",
     "مُفرَّغة تعني مُنزَّلة من السفينة. والإفراج يأتي لاحقاً، من الجمارك.",
     "crane", True),
])

LESSON = common.quiz(
    unit=common.UNIT[5], number="Vocabulary",
    title="The documents that travel",
    titleAr="الوثائق التي تسافر",
    setting="Part 1 · four papers, two clocks, and the six words that decide "
            "whether today is a good day",
    settingAr="الجزء الأول · أربع أوراق، وساعتان، والكلمات الست التي تقرّر "
              "هل اليوم يوم جيد",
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
            "en": "Four documents answer four questions: were the goods put "
                  "on board, what is inside, what is it worth, and where was "
                  "it made. Learn them that way and the set reads itself.",
            "ar": "أربع وثائق تجيب أربعة أسئلة: هل وُضعت البضاعة على المتن، "
                  "وما في الداخل، وكم تساوي، وحيث صُنعت. تعلّمها هكذا "
                  "فتقرأ المجموعة نفسها."},
    },
    vocab={
        "headline": "The six that matter most",
        "headlineAr": "الست الأهم",
        "items": [
            {"term": "the bill of lading",
             "def": "proves the goods were put on board",
             "ar": "سند الشحن", "arDef": "يثبت أنّ البضاعة وُضعت على المتن",
             "icon": "bill_lading"},
            {"term": "the consignee",
             "def": "the company the goods are sent to",
             "ar": "المرسل إليه", "arDef": "الشركة التي تُرسل إليها البضاعة",
             "icon": "buyer"},
            {"term": "the ETA", "def": "the expected day of arrival",
             "ar": "الوصول المتوقّع", "arDef": "يوم الوصول المرتقب",
             "icon": "due_date"},
            {"term": "the packing list",
             "def": "says what is in each container",
             "ar": "قائمة التعبئة", "arDef": "تقول ما في كل حاوية",
             "icon": "log_list"},
            {"term": "the certificate of origin",
             "def": "says where the goods were made",
             "ar": "شهادة المنشأ", "arDef": "تقول حيث صُنعت البضاعة",
             "icon": "stamp_ok"},
            {"term": "demurrage",
             "def": "money charged when containers stay too long",
             "ar": "الأرضيات",
             "arDef": "مال يُفرض حين تبقى الحاويات طويلاً", "icon": "two_clocks"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Learn each document by the question it answers, and each "
              "charge by who collects it. Then a document set is not six "
              "pages of English — it is four facts you can check in five "
              "minutes.",
        "ar": "تعلّم كل وثيقة بالسؤال الذي تجيبه، وكل أجر بمن يحصّله. فلا "
              "تكون مجموعة الوثائق ست صفحات إنجليزية — بل أربع حقائق "
              "تراجعها في خمس دقائق.",
        "icon": "match_docs"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Name the consignee, the notify party and the port of "
              "discharge on your company's last shipment — and say who read "
              "the set first.",
        "ar": "اذكر المرسل إليه وطرف الإخبار وميناء التفريغ في آخر شحنة "
              "لشركتك — وقل من قرأ المجموعة أولاً."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5vocab")
