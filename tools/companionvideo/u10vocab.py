# -*- coding: utf-8 -*-
"""Companion Unit 10, Vocabulary practice — figures, trends and proposals."""
import common
from common import teach

Q = common.blocks([
    (teach("TURNOVER is the total value of everything we sold. A MARGIN is "
           "what is left between cost and price.",
           "العوائد هي القيمة الإجمالية لكل ما بعناه، والهامش ما يتبقى بين "
           "الكلفة والسعر.",
           icon="cashflow",
           note="47 million turnover · 8.40 margin a tonne",
           noteAr="٤٧ مليوناً عوائد · ٨٫٤٠ هامش للطن"),
     "Which number tells you whether the year was good?",
     "أي رقم يخبرك هل كان العام جيداً؟",
     ["turnover", "margin"], 1, 5,
     "Turnover tells you how busy you were. Margin tells you whether it was "
     "worth it.",
     "العوائد تخبرك كم كنت مشغولاً، والهامش يخبرك هل استحق الأمر.",
     "price_gap", True),

    (teach("A TREND is the direction something has been moving in. One "
           "month is not a trend.",
           "الاتجاه هو الوجهة التي يتحرك فيها الشيء، وشهر واحد ليس اتجاهاً.",
           icon="growth_arrow",
           note="it widened slightly every month after March",
           noteAr="اتسعت قليلاً كل شهر بعد آذار"),
     "Margin fell a little in March, and a little every month after. That "
     "is…",
     "انخفض الهامش قليلاً في آذار وقليلاً كل شهر بعده. هذا…",
     ["noise", "a trend"], 1, 4,
     "Nine months in the same direction is a trend, however small each step "
     "was.",
     "تسعة أشهر في الاتجاه نفسه اتجاه، مهما كانت كل خطوة صغيرة.",
     "variance", True),

    (teach("A FORECAST is what we expect the figures to be. It is not a "
           "promise, and it must be net.",
           "التوقع ما نتوقع أن تكون عليه الأرقام، وليس وعداً، ويجب أن يكون "
           "صافياً.",
           icon="calendar_q",
           note="9,000 tonnes, net of the 40 per cent that moves from Homs",
           noteAr="٩٠٠٠ طن، صافية بعد حسم ٤٠٪ تنتقل من حمص"),
     "A new depot would sell 9,000 tonnes, but 40 per cent of them would "
     "have been sold anyway. The honest forecast is…",
     "مستودع جديد سيبيع ٩٠٠٠ طن، لكن ٤٠٪ منها كانت ستُباع على أي حال. التوقع "
     "الصادق هو…",
     ["9,000 tonnes", "5,400 tonnes of new business"], 1, 5,
     "Business that simply moves between your own branches is not new.",
     "ما ينتقل بين فروعك أنت ليس جديداً.",
     "swap", True),

    (teach("A PROPOSAL is a written argument for doing something new. It "
           "answers three numbers.",
           "الاقتراح حجة مكتوبة لفعل شيء جديد، ويجيب ثلاثة أرقام.",
           icon="contract",
           note="what it costs · what it earns · what doing nothing costs",
           noteAr="ماذا يكلّف · ماذا يُدرّ · وماذا يكلّف اللافعل"),
     "Which number is most often missing from a proposal?",
     "أي رقم يغيب غالباً عن الاقتراح؟",
     ["what it costs", "what happens if we do nothing"], 1, 5,
     "And it is the one that wins the argument.",
     "وهو من يكسب الجدال.",
     "write_off", True),

    (teach("To RECOMMEND is to say what you think should be done. Say it in "
           "one sentence, at the end.",
           "to recommend أن تقول ما ترى أنه ينبغي فعله، وقله في جملة واحدة "
           "في النهاية.",
           icon="approve",
           note="Approve the depot on a smaller forecast, with a review "
                "after four quarters.",
           noteAr="أقرّوا المستودع بتوقع أصغر، مع مراجعة بعد أربعة أرباع."),
     "Which recommendation is easiest to approve?",
     "أي توصية أسهل إقراراً؟",
     ["We recommend the board considers a depot at Hama.",
      "Approve the depot on a smaller forecast, with a review after four "
      "quarters."],
     1, 5,
     "The second tells the board exactly what to say yes to.",
     "الثانية تخبر المجلس بالضبط بماذا يقول نعم.",
     "handshake", True),

    (teach("A BRANCH here is a new shop, depot or office. Each one costs "
           "money in year one and less after that.",
           "الفرع هنا متجر أو مستودع أو مكتب جديد، ويكلّف كل منها مالاً في "
           "العام الأول وأقل بعده.",
           icon="shop",
           note="118,000 in year one, 74,000 a year after",
           noteAr="١١٨٠٠٠ في العام الأول و٧٤٠٠٠ سنوياً بعده"),
     "Why give both figures?",
     "لماذا تعطي الرقمين؟",
     ["Because the first year is not what the branch really costs.",
      "To make the total look smaller."],
     0, 5,
     "Fitting-out happens once. The board needs to see the ongoing number "
     "too.",
     "التجهيز يحدث مرة واحدة، والمجلس يحتاج رؤية الرقم المستمر أيضاً.",
     "money_part", True),

    (teach("To COMPARE is to put two things side by side. That is the whole "
           "method of this unit.",
           "to compare وضع شيئين جنباً إلى جنب، وهذه طريقة هذه الوحدة كلها.",
           icon="match_docs",
           note="sales beside margin, in one report",
           noteAr="المبيعات إلى جانب الهامش في تقرير واحد"),
     "Why were the two figures invisible last year?",
     "لماذا كان الرقمان غير مرئيين العام الماضي؟",
     ["Because nobody was looking.",
      "Because they were printed on two different reports."],
     1, 5,
     "People were looking. They were looking at one page each.",
     "كان الناس ينظرون، لكن كل واحد ينظر إلى صفحة.",
     "two_docs", True),

    (teach("SHARP, SLIGHT and STEADY describe how a figure moved.",
           "sharp و slight و steady تصف كيف تحرك الرقم.",
           icon="variance",
           note="sharp = fast and big · slight = small · steady = same "
                "speed",
           noteAr="حاد = سريع وكبير · طفيف = صغير · مطّرد = بالسرعة نفسها"),
     "Which fall is hardest to notice?",
     "أي هبوط أصعب ملاحظة؟",
     ["a sharp fall", "a slight, steady fall"], 1, 4,
     "Nobody notices eighty cents a tonne until the year is counted.",
     "لا أحد يلاحظ ثمانين سنتاً للطن حتى يُحسب العام.",
     "clock_late", True),

    (teach("A QUARTER is three months of a financial year. Four quarters "
           "make a review.",
           "الربع ثلاثة أشهر من السنة المالية، وأربعة أرباع تصنع مراجعة.",
           icon="calendar_q",
           note="flat for four quarters · review after four quarters",
           noteAr="ثابت أربعة أرباع · مراجعة بعد أربعة أرباع"),
     "Why attach a review to an approval?",
     "لماذا تُرفق المراجعة بالإقرار؟",
     ["Because it lets the board say yes to something reversible.",
      "Because it is traditional."],
     0, 5,
     "A decision you can unmake in a year is far easier to make today.",
     "القرار الذي يمكن نقضه بعد عام أسهل اتخاذاً اليوم بكثير.",
     "restart", True),

    (teach("Volumes and margin can move in opposite directions, and usually "
           "do.",
           "الكميات والهامش قد يتحركان في اتجاهين متعاكسين، وغالباً يفعلان.",
           icon="profit_loss",
           note="cement +19% · margin −3%",
           noteAr="إسمنت +١٩٪ · هامش −٣٪"),
     "Sales up fourteen and profit down three. The cause is…",
     "المبيعات +١٤ والربح −٣. السبب…",
     ["prices fell", "we sold more of the cheaper product"], 1, 5,
     "The mix moved. Nobody decided it; everybody made the easy sale.",
     "تغيّر المزيج. لم يقرره أحد، بل باع الجميع البيع السهل.",
     "cement", True),

    (None,
     "What would have caught it in March?",
     "ما الذي كان سيكشفها في آذار؟",
     ["a stricter target", "the two figures on one report"], 1, 5,
     "One report, two columns. It decides nothing and changes everything.",
     "تقرير واحد وعمودان: لا يقرر شيئاً ويغيّر كل شيء.",
     "ledger", True),

    (teach("The last word of the course: doing nothing is not standing "
           "still.",
           "آخر كلمة في المنهج: عدم الفعل ليس وقوفاً في المكان.",
           icon="write_off",
           note="two competitors opened · 1,400 tonnes lost",
           noteAr="افتتح منافسان · وخُسر ١٤٠٠ طن"),
     "What does that sentence mean for a proposal?",
     "ماذا تعني تلك الجملة للاقتراح؟",
     ["That refusing costs money too, and the figure can be named.",
      "That every proposal should be approved."],
     0, 5,
     "Name the cost of refusing, and the board is choosing between two "
     "numbers instead of one.",
     "سمِّ كلفة الرفض، فيصير المجلس يختار بين رقمين لا رقم واحد.",
     "scale_fair", True),
])

LESSON = common.quiz(
    unit=common.UNIT[10], number="Vocabulary practice",
    title="Figures, trends and proposals",
    titleAr="الأرقام والاتجاهات والاقتراحات",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Turnover and margin, and which one answers the question",
          "العوائد والهامش وأيهما يجيب السؤال", "cashflow"),
         ("Trends, and why one month is not one",
          "الاتجاهات ولماذا الشهر الواحد ليس اتجاهاً", "growth_arrow"),
         ("A forecast that is net, not gross",
          "توقع صافٍ لا إجمالي", "swap"),
         ("The three numbers of a proposal",
          "أرقام الاقتراح الثلاثة", "contract")],
        "The last vocabulary of the course is the vocabulary of a board "
        "room: figures, trends, and what it costs to do nothing.",
        "آخر مفردات المنهج هي مفردات قاعة مجلس الإدارة: الأرقام والاتجاهات "
        "وكلفة اللافعل."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("a trend", "the direction something has been moving in", "اتجاه",
          "الوجهة التي يتحرك فيها الشيء", "growth_arrow"),
         ("to rise", "to go up", "يرتفع", "يصعد", "growth_arrow"),
         ("to fall", "to go down", "ينخفض", "يهبط", "profit_loss"),
         ("a forecast", "what we expect the figures to be", "توقع",
          "ما نتوقع أن تكون عليه الأرقام", "calendar_q"),
         ("a proposal", "a written argument for doing something new",
          "اقتراح", "حجة مكتوبة لفعل شيء جديد", "contract"),
         ("turnover", "the total value of everything we sold", "عوائد",
          "القيمة الإجمالية لكل ما بعناه", "cashflow"),
         ("a margin", "what is left between cost and price", "هامش",
          "ما يتبقى بين الكلفة والسعر", "price_gap"),
         ("a branch", "a new shop, depot or office", "فرع",
          "متجر أو مستودع أو مكتب جديد", "shop")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Turnover says how busy you were; margin says whether it was worth "
        "it. Forecast net, not gross. And always name what doing nothing "
        "costs, because that is the number that decides.",
        "العوائد تقول كم كنت مشغولاً، والهامش يقول هل استحق الأمر. وتوقّع "
        "صافياً لا إجمالياً. وسمِّ دائماً كلفة اللافعل، فهو الرقم الذي يحسم.",
        "scale_fair"),
    discussion=common.talk(
        "Take one thing your company has not done this year. Put a number "
        "on what not doing it has cost so far.",
        "خذ أمراً لم تفعله شركتك هذا العام. وضع رقماً لما كلّفه عدم فعله حتى "
        "الآن.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u10vocab")
