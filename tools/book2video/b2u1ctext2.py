# -*- coding: utf-8 -*-
"""Case pack, Text 2 — one group company undersells another group company."""
import common

P = common.paras([
    ("Six hundred bags", "ستمئة كيس", "plant", [
        ("Maham is a construction company, and it is part of the Al-Hasan Group.",
         "مهام شركة إنشاءات، وهي جزء من مجموعة الحسن.",
         [{"at": "construction", "icon": "crane", "label": "Maham · construction"}]),
        ("It builds, and it buys from the Group too.",
         "تبني، وتشتري من المجموعة أيضاً.",
         [{"at": "buys", "icon": "swap", "label": "builds and buys"}]),
        ("Eng. Bilal runs a site for Maham outside Damascus, and in March he "
         "needed six hundred bags of cement.",
         "يدير المهندس بلال موقعاً لمهام خارج دمشق، وفي آذار احتاج ستمئة كيس "
         "إسمنت.",
         [{"at": "hundred", "icon": "cement", "label": "600 bags, March"}]),
    ]),
    ("Two prices in one afternoon", "سعران في عصر واحد", "damascus", [
        ("He asked Chemco, the Group’s wholesale company, and Chemco quoted him "
         "the wholesale price.",
         "سأل شيمكو، شركة الجملة في المجموعة، فعرضت عليه سعر الجملة.",
         [{"at": "wholesale", "icon": "price_tag", "label": "Chemco · wholesale price"}]),
        ("Then, on the same afternoon, a salesman from Alten IL — the Group’s "
         "retail chain — offered him the same cement for less.",
         "ثم في العصر نفسه، عرض عليه بائع من ألتن إي إل — سلسلة التجزئة في "
         "المجموعة — الإسمنت نفسه بأقل.",
         [{"at": "less", "icon": "price_gap", "label": "the same cement, for less"}]),
        ("Alten IL had taken too much stock that month and wanted to clear it.",
         "كانت ألتن إي إل قد أخذت مخزوناً أكثر من حاجتها ذلك الشهر وأرادت "
         "تصريفه.",
         [{"at": "clear", "icon": "crate", "label": "too much stock to clear"}]),
    ]),
    ("Everybody was right", "كان الجميع على حق", "plant", [
        ("Eng. Bilal bought from Alten IL. He was right to: his job is to build "
         "cheaply, and he bought cheaply.",
         "اشترى المهندس بلال من ألتن إي إل. وكان محقاً: فمهمته أن يبني بأقل كلفة، "
         "وقد اشترى بأقل كلفة.",
         [{"at": "right", "icon": "approve", "label": "he was right to"}]),
        ("Alten IL was pleased: it cleared its stock and recorded a sale.",
         "وسُرّت ألتن إي إل: فقد صرّفت مخزونها وسجّلت بيعاً.",
         [{"at": "pleased", "icon": "paid", "label": "stock cleared, sale recorded"}]),
        ("Nobody broke a rule. Both companies are inside the same Group, so the "
         "money did not leave the family.",
         "لم يخالف أحد قاعدة. والشركتان داخل المجموعة نفسها، فلم يخرج المال من "
         "العائلة.",
         [{"at": "rule", "icon": "scale_fair", "label": "no rule was broken"}]),
    ]),
    ("But the money changed shape", "لكن المال تغيّر شكله", "bank", [
        ("The money did change shape.",
         "لكن المال تغيّر شكله.",
         [{"at": "shape", "icon": "exchange", "label": "same money, different shape"}]),
        ("Chemco lost a wholesale customer it had spent two years building — and "
         "that customer was its own group.",
         "خسرت شيمكو زبون جملة بنته في عامين — وكان ذلك الزبون مجموعتها نفسها.",
         [{"at": "lost", "icon": "write_off", "label": "two years of work, lost"}]),
        ("Alten IL won a sale at a price it will now find hard to raise, because "
         "Eng. Bilal has learned what the cement can cost.",
         "وكسبت ألتن إي إل بيعاً بسعر سيصعب عليها رفعه، لأن المهندس بلال عرف "
         "بكم يمكن أن يكون الإسمنت.",
         [{"at": "raise", "icon": "hold_back", "label": "a price hard to raise"}]),
        ("And the Group as a whole sold the same cement for less than it had "
         "planned to.",
         "وباعت المجموعة ككل الإسمنت نفسه بأقل مما خطّطت له.",
         [{"at": "planned", "icon": "variance", "label": "less than planned"}]),
    ]),
    ("The question nobody had asked", "السؤال الذي لم يسأله أحد", "boardroom", [
        ("When Lina found it in the accounts, she did not blame anybody.",
         "حين وجدتها لينا في الحسابات، لم تلُم أحداً.",
         [{"at": "blame", "icon": "ledger", "label": "found in the accounts"}]),
        ("She asked a different question: who inside the Group is allowed to sell "
         "to whom, and at what price?",
         "بل سألت سؤالاً مختلفاً: من يحق له داخل المجموعة أن يبيع لمن، وبأي سعر؟",
         [{"at": "allowed", "icon": "question", "label": "who may sell to whom?"}]),
        ("Nobody had written that down, because for eleven years nobody had "
         "needed to.",
         "لم يكن أحد قد كتب ذلك، لأن أحداً لم يحتجه طوال أحد عشر عاماً.",
         [{"at": "written", "icon": "no_edit", "label": "never written down"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Case Text 2",
    title="The subsidiary that undersold its own customer",
    titleAr="الشركة التابعة التي باعت بأقل من زبونها",
    setting="March · two companies inside one group, two prices for one cement, "
            "and no rule broken",
    settingAr="آذار · شركتان في مجموعة واحدة، وسعران لإسمنت واحد، ولا قاعدة "
              "خُرقت",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Eng. Bilal needed, and who he asked first",
             "ar": "ما احتاجه المهندس بلال، ومن سأل أولاً", "icon": "cement"},
            {"en": "Why Alten IL sold it more cheaply",
             "ar": "لماذا باعته ألتن إي إل بأرخص", "icon": "price_gap"},
            {"en": "What Chemco lost, although the money stayed inside",
             "ar": "ما خسرته شيمكو مع أن المال بقي في الداخل", "icon": "write_off"},
            {"en": "The question Lina asked instead of blaming anybody",
             "ar": "السؤال الذي سألته لينا بدل أن تلوم أحداً", "icon": "question"},
        ],
        "teaser": {
            "en": "Everyone did their own job correctly, and the Group sold its "
                  "cement for less than it meant to. That is what a missing rule "
                  "costs.",
            "ar": "أدّى كل واحد عمله بإتقان، وباعت المجموعة إسمنتها بأقل مما "
                  "قصدت. هذا ما تكلّفه قاعدة غائبة."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "to quote", "def": "to give a price for goods",
             "ar": "يعرض سعراً", "arDef": "يحدّد سعراً لبضاعة", "icon": "price_tag"},
            {"term": "to clear stock", "def": "to sell goods you do not want",
             "ar": "يصرّف المخزون", "arDef": "يبيع بضائع لا يريدها", "icon": "crate"},
            {"term": "the wholesale price",
             "def": "the price for large amounts sold to businesses",
             "ar": "سعر الجملة", "arDef": "سعر الكميات الكبيرة المبيعة للشركات",
             "icon": "invoice"},
            {"term": "a site", "def": "a place where building work happens",
             "ar": "موقع بناء", "arDef": "مكان يجري فيه عمل بناء", "icon": "crane"},
            {"term": "a subsidiary", "def": "a company inside a bigger group",
             "ar": "شركة تابعة", "arDef": "شركة داخل مجموعة أكبر", "icon": "users_group"},
            {"term": "a salesman", "def": "a person whose job is to sell",
             "ar": "بائع", "arDef": "شخص عمله البيع", "icon": "buyer"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "When two of your own companies can sell the same thing, you need "
              "a written rule before you need it. Eleven quiet years is not "
              "proof that you never will.",
        "ar": "حين تستطيع شركتان من شركاتك بيع الشيء نفسه، تحتاج قاعدة مكتوبة "
              "قبل أن تحتاجها. وأحد عشر عاماً هادئاً ليست دليلاً على أنك لن "
              "تحتاجها أبداً.",
        "icon": "contract"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Eng. Bilal need, and who did he ask first?",
             "ar": "ما احتاجه المهندس بلال، ومن سأل أولاً؟"},
            {"en": "Why did Alten IL offer the cement more cheaply?",
             "ar": "لماذا عرضت ألتن إي إل الإسمنت بأرخص؟"},
            {"en": "Why was Eng. Bilal right to buy from Alten IL?",
             "ar": "لماذا كان المهندس بلال محقاً في الشراء من ألتن إي إل؟"},
            {"en": "What did Chemco lose, even though the money stayed inside "
                   "the Group?",
             "ar": "ما خسرته شيمكو مع أن المال بقي داخل المجموعة؟"},
            {"en": "Why had nobody written the rule down before?",
             "ar": "لماذا لم يكتب أحد القاعدة من قبل؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Should companies inside one group be allowed to compete with each "
              "other? What would you lose if you forbade it?",
        "ar": "هل يُسمح لشركات المجموعة الواحدة بالتنافس فيما بينها؟ وما الذي "
              "ستخسره إن منعت ذلك؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1ctext2")
