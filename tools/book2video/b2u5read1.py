# -*- coding: utf-8 -*-
"""Unit 5, Reading 1 — the Read passage: forty-eight containers and a name."""
import common

P = common.paras([
    ("Loaded on the tenth, sailing on the fourteenth",
     "مُحمّل في العاشر، مُقلع في الرابع عشر", "plant", [
        ("The steel is loaded at the mill on the tenth and the vessel sails "
         "on the fourteenth.",
         "يُحمّل الحديد في المصنع في العاشر وتُقلع السفينة في الرابع عشر.",
         [{"at": "loaded", "icon": "steel", "label": "loaded at the mill · 10th"}]),
        ("Forty-eight containers, twelve hundred tonnes. The voyage takes "
         "eleven days.",
         "ثمانٍ وأربعون حاوية، ألف ومئتا طن. والرحلة تستغرق أحد عشر يوماً.",
         [{"at": "Forty", "icon": "crate", "label": "48 containers · 1,200 t"}]),
        ("While the ship is at sea, the papers travel separately.",
         "وبينما السفينة في البحر، تسافر الأوراق منفصلة.",
         [{"at": "separately", "icon": "three_docs", "label": "the papers travel apart"}]),
    ]),
    ("Four documents, four facts", "أربع وثائق، أربع حقائق", "port", [
        ("Four documents are needed: the bill of lading, which proves the "
         "goods were put on board.",
         "تُطلب أربع وثائق: سند الشحن، الذي يثبت أنّ البضاعة وُضعت على "
         "المتن.",
         [{"at": "lading", "icon": "bill_lading", "label": "put on board"}]),
        ("The packing list, which says what is in each container; and the "
         "commercial invoice, which says what the goods are worth.",
         "وقائمة التعبئة، التي تقول ما في كل حاوية؛ والفاتورة التجارية، "
         "التي تقول كم تساوي البضاعة.",
         [{"at": "packing", "icon": "log_list", "label": "what is inside · what it is worth"}]),
        ("And the certificate of origin, which says where they were made. "
         "Without all four, nothing is released.",
         "وشهادة المنشأ، التي تقول حيث صُنعت. ودون الأربع كلها، لا يُفرج عن "
         "شيء.",
         [{"at": "origin", "icon": "stamp_ok", "label": "where they were made"}]),
    ]),
    ("On the fourth document he stops", "عند الوثيقة الرابعة يتوقّف", "port", [
        ("Mr. Samir of Komosh reads them on the nineteenth, before the ship "
         "arrives, the way a customs officer will read them.",
         "يقرأها السيد سمير من كوموش في التاسع عشر، قبل وصول السفينة، كما "
         "سيقرأها ضابط جمارك.",
         [{"at": "reads", "icon": "inspect", "label": "read as an officer reads"}]),
        ("“The certificate of origin is made out to Bashak Co.,” he says. "
         "“The bill of lading is made out to Al-Hasan Holding Group.”",
         "يقول: «شهادة المنشأ مُحرَّرة لشركة باشاك. وسند الشحن مُحرَّر "
         "لمجموعة الحسن القابضة».",
         [{"at": "Bashak", "icon": "no_name", "label": "two different names"}]),
        ("Rami does not see the problem at first. “It is the same group.”",
         "لا يرى رامي المشكلة في البداية. «إنها المجموعة نفسها».",
         [{"at": "group", "icon": "question", "label": "“the same group”"}]),
        ("“It is the same group to you and me. It is two companies to a "
         "customs officer. If the names do not match, the consignment is "
         "held.”",
         "«هي المجموعة نفسها لك ولي. وهي شركتان لضابط الجمارك. وإن لم "
         "يتطابق الاسمان، تُحتجز الشحنة».",
         [{"at": "held", "icon": "hold_back", "label": "the consignment is held"}]),
    ]),
    ("Corrected by one day", "مُصحَّحة بيوم واحد", "damascus", [
        ("So the correction is requested the same afternoon. Westgate is "
         "asked for a new certificate, and a courier is booked.",
         "فيُطلب التصحيح بعد الظهر نفسه. وتُسأل ويستغيت شهادة جديدة، "
         "ويُحجَز بريد سريع.",
         [{"at": "courier", "icon": "rush", "label": "a courier is booked"}]),
        ("The ship arrives at Lattakia on the twenty-fifth. The corrected "
         "certificate arrives on the twenty-fourth, by one day.",
         "تصل السفينة إلى اللاذقية في الخامس والعشرين. وتصل الشهادة "
         "المصحّحة في الرابع والعشرين، بيوم واحد.",
         [{"at": "twenty", "icon": "due_date", "label": "24th · by one day"}]),
        ("After five days a held consignment is charged storage, and the "
         "containers are charged demurrage by the line.",
         "وبعد خمسة أيام تُفرض على الشحنة المحتجزة أجور تخزين، وتُفرض على "
         "الحاويات أرضيات من الخط.",
         [{"at": "five", "icon": "two_clocks", "label": "five free days, then both clocks"}]),
    ]),
    ("Nothing was late, and it was close", "لم يتأخّر شيء، وكان قريباً",
     "port", [
        ("The containers are discharged on the twenty-sixth. The declaration "
         "is submitted the same morning.",
         "تُفرَّغ الحاويات في السادس والعشرين. وتُقدَّم البيان الصباح نفسه.",
         [{"at": "discharged", "icon": "crane", "label": "discharged · 26th"}]),
        ("Four containers are opened and inspected, and the consignment is "
         "released on the twenty-seventh.",
         "تُفتح أربع حاويات وتُفحص، ويُفرج عن الشحنة في السابع والعشرين.",
         [{"at": "Four", "icon": "inspect", "label": "4 opened · released 27th"}]),
        ("Komosh's trucks begin the run to Damascus that evening.",
         "وتبدأ شاحنات كوموش الرحلة إلى دمشق ذلك المساء.",
         [{"at": "trucks", "icon": "lorry", "label": "the run to Damascus"}]),
        ("Nothing was late. But it was close, and it was close because of a "
         "name.",
         "لم يتأخّر شيء. لكنه كان قريباً، وكان قريباً بسبب اسم.",
         [{"at": "name", "icon": "no_name", "label": "because of a name"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Reading 1",
    title="Forty-eight containers and a name",
    titleAr="ثمانٍ وأربعون حاوية واسم",
    setting="The Read passage · eleven days at sea, four documents on paper, "
            "and one word that did not match",
    settingAr="نصّ القراءة · أحد عشر يوماً في البحر، وأربع وثائق على ورق، "
              "وكلمة واحدة لم تتطابق",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What was loaded, and when the ship sailed",
             "ar": "ما حُمّل، ومتى أقلعت السفينة", "icon": "steel"},
            {"en": "The four documents, and what each proves",
             "ar": "الوثائق الأربع، وما تثبته كلٌّ منها", "icon": "three_docs"},
            {"en": "What Mr. Samir found on the fourth",
             "ar": "ما وجده السيد سمير على الرابعة", "icon": "no_name"},
            {"en": "How close it came",
             "ar": "كم اقترب الأمر", "icon": "due_date"},
        ],
        "teaser": {
            "en": "Twelve hundred tonnes of steel crossed a sea without "
                  "trouble. The whole shipment nearly stopped at a gate "
                  "because two pieces of paper named two different owners.",
            "ar": "عبر ألف ومئتا طن من الحديد بحراً بلا مشكلة. وكادت الشحنة "
                  "كلها تتوقّف عند بوّابة لأنّ ورقتين سمّتا مالكين "
                  "مختلفين."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "the vessel", "def": "the ship that carries the goods",
             "ar": "السفينة", "arDef": "السفينة التي تحمل البضاعة",
             "icon": "cargo_ship"},
            {"term": "the voyage",
             "def": "the journey of a ship from one port to another",
             "ar": "الرحلة البحرية", "arDef": "رحلة سفينة من ميناء إلى آخر",
             "icon": "globe_scan"},
            {"term": "the consignment",
             "def": "the goods sent in one shipment",
             "ar": "الشحنة", "arDef": "البضاعة المرسلة في شحنة واحدة",
             "icon": "crate"},
            {"term": "storage",
             "def": "money charged when goods stay too long at the port",
             "ar": "أجور التخزين",
             "arDef": "مال يُفرض حين تبقى البضاعة طويلاً في الميناء",
             "icon": "two_clocks"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A shipment moves on paper before it moves on water. Four "
              "documents, four facts — and all four must say the same name, "
              "letter by letter, or nothing is released.",
        "ar": "تتحرّك الشحنة على الورق قبل أن تتحرّك على الماء. أربع وثائق، "
              "وأربع حقائق — وعلى الأربع كلها أن تقول الاسم نفسه، حرفاً "
              "حرفاً، وإلا لم يُفرج عن شيء.",
        "icon": "match_docs"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "When was the steel loaded, and when did the vessel sail?",
             "ar": "متى حُمّل الحديد، ومتى أقلعت السفينة؟"},
            {"en": "What four documents are needed, and what does each one "
                   "prove?",
             "ar": "أيّ أربع وثائق تُطلب، وما تثبته كلٌّ منها؟"},
            {"en": "What does Mr. Samir find on the fourth document?",
             "ar": "ما يجده السيد سمير على الوثيقة الرابعة؟"},
            {"en": "Why is it a problem, if it is the same group?",
             "ar": "لماذا هي مشكلة، إن كانت المجموعة نفسها؟"},
            {"en": "What happens if a consignment is held for more than five "
                   "days?",
             "ar": "ماذا يحدث إن احتُجزت شحنة أكثر من خمسة أيام؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "Who clears goods through customs for your company? Has a "
              "shipment of yours ever been held, and why? How long does "
              "clearance usually take where you are?",
        "ar": "مَن يخلّص البضائع من الجمارك لشركتك؟ وهل احتُجزت شحنة لك "
              "قطّ، ولماذا؟ وكم يستغرق التخليص عادةً عندكم؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5read1")
