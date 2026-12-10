# -*- coding: utf-8 -*-
"""Unit 5, Reading 2 — Part 5: why a border stops paper, not goods."""
import common

P = common.paras([
    ("Mostly about paper", "عن الورق في الأغلب", "port", [
        ("People imagine that customs is about goods. It is mostly about "
         "paper.",
         "يتخيّل الناس أنّ الجمارك عن البضاعة. وهي عن الورق في الأغلب.",
         [{"at": "paper", "icon": "three_docs", "label": "mostly about paper"}]),
        ("An officer at a port has thousands of containers and a few hours. "
         "He cannot open them all, and he is not trying to.",
         "لدى الضابط في الميناء آلاف الحاويات وساعات قليلة. ولا يستطيع "
         "فتحها كلها، ولا يحاول.",
         [{"at": "thousands", "icon": "queue", "label": "thousands, a few hours"}]),
        ("What he is doing is reading documents and looking for sentences "
         "that disagree with each other.",
         "وما يفعله هو قراءة وثائق والبحث عن جمل تخالف بعضها.",
         [{"at": "disagree", "icon": "inspect", "label": "sentences that disagree"}]),
    ]),
    ("Four papers, four facts, four prices",
     "أربع أوراق، أربع حقائق، أربعة أثمان", "bank", [
        ("The invoice says what the goods are worth. The duty is calculated "
         "from that value.",
         "تقول الفاتورة كم تساوي البضاعة. وتُحسب الرسوم من تلك القيمة.",
         [{"at": "duty", "icon": "statement", "label": "duty from the value"}]),
        ("The certificate of origin says where the goods were made, and "
         "different countries pay different rates.",
         "وتقول شهادة المنشأ حيث صُنعت البضاعة، والبلدان المختلفة تدفع "
         "نسباً مختلفة.",
         [{"at": "rates", "icon": "globe_scan", "label": "origin changes the rate"}]),
        ("The packing list says what is inside, and the bill of lading says "
         "who owns it.",
         "وتقول قائمة التعبئة ما في الداخل، ويقول سند الشحن من يملكها.",
         [{"at": "owns", "icon": "bill_lading", "label": "who owns it"}]),
        ("Four papers, four facts, and every one of them has a price "
         "attached.",
         "أربع أوراق، وأربع حقائق، ولكلٍّ منها ثمن مرفق.",
         [{"at": "price", "icon": "price_tag", "label": "each one has a price"}]),
    ]),
    ("He is not being difficult", "ليس متعنّتاً", "port", [
        ("If the bill of lading says Al-Hasan Holding Group and the "
         "certificate says Bashak Co., he is not being difficult.",
         "إن قال سند الشحن مجموعة الحسن القابضة وقالت الشهادة شركة باشاك، "
         "فهو ليس متعنّتاً.",
         [{"at": "difficult", "icon": "scale_fair", "label": "not being difficult"}]),
        ("He is looking at two documents that name two different owners for "
         "the same steel.",
         "بل ينظر إلى وثيقتين تسمّيان مالكين مختلفين للحديد نفسه.",
         [{"at": "owners", "icon": "no_name", "label": "two owners, one steel"}]),
        ("And he cannot release goods to a company that is not on the bill "
         "of lading. The containers are not the problem. The sentence is.",
         "ولا يستطيع الإفراج عن بضاعة لشركة ليست على سند الشحن. فالحاويات "
         "ليست المشكلة. بل الجملة.",
         [{"at": "sentence", "icon": "ref_line", "label": "the sentence is the problem"}]),
    ]),
    ("Read it as the officer will", "اقرأها كما سيقرأها الضابط", "damascus", [
        ("This is why experienced freight people read the whole set before "
         "the ship arrives.",
         "ولهذا يقرأ أهل الشحن المخضرمون المجموعة كلها قبل وصول السفينة.",
         [{"at": "whole", "icon": "training", "label": "the whole set, early"}]),
        ("The name is copied letter by letter. The weights on the packing "
         "list are added up and compared with the bill of lading.",
         "يُنسخ الاسم حرفاً حرفاً. وتُجمع الأوزان على قائمة التعبئة وتُقارن "
         "بسند الشحن.",
         [{"at": "letter", "icon": "match_docs", "label": "letter by letter"}]),
        ("The invoice value is checked against the purchase order. Anything "
         "that disagrees is corrected while the goods are still at sea.",
         "وتُراجع قيمة الفاتورة مقابل أمر الشراء. ويُصحَّح كل ما يخالف "
         "بينما البضاعة ما زالت في البحر.",
         [{"at": "corrected", "icon": "patch", "label": "corrected while at sea"}]),
        ("A correction takes three days by courier, and a hold costs money "
         "every day after the fifth.",
         "فالتصحيح يستغرق ثلاثة أيام ببريد سريع، والاحتجاز يكلّف مالاً كل "
         "يوم بعد الخامس.",
         [{"at": "three", "icon": "rush", "label": "3 days · 5 free days"}]),
    ]),
    ("One name can move a date for five hundred people",
     "اسم واحد يحرّك تاريخاً لخمسمئة شخص", "port", [
        ("And the cost is not only storage. When a container sits at a "
         "port, the shipping line charges demurrage for its own box.",
         "والكلفة ليست التخزين وحده. فحين تجلس حاوية في ميناء، يفرض خطّ "
         "الشحن أرضيات على صندوقه.",
         [{"at": "demurrage", "icon": "two_clocks", "label": "demurrage on the box"}]),
        ("The depot plans for steel that does not come, and the customer "
         "who was promised a date is told a new one.",
         "ويخطّط المستودع لحديد لا يأتي، ويُبلَّغ الزبون الذي وُعد بتاريخ "
         "بتاريخ جديد.",
         [{"at": "promised", "icon": "calendar2", "label": "a new date for the customer"}]),
        ("One mismatched name on one page can move a date for five hundred "
         "people.",
         "فاسم واحد غير مطابق على صفحة واحدة يستطيع أن يحرّك تاريخاً لخمسمئة "
         "شخص.",
         [{"at": "mismatched", "icon": "users_group", "label": "a date for 500 people"}]),
        ("That is why the work is done in advance, quietly, by somebody "
         "reading very slowly.",
         "ولهذا يُنجَز العمل مسبقاً، بهدوء، من شخص يقرأ ببطء شديد.",
         [{"at": "slowly", "icon": "inspect", "label": "reading very slowly"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Reading 2",
    title="Why a border stops paper, not goods",
    titleAr="لماذا توقف الحدود الورق لا البضاعة",
    setting="Part 5 · an officer with thousands of containers and a few "
            "hours, looking for sentences that disagree",
    settingAr="الجزء الخامس · ضابط لديه آلاف الحاويات وساعات قليلة، يبحث "
              "عن جمل تخالف بعضها",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What the officer is actually reading for",
             "ar": "ما الذي يقرأ الضابط من أجله فعلاً", "icon": "inspect"},
            {"en": "Why every one of the four papers has a price",
             "ar": "لماذا لكلٍّ من الأوراق الأربع ثمن", "icon": "price_tag"},
            {"en": "Why he is not being difficult",
             "ar": "لماذا ليس متعنّتاً", "icon": "scale_fair"},
            {"en": "What a held container really costs",
             "ar": "ما تكلّفه حاوية محتجزة حقاً", "icon": "two_clocks"},
        ],
        "teaser": {
            "en": "He will never open your container. He will read four "
                  "sentences, and if two of them disagree, twelve hundred "
                  "tonnes of steel stops moving.",
            "ar": "لن يفتح حاويتك أبداً. بل سيقرأ أربع جمل، وإن خالفت "
                  "اثنتان منها، توقّف ألف ومئتا طن من الحديد عن الحركة."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "to disagree", "def": "to not agree with each other",
             "ar": "يتخالف", "arDef": "ألّا يتّفقا", "icon": "price_gap"},
            {"term": "to release",
             "def": "to say the goods may leave the port",
             "ar": "يُفرج", "arDef": "يقول إنّ البضاعة قد تغادر الميناء",
             "icon": "stamp_ok"},
            {"term": "demurrage",
             "def": "money charged by the line for its own container",
             "ar": "أرضيات", "arDef": "مال يفرضه الخط على حاويته",
             "icon": "two_clocks"},
            {"term": "a mismatch",
             "def": "where two papers say different things",
             "ar": "عدم تطابق", "arDef": "حيث تقول ورقتان شيئين مختلفين",
             "icon": "no_name"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Customs reads, it does not unpack. Make your four documents "
              "agree with each other before the ship arrives, and the border "
              "has nothing to stop.",
        "ar": "الجمارك تقرأ، ولا تفرّغ. فاجعل وثائقك الأربع تتّفق قبل وصول "
              "السفينة، فلا يبقى للحدود ما توقفه.",
        "icon": "match_docs"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why can't the officer open every container?",
             "ar": "لماذا لا يستطيع الضابط فتح كل حاوية؟"},
            {"en": "How is the duty calculated, and why does the invoice "
                   "matter?",
             "ar": "كيف تُحسب الرسوم، ولماذا تهمّ الفاتورة؟"},
            {"en": "Why does the certificate of origin change the money?",
             "ar": "لماذا تغيّر شهادة المنشأ المال؟"},
            {"en": "Why is the officer not “being difficult” about the "
                   "names?",
             "ar": "لماذا ليس الضابط «متعنّتاً» بشأن الأسماء؟"},
            {"en": "Name two costs of a held container, apart from storage.",
             "ar": "اذكر كلفتين لحاوية محتجزة، غير التخزين."},
        ],
    },
    discussion={
        "headline": "Discuss",
        "headlineAr": "ناقش",
        "en": "Who checks shipping documents in your company, and when? What "
              "is the worst delay you have seen at a border, and what caused "
              "it?",
        "ar": "مَن يدقّق وثائق الشحن في شركتك، ومتى؟ وما أسوأ تأخير رأيته "
              "على حدود، وما سببه؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5read2")
