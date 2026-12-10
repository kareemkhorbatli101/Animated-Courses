# -*- coding: utf-8 -*-
"""Unit 5 case pack, Text 6 — the E in ETA."""
import common

P = common.paras([
    ("Four departments, one date", "أربع دوائر، تاريخ واحد", "damascus", [
        ("The ETA was the twenty-fifth. Four departments read it and three "
         "of them planned against it as a fact.",
         "كان الوصول المتوقّع في الخامس والعشرين. قرأته أربع دوائر وخطّطت "
         "ثلاث منها عليه كحقيقة.",
         [{"at": "ETA", "icon": "due_date", "label": "ETA: the 25th"}]),
        ("The depot booked labour for the twenty-sixth. Sales told Maham the "
         "steel would be on site by the end of the month.",
         "حجز المستودع عمالاً للسادس والعشرين. وأخبر البيع مهام أنّ الحديد "
         "سيكون في الموقع بنهاية الشهر.",
         [{"at": "labour", "icon": "users_group", "label": "labour booked · a promise made"}]),
        ("Finance scheduled the duty payment for the twenty-sixth, because "
         "duty is paid against a declaration and a declaration is filed "
         "after discharge.",
         "وبرمجت المالية دفع الرسوم للسادس والعشرين، لأنّ الرسوم تُدفع "
         "مقابل بيان والبيان يُقدَّم بعد التفريغ.",
         [{"at": "scheduled", "icon": "calendar2", "label": "duty scheduled"}]),
    ]),
    ("Only one man planned against a range",
     "رجل واحد فقط خطّط على مدة", "port", [
        ("Only Mr. Samir planned against a range, because he has spent "
         "twenty years watching the word estimated do nothing at all.",
         "السيد سمير وحده خطّط على مدة، لأنه أمضى عشرين سنة يراقب كلمة "
         "«متوقّع» لا تفعل شيئاً أبداً.",
         [{"at": "estimated", "icon": "two_clocks", "label": "a range, not a date"}]),
        ("The vessel arrived on the twenty-eighth. Three days is not a bad "
         "voyage; it is an ordinary one.",
         "وصلت السفينة في الثامن والعشرين. وثلاثة أيام ليست رحلة سيّئة؛ بل "
         "رحلة عادية.",
         [{"at": "ordinary", "icon": "cargo_ship", "label": "three days late: ordinary"}]),
        ("Weather in one place, a berth occupied in another, and a port that "
         "works to its own queue and not to yours.",
         "طقس في مكان، ومرسى مشغول في آخر، وميناء يعمل بطابوره لا بطابورك.",
         [{"at": "berth", "icon": "queue", "label": "weather · a berth · a queue"}]),
    ]),
    ("Nothing went wrong, and the week did",
     "لم يخطأ شيء، وأخطأ الأسبوع", "damascus", [
        ("Nothing about the shipment went wrong. Everything about the week "
         "did.",
         "لم يخطأ شيء في الشحنة. وأخطأ كل شيء في الأسبوع.",
         [{"at": "week", "icon": "variance", "label": "the shipment · the week"}]),
        ("The labour was paid for a day on which there was nothing to "
         "unload.",
         "دُفع للعمال عن يوم لم يكن فيه ما يُفرَّغ.",
         [{"at": "paid", "icon": "write_off", "label": "a day of labour, wasted"}]),
        ("The duty payment sat as a committed amount in a bank account for "
         "two days, which cost nothing and annoyed Lina on principle.",
         "وجلس دفع الرسوم مبلغاً مرتبطاً في حساب بنكي يومين، وهو ما لم "
         "يكلّف شيئاً وأزعج لينا من حيث المبدأ.",
         [{"at": "committed", "icon": "frozen_proj", "label": "committed for two days"}]),
        ("And Maham was told a new date by a sales manager who had given the "
         "old one in good faith.",
         "وأُخبرت مهام بتاريخ جديد من مديرة بيع كانت قد أعطت القديم بحسن "
         "نيّة.",
         [{"at": "faith", "icon": "handshake", "label": "given in good faith"}]),
    ]),
    ("One change in wording", "تغيير واحد في الصياغة", "boardroom", [
        ("The fix was not a new system. Mr. Tarek asked for one change in "
         "wording.",
         "لم يكن الحلّ نظاماً جديداً. بل طلب السيد طارق تغييراً واحداً في "
         "الصياغة.",
         [{"at": "wording", "icon": "handwritten", "label": "wording, not a system"}]),
        ("Every internal message about an arriving vessel now carries two "
         "dates: the ETA, and the date from which the depot should be ready.",
         "كل رسالة داخلية عن سفينة قادمة تحمل الآن تاريخين: الوصول "
         "المتوقّع، والتاريخ الذي ينبغي أن يكون المستودع جاهزاً منه.",
         [{"at": "two", "icon": "two_docs", "label": "two dates, always"}]),
        ("The second date is the ETA plus three days, and it is the only one "
         "labour is booked against.",
         "والتاريخ الثاني هو الوصول المتوقّع زائد ثلاثة أيام، وهو الوحيد "
         "الذي يُحجز العمال مقابله.",
         [{"at": "only", "icon": "block_rule", "label": "labour: the second date only"}]),
    ]),
    ("Who carries the uncertainty", "من يحمل عدم اليقين", "damascus", [
        ("It looks like paperwork.",
         "يبدو ورقاً إدارياً.",
         [{"at": "paperwork", "icon": "log_list", "label": "it looks like paperwork"}]),
        ("What it actually does is move three days of uncertainty from the "
         "people who cannot see the ship to the one man who can.",
         "وما يفعله فعلاً هو نقل ثلاثة أيام من عدم اليقين من الناس الذين لا "
         "يرون السفينة إلى الرجل الواحد الذي يراها.",
         [{"at": "uncertainty", "icon": "delegate", "label": "moved to the man who can see"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Case Text 6",
    title="The E in ETA",
    titleAr="الحرف الأول في «الوصول المتوقّع»",
    setting="Case pack · an estimate read as a fact by three departments, "
            "and a vessel that was three ordinary days late",
    settingAr="حزمة الحالات · تقدير قرأته ثلاث دوائر كحقيقة، وسفينة تأخّرت "
              "ثلاثة أيام عادية",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What each department did with the date",
             "ar": "ما فعلته كل دائرة بالتاريخ", "icon": "users_group"},
            {"en": "Why only one man planned against a range",
             "ar": "لماذا خطّط رجل واحد على مدة", "icon": "two_clocks"},
            {"en": "What the week actually cost",
             "ar": "ما كلّفه الأسبوع فعلاً", "icon": "write_off"},
            {"en": "The one change in wording",
             "ar": "التغيير الواحد في الصياغة", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "The E stands for estimated. It is in the abbreviation, "
                  "everybody uses it, and nobody reads it — and that cost a "
                  "day of labour and a promise to a customer.",
            "ar": "الحرف الأول يعني «متوقّع». وهو في الاختصار، يستخدمه "
                  "الجميع، ولا يقرأه أحد — وقد كلّف ذلك يوم عمالة ووعداً "
                  "لزبون."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "an ETA", "def": "the expected day of arrival",
             "ar": "الوصول المتوقّع", "arDef": "يوم الوصول المرتقب",
             "icon": "due_date"},
            {"term": "a berth",
             "def": "the place at a quay where a ship ties up",
             "ar": "مرسى", "arDef": "الموضع على الرصيف حيث ترسو سفينة",
             "icon": "crane"},
            {"term": "a range",
             "def": "two dates with the real answer between them",
             "ar": "مدة", "arDef": "تاريخان والجواب الحقيقي بينهما",
             "icon": "two_clocks"},
            {"term": "to be committed (of money)",
             "def": "set aside and no longer available to spend",
             "ar": "مرتبط (عن المال)",
             "arDef": "مجنّب ولم يعد متاحاً للصرف", "icon": "frozen_proj"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "An estimate is information; a commitment is a date somebody "
              "will be held to. Circulate both, and book labour and promises "
              "only against the second one.",
        "ar": "التقدير معلومة؛ والالتزام تاريخ يُحاسب عليه أحد. فعمّم "
              "الاثنين، واحجز العمال والوعود مقابل الثاني فقط.",
        "icon": "two_docs"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did each of the four departments do with the ETA?",
             "ar": "ما فعلته كل دائرة من الأربع بالوصول المتوقّع؟"},
            {"en": "Why did only Mr. Samir plan against a range?",
             "ar": "لماذا خطّط السيد سمير وحده على مدة؟"},
            {"en": "When did the vessel actually arrive, and was that "
                   "unusual?",
             "ar": "متى وصلت السفينة فعلاً، وهل كان ذلك غريباً؟"},
            {"en": "What did the early labour booking cost?",
             "ar": "كم كلّف حجز العمال المبكر؟"},
            {"en": "What change in wording did Mr. Tarek ask for?",
             "ar": "أيّ تغيير في الصياغة طلبه السيد طارق؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Three departments treated an estimate as a fact. Is the answer "
              "better wording, or better habits? What would you change first "
              "in your own company?",
        "ar": "عاملت ثلاث دوائر تقديراً كحقيقة. فهل الحلّ صياغة أفضل، أم "
              "عادات أفضل؟ وما الذي تغيّره أولاً في شركتك؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5ctext6")
