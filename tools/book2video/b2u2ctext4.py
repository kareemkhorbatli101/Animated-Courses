# -*- coding: utf-8 -*-
"""Unit 2 case pack, Text 4 — a reference that shares the supplier's address."""
import common

P = common.paras([
    ("Why Westgate won", "لماذا فازت ويستغيت", "boardroom", [
        ("Westgate won the trial order because it had what NorthBridge did not: "
         "a certificate, sixty days, and two trade references.",
         "فازت ويستغيت بالطلب التجريبي لأنها امتلكت ما لم تمتلكه نورثبريدج: "
         "شهادة، وستين يوماً، ومرجعين تجاريين.",
         [{"at": "two", "icon": "three_docs", "label": "certificate · 60 days · 2 refs"}]),
        ("Rami telephoned both references himself in November.",
         "اتصل رامي بالمرجعين بنفسه في تشرين الثاني.",
         [{"at": "telephoned", "icon": "phone_call", "label": "he called both himself"}]),
        ("And both said the same encouraging thing. Westgate delivers on time, "
         "and the machines work.",
         "وقال كلاهما الشيء المشجّع نفسه: ويستغيت تسلّم في الموعد، والآلات "
         "تعمل.",
         [{"at": "encouraging", "icon": "approve", "label": "on time · they work"}]),
    ]),
    ("January, and a public register", "كانون الثاني، وسجل علني", "datacenter", [
        ("In January, Fadi was building the Group's first approved-supplier "
         "file.",
         "في كانون الثاني كان فادي يبني أول ملف للمورّدين المعتمدين في "
         "المجموعة.",
         [{"at": "building", "icon": "log_list", "label": "the first approved file"}]),
        ("And he typed the two reference companies into the public register.",
         "وأدخل اسمي الشركتين المرجعيتين في السجل العلني.",
         [{"at": "register", "icon": "globe_scan", "label": "into the public register"}]),
        ("Which is a thing nobody had thought to do in November, because both "
         "of them had answered the telephone.",
         "وهو أمر لم يفكر أحد في فعله في تشرين الثاني، لأن كلتيهما ردّت على "
         "الهاتف.",
         [{"at": "answered", "icon": "phone_call", "label": "they answered, so nobody checked"}]),
    ]),
    ("What he found", "ما وجده", "datacenter", [
        ("The first was a real company, nine years old, in a different city, in "
         "a different line of business.",
         "كانت الأولى شركة حقيقية، عمرها تسع سنوات، في مدينة أخرى، وفي مجال عمل "
         "آخر.",
         [{"at": "real", "icon": "stamp_ok", "label": "real · 9 years · elsewhere"}]),
        ("The second had been registered fourteen months earlier.",
         "أما الثانية فكانت مسجّلة قبل أربعة عشر شهراً.",
         [{"at": "fourteen", "icon": "calendar2", "label": "registered 14 months ago"}]),
        ("At the same street address as Westgate Metals.",
         "في عنوان الشارع نفسه الذي لويستغيت ميتالز.",
         [{"at": "address", "icon": "flag_alert", "label": "the same street address"}]),
    ]),
    ("Not proof of anything", "ليس دليلاً على شيء", "damascus", [
        ("That is not proof of anything dishonest.",
         "هذا ليس دليلاً على أي خداع.",
         [{"at": "dishonest", "icon": "scale_fair", "label": "not proof of dishonesty"}]),
        ("A group of companies can share an address for perfectly ordinary "
         "reasons.",
         "فمجموعة شركات قد تتشارك عنواناً لأسباب عادية تماماً.",
         [{"at": "ordinary", "icon": "users_group", "label": "ordinary reasons exist"}]),
        ("Al-Hasan itself has twelve companies at one door in Damascus.",
         "والحسن نفسها لديها اثنتا عشرة شركة على باب واحد في دمشق.",
         [{"at": "twelve", "icon": "city", "label": "twelve at one door"}]),
        ("But a reference from a company at your own address is not "
         "independent, and the whole value of a reference is that it is "
         "independent.",
         "لكن مرجعاً من شركة في عنوانك ليس مستقلاً، وقيمة المرجع كلها في أنه "
         "مستقل.",
         [{"at": "independent", "icon": "net_balance", "label": "value = independence"}]),
    ]),
    ("One more question", "سؤال إضافي واحد", "boardroom", [
        ("So Al-Hasan has one real reference for Westgate, not two, and the "
         "machines are already on a ship.",
         "فلدى الحسن مرجع حقيقي واحد لويستغيت، لا اثنان، والآلات على سفينة "
         "بالفعل.",
         [{"at": "ship", "icon": "cargo_ship", "label": "already on a ship"}]),
        ("Mr. Tarek did not reverse the order, which would have cost the "
         "winter.",
         "لم يلغِ السيد طارق الطلب، فذلك كان سيكلّف الشتاء.",
         [{"at": "reverse", "icon": "hold_back", "label": "he did not reverse it"}]),
        ("He changed the form instead. The reference question is now three "
         "questions.",
         "بل غيّر النموذج. فسؤال المرجع صار الآن ثلاثة أسئلة.",
         [{"at": "three", "icon": "three_docs", "label": "one question → three"}]),
        ("Who are they, what did they buy, and are they connected to you in any "
         "way?",
         "من هم، وماذا اشتروا، وهل لهم صلة بكم بأي شكل؟",
         [{"at": "connected", "icon": "bank_chain", "label": "are you connected?"}]),
        ("The third one costs nothing to ask, and would have saved two months "
         "of believing something untrue.",
         "والثالث لا يكلّف شيئاً، وكان سيوفّر شهرين من تصديق أمر غير صحيح.",
         [{"at": "nothing", "icon": "clock_fast", "label": "free · saves two months"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[2], number="Case Text 4",
    title="The reference that shared an address",
    titleAr="المرجع الذي شارك العنوان",
    setting="November and January · two references that both answered, and one "
            "that was not independent",
    settingAr="تشرين الثاني وكانون الثاني · مرجعان ردّا كلاهما، وواحد لم يكن "
              "مستقلاً",
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "What Westgate had that NorthBridge did not",
             "ar": "ما امتلكته ويستغيت ولم تمتلكه نورثبريدج", "icon": "three_docs"},
            {"en": "Why nobody checked the register in November",
             "ar": "لماذا لم يتحقق أحد من السجل في تشرين الثاني",
             "icon": "phone_call"},
            {"en": "What Fadi found about the second reference",
             "ar": "ما وجده فادي بشأن المرجع الثاني", "icon": "flag_alert"},
            {"en": "The third question that costs nothing to ask",
             "ar": "السؤال الثالث الذي لا يكلّف شيئاً", "icon": "bank_chain"},
        ],
        "teaser": {
            "en": "Both references answered the telephone and both said good "
                  "things. One of them was registered at the supplier’s own "
                  "street address.",
            "ar": "ردّ المرجعان على الهاتف وقال كلاهما كلاماً طيباً. وكان أحدهما "
                  "مسجّلاً في عنوان شارع المورّد نفسه."},
    },
    vocab={
        "headline": "Six words before you listen",
        "headlineAr": "ست كلمات قبل الاستماع",
        "items": [
            {"term": "a trade reference",
             "def": "a company that says whether a supplier is good",
             "ar": "مرجع تجاري", "arDef": "شركة تشهد إن كان المورّد جيداً",
             "icon": "handshake"},
            {"term": "independent", "def": "not connected to either side",
             "ar": "مستقل", "arDef": "غير مرتبط بأي من الطرفين", "icon": "net_balance"},
            {"term": "the public register",
             "def": "the official list of companies",
             "ar": "السجل العلني", "arDef": "القائمة الرسمية للشركات",
             "icon": "log_list"},
            {"term": "a registered address",
             "def": "where a company is officially based",
             "ar": "العنوان المسجّل", "arDef": "حيث تتخذ الشركة مقرها رسمياً",
             "icon": "city"},
            {"term": "to reverse an order", "def": "to cancel it after it is placed",
             "ar": "يلغي طلباً", "arDef": "يبطله بعد تقديمه", "icon": "hold_back"},
            {"term": "a line of business", "def": "the kind of work a company does",
             "ar": "مجال العمل", "arDef": "نوع العمل الذي تقوم به الشركة",
             "icon": "factory"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "A reference you have not checked is a decoration. Ask the one "
              "question nobody thinks to ask: are you connected to each other?",
        "ar": "المرجع الذي لم تتحقق منه زينة. فاسأل السؤال الذي لا يفكر أحد في "
              "سؤاله: هل بينكما صلة؟",
        "icon": "bank_chain"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "Why did Westgate win the trial order?",
             "ar": "لماذا فازت ويستغيت بالطلب التجريبي؟"},
            {"en": "What did Rami do in November, and what did both references "
                   "say?",
             "ar": "ما فعله رامي في تشرين الثاني، وما قاله المرجعان؟"},
            {"en": "What did Fadi do in January that nobody had done before?",
             "ar": "ما فعله فادي في كانون الثاني ولم يفعله أحد قبله؟"},
            {"en": "Why is this not proof of dishonesty?",
             "ar": "لماذا ليس هذا دليلاً على الخداع؟"},
            {"en": "What did Mr. Tarek change, and why did he not reverse the "
                   "order?",
             "ar": "ما الذي غيّره السيد طارق، ولماذا لم يلغِ الطلب؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "The third question costs nothing and nobody had asked it. What "
              "question is missing from a form you use? Write it, in one line.",
        "ar": "السؤال الثالث لا يكلّف شيئاً ولم يسأله أحد. أي سؤال ينقص نموذجاً "
              "تستخدمه؟ اكتبه في سطر واحد."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u2ctext4")
