# -*- coding: utf-8 -*-
"""Unit 4, Part 3 Dialogue 1 — at the bank (in person, Damascus)."""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "the bank, Damascus", "placeAr": "البنك، دمشق",
        "backdrop": "bank", "side": "left", "look": "rami", "color": "#6c8cff",
        "voice": "en-US-EricNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "haitham": {
        "name": "Mr. Haitham", "role": "the import desk, the bank",
        "roleAr": "مكتب الاستيراد، البنك",
        "place": "the bank, Damascus", "placeAr": "البنك، دمشق",
        "backdrop": "bank", "side": "right", "look": "bilal", "color": "#2bb3a3",
        "voice": "en-GB-ThomasNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("rami", "Mr. Haitham, we are sending two hundred and nineteen thousand "
             "dollars to Westgate Metals. Here is the instruction.",
     "سيد هيثم، نرسل مئتين وتسعة عشر ألف دولار إلى ويستغيت ميتالز. وهذه "
     "التعليمات.",
     "neutral",
     [{"at": "sending", "icon": "swift", "label": "$219,000 to Westgate"}]),
    ("haitham", "Thank you. Let me check the beneficiary details against the "
                "invoice. Account name, account number… yes, they match.",
     "شكراً. دعني أتحقق من تفاصيل المستفيد مقابل الفاتورة. اسم الحساب، ورقم "
     "الحساب… نعم، متطابقة.",
     "neutral",
     [{"at": "beneficiary", "icon": "match_docs", "label": "beneficiary vs invoice"}]),
    ("rami", "When will it reach them?",
     "متى تصلهم؟",
     "concerned",
     [{"at": "reach", "icon": "two_clocks", "label": "when will it arrive?"}]),
    ("haitham", "It is leaving here on Sunday. It usually arrives two working "
                "days later, so Tuesday. I will send you the confirmation the "
                "same day.",
     "ستخرج من هنا الأحد. وتصل عادةً بعد يومي عمل، أي الثلاثاء. وسأرسل لك "
     "التأكيد في اليوم نفسه.",
     "warm",
     [{"at": "leaving", "icon": "bank_send", "label": "leaving Sunday · arriving Tuesday"}]),
    ("rami", "Good, because production doesn't start until the money clears.",
     "جيد، لأن الإنتاج لا يبدأ حتى يُصفّى المال.",
     "firm",
     [{"at": "clears", "icon": "frozen_proj", "label": "no production until it clears"}]),
    ("haitham", "Then I am going to tell you the thing people forget. The "
                "reference. Put the purchase order number in it.",
     "إذاً سأخبرك بالشيء الذي ينساه الناس. المرجع. ضع رقم أمر الشراء فيه.",
     "firm",
     [{"at": "reference", "icon": "ref_line", "label": "the reference"}]),
    ("rami", "PO-4417.",
     "أمر شراء ٤٤١٧.",
     "neutral",
     [{"at": "PO-4417", "icon": "po", "label": "PO-4417"}]),
    ("haitham", "Exactly. Without it, their accounts department sees an amount "
                "and no name they recognise, and it sits for a week.",
     "بالضبط. وبدونه، يرى قسم حساباتهم مبلغاً ولا اسماً يعرفونه، فيبقى "
     "أسبوعاً.",
     "firm",
     [{"at": "week", "icon": "clock_late", "label": "it sits for a week"}]),
    ("rami", "One more question. Who pays the bank charges?",
     "سؤال آخر. من يدفع رسوم البنك؟",
     "neutral",
     [{"at": "charges", "icon": "question", "label": "who pays the charges?"}]),
    ("haitham", "That depends on your instruction. If you choose “shared”, "
                "they will receive a little less than you send. If they need "
                "the full amount, you pay all the charges.",
     "ذلك يعتمد على تعليماتك. إن اخترت «مشتركة»، فسيتلقّون أقل قليلاً مما "
     "ترسل. وإن احتاجوا المبلغ كاملاً، فأنت تدفع كل الرسوم.",
     "neutral",
     [{"at": "shared", "icon": "sha_our", "label": "shared · or all ours"}]),
    ("rami", "Then we will pay all the charges. I don't want an argument over "
             "forty dollars in December.",
     "إذاً سندفع كل الرسوم. لا أريد جدالاً على أربعين دولاراً في كانون الأول.",
     "firm",
     [{"at": "argument", "icon": "shield", "label": "no argument in December"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Conversation 1",
    title="At the bank",
    titleAr="في البنك",
    mode="inPerson",
    setting="Part 3, Dialogue 1 · the import desk · checking a beneficiary, "
            "naming a reference, and choosing who pays forty dollars",
    settingAr="الجزء الثالث، الحوار الأول · مكتب الاستيراد · التحقق من "
              "المستفيد، وتسمية مرجع، واختيار من يدفع أربعين دولاراً",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Mr. Haitham checks first, and against what",
             "ar": "ما يتحقق منه السيد هيثم أولاً، ومقابل ماذا",
             "icon": "match_docs"},
            {"en": "When the money leaves, and when it arrives",
             "ar": "متى يخرج المال، ومتى يصل", "icon": "two_clocks"},
            {"en": "Why the purchase order number matters so much",
             "ar": "لماذا يهمّ رقم أمر الشراء كثيراً", "icon": "ref_line"},
            {"en": "The two choices about bank charges",
             "ar": "الخياران في رسوم البنك", "icon": "sha_our"},
        ],
        "teaser": {
            "en": "The money can arrive on Tuesday and still do nothing. "
                  "Without one number in the reference, it sits for a week.",
            "ar": "قد يصل المال الثلاثاء ولا يفعل شيئاً. فبدون رقم واحد في "
                  "المرجع، يبقى أسبوعاً."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "the beneficiary",
             "def": "the person or company receiving the money",
             "ar": "المستفيد", "arDef": "الشخص أو الشركة التي تتلقّى المال",
             "icon": "bank_send"},
            {"term": "the reference",
             "def": "the number that tells them what the money is for",
             "ar": "المرجع", "arDef": "الرقم الذي يخبرهم لماذا المال",
             "icon": "ref_line"},
            {"term": "to clear", "def": "to arrive and be usable",
             "ar": "يُصفّى", "arDef": "يصل ويصبح قابلاً للاستخدام",
             "icon": "paid"},
            {"term": "bank charges",
             "def": "what the banks take for sending the money",
             "ar": "رسوم البنك", "arDef": "ما تأخذه البنوك لإرسال المال",
             "icon": "deduct"},
            {"term": "shared charges",
             "def": "each side pays its own bank",
             "ar": "رسوم مشتركة", "arDef": "كل طرف يدفع لبنكه", "icon": "sha_our"},
            {"term": "a working day", "def": "a day the banks are open",
             "ar": "يوم عمل", "arDef": "يوم تفتح فيه البنوك", "icon": "calendar2"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "A transfer is three things, not one: the right beneficiary, a "
              "reference the supplier can recognise, and a decision about who "
              "pays the charges. Get the middle one wrong and the first two "
              "do not help.",
        "ar": "الحوالة ثلاثة أمور لا أمر واحد: المستفيد الصحيح، ومرجع يعرفه "
              "المورّد، وقرار بمن يدفع الرسوم. وإن أخطأت الوسط، فالأولان لا "
              "يساعدان.",
        "icon": "ref_line"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What does Mr. Haitham check first, and against what?",
             "ar": "ما يتحقق منه السيد هيثم أولاً، ومقابل ماذا؟"},
            {"en": "When will the money leave, and when will it probably "
                   "arrive?",
             "ar": "متى يخرج المال، ومتى يصل على الأرجح؟"},
            {"en": "Why does the purchase order number matter so much?",
             "ar": "لماذا يهمّ رقم أمر الشراء كثيراً؟"},
            {"en": "What are the two choices about bank charges?",
             "ar": "ما الخياران في رسوم البنك؟"},
            {"en": "Which does Rami choose, and why?",
             "ar": "أيّهما يختار رامي، ولماذا؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Find the three grammar forms in this dialogue: a present "
              "continuous for a fixed arrangement, a “going to” for something "
              "decided earlier, and a “will” for a promise.",
        "ar": "جد الصيغ الثلاث في هذا الحوار: مضارع مستمر لترتيب ثابت، "
              "و«going to» لشيء قُرّر سابقاً، و«will» لوعد."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u4conv1")
