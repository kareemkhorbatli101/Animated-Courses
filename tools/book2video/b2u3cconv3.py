# -*- coding: utf-8 -*-
"""Unit 3 case pack, Conversation 3 — what did you pay for it?"""
import common

SPK = {
    "jamil": {
        "name": "Mr. Jamil", "role": "builder, Homs",
        "roleAr": "بنّاء، حمص",
        "place": "the Alten IL yard, Homs", "placeAr": "ساحة ألتن إي إل، حمص",
        "backdrop": "damascus", "side": "left", "look": "omar", "color": "#2bb3a3",
        "voice": "en-US-GuyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "maya": {
        "name": "Ms. Maya", "role": "Sales Manager, Alten IL",
        "roleAr": "مديرة المبيعات، ألتن إي إل",
        "place": "the Alten IL yard, Homs", "placeAr": "ساحة ألتن إي إل، حمص",
        "backdrop": "damascus", "side": "right", "look": "maya", "color": "#f5b942",
        "voice": "en-US-AriaNeural", "rate": "-5%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
}

T = common.turns([
    ("jamil", "Maya, I have bought from you for four years. Tell me honestly "
              "what this steel cost you.",
     "مايا، أشتري منك منذ أربع سنوات. أخبريني بصدق كم كلّفك هذا الحديد.",
     "firm",
     [{"at": "honestly", "icon": "question", "label": "what did it cost you?"}]),
    ("maya", "I can't tell you that, Mr. Jamil, and you would not tell me what "
             "you charge the ministry.",
     "لا أستطيع أن أخبرك بذلك يا سيد جميل، وأنت لن تخبرني بما تتقاضاه من "
     "الوزارة.",
     "firm",
     [{"at": "can't", "icon": "padlock", "label": "“I can't tell you that”"}]),
    ("jamil", "The yard in Homs is eleven thousand pounds under you.",
     "الساحة في حمص أقل منك بأحد عشر ألف ليرة.",
     "concerned",
     [{"at": "eleven", "icon": "price_gap", "label": "11,000 pounds cheaper"}]),
    ("maya", "Their sheet is four millimetre. Mine is five. Put the two side "
             "by side and the eleven thousand explains itself.",
     "صفيحتهم أربعة ميليمترات. وصفيحتي خمسة. ضع الاثنتين جنباً إلى جنب فيفسّر "
     "الأحد عشر ألفاً نفسه.",
     "firm",
     [{"at": "side", "icon": "inspect", "label": "4 mm against 5 mm"}]),
    ("jamil", "You always say that.",
     "تقولين ذلك دائماً.",
     "concerned",
     [{"at": "always", "icon": "variance", "label": "“you always say that”"}]),
    ("maya", "Because it is always the answer. Look at the card — the "
             "specification is printed on it now. If you want four millimetre, "
             "I will sell you four millimetre, and it will be under their "
             "price.",
     "لأنه الجواب دائماً. انظر إلى البطاقة — المواصفة مطبوعة عليها الآن. وإن "
     "أردت أربعة ميليمترات، فسأبيعك أربعة، وسيكون تحت سعرهم.",
     "warm",
     [{"at": "printed", "icon": "role_card", "label": "the spec is on the card now"}]),
    ("jamil", "You have four millimetre?",
     "لديك أربعة ميليمترات؟",
     "neutral",
     [{"at": "four", "icon": "crate", "label": "you have it?"}]),
    ("maya", "For some things, yes. If you are pouring a slab, five. If you "
             "are making a fence, four, and do not pay me for the extra "
             "millimetre.",
     "لبعض الأمور، نعم. إن كنت تصبّ بلاطة، فخمسة. وإن كنت تصنع سياجاً، "
     "فأربعة، ولا تدفع لي ثمن الميليمتر الزائد.",
     "warm",
     [{"at": "fence", "icon": "scale_fair", "label": "slab → 5 · fence → 4"}]),
    ("jamil", "That is the first time anybody in this trade has told me to buy "
              "the cheaper one.",
     "هذه أول مرة يخبرني فيها أحد في هذه التجارة أن أشتري الأرخص.",
     "warm",
     [{"at": "cheaper", "icon": "handshake", "label": "first time anybody said that"}]),
    ("maya", "You will be back in April, and in April you will need five. I "
             "would rather you trusted the card than liked the price.",
     "ستعود في نيسان، وفي نيسان ستحتاج خمسة. وأفضّل أن تثق بالبطاقة على أن "
     "يعجبك السعر.",
     "warm",
     [{"at": "trusted", "icon": "loyalty", "label": "trust the card, not the price"}]),
    ("jamil", "And if the price moves before April?",
     "وإن تحرّك السعر قبل نيسان؟",
     "neutral",
     [{"at": "moves", "icon": "variance", "label": "if it moves before April?"}]),
    ("maya", "Then the card will say so, with a date on it. I won't quote you "
             "a number I cannot stand behind until the new card comes.",
     "فستقول البطاقة ذلك، وعليها تاريخ. ولن أعطيك رقماً لا أستطيع الوقوف خلفه "
     "حتى تأتي البطاقة الجديدة.",
     "firm",
     [{"at": "date", "icon": "due_date", "label": "the card carries a date"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[3], number="Case Conversation 3",
    title="What did you pay for it?",
    titleAr="بكم اشتريته؟",
    mode="inPerson",
    setting="Case pack · a customer of four years asks for the seller's cost, "
            "and is told to buy the cheaper product",
    settingAr="حزمة الحالات · زبون من أربع سنوات يسأل عن كلفة البائع، فيُقال "
              "له أن يشتري المنتج الأرخص",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "How Maya refuses the question",
             "ar": "كيف ترفض مايا السؤال", "icon": "padlock"},
            {"en": "How she explains eleven thousand pounds in one sentence",
             "ar": "كيف تفسّر أحد عشر ألف ليرة في جملة", "icon": "inspect"},
            {"en": "When she says to buy five millimetre, and when four",
             "ar": "متى تقول أن تشتري خمسة، ومتى أربعة", "icon": "scale_fair"},
            {"en": "What she promises about a price she cannot stand behind",
             "ar": "ما تعدّ به عن سعر لا تستطيع الوقوف خلفه", "icon": "due_date"},
        ],
        "teaser": {
            "en": "She will not say what she paid. She will tell him to buy "
                  "the cheaper steel. Both answers are about April, not "
                  "today.",
            "ar": "لن تقول بكم اشترت. وستخبره أن يشتري الحديد الأرخص. "
                  "والجوابان كلاهما عن نيسان، لا عن اليوم."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "I can't tell you that.",
             "def": "refuse without apologising",
             "ar": "لا أستطيع أن أخبرك بذلك",
             "arDef": "ارفض دون اعتذار", "icon": "padlock"},
            {"term": "Put the two side by side.",
             "def": "let the comparison answer the question",
             "ar": "ضع الاثنتين جنباً إلى جنب",
             "arDef": "دع المقارنة تجيب السؤال", "icon": "inspect"},
            {"term": "The specification is printed on it now.",
             "def": "put the reason where the customer sees it",
             "ar": "المواصفة مطبوعة عليها الآن",
             "arDef": "ضع السبب حيث يراه الزبون", "icon": "role_card"},
            {"term": "Do not pay me for the extra millimetre.",
             "def": "sell the cheaper thing when it fits",
             "ar": "لا تدفع لي ثمن الميليمتر الزائد",
             "arDef": "بِع الأرخص حين يناسب", "icon": "scale_fair"},
            {"term": "I would rather you trusted the card than liked the "
                     "price.",
             "def": "trade one sale for the next one",
             "ar": "أفضّل أن تثق بالبطاقة على أن يعجبك السعر",
             "arDef": "قايض بيعة بالتي تليها", "icon": "loyalty"},
            {"term": "I won't quote a number I cannot stand behind.",
             "def": "say nothing rather than say something you will retract",
             "ar": "لن أعطي رقماً لا أستطيع الوقوف خلفه",
             "arDef": "لا تقل شيئاً ستسحبه", "icon": "due_date"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "You never have to reveal your cost. You do have to explain your "
              "price in one sentence a customer can check — and sometimes the "
              "honest answer is to sell him the cheaper product.",
        "ar": "لا يلزمك أبداً كشف كلفتك. لكن يلزمك تفسير سعرك في جملة يستطيع "
              "الزبون التحقق منها — وأحياناً الجواب الصادق أن تبيعه الأرخص.",
        "icon": "loyalty"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Mr. Jamil ask for, and how does Maya refuse?",
             "ar": "ما يطلبه السيد جميل، وكيف ترفض مايا؟"},
            {"en": "What is the Homs yard's price, and how does Maya explain "
                   "the difference?",
             "ar": "ما سعر ساحة حمص، وكيف تفسّر مايا الفرق؟"},
            {"en": "Where is the specification printed now?",
             "ar": "أين تُطبع المواصفة الآن؟"},
            {"en": "When does Maya tell him to buy five millimetre, and when "
                   "four?",
             "ar": "متى تطلب منه مايا شراء خمسة ميليمترات، ومتى أربعة؟"},
            {"en": "Why would Maya rather he trusted the card than liked the "
                   "price?",
             "ar": "لماذا تفضّل مايا أن يثق بالبطاقة على أن يعجبه السعر؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A is a long-standing customer quoting a cheaper competitor and "
              "asking for the seller's cost. B must refuse, explain the "
              "difference in one sentence, and may recommend the cheaper "
              "product where it genuinely fits.",
        "ar": "أ زبون قديم يذكر منافساً أرخص ويسأل عن كلفة البائع. وب عليه "
              "الرفض وتفسير الفرق في جملة، ويمكنه أن ينصح بالأرخص حيث يناسب "
              "فعلاً."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u3cconv3")
