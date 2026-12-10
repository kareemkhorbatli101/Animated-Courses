# -*- coding: utf-8 -*-
"""Unit 5 case pack, Text 5 — made where, exactly?"""
import common

P = common.paras([
    ("Two true documents", "وثيقتان صحيحتان", "port", [
        ("The certificate of origin said one country. The invoice came from "
         "a company in another.",
         "قالت شهادة المنشأ بلداً. وجاءت الفاتورة من شركة في بلد آخر.",
         [{"at": "certificate", "icon": "stamp_ok", "label": "origin: one country"}]),
        ("Both documents were true, and the rate of duty depended on which "
         "answer customs accepted.",
         "كانت الوثيقتان صحيحتين، وتوقّفت نسبة الرسوم على أيّ جواب تقبله "
         "الجمارك.",
         [{"at": "rate", "icon": "statement", "label": "the rate depends on it"}]),
    ]),
    ("Melted here, coated there", "مصهور هنا، مطليّ هناك", "shanghai", [
        ("NorthBridge melts steel in one country and runs its coating line "
         "in a second.",
         "تصهر نورث بريدج الحديد في بلد وتشغّل خطّ الطلي في بلد ثانٍ.",
         [{"at": "melts", "icon": "factory", "label": "melted in one country"}]),
        ("This had never mattered before, because Al-Hasan had only ever "
         "bought the uncoated product.",
         "ولم يهمّ هذا قبلاً قطّ، لأنّ الحسن لم تشترِ قطّ إلا المنتج غير "
         "المطليّ.",
         [{"at": "never", "icon": "history_good", "label": "it had never mattered"}]),
        ("The certificate had been issued, perfectly honestly, by the "
         "chamber in the country where the coating is done.",
         "وكانت الشهادة قد صُدرت، بصدق تامّ، من الغرفة في البلد الذي "
         "يُجرى فيه الطلي.",
         [{"at": "honestly", "icon": "shield", "label": "honestly issued"}]),
    ]),
    ("One question, in writing", "سؤال واحد، كتابةً", "port", [
        ("Customs did not reject it. Customs asked a question, in writing, "
         "and the question was the correct one.",
         "لم ترفضها الجمارك. بل سألت الجمارك سؤالاً، كتابةً، وكان السؤال "
         "هو الصحيح.",
         [{"at": "asked", "icon": "question", "label": "a question, in writing"}]),
        ("What percentage of the value is added by the coating?",
         "ما نسبة القيمة التي يضيفها الطلي؟",
         [{"at": "percentage", "icon": "variance", "label": "“what percentage?”"}]),
        ("This is the whole of origin law in one sentence, and nobody at "
         "Al-Hasan knew it.",
         "وهذا قانون المنشأ كله في جملة، ولم يعرفه أحد في الحسن.",
         [{"at": "whole", "icon": "training", "label": "the whole rule, in one line"}]),
        ("Goods take the origin of the country where they were last "
         "substantially transformed.",
         "تأخذ البضاعة منشأ البلد الذي حُوِّلت فيه تحويلاً جوهرياً آخر مرة.",
         [{"at": "substantially", "icon": "exchange", "label": "last substantial transformation"}]),
    ]),
    ("Eleven per cent", "أحد عشر بالمئة", "damascus", [
        ("Ms. Chen had the figure in an hour: eleven per cent.",
         "كان الرقم عند السيدة تشن في ساعة: أحد عشر بالمئة.",
         [{"at": "eleven", "icon": "variance", "label": "coating adds 11%"}]),
        ("Eleven per cent is not substantial. The origin was the first "
         "country, not the second.",
         "وأحد عشر بالمئة ليست جوهرية. فكان المنشأ البلد الأول، لا الثاني.",
         [{"at": "first", "icon": "globe_scan", "label": "origin: the first country"}]),
        ("And the rate was two points higher — about fourteen thousand "
         "dollars on this shipment.",
         "وكانت النسبة أعلى بنقطتين — نحو أربعة عشر ألف دولار على هذه "
         "الشحنة.",
         [{"at": "fourteen", "icon": "deduct", "label": "+$14,000"}]),
    ]),
    ("What have we won?", "ماذا كسبنا؟", "damascus", [
        ("Rami's first instinct was to argue. Mr. Samir talked him out of it "
         "in two minutes, with a question of his own.",
         "كان أول ما خطر لرامي أن يجادل. فأقنعه السيد سمير بالعدول في "
         "دقيقتين، بسؤال من عنده.",
         [{"at": "argue", "icon": "scale_fair", "label": "“if we win, what have we won?”"}]),
        ("A ruling on file that says our coated sheet is origin second "
         "country, which an officer will read for the next ten years, and "
         "which is wrong.",
         "قرار في الملف يقول إنّ صفائحنا المطليّة منشؤها البلد الثاني، "
         "يقرأه ضابط العشر سنوات القادمة، وهو خطأ.",
         [{"at": "ruling", "icon": "no_edit", "label": "a wrong ruling, for ten years"}]),
        ("They paid the fourteen thousand.",
         "فدفعوا الأربعة عشر ألفاً.",
         [{"at": "paid", "icon": "paid", "label": "they paid it"}]),
        ("Then Lina rebuilt the price card with the higher rate in it, and "
         "Maya put the new price in front of Maham before the first "
         "delivery.",
         "ثم أعادت لينا بناء بطاقة السعر بالنسبة الأعلى فيها، ووضعت مايا "
         "السعر الجديد أمام مهام قبل أول تسليم.",
         [{"at": "rebuilt", "icon": "price_tag", "label": "a new price card"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Case Text 5",
    title="Made where, exactly?",
    titleAr="مصنوع حيث، بالضبط؟",
    setting="Case pack · steel melted in one country and coated in another, "
            "and a certificate that was honest and wrong",
    settingAr="حزمة الحالات · حديد مصهور في بلد ومطليّ في آخر، وشهادة كانت "
              "صادقة وخاطئة",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why two true documents disagreed",
             "ar": "لماذا تخالفت وثيقتان صحيحتان", "icon": "price_gap"},
            {"en": "The question customs asked",
             "ar": "السؤال الذي سألته الجمارك", "icon": "question"},
            {"en": "The rule about where goods are from",
             "ar": "القاعدة عن منشأ البضاعة", "icon": "globe_scan"},
            {"en": "Why they paid rather than win",
             "ar": "لماذا دفعوا بدل أن يكسبوا", "icon": "scale_fair"},
        ],
        "teaser": {
            "en": "Nobody lied. The chamber issued a true certificate, the "
                  "supplier sent a true invoice, and the two of them named "
                  "different countries. Fourteen thousand dollars hung on "
                  "one word: substantially.",
            "ar": "لم يكذب أحد. أصدرت الغرفة شهادة صحيحة، وأرسل المورّد "
                  "فاتورة صحيحة، وسمّى الاثنان بلدين مختلفين. وتعلّق أربعة "
                  "عشر ألف دولار بكلمة واحدة: جوهرياً."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "origin", "def": "the country where goods were made",
             "ar": "المنشأ", "arDef": "البلد الذي صُنعت فيه البضاعة",
             "icon": "globe_scan"},
            {"term": "substantially transformed",
             "def": "changed enough to count as a new product",
             "ar": "محوَّل جوهرياً",
             "arDef": "متغيّر بما يكفي ليُعدّ منتجاً جديداً", "icon": "exchange"},
            {"term": "value added",
             "def": "how much the price rises because of one step of work",
             "ar": "القيمة المضافة",
             "arDef": "كم يرتفع السعر بسبب خطوة عمل واحدة", "icon": "variance"},
            {"term": "a ruling",
             "def": "an official decision that applies to later cases",
             "ar": "قرار", "arDef": "قرار رسمي ينطبق على حالات لاحقة",
             "icon": "no_edit"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Origin follows the last substantial transformation, and "
              "substantial means value. Ask your supplier for the value "
              "figures before you price a product, not after customs asks "
              "you for them.",
        "ar": "المنشأ يتبع آخر تحويل جوهري، والجوهري يعني القيمة. فاسأل "
              "مورّدك عن أرقام القيمة قبل أن تسعّر منتجاً، لا بعد أن تسألك "
              "الجمارك عنها.",
        "icon": "globe_scan"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why did two true documents give two different origins?",
             "ar": "لماذا أعطت وثيقتان صحيحتان منشأين مختلفين؟"},
            {"en": "What question did customs ask?",
             "ar": "أيّ سؤال سألته الجمارك؟"},
            {"en": "What is the rule about where goods take their origin "
                   "from?",
             "ar": "ما القاعدة عن مصدر منشأ البضاعة؟"},
            {"en": "What was Ms. Chen's figure, and what did it mean?",
             "ar": "ما رقم السيدة تشن، وما معناه؟"},
            {"en": "Why did Mr. Samir advise against arguing?",
             "ar": "لماذا نصح السيد سمير بعدم الجدال؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Al-Hasan paid fourteen thousand dollars rather than win an "
              "argument. Was that right? When is it worth losing money to "
              "avoid being right on paper?",
        "ar": "دفعت الحسن أربعة عشر ألف دولار بدل أن تكسب جدالاً. فهل كان "
              "ذلك صحيحاً؟ ومتى يستحقّ خسران المال تفادي أن تكون محقّاً على "
              "الورق؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5ctext5")
