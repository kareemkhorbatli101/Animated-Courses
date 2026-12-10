# -*- coding: utf-8 -*-
"""Unit 7, Reading 1 — the Read passage: two rooms, and two kinds of sale."""
import common

P = common.paras([
    ("Steel on a shelf is not money", "الحديد على الرفّ ليس مالاً", "plant", [
        ("Six thousand four hundred tonnes of steel are in the depot, and "
         "steel on a shelf is not money.",
         "ستة آلاف وأربعمئة طن من الحديد في المستودع، والحديد على الرفّ ليس "
         "مالاً.",
         [{"at": "thousand", "icon": "steel", "label": "6,400 tonnes"}]),
        ("Somebody has to sell it, and at Al-Hasan that happens in two "
         "completely different rooms.",
         "لا بدّ أن يبيعه أحد، وفي الحسن يحدث ذلك في غرفتين مختلفتين "
         "تماماً.",
         [{"at": "rooms", "icon": "two_docs", "label": "two different rooms"}]),
    ]),
    ("The first room: a site office in Homs",
     "الغرفة الأولى: مكتب موقع في حمص", "plant", [
        ("Eng. Bilal of Maham is building a warehouse, and he needs two "
         "hundred tonnes. He telephones on Sunday and says he wants a "
         "quotation.",
         "المهندس بلال من مهام يبني مستودعاً، ويحتاج مئتي طن. يهاتف الأحد "
         "ويقول إنه يريد عرض سعر.",
         [{"at": "hundred", "icon": "po", "label": "200 tonnes · a quotation"}]),
        ("Then he asks three questions that every project customer asks: is "
         "the price delivered to site or collected from the depot?",
         "ثم يسأل ثلاثة أسئلة يسألها كل عميل مشروع: هل السعر مُسلَّم إلى "
         "الموقع أم مُستلَم من المستودع؟",
         [{"at": "delivered", "icon": "lorry",
           "label": "delivered, or collected?"}]),
        ("Can he pay in sixty days instead of thirty, and what happens if he "
         "needs another fifty tonnes in March?",
         "وهل يستطيع الدفع في ستين يوماً بدل ثلاثين، وما يحدث إن احتاج "
         "خمسين طناً أخرى في آذار؟",
         [{"at": "sixty", "icon": "credit_line", "label": "60 days · March"}]),
    ]),
    ("She knows the landed cost", "تعرف الكلفة الواصلة", "damascus", [
        ("Lina writes the quotation. She knows the landed cost, so she knows "
         "what she can give away and what she cannot.",
         "تكتب لينا عرض السعر. وهي تعرف الكلفة الواصلة، فتعرف ما تستطيع "
         "التنازل عنه وما لا تستطيع.",
         [{"at": "landed", "icon": "ledger", "label": "she knows the landed cost"}]),
        ("She tells him that the price includes delivery to Homs, and that "
         "sixty days is possible on his first order.",
         "تخبره أنّ السعر يشمل التسليم إلى حمص، وأنّ ستين يوماً ممكنة على "
         "طلبه الأول.",
         [{"at": "includes", "icon": "approve",
           "label": "delivery in · 60 days on the first order"}]),
        ("And that March steel will be quoted in March, because nobody knows "
         "the exchange rate.",
         "وأنّ حديد آذار سيُسعَّر في آذار، لأنّ أحداً لا يعرف سعر الصرف.",
         [{"at": "exchange", "icon": "exchange",
           "label": "March is quoted in March"}]),
    ]),
    ("The second room: a shop in Rural Damascus",
     "الغرفة الثانية: محلّ في ريف دمشق", "damascus", [
        ("A man comes in and asks whether Alten IL has cement. Ms. Maya says "
         "they have, and he buys twenty bags.",
         "يدخل رجل ويسأل إن كان لدى ألتن آي إل إسمنت. فتقول السيدة مايا إنّ "
         "لديهم، ويشتري عشرين كيساً.",
         [{"at": "twenty", "icon": "cement", "label": "twenty bags"}]),
        ("The whole sale takes two minutes, he pays cash, and he carries the "
         "bags to his van himself.",
         "تستغرق البيعة كلها دقيقتين، ويدفع نقداً، ويحمل الأكياس إلى شاحنته "
         "بنفسه.",
         [{"at": "minutes", "icon": "clock_fast", "label": "two minutes, cash"}]),
        ("He will never negotiate, never ask for credit, and never read a "
         "quotation.",
         "ولن يفاوض أبداً، ولن يطلب أجلاً أبداً، ولن يقرأ عرض سعر أبداً.",
         [{"at": "negotiate", "icon": "shop",
           "label": "no haggling, no credit, no paper"}]),
    ]),
    ("The thing that actually matters",
     "الشيء الذي يهمّ فعلاً", "damascus", [
        ("In the evening Ms. Maya telephones Lina with the thing that "
         "actually matters.",
         "في المساء تهاتف السيدة مايا لينا بالشيء الذي يهمّ فعلاً.",
         [{"at": "evening", "icon": "phone_call", "label": "the evening call"}]),
        ("“Eleven people asked for five-millimetre steel bar this week,” she "
         "says. “I told them we didn't stock it.",
         "تقول: «أحد عشر شخصاً سألوا عن قضيب حديد بخمسة مليمترات هذا "
         "الأسبوع. أخبرتهم أننا لا نخزّنه.",
         [{"at": "Eleven", "icon": "question", "label": "eleven asked for bar"}]),
        ("Three of them said they would go to Homs for it.”",
         "وثلاثة منهم قالوا إنهم سيذهبون إلى حمص من أجله».",
         [{"at": "Three", "icon": "clock_late", "label": "three went to Homs"}]),
    ]),
    ("Not the same steel", "ليس الحديد نفسه", "damascus", [
        ("Lina writes it down. Six thousand four hundred tonnes of coil in "
         "the depot, and eleven people walking out of a shop asking for bar.",
         "تكتبها لينا. ستة آلاف وأربعمئة طن من اللفائف في المستودع، وأحد "
         "عشر شخصاً يخرجون من محلّ يسألون عن قضيب.",
         [{"at": "writes", "icon": "handwritten", "label": "she writes it down"}]),
        ("The steel the Group bought and the steel the market wants are not "
         "the same steel.",
         "فالحديد الذي اشترته المجموعة والحديد الذي يريده السوق ليسا الحديد "
         "نفسه.",
         [{"at": "market", "icon": "price_gap",
           "label": "what we bought ≠ what they want"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[7], number="Reading 1",
    title="Two rooms, and two kinds of sale",
    titleAr="غرفتان، ونوعان من البيع",
    setting="The Read passage · a site engineer who asks three questions, a "
            "man who pays cash in two minutes, and a telephone call in the "
            "evening that matters more than both",
    settingAr="نصّ القراءة · مهندس موقع يسأل ثلاثة أسئلة، ورجل يدفع نقداً في "
              "دقيقتين، ومكالمة هاتفية في المساء تهمّ أكثر منهما",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The three questions every project customer asks",
             "ar": "الأسئلة الثلاثة التي يسألها كل عميل مشروع", "icon": "po"},
            {"en": "Why Lina can decide what to give away",
             "ar": "لماذا تستطيع لينا أن تقرّر ما تتنازل عنه", "icon": "ledger"},
            {"en": "A sale that takes two minutes",
             "ar": "بيعة تستغرق دقيقتين", "icon": "clock_fast"},
            {"en": "And eleven people who bought nothing",
             "ar": "وأحد عشر شخصاً لم يشتروا شيئاً", "icon": "question"},
        ],
        "teaser": {
            "en": "One customer telephoned and bought two hundred tonnes. "
                  "Eleven customers walked in, asked for something else, and "
                  "left. Listen to which of the two Lina writes down.",
            "ar": "عميل واحد هاتف واشترى مئتي طن. وأحد عشر عميلاً دخلوا، "
                  "وسألوا عن شيء آخر، وخرجوا. فاستمع أيّهما تكتبه لينا."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a quotation",
             "def": "a written price for a customer",
             "ar": "عرض سعر", "arDef": "سعر مكتوب لعميل", "icon": "price_tag"},
            {"term": "a delivered price",
             "def": "a price that includes transport to the customer",
             "ar": "سعر مُسلَّم", "arDef": "سعر يشمل النقل إلى العميل",
             "icon": "lorry"},
            {"term": "to buy on credit",
             "def": "to pay later instead of now",
             "ar": "يشتري بالأجل", "arDef": "يدفع لاحقاً بدل الآن",
             "icon": "credit_line"},
            {"term": "to collect goods",
             "def": "to take them from the depot yourself",
             "ar": "يستلم البضاعة", "arDef": "يأخذها من المستودع بنفسه",
             "icon": "crate"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "The same tonne of steel is sold two completely different "
              "ways: one customer wants paper, credit and a delivered "
              "price, the other wants twenty bags and a receipt. And the "
              "most valuable sentence of the week came from the customers "
              "who bought nothing at all.",
        "ar": "الطنّ نفسه من الحديد يُباع بطريقتين مختلفتين تماماً: عميل "
              "يريد ورقاً وأجلاً وسعراً مُسلَّماً، وآخر يريد عشرين كيساً "
              "وإيصالاً. وأثمن جملة في الأسبوع جاءت من العملاء الذين لم "
              "يشتروا شيئاً أبداً.",
        "icon": "question"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why must the steel be sold?",
             "ar": "لماذا يجب أن يُباع الحديد؟"},
            {"en": "What does Eng. Bilal need, and what three questions does "
                   "he ask?",
             "ar": "ماذا يحتاج المهندس بلال، وأيّ ثلاثة أسئلة يسألها؟"},
            {"en": "Why can Lina decide what to give away?",
             "ar": "لماذا تستطيع لينا أن تقرّر ما تتنازل عنه؟"},
            {"en": "What three answers does she give him?",
             "ar": "أيّ ثلاثة أجوبة تعطيه؟"},
            {"en": "How long does the sale at the shop take, and how does "
                   "the customer pay?",
             "ar": "كم تستغرق البيعة في المحلّ، وكيف يدفع العميل؟"},
            {"en": "What does Ms. Maya report in the evening, and why does "
                   "it matter?",
             "ar": "ما تبلّغه السيدة مايا في المساء، ولماذا يهمّ؟"},
        ],
    },
    discussion={
        "headline": "Over to you",
        "headlineAr": "والآن أنت",
        "en": "Does your company give credit — to whom, and for how long? "
              "What do your customers ask for that you do not have? And who "
              "takes messages in your office, and how do they pass them on?",
        "ar": "هل تمنح شركتك أجلاً — لمن، ولكم؟ وما يسأله عملاؤك ولا تملكه؟ "
              "ومن يتلقّى الرسائل في مكتبك، وكيف ينقلها؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u7read1")
