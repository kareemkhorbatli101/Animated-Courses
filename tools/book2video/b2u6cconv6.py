# -*- coding: utf-8 -*-
"""Unit 6 case pack, Conversation 6 — what the yard is worth."""
import common
import _u6spk as S

SPK = S.pair(("lina", S.LINA_HO), ("dana", S.DANA_DEPOT))

T = common.turns([
    ("lina", "Dana, the north bay. Two hundred and forty tonnes, and nine "
             "counts in a row have agreed with each other.",
     "دانا، الحوض الشمالي. مئتان وأربعون طناً، وتسعة جرود متتالية اتّفقت "
     "بعضها مع بعض.",
     "neutral",
     [{"at": "nine", "icon": "ledger", "label": "nine counts agreeing"}]),
    ("dana", "Because there are two hundred and forty tonnes. I would sign "
             "that today.",
     "لأنّ هناك مئتين وأربعين طناً. وأنا أوقّع على ذلك اليوم.",
     "firm",
     [{"at": "sign", "icon": "approve", "label": "“I would sign that”"}]),
    ("lina", "I am sure of it. I am asking a different question. What is it "
             "worth?",
     "أنا واثقة من ذلك. أسأل سؤالاً مختلفاً. كم تساوي؟",
     "neutral",
     [{"at": "worth", "icon": "price_tag", "label": "“what is it worth?”"}]),
    ("dana", "Nobody has ever asked me that. It is in the books at what we "
             "paid, is it not?",
     "لم يسألني أحد ذلك قطّ. هي في الدفاتر بما دفعنا، أليس كذلك؟",
     "neutral",
     [{"at": "books", "icon": "invoice", "label": "at cost, in the books"}]),
    ("lina", "A hundred and thirty-nine thousand dollars, from an invoice "
             "fourteen months old. Walk the bay for me.",
     "مئة وتسعة وثلاثون ألف دولار، من فاتورة عمرها أربعة عشر شهراً. تفقّدي "
     "الحوض من أجلي.",
     "firm",
     [{"at": "Walk", "icon": "inspect", "label": "“walk the bay for me”"}]),
    ("dana", "Give me until Thursday and I will walk it with Karim. I can "
             "tell you one thing now. The roof over the two outside rows "
             "leaks at the north corner.",
     "أمهليني إلى الخميس وسأتفقّده مع كريم. أستطيع أن أقول لك شيئاً الآن. "
     "السقف فوق الصفّين الخارجيين يرشح في الزاوية الشمالية.",
     "serious",
     [{"at": "leaks", "icon": "water", "label": "the roof leaks"}]),
    ("lina", "How much steel is standing under it?",
     "كم حديداً يقف تحته؟",
     "concerned",
     [{"at": "under", "icon": "question", "label": "“how much is under it?”"}]),
    ("dana", "Perhaps thirty tonnes. The edges are rusted. It is not scrap, "
             "but no builder who has a choice will pay full price for it.",
     "نحو ثلاثين طناً. والحواف صدئة. ليست خرَدة، لكن لا بنّاء لديه خيار "
     "سيدفع لها السعر الكامل.",
     "serious",
     [{"at": "thirty", "icon": "bottle_bad", "label": "≈ 30 t, rusted edges"}]),
    ("lina", "And the market on that grade has come down since we bought it. "
             "Two hundred and forty tonnes today is about a hundred and "
             "four.",
     "وسوق تلك الدرجة هبط منذ أن اشتريناها. فمئتان وأربعون طناً اليوم نحو "
     "مئة وأربعة.",
     "serious",
     [{"at": "market", "icon": "price_gap", "label": "$104,000 at market"}]),
    ("dana", "Then with the rust, call it ninety-six. I would rather tell "
             "you ninety-six and be believed than tell you a hundred and "
             "thirty-nine and be counted.",
     "فمع الصدأ، سمّيها ستة وتسعين. أفضّل أن أقول لك ستة وتسعين وأُصدَّق على "
     "أن أقول لك مئة وتسعة وثلاثين وأُعدَّ.",
     "firm",
     [{"at": "ninety", "icon": "scale_fair", "label": "$96,000, honestly"}]),
    ("lina", "Mr. Adnan will write off the difference and he will not enjoy "
             "it. What stops this happening again?",
     "سيشطب السيد عدنان الفرق ولن يسعده ذلك. فما يمنع حدوث هذا مرة أخرى؟",
     "neutral",
     [{"at": "write", "icon": "write_off", "label": "the write-off"}]),
    ("dana", "Two columns on the count sheet. The age in months, which costs "
             "me nothing. And a price for anything which has been in this "
             "yard more than six months. A count tells you what is there. "
             "Only a price tells you what you have.",
     "عمودان على ورقة الجرد. العمر بالأشهر، ولا يكلّفني شيئاً. وسعرٌ لكل ما "
     "بقي في هذه الساحة أكثر من ستة أشهر. فالجرد يقول لك ما هو موجود. "
     "والسعر وحده يقول لك ما تملك.",
     "decisive",
     [{"at": "columns", "icon": "price_tag",
       "label": "age · value over six months"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Case Conversation 6",
    title="What the yard is worth",
    titleAr="كم تساوي الساحة",
    mode="phone",
    setting="Case pack · the day after the April review · a quantity nobody "
            "doubts and a value nobody has ever asked for",
    settingAr="حزمة الحالات · اليوم التالي لمراجعة نيسان · كمية لا يشكّ فيها "
              "أحد وقيمة لم يسألها أحد قطّ",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Nine counts that all agreed with each other",
             "ar": "تسعة جرود اتّفقت بعضها مع بعض", "icon": "ledger"},
            {"en": "The different question Lina is asking",
             "ar": "السؤال المختلف الذي تسأله لينا", "icon": "price_tag"},
            {"en": "A roof, a corner, and thirty tonnes",
             "ar": "سقف، وزاوية، وثلاثون طناً", "icon": "water"},
            {"en": "Two columns that cost nothing to add",
             "ar": "عمودان لا تكلّف إضافتهما شيئاً", "icon": "log_list"},
        ],
        "teaser": {
            "en": "The quantity was never in doubt. Listen to a yard "
                  "supervisor volunteer a number forty-three thousand "
                  "dollars lower than the books, and say exactly why she "
                  "would rather be believed.",
            "ar": "لم تكن الكمية موضع شكّ قطّ. فاستمع لمشرفة ساحة تتبرّع "
                  "برقم أقلّ من الدفاتر بثلاثة وأربعين ألف دولار، وتقول "
                  "بالضبط لماذا تفضّل أن تُصدَّق."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Nine counts in a row have agreed with each other.",
             "def": "agreement is not the same as accuracy",
             "ar": "تسعة جرود متتالية اتّفقت بعضها مع بعض",
             "arDef": "الاتّفاق ليس كالدقّة", "icon": "ledger"},
            {"term": "I am asking a different question.",
             "def": "separate the two questions out loud",
             "ar": "أسأل سؤالاً مختلفاً",
             "arDef": "افصل السؤالين بصوت عالٍ", "icon": "question"},
            {"term": "Walk the bay for me.",
             "def": "ask for the thing itself, not the file",
             "ar": "تفقّدي الحوض من أجلي",
             "arDef": "اطلب الشيء نفسه، لا الملف", "icon": "inspect"},
            {"term": "No builder who has a choice will pay full price.",
             "def": "value the goods through the buyer's eyes",
             "ar": "لا بنّاء لديه خيار سيدفع السعر الكامل",
             "arDef": "قيّم البضاعة بعيني المشتري", "icon": "buyer"},
            {"term": "I would rather tell you ninety-six and be believed.",
             "def": "trade a comfortable figure for credibility",
             "ar": "أفضّل أن أقول لك ستة وتسعين وأُصدَّق",
             "arDef": "قايض رقماً مريحاً بالمصداقية", "icon": "scale_fair"},
            {"term": "Only a price tells you what you have.",
             "def": "the sentence that fixes it in future",
             "ar": "والسعر وحده يقول لك ما تملك",
             "arDef": "الجملة التي تصلحه في المستقبل", "icon": "price_tag"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Nine counts agreeing with each other prove only that the "
              "quantity is right. Ask the other question out loud, look at "
              "the goods rather than the file, and give the honest number "
              "first — it is worth more than the comfortable one.",
        "ar": "تسعة جرود تتّفق بعضها مع بعض لا تثبت إلا أنّ الكمية صحيحة. "
              "فاسأل السؤال الآخر بصوت عالٍ، وانظر إلى البضاعة لا إلى "
              "الملف، وأعطِ الرقم الصادق أولاً — فهو أثمن من المريح.",
        "icon": "price_tag"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What have the nine counts established, and what have "
                   "they not?",
             "ar": "ما أثبتته الجرود التسعة، وما لم تثبته؟"},
            {"en": "At what figure does the coil appear in the accounts, and "
                   "where does that figure come from?",
             "ar": "بأيّ رقم تظهر اللفائف في الحسابات، ومن أين يأتي ذلك "
                   "الرقم؟"},
            {"en": "What two things has Ms. Dana already noticed about the "
                   "north bay?",
             "ar": "أيّ أمرين لاحظتهما السيدة دانا سلفاً عن الحوض الشمالي؟"},
            {"en": "How does the market price change the picture?",
             "ar": "كيف يغيّر سعر السوق الصورة؟"},
            {"en": "What figure do they settle on, and how does Ms. Dana "
                   "justify it?",
             "ar": "على أيّ رقم يتّفقان، وكيف تبرّره السيدة دانا؟"},
            {"en": "What two columns does she want added, and what is her "
                   "closing sentence?",
             "ar": "أيّ عمودين تريد إضافتهما، وما جملتها الختامية؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A is in finance and needs an honest valuation, not a defence "
              "of a count. B runs the yard, is confident about the quantity "
              "and has never been asked about the value. Together they must "
              "produce one figure A can put in the accounts and one change "
              "that stops the question being asked again in a year.",
        "ar": "أ في المالية ويحتاج تقييماً صادقاً، لا دفاعاً عن جرد. وب "
              "يدير الساحة، وواثق من الكمية ولم يُسأل قطّ عن القيمة. "
              "وعليهما معاً أن ينتجا رقماً واحداً يستطيع أ أن يضعه في "
              "الحسابات وتغييراً واحداً يمنع سؤال السؤال مرة أخرى بعد عام."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6cconv6")
