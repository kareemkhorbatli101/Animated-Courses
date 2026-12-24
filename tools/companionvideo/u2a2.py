# -*- coding: utf-8 -*-
"""Companion Unit 2, Listening 2 — Audio 2: Why the rules are written down."""
import common
from common import cue

SPK = {
    "rana": common.person("rana", "head office, Damascus", "practice_office",
                          "left", placeAr="المكتب الرئيسي، دمشق"),
    "lina": common.person("lina", "head office, Damascus", "practice_office",
                          "right", placeAr="المكتب الرئيسي، دمشق"),
}

D = [
    ("rana", "Lina, can I ask you something about the supplier rules?",
     "لينا، هل يمكنني أن أسألك عن قواعد الموردين؟", "neutral",
     [cue("can", "question", "Can I …? · permission", tone="key")]),
    ("lina", "Ask.",
     "اسألي.", "warm", [cue("Ask", "approve", "permission given")]),
    ("rana", "Why are they written down? Everybody here knows them.",
     "لماذا تُكتب؟ الجميع هنا يعرفها.", "neutral",
     [cue("written", "living_doc", "why write a known rule?")]),
    ("lina", "Everybody here knows them today. That is not the same thing.",
     "الجميع هنا يعرفها اليوم. وهذا ليس الشيء نفسه.", "neutral",
     [cue("today", "calendar2", "today ≠ always", tone="key", term=True)]),
    ("rana", "Because people leave?",
     "لأن الناس يغادرون؟", "neutral",
     [cue("leave", "door_open", "people leave")]),
    ("lina", "People leave. And people get tired. A rule is a promise you "
     "make before you are tempted.",
     "الناس يغادرون. ويتعبون أيضاً. القاعدة وعد تقطعه قبل أن تُغرى.",
     "neutral",
     [cue("promise", "contract", "a promise made in advance", tone="key")]),
    ("rana", "Tempted by what?",
     "تُغرى بماذا؟", "concerned",
     [cue("Tempted", "question", "tempted by what?")]),
    ("lina", "By a good price on a bad afternoon. The depot is empty, a "
     "site is waiting, and somebody offers you a box with no papers.",
     "بسعر جيد في بعد ظهر سيّئ. المستودع فارغ، وموقع ينتظر، ويعرض عليك أحدهم "
     "صندوقاً بلا أوراق.", "concerned",
     [cue("empty", "empty_account", "empty depot · waiting site",
          tone="bad"),
      cue("papers", "no_stamp", "no papers", tone="bad")]),
    ("rana", "And the rule says no.",
     "والقاعدة تقول لا.", "neutral",
     [cue("no", "block_rule", "the rule says no")]),
    ("lina", "The rule says no, and the rule is not tired. That is its "
     "whole job.",
     "القاعدة تقول لا، والقاعدة ليست متعبة. هذا هو عملها كله.", "warm",
     [cue("tired", "shield", "the rule is never tired", tone="good",
          term=True)]),
    ("rana", "Can a manager ever skip one?",
     "هل يمكن لمدير أن يتجاوز قاعدة؟", "neutral",
     [cue("Can", "question", "can a manager skip it?")]),
    ("lina", "Mr. Tarek can agree in writing. He has agreed twice in four "
     "years, and we paid for it both times.",
     "يستطيع السيد طارق أن يوافق كتابةً. وافق مرتين في أربع سنوات، ودفعنا ثمن "
     "ذلك في المرتين.", "concerned",
     [cue("writing", "handwritten", "in writing only"),
      cue("twice", "variance", "2 times in 4 years · both cost us",
          tone="bad")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[2], number="Listening 2 · Audio 2",
    mode="inPerson",
    title="Why the rules are written down",
    titleAr="لماذا تُكتب القواعد",
    setting="head office, Damascus · the newest member of staff asks the "
            "question everybody thinks and nobody asks",
    settingAr="المكتب الرئيسي، دمشق · أحدث الموظفين تسأل السؤال الذي يفكر فيه "
              "الجميع ولا يسأله أحد",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Rana's question, and why it is a fair one",
          "سؤال رنا، ولماذا هو سؤال عادل", "question"),
         ("Two reasons a known rule still gets written",
          "سببان لكتابة قاعدة معروفة أصلاً", "living_doc"),
         ("The picture of the bad afternoon",
          "صورة بعد الظهر السيّئ", "cash_tight"),
         ("How many times a rule has been skipped in four years",
          "كم مرة جرى تجاوز قاعدة في أربع سنوات", "variance")],
        "A rule is not there for the day you are sensible. It is there for "
        "the afternoon when you are not.",
        "القاعدة ليست لليوم الذي تكون فيه عاقلاً، بل لبعد الظهر الذي لا تكون "
        "فيه كذلك."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a rule", "something everybody must do, every time", "قاعدة",
          "أمر يلتزم به الجميع في كل مرة", "block_rule"),
         ("tempted", "wanting to do the easy wrong thing", "مُغرى",
          "يرغب في الأمر الخاطئ السهل", "rush"),
         ("to skip a check", "to leave a step out", "يتجاوز تدقيقاً",
          "يترك خطوة دون تنفيذ", "no_edit"),
         ("in writing", "written down, not only said", "كتابةً",
          "مكتوب لا مقول فقط", "handwritten"),
         ("to approve", "to say officially that something may happen",
          "يعتمد", "يقول رسمياً إن الأمر مسموح", "approve")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Everybody knows the rules today. The writing is not for today. It "
        "is for the staff who are not here yet, and for the afternoon when "
        "the depot is empty.",
        "الجميع يعرف القواعد اليوم. والكتابة ليست لليوم، بل للموظفين الذين لم "
        "يأتوا بعد، ولبعد الظهر الذي يكون فيه المستودع فارغاً.",
        "shield"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What does Rana want to know?", "ما الذي تريد رنا معرفته؟"),
         ("What two reasons does Lina give?",
          "ما السببان اللذان تذكرهما لينا؟"),
         ("Describe the “bad afternoon” Lina talks about.",
          "صف «بعد الظهر السيّئ» الذي تتحدث عنه لينا."),
         ("Who can agree to skip a rule, and how?",
          "من يستطيع الموافقة على تجاوز قاعدة، وكيف؟"),
         ("How many times has it happened, and what was the result?",
          "كم مرة حدث ذلك، وما النتيجة؟")]),
    discussion=common.talk(
        "Mr. Tarek agreed twice in four years and the company paid both "
        "times. Should he be allowed to agree at all?",
        "وافق السيد طارق مرتين في أربع سنوات ودفعت الشركة الثمن في المرتين. "
        "هل ينبغي السماح له بالموافقة أصلاً؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u2a2")
