# -*- coding: utf-8 -*-
"""Case pack, Text 3 — volume rose, margin did not, and nobody said so."""
import common

P = common.paras([
    ("The sentence the room kept", "الجملة التي حفظتها الغرفة", "boardroom", [
        ("“We have sold more than last year,” Lina said at the review, and the "
         "room was pleased. It was true.",
         "قالت لينا في المراجعة: «بعنا أكثر من العام الماضي»، فسُرّت الغرفة. "
         "وكان ذلك صحيحاً.",
         [{"at": "true", "icon": "approve", "label": "and it was true"}]),
        ("The depot has sold nine thousand tonnes of steel against seven thousand "
         "last year. Alten IL has opened a third shop.",
         "باع المستودع تسعة آلاف طن من الفولاذ مقابل سبعة آلاف العام الماضي. "
         "وافتتحت ألتن إي إل متجراً ثالثاً.",
         [{"at": "nine", "icon": "growth_arrow", "label": "9,000 t vs 7,000 t"}]),
        ("On every count that the Group has always counted, this year beat last "
         "year.",
         "وبكل مقياس اعتادت المجموعة أن تعدّه، تجاوز هذا العام العام الماضي.",
         [{"at": "beat", "icon": "ledger", "label": "every usual count"}]),
    ]),
    ("Then she turned the page", "ثم قلبت الصفحة", "boardroom", [
        ("Then Lina turned her page over. “We sold more,” she said, “and we kept "
         "less.”",
         "ثم قلبت لينا صفحتها وقالت: «بعنا أكثر، واحتفظنا بأقل».",
         [{"at": "kept", "icon": "profit_loss", "label": "sold more, kept less"}]),
        ("Last year the Group bought its steel at one price and sold it at "
         "another, and the difference — the margin — paid for everything.",
         "في العام الماضي اشترت المجموعة فولاذها بسعر وباعته بسعر آخر، والفرق — "
         "الهامش — كان يدفع عن كل شيء.",
         [{"at": "margin", "icon": "price_gap", "label": "the margin"}]),
        ("The trucks, the depot, the offices, the salaries.",
         "الشاحنات، والمستودع، والمكاتب، والرواتب.",
         [{"at": "salaries", "icon": "batch_pay", "label": "trucks · depot · wages"}]),
        ("This year the buying price rose and the selling price did not.",
         "هذا العام ارتفع سعر الشراء ولم يرتفع سعر البيع.",
         [{"at": "rose", "icon": "variance", "label": "buy ↑ · sell ="}]),
    ]),
    ("There were good reasons", "كانت هناك أسباب وجيهة", "port", [
        ("Rami had to take two suppliers he had not used before, because the "
         "usual one was full. The new ones were dearer.",
         "اضطر رامي إلى التعامل مع مورّدين لم يسبق أن تعامل معهما، لأن المورّد "
         "المعتاد كان ممتلئاً. وكان الجديدان أغلى.",
         [{"at": "dearer", "icon": "cash_tight", "label": "new suppliers, dearer"}]),
        ("And in Syria the shops could not raise their prices, because customers "
         "compare and leave.",
         "وفي سورية لم تستطع المتاجر رفع أسعارها، لأن الزبائن يقارنون ويذهبون.",
         [{"at": "compare", "icon": "exchange", "label": "customers compare and leave"}]),
        ("So the Group bought dearer and sold at the same price, and did it nine "
         "thousand times instead of seven thousand.",
         "فاشترت المجموعة بأغلى وباعت بالسعر نفسه، وفعلت ذلك تسعة آلاف مرة بدل "
         "سبعة آلاف.",
         [{"at": "instead", "icon": "duplicate", "label": "the same deal, 9,000 times"}]),
    ]),
    ("A bigger version of the same year", "نسخة أكبر من العام نفسه", "boardroom", [
        ("“Growth that costs more than it earns is not growth,” Lina said. “It is "
         "a bigger version of the same year.”",
         "قالت لينا: «النمو الذي يكلّف أكثر مما يكسب ليس نمواً. إنه نسخة أكبر من "
         "العام نفسه».",
         [{"at": "growth", "icon": "growth_arrow", "label": "not growth"}]),
        ("Mr. Tarek asked whether that meant they should have sold less.",
         "سأل السيد طارق إن كان ذلك يعني أنه كان عليهم أن يبيعوا أقل.",
         [{"at": "less", "icon": "question", "label": "should we have sold less?"}]),
        ("She said no: it meant they should have known sooner.",
         "قالت لا: بل يعني أنه كان عليهم أن يعرفوا أبكر.",
         [{"at": "sooner", "icon": "clock_late", "label": "we should have known sooner"}]),
        ("The first month the margin fell was February, and it is now December.",
         "أول شهر انخفض فيه الهامش كان شباط، والآن كانون الأول.",
         [{"at": "February", "icon": "calendar2", "label": "February → December"}]),
    ]),
    ("Two sentences that sound the same", "جملتان تتشابهان", "damascus", [
        ("This is the difference between two sentences that sound the same.",
         "هذا هو الفرق بين جملتين تتشابهان في وقعهما.",
         [{"at": "difference", "icon": "two_docs", "label": "two sentences"}]),
        ("“We have sold more” is about volume, and it is true.",
         "«بعنا أكثر» تتعلق بالحجم، وهي صحيحة.",
         [{"at": "volume", "icon": "crate", "label": "volume · true"}]),
        ("“We have done better” is about margin, and it is not.",
         "و«أدّينا أفضل» تتعلق بالهامش، وهي غير صحيحة.",
         [{"at": "margin", "icon": "price_gap", "label": "margin · not true"}]),
        ("For ten months the Group reported the first and believed the second.",
         "طوال عشرة أشهر كانت المجموعة تبلّغ عن الأولى وتصدّق الثانية.",
         [{"at": "believed", "icon": "history_good", "label": "reported one, believed the other"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Case Text 3",
    title="We have grown. Have we?",
    titleAr="لقد نمَونا. هل نمَونا فعلاً؟",
    setting="the annual review · two true sentences, and the ten months between "
            "them",
    settingAr="المراجعة السنوية · جملتان صحيحتان، وعشرة أشهر بينهما",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "The figures that show the Group sold more",
             "ar": "الأرقام التي تُظهر أن المجموعة باعت أكثر", "icon": "growth_arrow"},
            {"en": "What the margin is, and what it pays for",
             "ar": "ما هو الهامش، وعن أي شيء يدفع", "icon": "price_gap"},
            {"en": "Two reasons the margin fell",
             "ar": "سببان لانخفاض الهامش", "icon": "cash_tight"},
            {"en": "The month Lina says they should have known",
             "ar": "الشهر الذي تقول لينا إنه كان عليهم أن يعرفوا فيه",
             "icon": "calendar2"},
        ],
        "teaser": {
            "en": "The Group sold two thousand tonnes more and earned no more "
                  "for them. Volume went up. Nothing else did.",
            "ar": "باعت المجموعة ألفي طن إضافية ولم تكسب منها شيئاً إضافياً. "
                  "ارتفع الحجم، ولم يرتفع غيره."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "the margin", "def": "the money left after the cost is paid",
             "ar": "الهامش", "arDef": "المال المتبقي بعد دفع الكلفة",
             "icon": "price_gap"},
            {"term": "volume", "def": "how much you sell, counted in tonnes or units",
             "ar": "الحجم", "arDef": "مقدار ما تبيعه، محسوباً بالأطنان أو الوحدات",
             "icon": "crate"},
            {"term": "dearer", "def": "more expensive",
             "ar": "أغلى", "arDef": "أكثر تكلفة", "icon": "cash_tight"},
            {"term": "to compare and leave",
             "def": "to check other prices and buy elsewhere",
             "ar": "يقارن ويذهب", "arDef": "يفحص أسعاراً أخرى ويشتري من مكان آخر",
             "icon": "exchange"},
            {"term": "a salary", "def": "the money an employee is paid each month",
             "ar": "راتب", "arDef": "المال الذي يُدفع للموظف كل شهر",
             "icon": "batch_pay"},
            {"term": "growth", "def": "becoming bigger or earning more",
             "ar": "نمو", "arDef": "أن تصبح أكبر أو تكسب أكثر", "icon": "growth_arrow"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "“We sold more” and “we did better” are not the same sentence. "
              "Volume is easy to count, so it gets counted. Margin is the one "
              "that pays the wages.",
        "ar": "«بعنا أكثر» و«أدّينا أفضل» ليستا الجملة نفسها. الحجم سهل العدّ "
              "فيُعدّ، أما الهامش فهو الذي يدفع الرواتب.",
        "icon": "profit_loss"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What figures show that the Group sold more than last year?",
             "ar": "أي أرقام تُظهر أن المجموعة باعت أكثر من العام الماضي؟"},
            {"en": "What is the margin, and what does it pay for?",
             "ar": "ما هو الهامش، وعن أي شيء يدفع؟"},
            {"en": "Why did the buying price rise this year?",
             "ar": "لماذا ارتفع سعر الشراء هذا العام؟"},
            {"en": "Why could the shops not raise their selling prices?",
             "ar": "لماذا لم تستطع المتاجر رفع أسعار البيع؟"},
            {"en": "What was the real failure, according to Lina?",
             "ar": "ما الفشل الحقيقي برأي لينا؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Lina says the Group should have known in February. Whose job is "
              "it to notice that a margin is falling — finance, sales, or the "
              "founder?",
        "ar": "تقول لينا إن المجموعة كان عليها أن تعرف في شباط. من مهمته أن "
              "يلاحظ انخفاض الهامش: المالية، أم البيع، أم المؤسّس؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1ctext3")
