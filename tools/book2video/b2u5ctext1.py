# -*- coding: utf-8 -*-
"""Unit 5 case pack, Text 1 — sixty tonnes of packing."""
import common

P = common.paras([
    ("Adding up the list", "جمع القائمة", "damascus", [
        ("Three days before arrival, Rami added up the packing list. Net "
         "weight, twelve hundred tonnes, exactly as ordered.",
         "قبل ثلاثة أيام من الوصول، جمع رامي قائمة التعبئة. الوزن الصافي، "
         "ألف ومئتا طن، كما طُلب بالضبط.",
         [{"at": "Net", "icon": "scale_fair", "label": "net: 1,200 t"}]),
        ("Then he read the bill of lading. Gross weight, one million two "
         "hundred and sixty thousand kilograms.",
         "ثم قرأ سند الشحن. الوزن القائم، مليون ومئتان وستون ألف كيلوغرام.",
         [{"at": "Gross", "icon": "bill_lading", "label": "gross: 1,260,000 kg"}]),
        ("The difference is sixty tonnes, and nobody packs steel coil in "
         "sixty tonnes of anything.",
         "الفرق ستون طناً، ولا أحد يعبّئ لفائف حديد في ستين طناً من أيّ شيء.",
         [{"at": "sixty", "icon": "price_gap", "label": "60 t of “packing”"}]),
    ]),
    ("Four seconds", "أربع ثوان", "port", [
        ("He took it to Mr. Samir, who looked at it for about four seconds.",
         "أخذها إلى السيد سمير، الذي نظر إليها نحو أربع ثوان.",
         [{"at": "four", "icon": "inspect", "label": "four seconds"}]),
        ("“One of the two is wrong,” he said. “I do not care which.",
         "قال: «إحدى الاثنتين خطأ. ولا يهمّني أيّهما.",
         [{"at": "wrong", "icon": "question", "label": "“one of the two is wrong”"}]),
        ("I care that we find out before an officer does.”",
         "يهمّني أن نعرف قبل أن يعرف ضابط».",
         [{"at": "officer", "icon": "no_stamp", "label": "before an officer does"}]),
    ]),
    ("Three possibilities, all expensive",
     "ثلاثة احتمالات، كلها مكلفة", "damascus", [
        ("If the net is wrong, we have ordered twelve hundred tonnes and are "
         "being shipped less.",
         "إن كان الصافي خطأ، فقد طلبنا ألفاً ومئتي طن ويُشحن لنا أقلّ.",
         [{"at": "less", "icon": "money_part", "label": "less steel than ordered"}]),
        ("If the gross is wrong, the declaration will be filed against a "
         "figure the ship's papers do not support.",
         "وإن كان القائم خطأ، فسيُقدَّم البيان مقابل رقم لا تدعمه أوراق "
         "السفينة.",
         [{"at": "declaration", "icon": "no_stamp", "label": "an unsupported figure"}]),
        ("And if somebody has typed a five per cent error into one field, "
         "the same error is probably in the invoice, which is where the duty "
         "comes from.",
         "وإن طبع أحد خطأً خمسة بالمئة في خانة واحدة، فالخطأ نفسه في "
         "الفاتورة على الأرجح، ومنها تأتي الرسوم.",
         [{"at": "duty", "icon": "statement", "label": "the duty comes from there"}]),
    ]),
    ("Two numbers, side by side", "رقمان، جنباً إلى جنب", "damascus", [
        ("The supplier was closed. Westgate's country was six hours behind, "
         "and it was nine in the evening in Damascus.",
         "كان المورّد مغلقاً. وبلد ويستغيت متأخّر ست ساعات، وكانت التاسعة "
         "مساءً في دمشق.",
         [{"at": "six", "icon": "two_clocks", "label": "six hours behind"}]),
        ("Rami wrote one email with both figures in it, side by side, and "
         "asked which was correct.",
         "كتب رامي بريداً واحداً فيه الرقمان، جنباً إلى جنب، وسأل أيّهما "
         "صحيح.",
         [{"at": "both", "icon": "match_docs", "label": "both figures, side by side"}]),
        ("He copied Mr. Samir and the shipping line.",
         "ونسخ السيد سمير وخطّ الشحن.",
         [{"at": "copied", "icon": "email_doc", "label": "copied to both"}]),
    ]),
    ("Seven the next morning", "السابعة صباح الغد", "port", [
        ("The gross weight had been copied from a previous shipment of "
         "coated sheet, which is packed in crates.",
         "كان الوزن القائم قد نُسخ من شحنة سابقة من الصفائح المطليّة، "
         "المعبّأة في صناديق.",
         [{"at": "crates", "icon": "crate", "label": "copied from a crated product"}]),
        ("A corrected bill of lading was issued the same day and the "
         "declaration was filed against the right figure.",
         "وصُدر سند شحن مصحّح اليوم نفسه وقُدِّم البيان مقابل الرقم الصحيح.",
         [{"at": "corrected", "icon": "patch", "label": "corrected the same day"}]),
        ("Mr. Samir kept Rami's email. He uses it when he trains people.",
         "واحتفظ السيد سمير ببريد رامي. يستخدمه حين يدرّب الناس.",
         [{"at": "trains", "icon": "training", "label": "he trains with it"}]),
        ("It is four lines long and it does not accuse anybody — it just "
         "puts two numbers next to each other and asks a question.",
         "طوله أربعة أسطر ولا يتّهم أحداً — بل يضع رقمين بجانب بعضهما "
         "ويسأل سؤالاً.",
         [{"at": "accuse", "icon": "scale_fair", "label": "it accuses nobody"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Case Text 1",
    title="Sixty tonnes of packing",
    titleAr="ستون طناً من التعبئة",
    setting="Case pack · a gross weight five per cent above net, found at a "
            "desk three days before arrival",
    settingAr="حزمة الحالات · وزن قائم أعلى من الصافي بخمسة بالمئة، وُجد "
              "على مكتب قبل ثلاثة أيام من الوصول",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The two figures, and why they cannot both be right",
             "ar": "الرقمان، ولماذا لا يصحّان معاً", "icon": "price_gap"},
            {"en": "Three possibilities, all expensive",
             "ar": "ثلاثة احتمالات، كلها مكلفة", "icon": "three_docs"},
            {"en": "What Rami wrote at nine in the evening",
             "ar": "ما كتبه رامي في التاسعة مساءً", "icon": "email_doc"},
            {"en": "Where the wrong number came from",
             "ar": "من أين جاء الرقم الخطأ", "icon": "crate"},
        ],
        "teaser": {
            "en": "Gross minus net is the weight of the packing. Here it "
                  "came to sixty tonnes — and finding that at a desk is "
                  "worth more than finding it at a gate.",
            "ar": "القائم ناقص الصافي هو وزن التعبئة. وهنا بلغ ستين طناً — "
                  "ووجدان ذلك على مكتب أثمن من وجدانه عند بوّابة."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "gross weight",
             "def": "the goods and the packing together",
             "ar": "الوزن القائم", "arDef": "البضاعة والتعبئة معاً",
             "icon": "scale_fair"},
            {"term": "net weight", "def": "the weight of the goods alone",
             "ar": "الوزن الصافي", "arDef": "وزن البضاعة وحدها",
             "icon": "steel"},
            {"term": "a declaration",
             "def": "the paper filed with customs for a shipment",
             "ar": "البيان", "arDef": "الورقة المقدّمة للجمارك عن شحنة",
             "icon": "log_list"},
            {"term": "a discrepancy",
             "def": "a difference between two documents that should agree",
             "ar": "عدم تطابق",
             "arDef": "فرق بين وثيقتين ينبغي أن تتّفقا", "icon": "price_gap"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Add up the packing list and compare it with the bill of "
              "lading before the ship arrives. An email with two numbers in "
              "it, asking which is correct, costs nothing and accuses "
              "nobody.",
        "ar": "اجمع قائمة التعبئة وقارنها بسند الشحن قبل وصول السفينة. "
              "فبريد فيه رقمان، يسأل أيّهما صحيح، لا يكلّف شيئاً ولا يتّهم "
              "أحداً.",
        "icon": "match_docs"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What two figures did Rami compare?",
             "ar": "أيّ رقمين قارن رامي؟"},
            {"en": "Why is sixty tonnes of packing impossible?",
             "ar": "لماذا ستون طناً من التعبئة مستحيلة؟"},
            {"en": "What are the three possibilities Mr. Samir is worried "
                   "about?",
             "ar": "ما الاحتمالات الثلاثة التي يقلق منها السيد سمير؟"},
            {"en": "What had actually happened to the gross weight?",
             "ar": "ما الذي حدث فعلاً للوزن القائم؟"},
            {"en": "Why does Mr. Samir keep the email?",
             "ar": "لماذا يحتفظ السيد سمير بالبريد؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami found it three days before arrival. Under the new rule "
              "the set is read within forty-eight hours of issue. How much "
              "earlier would he have found it, and what would that be worth?",
        "ar": "وجدها رامي قبل ثلاثة أيام من الوصول. وبالقاعدة الجديدة تُقرأ "
              "المجموعة خلال ثمانٍ وأربعين ساعة من الإصدار. فكم أبكر كان "
              "سيجدها، وكم يساوي ذلك؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5ctext1")
