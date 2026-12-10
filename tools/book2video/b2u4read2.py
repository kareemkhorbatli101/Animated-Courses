# -*- coding: utf-8 -*-
"""Unit 4, Reading 2 — Part 5 Extended Reading: why a payment needs a name."""
import common

P = common.paras([
    ("A number in a list", "رقم في قائمة", "bank", [
        ("Money sent across a border is not like money handed over a counter.",
         "المال المرسل عبر حدود ليس كالمال المسلّم على طاولة.",
         [{"at": "counter", "icon": "swift", "label": "not like cash over a counter"}]),
        ("It passes through at least three banks, it takes two or three "
         "working days,",
         "فهو يمرّ بثلاثة بنوك على الأقل، ويستغرق يومي عمل أو ثلاثة،",
         [{"at": "three", "icon": "bank_chain", "label": "three banks · two or three days"}]),
        ("and when it arrives it is only a number in a list.",
         "وحين يصل لا يكون إلا رقماً في قائمة.",
         [{"at": "number", "icon": "log_list", "label": "a number in a list"}]),
        ("Somebody in the supplier's accounts department has to look at that "
         "number and decide what it belongs to.",
         "وعلى أحد في قسم حسابات المورّد أن ينظر إلى ذلك الرقم ويقرّر إلى ماذا "
         "ينتمي.",
         [{"at": "belongs", "icon": "accountant_look", "label": "somebody must match it"}]),
    ]),
    ("Thirty seconds, or a desk", "ثلاثون ثانية، أو مكتب", "datacenter", [
        ("This is why the reference matters more than almost anything else on "
         "the instruction.",
         "ولهذا فالمرجع يهمّ أكثر من أي شيء آخر تقريباً في التعليمات.",
         [{"at": "reference", "icon": "ref_line", "label": "the reference matters most"}]),
        ("A payment with a purchase order number is matched to an order in "
         "thirty seconds.",
         "الدفعة التي تحمل رقم أمر شراء تُطابق بطلب في ثلاثين ثانية.",
         [{"at": "thirty", "icon": "clock_fast", "label": "matched in thirty seconds"}]),
        ("A payment with no reference becomes a problem on a desk.",
         "والدفعة بلا مرجع تصبح مشكلة على مكتب.",
         [{"at": "problem", "icon": "queue", "label": "a problem on a desk"}]),
        ("It is not lost — the money is perfectly safe — but it is not doing "
         "its job, because the order it was supposed to start is still "
         "waiting.",
         "وهي ليست ضائعة — فالمال آمن تماماً — لكنها لا تؤدّي عملها، لأن الطلب "
         "الذي كان يُفترض أن تبدأه ما زال ينتظر.",
         [{"at": "waiting", "icon": "frozen_proj", "label": "safe, but doing nothing"}]),
    ]),
    ("Forty dollars holding up seven hundred thousand",
     "أربعون دولاراً تحتجز سبعمئة ألف", "bank", [
        ("The second thing people forget is the charges.",
         "والشيء الثاني الذي ينساه الناس هو الرسوم.",
         [{"at": "charges", "icon": "deduct", "label": "the charges"}]),
        ("If the instruction says “shared”, the beneficiary receives a little "
         "less than the sender sent.",
         "إن قالت التعليمات «مشتركة»، فالمستفيد يتلقّى أقل قليلاً مما أرسل "
         "المرسل.",
         [{"at": "shared", "icon": "sha_our", "label": "“shared” → they get less"}]),
        ("For a small payment nobody notices. For a deposit against a large "
         "order, the supplier's accounts department sees an amount that is not "
         "exactly thirty per cent,",
         "وفي دفعة صغيرة لا يلاحظ أحد. أما في عربون مقابل طلب كبير، فقسم "
         "حسابات المورّد يرى مبلغاً ليس ثلاثين بالمئة بالضبط،",
         [{"at": "exactly", "icon": "variance", "label": "not exactly 30%"}]),
        ("and a careful clerk will not release the order until somebody "
         "explains the difference. Forty dollars can hold up seven hundred "
         "thousand.",
         "ولن يُفرج كاتب حذر عن الطلب حتى يفسّر أحد الفرق. فأربعون دولاراً قد "
         "تحتجز سبعمئة ألف.",
         [{"at": "Forty", "icon": "hold_back", "label": "$40 holds up $700,000"}]),
    ]),
    ("An arrangement, and a prediction", "ترتيب، وتوقّع", "datacenter", [
        ("The third thing is timing, and this is where the three futures of "
         "this unit become practical.",
         "والشيء الثالث هو التوقيت، وهنا تصبح مستقبلات هذه الوحدة الثلاثة "
         "عملية.",
         [{"at": "futures", "icon": "two_clocks", "label": "three futures, made practical"}]),
        ("A payment that is leaving on Sunday is an arrangement — the bank has "
         "the instruction and a date.",
         "الدفعة التي تخرج الأحد ترتيب — فالبنك لديه التعليمات وتاريخ.",
         [{"at": "arrangement", "icon": "calendar2", "label": "leaving Sunday = an arrangement"}]),
        ("A payment that will probably arrive on Tuesday is a prediction, and "
         "predictions can be wrong, because a bank holiday in a third country "
         "can add a day.",
         "والدفعة التي ستصل الثلاثاء على الأرجح توقّع، والتوقّعات قد تخطئ، "
         "لأن عطلة بنكية في بلد ثالث قد تضيف يوماً.",
         [{"at": "prediction", "icon": "flag_alert", "label": "arriving Tuesday = a prediction"}]),
        ("So a careful buyer never says “the money has been sent” to a "
         "supplier.",
         "فالمشتري الحذر لا يقول للمورّد أبداً «أُرسل المال».",
         [{"at": "never", "icon": "no_edit", "label": "never just “it has been sent”"}]),
        ("A careful buyer says “the transfer left our bank on Sunday with "
         "reference PO-4417, and we expect it with you on Tuesday.” That "
         "sentence can be checked.",
         "بل يقول: «خرجت الحوالة من بنكنا الأحد بمرجع أمر الشراء ٤٤١٧، "
         "ونتوقّعها عندكم الثلاثاء». وتلك جملة يمكن التحقق منها.",
         [{"at": "checked", "icon": "audit_trail", "label": "a sentence that can be checked"}]),
    ]),
    ("The money is never the problem", "المال ليس المشكلة أبداً", "boardroom", [
        ("None of this is complicated.",
         "لا شيء من هذا معقّد.",
         [{"at": "complicated", "icon": "training", "label": "none of it is complicated"}]),
        ("It is simply the difference between a company whose orders start on "
         "time and a company that spends every December asking where its money "
         "went.",
         "إنه ببساطة الفرق بين شركة تبدأ طلباتها في الوقت وشركة تقضي كل كانون "
         "أول تسأل إلى أين ذهب مالها.",
         [{"at": "December", "icon": "question", "label": "or asking every December"}]),
        ("The money is almost never the problem. The information attached to "
         "the money is.",
         "المال ليس المشكلة تقريباً أبداً. بل المعلومات المرفقة بالمال.",
         [{"at": "information", "icon": "ref_line", "label": "the information is the problem"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[4], number="Reading 2",
    title="Why a payment needs a name",
    titleAr="لماذا تحتاج الدفعة اسماً",
    setting="Extended Reading · three banks, thirty seconds or a week, forty "
            "dollars holding up seven hundred thousand, and one sentence that "
            "can be checked",
    settingAr="قراءة موسّعة · ثلاثة بنوك، وثلاثون ثانية أو أسبوع، وأربعون "
              "دولاراً تحتجز سبعمئة ألف، وجملة واحدة يمكن التحقق منها",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What a payment looks like when it arrives",
             "ar": "كيف تبدو الدفعة حين تصل", "icon": "log_list"},
            {"en": "Thirty seconds, or a problem on a desk",
             "ar": "ثلاثون ثانية، أو مشكلة على مكتب", "icon": "ref_line"},
            {"en": "How forty dollars can hold up a large order",
             "ar": "كيف تحتجز أربعون دولاراً طلباً كبيراً", "icon": "hold_back"},
            {"en": "The difference between an arrangement and a prediction",
             "ar": "الفرق بين الترتيب والتوقّع", "icon": "two_clocks"},
        ],
        "teaser": {
            "en": "The money is almost never the problem. One empty field on "
                  "an instruction can leave seven hundred thousand dollars "
                  "sitting safely, doing nothing.",
            "ar": "المال ليس المشكلة تقريباً أبداً. فحقل فارغ واحد في "
                  "التعليمات قد يترك سبعمئة ألف دولار جالسة بأمان، لا تفعل "
                  "شيئاً."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "the beneficiary",
             "def": "the company receiving the money",
             "ar": "المستفيد", "arDef": "الشركة التي تتلقّى المال",
             "icon": "bank_send"},
            {"term": "to match a payment",
             "def": "to find the order it belongs to",
             "ar": "يطابق دفعة", "arDef": "يجد الطلب الذي تنتمي إليه",
             "icon": "match_docs"},
            {"term": "to release an order",
             "def": "to let the work on it begin",
             "ar": "يُفرج عن طلب", "arDef": "يسمح ببدء العمل عليه",
             "icon": "padlock_open"},
            {"term": "a bank holiday",
             "def": "a day the banks in a country are closed",
             "ar": "عطلة بنكية", "arDef": "يوم تُغلق فيه بنوك بلد",
             "icon": "calendar2"},
            {"term": "an arrangement",
             "def": "something already fixed with a date",
             "ar": "ترتيب", "arDef": "شيء مثبّت سلفاً بتاريخ", "icon": "calendar_fri"},
            {"term": "a prediction",
             "def": "what we think will happen, which may be wrong",
             "ar": "توقّع", "arDef": "ما نظنّ أنه سيحدث، وقد يخطئ",
             "icon": "flag_alert"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Never tell a supplier “the money has been sent”. Tell them when "
              "it left, with what reference, and when you expect it — three "
              "facts they can check, instead of one they cannot.",
        "ar": "لا تقل لمورّد أبداً «أُرسل المال». بل أخبره متى خرج، وبأي "
              "مرجع، ومتى تتوقّعه — ثلاث وقائع يستطيع التحقق منها، بدل واحدة "
              "لا يستطيع.",
        "icon": "audit_trail"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What happens to a payment with a purchase order number?",
             "ar": "ما يحدث لدفعة تحمل رقم أمر شراء؟"},
            {"en": "What happens to a payment with no reference?",
             "ar": "ما يحدث لدفعة بلا مرجع؟"},
            {"en": "Why can forty dollars of bank charges hold up a large "
                   "order?",
             "ar": "لماذا قد تحتجز أربعون دولاراً من رسوم البنك طلباً كبيراً؟"},
            {"en": "What is the difference between “leaving on Sunday” and "
                   "“arriving on Tuesday”?",
             "ar": "ما الفرق بين «تخرج الأحد» و«تصل الثلاثاء»؟"},
            {"en": "What does the writer say is almost never the problem?",
             "ar": "ما يقول الكاتب إنه ليس المشكلة تقريباً أبداً؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Write the careful sentence for your own last payment: when it "
              "left, with what reference, and when you expected it.",
        "ar": "اكتب الجملة الحذرة لآخر دفعة لك: متى خرجت، وبأي مرجع، ومتى "
              "توقّعتها."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4read2")
