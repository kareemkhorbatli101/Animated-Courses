# -*- coding: utf-8 -*-
"""Unit 2 case pack, Text 1 — a certificate that looks right and proves nothing."""
import common

P = common.paras([
    ("Rejected in October", "مرفوض في تشرين الأول", "port", [
        ("Rami rejected the third supplier in October.",
         "رفض رامي المورّد الثالث في تشرين الأول.",
         [{"at": "rejected", "icon": "block_rule", "label": "rejected in October"}]),
        ("Its price was the best by eleven per cent, and it had no certificate.",
         "كان سعره الأفضل بأحد عشر بالمئة، ولم تكن لديه شهادة.",
         [{"at": "eleven", "icon": "price_gap", "label": "cheapest by 11%"}]),
        ("He said at the time that eleven per cent is nothing if customs stops "
         "the machine at the port.",
         "وقال حينها إن أحد عشر بالمئة لا تعني شيئاً إذا أوقفت الجمارك الآلة في "
         "الميناء.",
         [{"at": "customs", "icon": "no_stamp", "label": "stopped at customs"}]),
    ]),
    ("Then it sent one", "ثم أرسل واحدة", "damascus", [
        ("In December the same company wrote again. “You asked for a "
         "certificate,” it said. “Here it is.”",
         "في كانون الأول كتبت الشركة نفسها مرة أخرى: «طلبتم شهادة. وهذه هي».",
         [{"at": "December", "icon": "email_doc", "label": "December · here it is"}]),
        ("The document was two pages, in English and in another language, with "
         "a stamp, a number, two signatures and a date eleven days old.",
         "كان المستند صفحتين، بالإنكليزية وبلغة أخرى، مع خاتم ورقم وتوقيعين "
         "وتاريخ عمره أحد عشر يوماً.",
         [{"at": "stamp", "icon": "stamped_invoice", "label": "stamp · number · signatures"}]),
        ("Fadi printed it and put it in front of Rami, and the two of them "
         "looked at it for a long time.",
         "طبعه فادي ووضعه أمام رامي، ونظر إليه الاثنان وقتاً طويلاً.",
         [{"at": "looked", "icon": "inspect", "label": "they looked a long time"}]),
        ("It certainly looked like a certificate.",
         "وكان يشبه الشهادة بلا شك.",
         [{"at": "looked", "icon": "duplicate", "label": "it looked right"}]),
    ]),
    ("Who issued it?", "من أصدرها؟", "damascus", [
        ("Then Rami asked the question that mattered: who issued it?",
         "ثم سأل رامي السؤال المهم: من أصدرها؟",
         [{"at": "issued", "icon": "question", "label": "who issued it?"}]),
        ("The name at the top was an institute none of them had heard of, in a "
         "city none of them had visited.",
         "كان الاسم في الأعلى لمعهد لم يسمع به أحد منهم، في مدينة لم يزرها أحد "
         "منهم.",
         [{"at": "institute", "icon": "no_name", "label": "an institute nobody knew"}]),
        ("This is the part the rule does not cover.",
         "وهذا هو الجزء الذي لا تغطّيه القاعدة.",
         [{"at": "cover", "icon": "block_rule", "label": "the rule stops here"}]),
    ]),
    ("What the rule does not say", "ما لا تقوله القاعدة", "boardroom", [
        ("The rule says a new supplier must send a certificate.",
         "تقول القاعدة إن على المورّد الجديد أن يرسل شهادة.",
         [{"at": "must", "icon": "contract", "label": "must send a certificate"}]),
        ("It does not say the certificate must be real.",
         "لكنها لا تقول إن الشهادة يجب أن تكون حقيقية.",
         [{"at": "real", "icon": "no_edit", "label": "it does not say: real"}]),
        ("Because nobody writing the rule imagined a document that was neither "
         "honest nor forged.",
         "لأن أحداً من كاتبي القاعدة لم يتخيّل مستنداً ليس صادقاً ولا مزوّراً.",
         [{"at": "neither", "icon": "split", "label": "neither honest nor forged"}]),
        ("Simply issued by a body whose approval means nothing to Syrian "
         "customs.",
         "بل صادراً عن جهة لا تعني موافقتها شيئاً للجمارك السورية.",
         [{"at": "nothing", "icon": "no_stamp", "label": "approval that means nothing"}]),
    ]),
    ("Half an hour, three checks", "نصف ساعة وثلاث تحقّقات", "datacenter", [
        ("Rami did three things, in half an hour and at no cost.",
         "فعل رامي ثلاثة أمور، في نصف ساعة وبلا كلفة.",
         [{"at": "three", "icon": "three_docs", "label": "three checks, free"}]),
        ("He looked for the institute's own public register of the certificates "
         "it had issued.",
         "بحث عن السجل العلني للمعهد نفسه بالشهادات التي أصدرها.",
         [{"at": "register", "icon": "log_list", "label": "1 · a public register"}]),
        ("He asked Komosh whether customs had ever cleared goods against that "
         "institute's paper.",
         "وسأل كوموش إن كانت الجمارك قد خلّصت يوماً بضائع بناءً على ورق ذلك "
         "المعهد.",
         [{"at": "Komosh", "icon": "bill_lading", "label": "2 · ask customs"}]),
        ("And he asked the supplier which standard it was issued against, by "
         "number.",
         "وسأل المورّد عن المعيار الذي صدرت وفقه، بالرقم.",
         [{"at": "number", "icon": "ref_line", "label": "3 · which standard, by number"}]),
        ("The first two told him nothing. The third was answered in one line, "
         "and the line did not contain a number.",
         "لم يخبره الأولان بشيء. وأُجيب الثالث بسطر واحد، ولم يحتوِ السطر على "
         "رقم.",
         [{"at": "line", "icon": "flag_alert", "label": "no number in the answer"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Case Text 1",
    title="The certificate nobody could read",
    titleAr="الشهادة التي لم يستطع أحد قراءتها",
    setting="December · the rejected supplier comes back with the one paper it "
            "was missing",
    settingAr="كانون الأول · يعود المورّد المرفوض بالورقة الوحيدة التي كانت "
              "تنقصه",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Why Rami rejected this supplier in October",
             "ar": "لماذا رفض رامي هذا المورّد في تشرين الأول", "icon": "price_gap"},
            {"en": "What the December document looked like",
             "ar": "كيف كان شكل مستند كانون الأول", "icon": "stamped_invoice"},
            {"en": "The one question Rami asked about it",
             "ar": "السؤال الوحيد الذي سأله رامي عنه", "icon": "question"},
            {"en": "Three checks that cost nothing",
             "ar": "ثلاث تحقّقات بلا كلفة", "icon": "three_docs"},
        ],
        "teaser": {
            "en": "The rule asked for a certificate and got one. It never said "
                  "the certificate had to mean anything.",
            "ar": "طلبت القاعدة شهادة فحصلت عليها. ولم تقل يوماً إن على "
                  "الشهادة أن تعني شيئاً."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a certificate",
             "def": "a paper that proves goods meet a standard",
             "ar": "شهادة", "arDef": "ورقة تثبت أن البضائع تطابق معياراً",
             "icon": "stamp_ok"},
            {"term": "a stamp", "def": "a mark pressed onto a document",
             "ar": "خاتم", "arDef": "علامة تُطبع على مستند", "icon": "stamped_invoice"},
            {"term": "to issue", "def": "to give out an official document",
             "ar": "يصدر", "arDef": "يمنح مستنداً رسمياً", "icon": "contract"},
            {"term": "a public register",
             "def": "an official list anyone can look at",
             "ar": "سجل علني", "arDef": "قائمة رسمية يمكن لأي شخص الاطلاع عليها",
             "icon": "log_list"},
            {"term": "a standard", "def": "an agreed level of quality",
             "ar": "معيار", "arDef": "مستوى جودة متفق عليه", "icon": "ref_line"},
            {"term": "to clear goods",
             "def": "to take goods through the customs office",
             "ar": "يخلّص البضائع", "arDef": "يمرّر البضائع عبر دائرة الجمارك",
             "icon": "bill_lading"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A rule that asks for a document gets a document. Ask instead "
              "what the document has to prove, and name who you will accept "
              "it from.",
        "ar": "القاعدة التي تطلب مستنداً تحصل على مستند. فاسأل بدلاً من ذلك "
              "عمّا يجب أن يثبته المستند، وسمِّ من تقبله منه.",
        "icon": "inspect"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why did Rami reject the third supplier in October?",
             "ar": "لماذا رفض رامي المورّد الثالث في تشرين الأول؟"},
            {"en": "What arrived in December, and what did it look like?",
             "ar": "ما الذي وصل في كانون الأول، وكيف كان شكله؟"},
            {"en": "What question mattered more than how it looked?",
             "ar": "أي سؤال كان أهم من شكله؟"},
            {"en": "What does the rule say, and what does it not say?",
             "ar": "ما تقوله القاعدة، وما لا تقوله؟"},
            {"en": "What three things did Rami do to check it?",
             "ar": "ما الأمور الثلاثة التي فعلها رامي للتحقق منها؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Should a rule say what a document must prove, or is that "
              "impossible to write down? Try writing the sentence yourself.",
        "ar": "هل ينبغي أن تقول القاعدة ما يجب أن يثبته المستند، أم إن كتابة "
              "ذلك مستحيلة؟ جرّب أن تكتب الجملة بنفسك."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2ctext1")
