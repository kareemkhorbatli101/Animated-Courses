# -*- coding: utf-8 -*-
"""Unit 6 case pack, Text 6 — counted every quarter, valued never."""
import common

P = common.paras([
    ("A question not asked in eleven years",
     "سؤال لم يُسأل في أحد عشر عاماً", "damascus", [
        ("Lina asked a question in the April review which had not been asked "
         "in the eleven years she had been reading these accounts.",
         "سألت لينا في مراجعة نيسان سؤالاً لم يُسأل في الأعوام الأحد عشر "
         "التي قرأت فيها هذه الحسابات.",
         [{"at": "April", "icon": "statement", "label": "the April review"}]),
        ("“The two hundred and forty tonnes in the north bay. When did "
         "somebody last put a price on it?”",
         "«المئتان والأربعون طناً في الحوض الشمالي. متى وضع أحدٌ عليها سعراً "
         "آخر مرة؟»",
         [{"at": "price", "icon": "question", "label": "“when was it priced?”"}]),
    ]),
    ("Counted nine times", "عُدّت تسع مرات", "plant", [
        ("It had been counted nine times. Every quarterly count had found "
         "240 tonnes, written 240 tonnes, agreed with the previous count and "
         "closed.",
         "عُدّت تسع مرات. كل جرد ربعي وجد مئتين وأربعين طناً، وكتب مئتين "
         "وأربعين طناً، واتّفق مع الجرد السابق وأُغلق.",
         [{"at": "nine", "icon": "ledger", "label": "nine counts, all agreeing"}]),
        ("It appeared in the accounts at cost: one hundred and thirty-nine "
         "thousand dollars, the figure on the invoice from fourteen months "
         "earlier.",
         "وظهرت في الحسابات بالكلفة: مئة وتسعة وثلاثين ألف دولار، الرقم على "
         "فاتورة من قبل أربعة عشر شهراً.",
         [{"at": "cost", "icon": "invoice", "label": "$139,000, at cost"}]),
        ("A stock count answers how much. It has never once answered what is "
         "it worth, and the two questions had been quietly treated as the "
         "same question for fourteen months.",
         "جرد المخزون يجيب كم. ولم يُجب قطّ كم يساوي، وكان السؤالان يُعامَلان "
         "بهدوء كسؤال واحد أربعة عشر شهراً.",
         [{"at": "worth", "icon": "price_tag",
           "label": "“how much” ≠ “what is it worth”"}]),
    ]),
    ("Walking the bay", "تفقّد الحوض", "plant", [
        ("Ms. Dana walked the bay with Karim on the Thursday. The market "
         "price of that grade had fallen; two hundred and forty tonnes at "
         "today's price was a hundred and four thousand dollars.",
         "تفقّدت السيدة دانا الحوض مع كريم في الخميس. كان سعر السوق لتلك "
         "الدرجة قد هبط؛ ومئتان وأربعون طناً بسعر اليوم مئة وأربعة آلاف "
         "دولار.",
         [{"at": "market", "icon": "price_gap", "label": "$104,000 at market"}]),
        ("Then there was the bay itself. The coil on the two outside rows "
         "had stood under a roof which leaks at one corner.",
         "ثم كان الحوض نفسه. فاللفائف على الصفّين الخارجيين وقفت تحت سقف "
         "يرشح في زاوية واحدة.",
         [{"at": "roof", "icon": "water", "label": "a roof that leaks"}]),
        ("And the edges of perhaps thirty tonnes were rusted — not scrap, "
         "but not sellable at full price either.",
         "وحواف نحو ثلاثين طناً كانت صدئة — ليست خرَدة، ولا قابلة للبيع "
         "بالسعر الكامل أيضاً.",
         [{"at": "rusted", "icon": "bottle_bad", "label": "30 t with rusted edges"}]),
    ]),
    ("Money that had stopped existing",
     "مال توقّف عن الوجود", "damascus", [
        ("The honest figure was ninety-six thousand dollars. The accounts "
         "said a hundred and thirty-nine.",
         "الرقم الصادق كان ستة وتسعين ألف دولار. وقالت الحسابات مئة وتسعة "
         "وثلاثين.",
         [{"at": "honest", "icon": "scale_fair", "label": "$96,000 vs $139,000"}]),
        ("The difference, forty-three thousand dollars, was not money "
         "anybody had stolen or spent.",
         "والفرق، ثلاثة وأربعون ألف دولار، لم يكن مالاً سرقه أحد أو أنفقه.",
         [{"at": "stolen", "icon": "no_name", "label": "nobody took it"}]),
        ("It was money that had stopped existing, slowly, while nine "
         "separate counts agreed with each other about something else.",
         "كان مالاً توقّف عن الوجود، ببطء، بينما تسعة جرودٍ منفصلة تتّفق "
         "بعضها مع بعض على شيء آخر.",
         [{"at": "slowly", "icon": "write_off", "label": "gone, slowly"}]),
    ]),
    ("One sentence on the front of the file",
     "جملة واحدة على واجهة الملف", "damascus", [
        ("Mr. Adnan wrote it off in a single meeting and said one sentence "
         "about it, which Karim wrote on the front of the stock file.",
         "شطبها السيد عدنان في اجتماع واحد وقال عنها جملة واحدة، كتبها كريم "
         "على واجهة ملف المخزون.",
         [{"at": "wrote", "icon": "write_off", "label": "written off in one meeting"}]),
        ("A count tells you what is there, and only a price tells you what "
         "you have.",
         "الجرد يقول لك ما هو موجود، والسعر وحده يقول لك ما تملك.",
         [{"at": "price", "icon": "price_tag",
           "label": "a count ≠ a value"}]),
    ]),
    ("A third column", "عمود ثالث", "plant", [
        ("The quarterly count now carries a third column. Quantity, as "
         "before.",
         "يحمل الجرد الربعي الآن عموداً ثالثاً. الكمية، كما كانت.",
         [{"at": "Quantity", "icon": "log_list", "label": "quantity"}]),
        ("Age, in months, which costs nothing to record and explains almost "
         "everything.",
         "والعمر، بالأشهر، الذي لا يكلّف تسجيله شيئاً ويفسّر كل شيء تقريباً.",
         [{"at": "Age", "icon": "two_clocks", "label": "age in months"}]),
        ("And value at today's market price, for any line which has been in "
         "the yard more than six months.",
         "والقيمة بسعر السوق اليوم، لأيّ خطّ بقي في الساحة أكثر من ستة أشهر.",
         [{"at": "value", "icon": "price_tag",
           "label": "value, over six months old"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Case Text 6",
    title="Counted every quarter, valued never",
    titleAr="عُدّت كل ربع، ولم تُقيَّم قطّ",
    setting="Case pack · two hundred and forty tonnes counted nine times "
            "and priced none",
    settingAr="حزمة الحالات · مئتان وأربعون طناً عُدّت تسع مرات ولم تُسعَّر "
              "مرة",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "The question Lina asked in April",
             "ar": "السؤال الذي سألته لينا في نيسان", "icon": "question"},
            {"en": "Nine counts that all agreed",
             "ar": "تسعة جرود اتّفقت كلها", "icon": "ledger"},
            {"en": "A fallen market, and a roof that leaks",
             "ar": "سوق هابط، وسقف يرشح", "icon": "water"},
            {"en": "What the third column costs to keep",
             "ar": "كم يكلّف الاحتفاظ بالعمود الثالث", "icon": "price_tag"},
        ],
        "teaser": {
            "en": "Nine stock counts were every one of them correct, and "
                  "the accounts were still wrong by forty-three thousand "
                  "dollars — because a count answers how much, and nobody "
                  "had asked the other question.",
            "ar": "تسعة جرود مخزون كان كلٌّ منها صحيحاً، ومع ذلك كانت "
                  "الحسابات خاطئة بثلاثة وأربعين ألف دولار — لأنّ الجرد "
                  "يجيب كم، ولم يسأل أحد السؤال الآخر."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "at cost",
             "def": "valued at the price originally paid for it",
             "ar": "بالكلفة", "arDef": "مقيَّم بالسعر المدفوع له أصلاً",
             "icon": "invoice"},
            {"term": "market price",
             "def": "what the goods would sell for today",
             "ar": "سعر السوق", "arDef": "بكم ستُباع البضاعة اليوم",
             "icon": "price_tag"},
            {"term": "to write off",
             "def": "to accept in the accounts that money is gone",
             "ar": "يشطب", "arDef": "يقبل في الحسابات أنّ المال ذهب",
             "icon": "write_off"},
            {"term": "the age of stock",
             "def": "how long goods have been in the warehouse",
             "ar": "عمر المخزون",
             "arDef": "كم بقيت البضاعة في المستودع", "icon": "two_clocks"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A count tells you what is there, and only a price tells you "
              "what you have. Record the age of every line, because it "
              "costs nothing and explains almost everything, and price "
              "anything that has been standing for more than six months.",
        "ar": "الجرد يقول لك ما هو موجود، والسعر وحده يقول لك ما تملك. "
              "فسجّل عمر كل خطّ، فهو لا يكلّف شيئاً ويفسّر كل شيء تقريباً، "
              "وسعّر كل ما وقف أكثر من ستة أشهر.",
        "icon": "price_tag"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What question did Lina ask, and why was it unusual?",
             "ar": "أيّ سؤال سألته لينا، ولماذا كان غير معتاد؟"},
            {"en": "What had the nine previous counts established?",
             "ar": "ما أثبتته الجرود التسعة السابقة؟"},
            {"en": "What is the difference between the two questions that "
                   "had been treated as one?",
             "ar": "ما الفرق بين السؤالين اللذين كانا يُعامَلان كسؤال واحد؟"},
            {"en": "What two separate things had reduced the value of the "
                   "coil?",
             "ar": "أيّ أمرين منفصلين خفّضا قيمة اللفائف؟"},
            {"en": "What was the honest figure, and what had the accounts "
                   "said?",
             "ar": "ما الرقم الصادق، وما قالته الحسابات؟"},
            {"en": "What three columns does the quarterly count now carry?",
             "ar": "أيّ ثلاثة أعمدة يحملها الجرد الربعي الآن؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن الأمر",
        "en": "Nine counts were all correct and the accounts were still "
              "wrong by forty-three thousand dollars. Which figure in your "
              "own company has been copied forward so long that nobody "
              "remembers when it was last tested?",
        "ar": "كانت تسعة جرود صحيحة كلها ومع ذلك كانت الحسابات خاطئة بثلاثة "
              "وأربعين ألف دولار. فأيّ رقم في شركتك نُسخ إلى الأمام مدّة "
              "طويلة حتى لم يتذكّر أحد متى اختُبر آخر مرة؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6ctext6")
