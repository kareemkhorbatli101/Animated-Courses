# -*- coding: utf-8 -*-
"""Case pack, Text 1 — a full depot and an empty shop, both reported as good."""
import common

P = common.paras([
    ("Two reports, both good", "تقريران، وكلاهما جيد", "boardroom", [
        ("At the annual review, Ms. Dana reported from the Chemco depot. She had "
         "reason to be pleased.",
         "في المراجعة السنوية، قدّمت السيدة دانا تقريرها من مستودع شيمكو. وكان "
         "لديها ما يسرّها.",
         [{"at": "review", "icon": "meeting_table", "label": "the annual review"}]),
        ("The depot has taken in more steel this year than in any year before it, "
         "and nothing has been damaged, and nothing has been lost.",
         "استقبل المستودع هذا العام فولاذاً أكثر من أي عام سبقه، ولم يتضرر شيء، "
         "ولم يُفقد شيء.",
         [{"at": "damaged", "icon": "shield", "label": "nothing damaged · nothing lost"}]),
        ("“We have four thousand tonnes on the floor,” she said. “Everything that "
         "arrived is still here, and still perfect.”",
         "قالت: «لدينا أربعة آلاف طن على الأرض. كل ما وصل لا يزال هنا، ولا يزال "
         "سليماً تماماً».",
         [{"at": "thousand", "icon": "steel", "label": "4,000 tonnes on the floor"}]),
    ]),
    ("And the shops", "وأما المتاجر", "damascus", [
        ("Ms. Maya reported next, from the shops. She was pleased too.",
         "ثم قدّمت السيدة مايا تقريرها من المتاجر. وكانت مسرورة هي أيضاً.",
         [{"at": "shops", "icon": "shop", "label": "the retail side"}]),
        ("“We have sold out of cement twice this month,” she said. “People queue "
         "outside.”",
         "قالت: «نفد الإسمنت عندنا مرتين هذا الشهر. والناس يصطفّون في الخارج».",
         [{"at": "twice", "icon": "queue", "label": "sold out twice"}]),
        ("“We opened a third shop in May, and it has already paid for itself.”",
         "«افتتحنا متجراً ثالثاً في أيار، وقد غطّى كلفته بالفعل».",
         [{"at": "third", "icon": "paid", "label": "already paid for itself"}]),
    ]),
    ("One question", "سؤال واحد", "boardroom", [
        ("Mr. Adnan listened to both reports and did not smile. He asked one "
         "question.",
         "استمع السيد عدنان إلى التقريرين ولم يبتسم. وسأل سؤالاً واحداً.",
         [{"at": "question", "icon": "question", "label": "one question"}]),
        ("“Dana, why is the steel still on your floor? Maya, why are your shelves "
         "empty?”",
         "«دانا، لماذا لا يزال الفولاذ على أرضك؟ مايا، لماذا رفوفك فارغة؟»",
         [{"at": "shelves", "icon": "empty_account", "label": "full floor · empty shelves"}]),
        ("Nobody answered, because each of them had answered for her own company "
         "and not for the Group.",
         "لم يجب أحد، لأن كل واحدة منهما كانت تجيب عن شركتها لا عن المجموعة.",
         [{"at": "Group", "icon": "users_group", "label": "her company, not the Group"}]),
    ]),
    ("The same fact, from two ends", "الحقيقة نفسها من طرفين", "plant", [
        ("The two facts are the same fact, seen from two ends.",
         "الحقيقتان حقيقة واحدة، مرئية من طرفين.",
         [{"at": "same", "icon": "two_docs", "label": "one fact, two ends"}]),
        ("The depot is full because the shops did not receive what they asked for. "
         "The shops are empty because the depot did not send it.",
         "المستودع ممتلئ لأن المتاجر لم تستلم ما طلبته. والمتاجر فارغة لأن "
         "المستودع لم يرسله.",
         [{"at": "empty", "icon": "lorry", "label": "the stock never moved"}]),
        ("Ms. Maya had written three times. Ms. Dana had not answered.",
         "كانت السيدة مايا قد كتبت ثلاث مرات. ولم تكن السيدة دانا قد ردّت.",
         [{"at": "three", "icon": "email_doc", "label": "written three times"}]),
        ("The depot measures its year by what it keeps safe. The shops measure "
         "theirs by what they sell.",
         "المستودع يقيس عامه بما حفظه سليماً. والمتاجر تقيس عامها بما باعته.",
         [{"at": "measures", "icon": "scale_fair", "label": "two measures"}]),
    ]),
    ("Twelve scoreboards", "اثنتا عشرة لوحة نتائج", "boardroom", [
        ("Mr. Tarek put it plainly afterwards. “We have twelve companies and "
         "twelve scoreboards.”",
         "قالها السيد طارق بصراحة بعد ذلك: «لدينا اثنتا عشرة شركة واثنتا عشرة "
         "لوحة نتائج».",
         [{"at": "twelve", "icon": "role_card", "label": "12 companies · 12 scoreboards"}]),
        ("“Every one of them can win while the Group loses.”",
         "«كل واحدة منها قادرة على الفوز بينما تخسر المجموعة».",
         [{"at": "loses", "icon": "profit_loss", "label": "all win, the Group loses"}]),
        ("Nobody in the room had lied. Nobody had made a mistake in her own job.",
         "لم يكذب أحد في الغرفة. ولم تخطئ أي منهما في عملها.",
         [{"at": "lied", "icon": "approve", "label": "nobody lied"}]),
        ("The year was still worse than it looked.",
         "ومع ذلك كان العام أسوأ مما بدا.",
         [{"at": "worse", "icon": "variance", "label": "worse than it looked"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[1], number="Case Text 1",
    title="A full depot and an empty shop",
    titleAr="مستودع ممتلئ ومتجر فارغ",
    setting="the annual review · two managers report a good year, and both are "
            "telling the truth",
    settingAr="المراجعة السنوية · مديرتان تبلّغان عن عام جيد، وكلتاهما صادقة",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Ms. Dana is proud of at the depot",
             "ar": "ما تفتخر به السيدة دانا في المستودع", "icon": "steel"},
            {"en": "What Ms. Maya is proud of in the shops",
             "ar": "ما تفتخر به السيدة مايا في المتاجر", "icon": "queue"},
            {"en": "The one question nobody could answer",
             "ar": "السؤال الوحيد الذي لم يستطع أحد الإجابة عنه", "icon": "question"},
            {"en": "What Mr. Tarek means by twelve scoreboards",
             "ar": "ما يقصده السيد طارق بـ«اثنتا عشرة لوحة نتائج»", "icon": "role_card"},
        ],
        "teaser": {
            "en": "One manager has sold everything she had. The other still has "
                  "everything she bought. Both of them call it a good year.",
            "ar": "مديرة باعت كل ما لديها، وأخرى لا تزال تملك كل ما اشترته. "
                  "وكلتاهما تسمّيه عاماً جيداً."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "stock", "def": "the goods a company has in store",
             "ar": "المخزون", "arDef": "البضائع التي تحفظها الشركة في المخزن",
             "icon": "crate"},
            {"term": "to queue", "def": "to stand in a line and wait",
             "ar": "يصطفّ", "arDef": "يقف في صف وينتظر", "icon": "queue"},
            {"term": "to pay for itself", "def": "to earn back what it cost",
             "ar": "يغطّي كلفته", "arDef": "يستردّ ما كلّفه", "icon": "paid"},
            {"term": "a scoreboard", "def": "a way of measuring success",
             "ar": "لوحة النتائج", "arDef": "طريقة لقياس النجاح", "icon": "role_card"},
            {"term": "a tonne", "def": "one thousand kilograms",
             "ar": "طن", "arDef": "ألف كيلوغرام", "icon": "steel"},
            {"term": "a shelf", "def": "the board in a shop where goods sit",
             "ar": "رفّ", "arDef": "اللوح في المتجر حيث توضع البضائع",
             "icon": "empty_account"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "When every department is measured separately, every department "
              "can pass while the business fails. The numbers were not wrong; "
              "the question was.",
        "ar": "حين يُقاس كل قسم على حدة، يمكن لكل قسم أن ينجح بينما يفشل العمل "
              "كله. لم تكن الأرقام خاطئة، بل كان السؤال خاطئاً.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Ms. Dana report, and why was she pleased?",
             "ar": "بماذا أبلغت السيدة دانا، ولماذا كانت مسرورة؟"},
            {"en": "What did Ms. Maya report, and why was she pleased?",
             "ar": "بماذا أبلغت السيدة مايا، ولماذا كانت مسرورة؟"},
            {"en": "What single question did Mr. Adnan ask, and why did nobody "
                   "answer it?",
             "ar": "ما السؤال الوحيد الذي سأله السيد عدنان، ولماذا لم يجب أحد؟"},
            {"en": "Explain how the full depot and the empty shop are the same fact.",
             "ar": "اشرح كيف أن المستودع الممتلئ والمتجر الفارغ حقيقة واحدة."},
            {"en": "Who made a mistake in this text? Give a reason.",
             "ar": "من أخطأ في هذا النص؟ اذكر سبباً."},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Mr. Tarek says every company can win while the Group loses. Is "
              "that the fault of the people, or of the way the Group measures "
              "them? What one number would you ask all twelve to report?",
        "ar": "يقول السيد طارق إن كل شركة قادرة على الفوز بينما تخسر المجموعة. "
              "هل الخطأ في الناس أم في طريقة قياس المجموعة لهم؟ وما الرقم "
              "الواحد الذي ستطلب من الشركات الاثنتي عشرة جميعها أن تبلّغ عنه؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1ctext1")
