# -*- coding: utf-8 -*-
"""Unit 4 case pack, Conversation 3 — who pays the charges?"""
import common

SPK = {
    "karim": {
        "name": "Karim", "role": "Finance & Accounts",
        "roleAr": "المالية والحسابات",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "left", "look": "mansour",
        "color": "#6c8cff", "voice": "en-US-GuyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "lina": {
        "name": "Lina", "role": "Financial Manager",
        "roleAr": "المديرة المالية",
        "place": "head office, Damascus", "placeAr": "المكتب الرئيسي، دمشق",
        "backdrop": "damascus", "side": "right", "look": "lina",
        "color": "#f28fb1", "voice": "en-US-JennyNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("karim", "Lina, Westgate say we have part-paid them. Three hundred and "
              "forty dollars short on seven hundred and twenty-nine "
              "thousand.",
     "لينا، تقول ويستغيت إننا دفعنا لهم جزئياً. ناقص ثلاثمئة وأربعين دولاراً "
     "على سبعمئة وتسعة وعشرين ألفاً.",
     "concerned",
     [{"at": "short", "icon": "money_part", "label": "$340 short"}]),
    ("lina", "We paid the invoice exactly. I signed it myself.",
     "دفعنا الفاتورة بالضبط. وقّعتها بنفسي.",
     "firm",
     [{"at": "exactly", "icon": "stamp_ok", "label": "paid exactly"}]),
    ("karim", "We did. Three banks took a fee on the way. Ours, one in "
              "Europe, and theirs.",
     "فعلنا. وأخذت ثلاثة بنوك أجراً على الطريق. بنكنا، وواحد في أوروبا، "
     "وبنكهم.",
     "neutral",
     [{"at": "Three", "icon": "bank_chain", "label": "three fees"}]),
    ("lina", "And their confirmation says we carry all of them.",
     "وتأكيدهم يقول إننا نحمل كلها.",
     "neutral",
     [{"at": "carry", "icon": "sha_our", "label": "we carry all of them"}]),
    ("karim", "Page two, at the bottom. All bank charges for the account of "
              "the remitter.",
     "الصفحة الثانية، في الأسفل. كل أجور البنوك على حساب المُحوِّل.",
     "neutral",
     [{"at": "bottom", "icon": "contract", "label": "page two, at the bottom"}]),
    ("lina", "Then pay it today, and not from the project — from finance. "
             "Twenty-eight cents a tonne is not the problem.",
     "فادفعها اليوم، وليس من المشروع — من المالية. ثمانية وعشرون سنتاً للطن "
     "ليست المشكلة.",
     "firm",
     [{"at": "cents", "icon": "price_tag", "label": "$0.28 a tonne"}]),
    ("karim", "What is the problem?",
     "فما المشكلة؟",
     "neutral",
     [{"at": "problem", "icon": "question", "label": "“what is?”"}]),
    ("lina", "That their system will not release goods against a part-paid "
             "invoice, and nobody told us for two days. How many of our "
             "suppliers have that clause?",
     "أنّ نظامهم لا يُفرج عن بضاعة مقابل فاتورة مدفوعة جزئياً، ولم يخبرنا "
     "أحد يومين. كم من مورّدينا عنده ذلك البند؟",
     "serious",
     [{"at": "release", "icon": "block_rule", "label": "no release, two days"}]),
    ("karim", "I am going to check all of them this week. I have done "
              "eleven. Seven have it.",
     "سأراجعها كلها هذا الأسبوع. أنجزت أحد عشر. سبعة عندها البند.",
     "neutral",
     [{"at": "Seven", "icon": "audit_trail", "label": "7 of 11 so far"}]),
    ("lina", "And on those seven?",
     "وعلى تلك السبعة؟",
     "neutral",
     [{"at": "seven", "icon": "statement", "label": "and on those?"}]),
    ("karim", "On four of them we have been paying charges shared. So four "
              "suppliers are carrying small shortfalls and saying nothing.",
     "على أربعة منها كنا ندفع أجوراً مُقسَّمة. فأربعة مورّدين يحملون نقصاً "
     "صغيراً ولا يقولون شيئاً.",
     "serious",
     [{"at": "nothing", "icon": "no_stamp", "label": "four, saying nothing"}]),
    ("lina", "Until one of them says something at the worst possible "
             "moment. Finish the list and bring me the four. I will pay all "
             "four this month.",
     "حتى يقول أحدهم شيئاً في أسوأ لحظة ممكنة. أكمل القائمة وأحضر لي "
     "الأربعة. سأدفع للأربعة كلهم هذا الشهر.",
     "firm",
     [{"at": "Finish", "icon": "approve", "label": "pay all four this month"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Case Conversation 3",
    title="Who pays the charges?",
    titleAr="من يدفع الأجور؟",
    setting="Case pack · a statement showing three hundred and forty dollars "
            "outstanding, and a manager who looks past the number",
    settingAr="حزمة الحالات · كشف يُظهر ثلاثمئة وأربعين دولاراً مستحقّة، "
              "ومديرة تنظر خلف الرقم",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why the invoice is short",
             "ar": "لماذا الفاتورة ناقصة", "icon": "deduct"},
            {"en": "Where the clause was hiding",
             "ar": "أين كان البند مختفياً", "icon": "contract"},
            {"en": "Why Lina is not worried about the money",
             "ar": "لماذا لا تقلق لينا على المال", "icon": "price_tag"},
            {"en": "The question that changes the task",
             "ar": "السؤال الذي يغيّر المهمة", "icon": "audit_trail"},
        ],
        "teaser": {
            "en": "A junior brings a small problem. A good manager pays it "
                  "in one sentence and then asks the question that turns it "
                  "into a week's work.",
            "ar": "يحضر موظّف مشكلة صغيرة. فتدفعها مديرة جيدة بجملة واحدة "
                  "ثم تسأل السؤال الذي يحوّلها إلى عمل أسبوع."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "They say we have part-paid them.",
             "def": "report the claim, not your feeling about it",
             "ar": "يقولون إننا دفعنا لهم جزئياً",
             "arDef": "انقل الادّعاء لا شعورك نحوه", "icon": "money_part"},
            {"term": "All bank charges for the account of the remitter.",
             "def": "quote the clause, word for word",
             "ar": "كل أجور البنوك على حساب المُحوِّل",
             "arDef": "اقتبس البند، حرفياً", "icon": "sha_our"},
            {"term": "Twenty-eight cents a tonne is not the problem.",
             "def": "put the number in a unit that settles it",
             "ar": "ثمانية وعشرون سنتاً للطن ليست المشكلة",
             "arDef": "ضع الرقم في وحدة تحسم الأمر", "icon": "price_tag"},
            {"term": "Pay it today — and not from the project.",
             "def": "decide the amount and the budget together",
             "ar": "ادفعها اليوم — وليس من المشروع",
             "arDef": "اقرر المبلغ والموازنة معاً", "icon": "approve"},
            {"term": "How many of our suppliers have that clause?",
             "def": "turn one case into a list",
             "ar": "كم من مورّدينا عنده ذلك البند؟",
             "arDef": "حوّل حالة واحدة إلى قائمة", "icon": "audit_trail"},
            {"term": "Finish the list and bring me the four.",
             "def": "close with an instruction, not a worry",
             "ar": "أكمل القائمة وأحضر لي الأربعة",
             "arDef": "اختم بتعليمة لا بقلق", "icon": "log_list"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Pay the small amount at once, then ask how many other files "
              "carry the same clause. The cost of one case is the fee; the "
              "cost of the pattern is a shipment.",
        "ar": "ادفع المبلغ الصغير فوراً، ثم اسأل كم ملفاً آخر يحمل البند "
              "نفسه. فكلفة حالة واحدة هي الأجر؛ وكلفة النمط شحنة.",
        "icon": "audit_trail"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why was the invoice short-paid?",
             "ar": "لماذا دُفعت الفاتورة ناقصة؟"},
            {"en": "Where was the clause about bank charges?",
             "ar": "أين كان البند عن أجور البنوك؟"},
            {"en": "Why is Lina not worried about the amount?",
             "ar": "لماذا لا تقلق لينا على المبلغ؟"},
            {"en": "What does she say the real problem is?",
             "ar": "ما تقول إنّ المشكلة الحقيقية هي؟"},
            {"en": "What has Karim found in eleven confirmations?",
             "ar": "ما وجده كريم في أحد عشر تأكيداً؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A brings a small discrepancy that is blocking a shipment. B "
              "must decide whether it is a payment to be made or a pattern "
              "to be found, and must give one clear instruction before the "
              "conversation ends.",
        "ar": "أ يحضر فرقاً صغيراً يعيق شحنة. وعلى ب أن يقرّر هل هو دفعة "
              "تُدفع أم نمط يُكتشف، وأن يعطي تعليمة واحدة واضحة قبل أن "
              "تنتهي المحادثة."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4cconv3")
