# -*- coding: utf-8 -*-
"""Companion Unit 10, Grammar — describing figures, and the whole course."""
import common
from common import teach

Q = common.blocks([
    (teach("ROSE and FELL are the plain words for figures. Use the past "
           "simple for a finished year.",
           "rose و fell هما الكلمتان البسيطتان للأرقام، واستخدم الماضي "
           "البسيط لعام منتهٍ.",
           icon="growth_arrow",
           note="Turnover rose. Profit fell. Steel stayed flat.",
           noteAr="ارتفعت العوائد. وانخفض الربح. وبقي الحديد ثابتاً."),
     "Which is right for a year that has ended?",
     "أيها صحيح لعام انتهى؟",
     ["Turnover has risen fourteen per cent.",
      "Turnover rose fourteen per cent."],
     1, 4,
     "A finished year takes the past simple.",
     "العام المنتهي يأخذ الماضي البسيط.",
     "calendar_q", True),

    (teach("BY gives the SIZE of the change. FROM and TO give the TWO ENDS.",
           "by تعطي مقدار التغيّر، و from و to تعطيان الطرفين.",
           icon="exchange",
           note="rose by 14 per cent · rose from 41 million to 47",
           noteAr="ارتفعت بـ١٤٪ · ارتفعت من ٤١ مليوناً إلى ٤٧"),
     "Find the mistake.",
     "جد الخطأ.",
     ["It rose from 41 million to 47 million.",
      "It rose by 41 million to 47 million."],
     1, 5,
     "Never mix BY with FROM and TO. One or the other.",
     "لا تخلط by مع from و to أبداً. إحداهما لا كلتاهما.",
     "no_edit", True),

    (None,
     "Complete: “Margin per tonne fell ____ 9.20 ____ 8.40.”",
     "أكمل: «انخفض الهامش للطن ____ ٩٫٢٠ ____ ٨٫٤٠.»",
     ["by / by", "from / to"], 1, 4,
     "Two ends, so FROM and TO.",
     "طرفان، إذاً from و to.",
     "price_gap", True),

    (teach("A SHARP rise is big and quick. A SLIGHT fall is small. A STEADY "
           "rise keeps the same speed.",
           "الارتفاع الحاد كبير وسريع، والهبوط الطفيف صغير، والارتفاع "
           "المطّرد يحافظ على السرعة نفسها.",
           icon="variance",
           note="a sharp rise · it rose sharply",
           noteAr="ارتفاع حاد · ارتفع بحدة"),
     "Which pair is correct?",
     "أي زوج صحيح؟",
     ["a sharply rise / it rose sharp",
      "a sharp rise / it rose sharply"],
     1, 4,
     "The adjective goes before the noun; the adverb goes after the verb.",
     "الصفة قبل الاسم، والحال بعد الفعل.",
     "match_docs", True),

    (None,
     "Which fall is the most dangerous for a business?",
     "أي هبوط هو الأخطر على شركة؟",
     ["a sharp fall in one month", "a slight, steady fall every month"],
     1, 5,
     "A sharp fall gets a meeting. A slight one gets a whole year.",
     "الهبوط الحاد يحصل على اجتماع، والطفيف يحصل على عام كامل.",
     "clock_late", True),

    (teach("STAYED FLAT and LEVELLED OFF mean no change. Flat is not the "
           "same as safe.",
           "stayed flat و levelled off تعنيان لا تغيير، والثبات ليس كالأمان.",
           icon="net_balance",
           note="Steel stayed flat for four quarters.",
           noteAr="بقي الحديد ثابتاً أربعة أرباع."),
     "Steel stayed flat while cement rose nineteen per cent. What does that "
     "mean for margin?",
     "بقي الحديد ثابتاً بينما ارتفع الإسمنت تسعة عشر بالمئة. ماذا يعني ذلك "
     "للهامش؟",
     ["Nothing; flat is neutral.",
      "Margin falls, because the mix moved to the cheaper product."],
     1, 5,
     "Flat in a growing year means losing share of your own sales.",
     "الثبات في عام نامٍ يعني خسارة حصة من مبيعاتك أنت.",
     "price_gap", True),

    (teach("RAISE takes an object. RISE does not. This is the mistake "
           "everybody makes.",
           "raise تأخذ مفعولاً به، و rise لا تأخذ. وهذا الخطأ الذي يقع فيه "
           "الجميع.",
           icon="no_edit",
           note="We raised the price. · The price rose.",
           noteAr="رفعنا السعر. · ارتفع السعر."),
     "Which is right?",
     "أيها صحيح؟",
     ["The price raised in March.", "The price rose in March."],
     1, 4,
     "RISE never takes an object. Somebody must RAISE something.",
     "rise لا تأخذ مفعولاً أبداً، وراء raise لا بد من فاعل يرفع شيئاً.",
     "price_tag", True),

    (None,
     "And: “Did anybody ____ it in March?”",
     "و: «هل ____ أحد الأمر في آذار؟»",
     ["rise", "raise"], 1, 4,
     "RAISE a matter: there is an object, so it is raise.",
     "raise a matter: هناك مفعول، إذاً raise.",
     "question", True),

    (teach("Now the course in one line. Each unit gave you one tool.",
           "والآن المنهج في سطر واحد: كل وحدة أعطتك أداة.",
           icon="agenda",
           note="present perfect · must · if · will · passive · who/which · "
                "reported · should · past continuous · figures",
           noteAr="مضارع تام · must · if · will · مجهول · who/which · منقول "
                  "· should · ماضٍ مستمر · أرقام"),
     "Which unit gave you the passive?",
     "أي وحدة أعطتك المبني للمجهول؟",
     ["Unit 5", "Unit 7"], 0, 5,
     "Unit 5, with the container that was stopped at the gate.",
     "الوحدة الخامسة، مع الحاوية التي أُوقفت عند البوابة.",
     "crate", True),

    (None,
     "And which gave you say, tell and ask?",
     "وأيها أعطتك say و tell و ask؟",
     ["Unit 6", "Unit 7"], 1, 5,
     "Unit 7, with four messages at a shop counter.",
     "الوحدة السابعة، مع أربع رسائل عند شباك متجر.",
     "reminder", True),

    (teach("One habit from all ten units: put the two numbers that matter "
           "on the same page.",
           "عادة واحدة من الوحدات العشر: ضع الرقمين المهمين في الصفحة نفسها.",
           icon="ledger",
           note="sales and margin · ordered and received · sent and cleared",
           noteAr="المبيعات والهامش · المطلوب والمستلم · المُرسل والمُحصَّل"),
     "Why does putting two figures side by side change behaviour?",
     "لماذا يغيّر وضع رقمين جنباً إلى جنب السلوك؟",
     ["Because it removes the option of not noticing.",
      "Because it saves paper."],
     0, 5,
     "Nobody chose the bad year. They simply could not see it.",
     "لم يختر أحد العام السيئ، بل لم يستطيعوا رؤيته فحسب.",
     "inspect", True),

    (teach("Last question of the course.",
           "آخر سؤال في المنهج.",
           icon="thanks",
           note="costs · earns · what happens if we do nothing",
           noteAr="الكلفة · العائد · وماذا يحدث إن لم نفعل شيئاً"),
     "Which of the three proposal numbers is most often missing?",
     "أي من أرقام الاقتراح الثلاثة يغيب غالباً؟",
     ["what it costs", "what happens if we do nothing"],
     1, 5,
     "And it is the one that wins the argument. Doing nothing is not "
     "standing still.",
     "وهو من يكسب الجدال. فعدم الفعل ليس وقوفاً في المكان.",
     "write_off", True),
])

LESSON = common.quiz(
    unit=common.UNIT[10], number="Grammar",
    title="Describing figures — and the whole course",
    titleAr="وصف الأرقام — والمنهج كله",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("ROSE, FELL and STAYED FLAT",
          "rose و fell و stayed flat", "growth_arrow"),
         ("BY for the change, FROM and TO for the ends",
          "by للتغيّر و from و to للطرفين", "exchange"),
         ("Sharp, slight and steady — and which is worst",
          "الحاد والطفيف والمطّرد وأيها الأسوأ", "variance"),
         ("RAISE and RISE, and the whole course in one page",
          "raise و rise والمنهج كله في صفحة", "agenda")],
        "The last grammar of the course is the simplest, and it is the one "
        "that gets written in front of a board.",
        "آخر قواعد المنهج أبسطها، وهي التي تُكتب أمام مجلس إدارة."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("a trend", "the direction something has been moving in", "اتجاه",
          "الاتجاه الذي يتحرك فيه الشيء", "growth_arrow"),
         ("to rise", "to go up", "يرتفع", "يصعد", "growth_arrow"),
         ("to fall", "to go down", "ينخفض", "يهبط", "profit_loss"),
         ("a figure", "a number in a report", "رقم",
          "عدد في تقرير", "ledger"),
         ("to compare", "to put two things side by side", "يقارن",
          "يضع شيئين جنباً إلى جنب", "match_docs")]),
    quiz=Q,
    takeaway=common.takeaway(
        "BY for the size, FROM and TO for the ends, and never both. RAISE "
        "takes an object, RISE does not. And a slight, steady fall is the "
        "most expensive shape a chart can have.",
        "by للمقدار، و from و to للطرفين، ولا تجمع بينهما. و raise تأخذ "
        "مفعولاً و rise لا. والهبوط الطفيف المطّرد أغلى شكل يمكن أن يأخذه رسم "
        "بياني.",
        "ledger"),
    discussion=common.talk(
        "Describe last year at your own work in four sentences: one rise, "
        "one fall, one thing that stayed flat, and one decision.",
        "صف العام الماضي في عملك بأربع جمل: ارتفاع وانخفاض وأمر بقي ثابتاً "
        "وقرار واحد.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u10gram")
