# -*- coding: utf-8 -*-
"""Companion Unit 10, Listening 1 — Audio 1: Sales are up, so why is profit down?"""
import common
from common import cue

SPK = {
    "lina": common.person("lina", "head office, Damascus",
                          "practice_office", "left",
                          placeAr="الإدارة العامة، دمشق"),
    "adnan": common.person("adnan", "head office, Damascus",
                           "practice_office", "right",
                           placeAr="الإدارة العامة، دمشق"),
}

D = [
    ("lina", "Two charts. Sales on the left, margin on the right.",
     "رسمان بيانيان: المبيعات يساراً والهامش يميناً.", "neutral",
     [cue("charts", "profit_loss", "two charts, side by side",
          tone="key")]),
    ("adnan", "Sales are up fourteen per cent.",
     "المبيعات مرتفعة أربعة عشر بالمئة.", "neutral",
     [cue("fourteen", "growth_arrow", "sales +14%", tone="good")]),
    ("lina", "They are. Now look at the right-hand chart.",
     "نعم. والآن انظر إلى الرسم الأيمن.", "neutral",
     [cue("right", "question", "now the other chart")]),
    ("adnan", "Margin is down three. Which product did that?",
     "الهامش منخفض ثلاثة. أي منتج فعل ذلك؟", "concerned",
     [cue("down", "price_gap", "margin −3%", tone="bad")]),
    ("lina", "Cement. Volumes rose nineteen per cent.",
     "الإسمنت. ارتفعت الكميات تسعة عشر بالمئة.", "neutral",
     [cue("rose", "cement", "cement volumes +19%", tone="key",
          term=True)]),
    ("adnan", "And steel?",
     "والحديد؟", "neutral",
     [cue("steel", "steel", "and steel?")]),
    ("lina", "Steel stayed flat. It carries three times the margin of "
     "cement.",
     "بقي الحديد ثابتاً. وهو يحمل ثلاثة أضعاف هامش الإسمنت.", "neutral",
     [cue("flat", "net_balance", "steel stayed FLAT", tone="key",
          term=True),
      cue("three", "scale_fair", "3× the margin", tone="key")]),
    ("adnan", "So we sold more of the cheap one. Who decided that?",
     "إذاً بعنا أكثر من الرخيص. من قرر ذلك؟", "concerned",
     [cue("decided", "question", "who decided?", tone="key")]),
    ("lina", "Nobody. There was no decision anywhere in the year.",
     "لا أحد. لم يكن هناك قرار في العام كله.", "neutral",
     [cue("Nobody", "no_name", "no decision anywhere", tone="bad")]),
    ("adnan", "Then how did it happen?",
     "إذاً كيف حدث؟", "neutral",
     [cue("how", "question", "then how?")]),
    ("lina", "One order at a time. Cement is the easy sale, so it is the one "
     "people make.",
     "طلبية تلو الأخرى. فالإسمنت هو البيع السهل، ولذلك هو ما يبيعه الناس.",
     "neutral",
     [cue("easy", "shop", "the easy sale wins by default", tone="key")]),
    ("adnan", "Which month did the gap open?",
     "في أي شهر انفتحت الفجوة؟", "neutral",
     [cue("month", "calendar2", "which month?")]),
    ("lina", "March. It widened slightly every month after that.",
     "آذار. واتسعت قليلاً كل شهر بعده.", "concerned",
     [cue("slightly", "variance", "slightly, every month", tone="bad")]),
    ("adnan", "Did anybody raise it in March?",
     "هل أثارها أحد في آذار؟", "neutral",
     [cue("raise", "question", "did anybody raise it?")]),
    ("lina", "Nobody could. The two figures were on different reports.",
     "لم يستطع أحد. فالرقمان كانا على تقريرين مختلفين.", "concerned",
     [cue("different", "two_docs", "two figures, two reports", tone="bad")]),
    ("adnan", "And now?",
     "والآن؟", "neutral",
     [cue("now", "question", "and now?")]),
    ("lina", "One report, two columns, side by side. From this month.",
     "تقرير واحد وعمودان جنباً إلى جنب، من هذا الشهر.", "neutral",
     [cue("columns", "ledger", "one report, two columns", tone="good")]),
    ("adnan", "What will that change?",
     "وماذا سيغيّر ذلك؟", "neutral",
     [cue("change", "question", "what will it change?")]),
    ("lina", "Nothing on its own. It will stop people being able to not "
     "notice, and that is usually enough.",
     "لا شيء بذاته. لكنه سيمنع الناس من القدرة على عدم الملاحظة، وهذا كافٍ "
     "عادةً.", "warm",
     [cue("notice", "inspect", "it removes the option of not noticing",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[10], number="Listening 1 · Audio 1",
    mode="inPerson",
    title="Sales are up, so why is profit down?",
    titleAr="المبيعات مرتفعة، فلماذا الربح منخفض؟",
    setting="head office in January · two charts, and a year nobody decided "
            "on",
    settingAr="الإدارة العامة في كانون الثاني · رسمان بيانيان وعام لم يقرره "
              "أحد",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Two numbers that move in opposite directions",
          "رقمان يتحركان في اتجاهين متعاكسين", "profit_loss"),
         ("Which product rose, and which stayed flat",
          "أي منتج ارتفع وأيها بقي ثابتاً", "cement"),
         ("Who made the decision",
          "من اتخذ القرار", "no_name"),
         ("Why nobody could see it in March",
          "لماذا لم يستطع أحد رؤيتها في آذار", "two_docs")],
        "Sales up fourteen, profit down three, and no decision anywhere in "
        "the year that caused it.",
        "المبيعات مرتفعة أربعة عشر والربح منخفض ثلاثة، ولا قرار في العام كله "
        "تسبب في ذلك."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a margin", "what is left between cost and price", "هامش",
          "ما يتبقى بين الكلفة والسعر", "price_gap"),
         ("volumes", "how much was sold, in tonnes or units", "كميات",
          "كم بيع بالأطنان أو بالوحدات", "crate"),
         ("to stay flat", "not to change at all", "يبقى ثابتاً",
          "لا يتغير إطلاقاً", "net_balance"),
         ("a gap", "the space between two lines on a chart", "فجوة",
          "المسافة بين خطين في رسم بياني", "variance"),
         ("to raise", "to bring a matter up for discussion", "يثير",
          "يطرح أمراً للنقاش", "question")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Nobody chose the bad year. It was chosen one easy order at a time, "
        "because the two numbers that mattered were never on the same page.",
        "لم يختر أحد العام السيئ، بل اختير طلبية سهلة تلو الأخرى، لأن الرقمين "
        "المهمين لم يجتمعا في صفحة واحدة قط.",
        "ledger"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What happened to sales, and what happened to margin?",
          "ماذا حدث للمبيعات وماذا حدث للهامش؟"),
         ("Which product rose, and by how much?",
          "أي منتج ارتفع وبكم؟"),
         ("What did steel do, and why does that matter?",
          "ماذا فعل الحديد ولماذا يهم ذلك؟"),
         ("Who decided to sell more cement?",
          "من قرر بيع إسمنت أكثر؟"),
         ("What is changing from this month, and what will it change?",
          "ما الذي يتغير من هذا الشهر، وماذا سيغيّر؟")]),
    discussion=common.talk(
        "Lina says the new column will stop people being able to not notice. "
        "Is that enough on its own, or does something else have to change?",
        "تقول لينا إن العمود الجديد سيمنع الناس من القدرة على عدم الملاحظة. "
        "فهل يكفي ذلك وحده أم يجب أن يتغير شيء آخر؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u10a1")
