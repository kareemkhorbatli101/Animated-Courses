# -*- coding: utf-8 -*-
"""Companion Unit 4, Listening 3 — Audio 3: Karim counts backwards."""
import common
from common import cue

KARIM = {"voice": common.CAST["karim"]["voice"], "rate": common.RATE,
         "look": common.CAST["karim"]["look"]}

P = common.paras([
    ("The wrong direction", "الاتجاه الخاطئ", "damascus", [
        ("Never count forwards from today.",
         "لا تعُدّ إلى الأمام من اليوم أبداً.",
         [cue("forwards", "no_edit", "never count forwards", tone="bad",
              term=True)]),
        ("Start at the date that matters and walk back.",
         "ابدأ من التاريخ الذي يهم وامشِ إلى الوراء.",
         [cue("back", "history_good", "start at the date, walk back",
              tone="key")]),
    ]),
    ("The six days", "الأيام الستة", "damascus", [
        ("Clearance is two days. The transfer is two more.",
         "التخليص يومان. والحوالة يومان آخران.",
         [cue("Clearance", "stamp_ok", "clearance 2 + transfer 2")]),
        ("The supplier needs one day to release. The approval needs one, if "
         "somebody is in the building.",
         "المورّد يحتاج يوماً للإفراج. والموافقة يوماً، إن كان أحد في المبنى.",
         [cue("approval", "approve", "release 1 + approval 1")]),
        ("That is six working days. Then look at the calendar.",
         "هذه ستة أيام عمل. ثم انظر إلى الرزنامة.",
         [cue("six", "calendar2", "six working days", tone="key")]),
    ]),
    ("The honest part", "الجزء الصادق", "damascus", [
        ("If it is already behind you, nothing you do will be enough.",
         "إن كان التاريخ قد مضى، فلن يكفي أي شيء تفعله.",
         [cue("behind", "clock_late", "already behind you", tone="bad")]),
        ("You are not planning. You are hoping.",
         "أنت لا تخطط، بل تتمنى.",
         [cue("hoping", "flag_alert", "planning ≠ hoping", tone="bad",
              term=True)]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[4], number="Listening 3 · Audio 3",
    narrator=KARIM,
    title="Karim counts backwards",
    titleAr="كريم يعدّ إلى الوراء",
    setting="head office · the only way to work out whether a date is "
            "possible",
    settingAr="المكتب الرئيسي · الطريقة الوحيدة لمعرفة هل التاريخ ممكن",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The direction he says never to count in",
          "الاتجاه الذي يقول ألا تعدّ فيه أبداً", "no_edit"),
         ("The four steps, and the days each one takes",
          "الخطوات الأربع وأيام كل منها", "agenda"),
         ("The total, in working days",
          "المجموع بأيام العمل", "calendar2"),
         ("The sentence that tells you to stop",
          "الجملة التي تقول لك توقف", "flag_alert")],
        "Six working days, counted backwards from the date that matters. "
        "Count them forwards and you are not planning at all.",
        "ستة أيام عمل تُعدّ إلى الوراء من التاريخ الذي يهم. وإن عددتها إلى "
        "الأمام فأنت لا تخطط أصلاً."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("clearance", "getting goods through customs", "تخليص",
          "إخراج البضاعة من الجمارك", "stamp_ok"),
         ("to release", "to let the goods go", "يفرج",
          "يسمح للبضاعة بالمغادرة", "padlock_open"),
         ("an approval", "official permission inside your own company",
          "موافقة", "إذن رسمي داخل شركتك", "approve"),
         ("a working day", "a day the offices are open", "يوم عمل",
          "يوم تكون فيه المكاتب مفتوحة", "calendar2"),
         ("a deadline", "the last day something can be done",
          "موعد نهائي", "آخر يوم يمكن إنجاز الأمر فيه", "due_date")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "Counting forwards tells you when things might be ready. Counting "
        "backwards tells you whether to start at all — and sometimes the "
        "answer is that you should have started last week.",
        "العدّ إلى الأمام يخبرك متى قد تجهز الأمور. أما العدّ إلى الوراء "
        "فيخبرك هل تبدأ أصلاً — وأحياناً يكون الجواب أنه كان عليك أن تبدأ "
        "الأسبوع الماضي.",
        "history_good"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("Which direction does Karim say never to count in?",
          "في أي اتجاه يقول كريم ألا تعدّ أبداً؟"),
         ("How many days is clearance, and how many is the transfer?",
          "كم يوماً التخليص، وكم الحوالة؟"),
         ("What two things take one day each?",
          "ما الأمران اللذان يستغرق كل منهما يوماً؟"),
         ("How many working days is the whole thing?",
          "كم يوم عمل في المجموع؟"),
         ("What does he say you are doing if the date has already passed?",
          "ماذا يقول إنك تفعله إن كان التاريخ قد مضى؟")]),
    discussion=common.talk(
        "Take a deadline you are working to now. Count backwards out loud, "
        "step by step. Is it still possible?",
        "خذ موعداً تعمل من أجله الآن. عُدّ إلى الوراء بصوت مسموع خطوة خطوة. "
        "هل ما زال ممكناً؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u4a3")
