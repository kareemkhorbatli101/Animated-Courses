# -*- coding: utf-8 -*-
"""Companion Unit 10, Listening 4 — Audio 4: Two pages or one."""
import common
from common import cue

SPK = {
    "adnan": common.person("adnan", "head office, Damascus",
                           "practice_office", "left",
                           placeAr="الإدارة العامة، دمشق"),
    "mgr": common.guest(
        "The Altintash manager", "Altintash, Damascus", "ألتنتاش، دمشق",
        "fadi", "en-US-SteffanNeural", "head office, Damascus",
        "practice_office", "right", color="#5f8f6f",
        placeAr="الإدارة العامة، دمشق"),
}

D = [
    ("adnan", "Two pages. Make it one, and answer three numbers.",
     "صفحتان. اجعلها واحدة وأجب عن ثلاثة أرقام.", "neutral",
     [cue("three", "agenda", "one page, three numbers", tone="key")]),
    ("mgr", "Which three?",
     "أي ثلاثة؟", "neutral",
     [cue("Which", "question", "which three?")]),
    ("adnan", "What it costs. What it earns. What happens if we do nothing.",
     "ماذا يكلّف. وماذا يُدرّ. وماذا يحدث إن لم نفعل شيئاً.", "neutral",
     [cue("costs", "money_ready", "1 · what it costs", tone="key"),
      cue("earns", "growth_arrow", "2 · what it earns", tone="key"),
      cue("nothing", "freeze", "3 · what if we do nothing", tone="key")]),
    ("mgr", "The first two are in here already.",
     "الأولان موجودان هنا أصلاً.", "neutral",
     [cue("already", "approve", "two of three, he says")]),
    ("adnan", "The second one is not. Forty per cent of your forecast moves "
     "from Homs.",
     "الثاني ليس موجوداً. فأربعون بالمئة من توقعك تنتقل من حمص.", "concerned",
     [cue("forty", "swap", "40% just moves from Homs", tone="bad")]),
    ("mgr", "That is fair. And the third?",
     "هذا منصف. والثالث؟", "neutral",
     [cue("third", "question", "and the third?")]),
    ("adnan", "The third is missing, and it is the one that would have won "
     "it. Two competitors opened in Hama this year.",
     "الثالث مفقود، وهو الذي كان سيكسبها. فقد افتتح منافسان في حماة هذا "
     "العام.", "neutral",
     [cue("competitors", "flag_alert", "two competitors in Hama",
          tone="key")]),
    ("mgr", "We lost fourteen hundred tonnes there.",
     "خسرنا ألفاً وأربعمئة طن هناك.", "concerned",
     [cue("lost", "variance", "−1,400 tonnes", tone="bad")]),
    ("adnan", "Then put that on the page. Doing nothing is not standing "
     "still.",
     "إذاً ضع ذلك في الصفحة. فعدم الفعل ليس وقوفاً في المكان.", "neutral",
     [cue("nothing", "write_off", "doing nothing is not standing still",
          tone="key", term=True)]),
    ("mgr", "One page, smaller forecast.",
     "صفحة واحدة وتوقع أصغر.", "neutral",
     [cue("smaller", "scale_fair", "one page · a smaller forecast",
          tone="good")]),
    ("adnan", "Approved, with a review after four quarters.",
     "موافَق عليه، مع مراجعة بعد أربعة أرباع.", "warm",
     [cue("review", "calendar_q", "approved · review in 4 quarters",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[10], number="Listening 4 · Audio 4",
    mode="inPerson",
    title="Two pages or one",
    titleAr="صفحتان أم واحدة",
    setting="head office · a proposal sent back, and approved smaller",
    settingAr="الإدارة العامة · اقتراح يُعاد ويُقرّ أصغر",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The three numbers every proposal must answer",
          "الأرقام الثلاثة التي يجب أن يجيبها كل اقتراح", "agenda"),
         ("Why the second number was wrong",
          "لماذا كان الرقم الثاني خاطئاً", "swap"),
         ("The missing number that would have won it",
          "الرقم المفقود الذي كان سيكسبها", "flag_alert"),
         ("What was finally approved",
          "ما الذي أُقرّ في النهاية", "calendar_q")],
        "The proposal was two pages long and still missing the one argument "
        "that would have carried it.",
        "كان الاقتراح في صفحتين وكان ينقصه مع ذلك الحجة الوحيدة التي كانت "
        "ستحمله."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a proposal", "a written argument for doing something new",
          "اقتراح", "حجة مكتوبة لفعل شيء جديد", "contract"),
         ("a forecast", "what we expect the figures to be", "توقع",
          "ما نتوقع أن تكون عليه الأرقام", "growth_arrow"),
         ("a competitor", "another company selling the same thing",
          "منافس", "شركة أخرى تبيع الشيء نفسه", "flag_alert"),
         ("net of", "after taking something away", "صافياً بعد",
          "بعد حسم شيء", "deduct"),
         ("to approve", "to agree officially", "يقرّ",
          "يوافق رسمياً", "approve")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A proposal answers three numbers: what it costs, what it truly "
        "earns net of what simply moves, and what it costs to do nothing. "
        "The third is the one that wins.",
        "الاقتراح يجيب ثلاثة أرقام: ماذا يكلّف، وماذا يُدرّ فعلاً بعد حسم ما "
        "ينتقل فحسب، وماذا تكلّف اللافعل. والثالث هو من يكسب.",
        "agenda"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What are the three numbers Mr. Adnan asks for?",
          "ما الأرقام الثلاثة التي يطلبها السيد عدنان؟"),
         ("Why was the second number wrong?",
          "لماذا كان الرقم الثاني خاطئاً؟"),
         ("What is happening in Hama?", "ماذا يحدث في حماة؟"),
         ("How many tonnes were lost there?",
          "كم طناً خُسر هناك؟"),
         ("What was approved, and with what condition?",
          "ما الذي أُقرّ وبأي شرط؟")]),
    discussion=common.talk(
        "Mr. Adnan says doing nothing is not standing still. Name one place "
        "at your work where doing nothing is already costing something.",
        "يقول السيد عدنان إن عدم الفعل ليس وقوفاً في المكان. اذكر موضعاً في "
        "عملك يكلّف فيه عدم الفعل شيئاً أصلاً."),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u10a4")
