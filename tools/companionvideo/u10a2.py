# -*- coding: utf-8 -*-
"""Companion Unit 10, Listening 2 — Audio 2: A year in four minutes."""
import common
from common import cue

SPK = {
    "tarek": common.person("tarek", "the board room", "staff_room", "left",
                           placeAr="قاعة مجلس الإدارة"),
    "member": common.guest(
        "The board member", "Al-Hasan Holding Group", "مجموعة الحسن القابضة",
        "mansour", "en-US-RogerNeural", "the board room", "staff_room",
        "right", color="#8a8f9c", placeAr="قاعة مجلس الإدارة"),
}

D = [
    ("tarek", "Four minutes. Three figures up, two down, one decision.",
     "أربع دقائق: ثلاثة أرقام صاعدة واثنان هابطان وقرار واحد.", "neutral",
     [cue("Four", "countdown", "4 minutes · 3 up · 2 down · 1 decision",
          tone="key")]),
    ("member", "Start with the good news.",
     "ابدأ بالأخبار الجيدة.", "neutral",
     [cue("good", "question", "the good news first")]),
    ("tarek", "Turnover rose fourteen per cent, from 41 million to 47.",
     "ارتفعت العوائد أربعة عشر بالمئة، من واحد وأربعين مليوناً إلى سبعة "
     "وأربعين.", "neutral",
     [cue("from", "growth_arrow", "FROM 41 TO 47 · the two ends",
          tone="key", term=True)]),
    ("member", "And volumes?",
     "والكميات؟", "neutral",
     [cue("volumes", "crate", "and volumes?")]),
    ("tarek", "Cement volumes rose sharply, by nineteen per cent. New trade "
     "customers rose from 60 to 74.",
     "ارتفعت كميات الإسمنت بحدة، بنسبة تسعة عشر بالمئة. وارتفع الزبائن "
     "التجاريون الجدد من ستين إلى أربعة وسبعين.", "neutral",
     [cue("sharply", "cement", "rose SHARPLY · BY 19%", tone="key"),
      cue("customers", "users_group", "60 → 74 customers", tone="good")]),
    ("member", "That is three. Now the two down.",
     "هذه ثلاثة. والآن الهابطان.", "neutral",
     [cue("two", "question", "now the two down")]),
    ("tarek", "Profit fell by three per cent. Margin per tonne fell from "
     "nine dollars twenty to eight dollars forty.",
     "انخفض الربح ثلاثة بالمئة. وانخفض الهامش للطن الواحد من تسعة دولارات "
     "وعشرين سنتاً إلى ثمانية دولارات وأربعين.", "concerned",
     [cue("fell", "profit_loss", "profit fell BY 3%", tone="bad"),
      cue("margin", "price_gap", "9.20 → 8.40 a tonne", tone="bad")]),
    ("member", "A slight fall or a sharp one?",
     "هبوط طفيف أم حاد؟", "neutral",
     [cue("slight", "question", "slight or sharp?", tone="key")]),
    ("tarek", "Slight, and steady. That is worse than sharp, because nobody "
     "notices a slight fall.",
     "طفيف ومطّرد. وذلك أسوأ من الحاد، لأن أحداً لا يلاحظ هبوطاً طفيفاً.",
     "concerned",
     [cue("steady", "clock_late", "slight + steady = invisible",
          tone="key")]),
    ("member", "And steel?",
     "والحديد؟", "neutral",
     [cue("steel", "steel", "and steel?")]),
    ("tarek", "Flat. Not down, not up. Flat for four quarters.",
     "ثابت. لا هابط ولا صاعد. ثابت أربعة أرباع.", "neutral",
     [cue("Flat", "net_balance", "flat for four quarters", tone="warn")]),
    ("member", "So the decision?",
     "والقرار إذاً؟", "neutral",
     [cue("decision", "question", "so the decision?")]),
    ("tarek", "Margin goes on the monthly report, beside sales, from this "
     "month. One column.",
     "ينتقل الهامش إلى التقرير الشهري إلى جانب المبيعات، من هذا الشهر. عمود "
     "واحد.", "neutral",
     [cue("column", "ledger", "one column, from this month", tone="good")]),
    ("member", "That is a small decision for a bad year.",
     "هذا قرار صغير لعام سيئ.", "concerned",
     [cue("small", "variance", "a small decision?", tone="key")]),
    ("tarek", "It is. The bad year was made of small things that nobody "
     "could see.",
     "صحيح. فالعام السيئ تكوّن من أمور صغيرة لم يستطع أحد رؤيتها.", "warm",
     [cue("small", "inspect", "small things, unseen", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[10], number="Listening 2 · Audio 2",
    mode="meeting",
    title="A year in four minutes",
    titleAr="عام في أربع دقائق",
    setting="the board room · three figures up, two down, one decision",
    settingAr="قاعة مجلس الإدارة · ثلاثة أرقام صاعدة واثنان هابطان وقرار واحد",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Turnover: the two ends, not the change",
          "العوائد: الطرفان لا التغيّر", "growth_arrow"),
         ("Margin per tonne, in dollars and cents",
          "الهامش للطن الواحد بالدولار والسنت", "price_gap"),
         ("Why slight and steady is worse than sharp",
          "لماذا الطفيف المطّرد أسوأ من الحاد", "clock_late"),
         ("The one decision, and why it is small",
          "القرار الواحد ولماذا هو صغير", "ledger")],
        "A whole year in four minutes: three figures up, two down, and one "
        "column added to a report.",
        "عام كامل في أربع دقائق: ثلاثة أرقام صاعدة واثنان هابطان وعمود واحد "
        "يُضاف إلى تقرير."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("turnover", "the total value of everything we sold", "عوائد",
          "القيمة الإجمالية لكل ما بعناه", "cashflow"),
         ("a quarter", "three months of a financial year", "ربع سنة",
          "ثلاثة أشهر من السنة المالية", "calendar_q"),
         ("sharply", "quickly and by a lot", "بحدة",
          "بسرعة وبمقدار كبير", "growth_arrow"),
         ("slightly", "by only a little", "قليلاً",
          "بمقدار ضئيل", "variance"),
         ("steady", "going on at the same speed", "مطّرد",
          "مستمر بالسرعة نفسها", "clock_late")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A sharp fall gets a meeting. A slight, steady fall gets a whole "
        "year, because nobody notices it until the year is over.",
        "الهبوط الحاد يحصل على اجتماع، أما الهبوط الطفيف المطّرد فيحصل على عام "
        "كامل، لأن أحداً لا يلاحظه حتى ينتهي العام.",
        "clock_late"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What were the three figures that rose?",
          "ما الأرقام الثلاثة التي ارتفعت؟"),
         ("What were the two that fell, and by how much?",
          "ما الرقمان اللذان انخفضا وبكم؟"),
         ("Why is a slight, steady fall worse than a sharp one?",
          "لماذا الهبوط الطفيف المطّرد أسوأ من الحاد؟"),
         ("What did steel do for four quarters?",
          "ماذا فعل الحديد طوال أربعة أرباع؟"),
         ("What is the one decision?", "ما القرار الواحد؟")]),
    discussion=common.talk(
        "The board member calls it a small decision for a bad year. Was he "
        "right, or is a reporting change the biggest thing they could have "
        "done?",
        "يسمّيه عضو المجلس قراراً صغيراً لعام سيئ. فهل كان محقاً، أم إن تغيير "
        "التقرير أكبر ما كان يمكنهم فعله؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u10a2")
