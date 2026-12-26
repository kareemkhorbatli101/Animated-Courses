# -*- coding: utf-8 -*-
"""Case pack, Text 5 — a newcomer turns a list of names into a chain."""
import common

P = common.paras([
    ("A list on the first morning", "قائمة في الصباح الأول", "damascus", [
        ("Fadi joined the admin desk in September, and on his first morning he "
         "was given a list.",
         "انضم فادي إلى مكتب الإدارة في أيلول، وفي صباحه الأول أُعطي قائمة.",
         [{"at": "list", "icon": "log_list", "label": "a list, first morning"}]),
        ("Bashak. Komosh. Chemco. Chemac. Alten IL. Altintash. Khalifa Iron. "
         "Khalifa Concrete. Maham. And three more.",
         "باشاك. كوموش. شيمكو. شيماك. ألتن إي إل. ألتنطاش. خليفة للحديد. خليفة "
         "للباطون. مهام. وثلاث أخرى.",
         [{"at": "three", "icon": "role_card", "label": "twelve names"}]),
        ("He asked what they did, and the answers he received were all correct "
         "and none of them helped.",
         "سأل عمّا تفعله، فكانت الأجوبة التي تلقّاها كلها صحيحة ولم يساعده أي "
         "منها.",
         [{"at": "correct", "icon": "question", "label": "correct, and no help"}]),
    ]),
    ("“Bashak is Rami”", "«باشاك هي رامي»", "damascus", [
        ("“Bashak is Rami,” somebody told him. “Komosh is Samir.”",
         "قال له أحدهم: «باشاك هي رامي. وكوموش هي سمير».",
         [{"at": "Rami", "icon": "role_card", "label": "a name, not a job"}]),
        ("This is how people inside a company actually talk: they name the "
         "person, because the person is who you telephone.",
         "هكذا يتحدث الناس داخل الشركة فعلاً: يسمّون الشخص، لأن الشخص هو من "
         "تتصل به.",
         [{"at": "telephone", "icon": "phone_call", "label": "the person you ring"}]),
        ("But Fadi did not yet know Rami or Samir, so the answer told him "
         "nothing except that there were people.",
         "لكن فادي لم يكن يعرف رامي ولا سمير بعد، فلم يخبره الجواب بشيء إلا أن "
         "هناك أشخاصاً.",
         [{"at": "nothing", "icon": "no_name", "label": "it told him nothing"}]),
    ]),
    ("A different question", "سؤال مختلف", "port", [
        ("He tried a different question. Instead of asking what each company is, "
         "he asked what each company does to a crate of steel.",
         "جرّب سؤالاً مختلفاً. فبدل أن يسأل ما هي كل شركة، سأل ما تفعله كل شركة "
         "بصندوق فولاذ.",
         [{"at": "crate", "icon": "crate", "label": "one crate of steel"}]),
        ("The answers came in order, and they made a line.",
         "جاءت الأجوبة بالترتيب، فصنعت خطّاً.",
         [{"at": "line", "icon": "ref_line", "label": "a line, in order"}]),
        ("Bashak finds it and buys it. Komosh brings it in, clears it at customs "
         "and drives it.",
         "باشاك تجده وتشتريه. وكوموش تُدخله، وتخلّصه في الجمارك، وتنقله.",
         [{"at": "clears", "icon": "bill_lading", "label": "find · buy · move"}]),
        ("The depot keeps it. Chemco sells it to a factory, or Alten IL sells it "
         "in a shop. Maham buys it back to build with.",
         "والمستودع يحفظه. وشيمكو تبيعه لمصنع، أو تبيعه ألتن إي إل في متجر. "
         "ومهام تعيد شراءه لتبني به.",
         [{"at": "back", "icon": "swap", "label": "keep · sell · build"}]),
    ]),
    ("A list and a chain", "قائمة وسلسلة", "boardroom", [
        ("In one afternoon Fadi had understood the Group better than the list "
         "could ever have taught him.",
         "في عصر واحد فهم فادي المجموعة أفضل مما كانت القائمة قادرة على تعليمه "
         "يوماً.",
         [{"at": "afternoon", "icon": "training", "label": "one afternoon"}]),
        ("A list is a set of names. A chain is an explanation.",
         "القائمة مجموعة أسماء. أما السلسلة فهي شرح.",
         [{"at": "chain", "icon": "bank_chain", "label": "a list ≠ a chain"}]),
        ("The twelve names had looked like twelve separate things; they were four "
         "jobs — buy, move, sell, make — done by twelve companies.",
         "كانت الأسماء الاثنا عشر تبدو اثني عشر شيئاً منفصلاً؛ وكانت في الحقيقة "
         "أربع وظائف — شراء، ونقل، وبيع، وصناعة — تقوم بها اثنتا عشرة شركة.",
         [{"at": "four", "icon": "users_group", "label": "4 jobs · 12 companies"}]),
    ]),
    ("One page above a desk", "صفحة واحدة فوق مكتب", "damascus", [
        ("He wrote the chain on one page and pinned it above his desk.",
         "كتب السلسلة على صفحة واحدة وعلّقها فوق مكتبه.",
         [{"at": "page", "icon": "handwritten", "label": "one page, pinned up"}]),
        ("Within a month three other people had asked for a copy.",
         "وفي غضون شهر طلب ثلاثة أشخاص آخرون نسخة منها.",
         [{"at": "three", "icon": "duplicate", "label": "three asked for a copy"}]),
        ("Two of them had worked there for years.",
         "وكان اثنان منهم يعملان هناك منذ سنوات.",
         [{"at": "years", "icon": "history_good", "label": "two had worked there for years"}]),
        ("Nobody had ever written the line down. Everybody knew their own part "
         "of it.",
         "لم يكتب أحد ذلك الخطّ يوماً. وكان كل واحد يعرف جزءه منه فقط.",
         [{"at": "part", "icon": "split", "label": "each knew only their part"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Case Text 5",
    title="Twelve companies, seen from outside",
    titleAr="اثنتا عشرة شركة، كما تُرى من الخارج",
    setting="September · a new assistant, twelve names, and the question that "
            "finally worked",
    settingAr="أيلول · مساعد جديد، واثنا عشر اسماً، والسؤال الذي نجح أخيراً",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Fadi was given on his first morning",
             "ar": "ما أُعطي فادي في صباحه الأول", "icon": "log_list"},
            {"en": "Why “Bashak is Rami” did not help him",
             "ar": "لماذا لم تساعده «باشاك هي رامي»", "icon": "no_name"},
            {"en": "The chain, in order, from buying to building",
             "ar": "السلسلة بالترتيب، من الشراء إلى البناء", "icon": "ref_line"},
            {"en": "Who asked him for a copy of his page",
             "ar": "من طلب منه نسخة من صفحته", "icon": "duplicate"},
        ],
        "teaser": {
            "en": "Every answer Fadi was given was true. None of them was an "
                  "explanation. The difference is the whole text.",
            "ar": "كل جواب أُعطي لفادي كان صحيحاً، ولم يكن أي منها شرحاً. "
                  "والفرق بينهما هو النص كله."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "head office", "def": "the office where the managers work",
             "ar": "المكتب الرئيسي", "arDef": "المكتب الذي يعمل فيه المديرون",
             "icon": "city"},
            {"term": "a crate", "def": "a large box of goods",
             "ar": "صندوق", "arDef": "صندوق كبير للبضائع", "icon": "crate"},
            {"term": "a chain",
             "def": "a series of steps, each one joined to the next",
             "ar": "سلسلة", "arDef": "سلسلة خطوات، كل واحدة متصلة بالتالية",
             "icon": "bank_chain"},
            {"term": "an assistant", "def": "somebody who helps in an office",
             "ar": "مساعد", "arDef": "من يساعد في مكتب", "icon": "clerk"},
            {"term": "to pin up", "def": "to fix a page to a wall",
             "ar": "يعلّق", "arDef": "يثبّت صفحة على جدار", "icon": "handwritten"},
            {"term": "a copy", "def": "another one exactly the same",
             "ar": "نسخة", "arDef": "واحدة أخرى مطابقة تماماً", "icon": "duplicate"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Ask what a thing does, not what it is called. The people who had "
              "worked there for years wanted Fadi’s page because nobody had ever "
              "drawn the line they all stood on.",
        "ar": "اسأل ما يفعله الشيء، لا ما يُسمّى. أراد من عملوا هناك سنوات صفحة "
              "فادي لأن أحداً لم يرسم يوماً الخطّ الذي يقفون عليه جميعاً.",
        "icon": "ref_line"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What was Fadi given on his first morning, and what did he ask?",
             "ar": "ما أُعطي فادي في صباحه الأول، وعمّا سأل؟"},
            {"en": "Why was “Bashak is Rami” a correct answer that did not help?",
             "ar": "لماذا كانت «باشاك هي رامي» جواباً صحيحاً لم يساعد؟"},
            {"en": "What better question did Fadi ask?",
             "ar": "أي سؤال أفضل سأله فادي؟"},
            {"en": "Put the chain in order, from buying to building.",
             "ar": "رتّب السلسلة من الشراء إلى البناء."},
            {"en": "Why did people who had worked there for years want a copy?",
             "ar": "لماذا أراد من عملوا هناك سنوات نسخة منها؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Draw your own organisation as a chain, not a list. What travels "
              "through it, and who touches it at each step?",
        "ar": "ارسم مؤسستك سلسلةً لا قائمةً. ما الذي يسافر عبرها، ومن يلمسه في "
              "كل خطوة؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1ctext5")
