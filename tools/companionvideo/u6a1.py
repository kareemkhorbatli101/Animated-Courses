# -*- coding: utf-8 -*-
"""Companion Unit 6, Listening 1 — Audio 1: Which steel, exactly?"""
import common
from common import cue

SPK = {
    "dana": common.person("dana", "the depot gate", "shopfloor", "left",
                          placeAr="بوابة المستودع"),
    "driver": common.guest(
        "The driver", "Delivering for the supplier", "يوصّل للمورّد",
        "mansour", "en-US-RogerNeural", "the depot gate", "shopfloor",
        "right", color="#9a7b52", placeAr="بوابة المستودع"),
}

D = [
    ("dana", "Good afternoon. Before I sign, I need three things.",
     "مساء الخير. قبل أن أوقّع، أحتاج ثلاثة أمور.", "neutral",
     [cue("sign", "handwritten", "before I sign", tone="key")]),
    ("driver", "I have another delivery at six.",
     "عندي توصيلة أخرى في السادسة.", "concerned",
     [cue("delivery", "lorry", "he is in a hurry")]),
    ("dana", "Then we should start. Which pallet is the 16 millimetre?",
     "إذاً لنبدأ. أي منصة هي قياس ١٦ ملم؟", "neutral",
     [cue("millimetre", "steel", "which pallet is the 16?", tone="key")]),
    ("driver", "They are all bar.",
     "كلها حديد تسليح.", "neutral",
     [cue("bar", "steel", "“all bar” · no size", tone="warn")]),
    ("dana", "They are all bar. Which one is the 16?",
     "كلها حديد تسليح. أيها قياس ١٦؟", "neutral",
     [cue("Which", "question", "she asks again")]),
    ("driver", "The two at the back, I think.",
     "الاثنتان في الخلف، على ما أظن.", "concerned",
     [cue("think", "flag_alert", "“I think” is not a record", tone="bad")]),
    ("dana", "You think. Is there a batch number on the label?",
     "تظن. هل على البطاقة رقم دفعة؟", "neutral",
     [cue("batch", "suffix_tag", "a batch number", tone="key",
          term=True)]),
    ("driver", "H-2219 on this one. The other says H-2220.",
     "H-2219 على هذه، والأخرى تقول H-2220.", "neutral",
     [cue("H-2219", "ref_line", "H-2219 · H-2220", tone="good")]),
    ("dana", "Good. And the note says which batches?",
     "جيد. وأي دفعات يذكر إشعار التسليم؟", "neutral",
     [cue("note", "invoice", "what does the note say?")]),
    ("driver", "It says bar, 80 lengths.",
     "يقول حديد تسليح، ثمانون قضيباً.", "neutral",
     [cue("lengths", "log_list", "“bar, 80 lengths”", tone="warn")]),
    ("dana", "That is the problem. A note which says bar tells me nothing.",
     "هنا المشكلة. إشعار يقول «حديد تسليح» لا يخبرني بشيء.", "concerned",
     [cue("which", "no_name", "a note WHICH says bar", tone="key",
          term=True)]),
    ("driver", "It has always said bar.",
     "لطالما قال حديد تسليح.", "neutral",
     [cue("always", "history_good", "always, and always wrong")]),
    ("dana", "I know. Help me count the two pallets that say H-2220.",
     "أعرف. ساعدني بعدّ المنصتين اللتين تحملان H-2220.", "neutral",
     [cue("count", "inspect", "count the H-2220 pallets", tone="key")]),
    ("driver", "Forty lengths. I counted them this morning.",
     "أربعون قضيباً. عددتها هذا الصباح.", "neutral",
     [cue("Forty", "crate", "he says 40")]),
    ("dana", "Then counting them again will take two minutes.",
     "إذاً عدّها مرة أخرى يستغرق دقيقتين.", "warm",
     [cue("again", "clock_fast", "two minutes", tone="key")]),
    ("driver", "Thirty-eight. Two are missing.",
     "ثمانية وثلاثون. اثنان ناقصان.", "surprised",
     [cue("Thirty-eight", "variance", "38, not 40", tone="bad")]),
    ("dana", "Thirty-eight. I will write 38 on the note, and we both sign "
     "that.",
     "ثمانية وثلاثون. سأكتب ٣٨ على الإشعار، ونوقّع عليه كلانا.", "neutral",
     [cue("sign", "handshake", "both sign the real number", tone="good")]),
    ("driver", "My office will ask me why.",
     "سيسألني مكتبي عن السبب.", "concerned",
     [cue("why", "question", "he will be asked")]),
    ("dana", "Tell them a woman who counted found 38. That is the whole "
     "reason.",
     "قل لهم إن امرأة عدّت فوجدت ٣٨. هذا هو السبب كله.", "warm",
     [cue("who", "role_card", "a woman WHO counted", tone="key",
          term=True)]),
]

LESSON = common.dialogue(
    unit=common.UNIT[6], number="Listening 1 · Audio 1",
    mode="inPerson",
    title="Which steel, exactly?",
    titleAr="أي حديد بالضبط؟",
    setting="the depot gate outside Damascus · a signature, and what has to "
            "happen before it",
    settingAr="بوابة المستودع قرب دمشق · توقيع، وما يجب أن يسبقه",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What the delivery note says, and what it does not",
          "ماذا يقول إشعار التسليم وماذا لا يقول", "invoice"),
         ("Where the only real identification is",
          "أين التعريف الحقيقي الوحيد", "suffix_tag"),
         ("The difference between counting and remembering",
          "الفرق بين العدّ والتذكّر", "inspect"),
         ("What gets written on the note in the end",
          "ما الذي يُكتب على الإشعار في النهاية", "handwritten")],
        "He counted this morning and he is sure. Two minutes of counting "
        "again changes the number by two, and the claim by everything.",
        "عدّ هذا الصباح وهو واثق. دقيقتان من إعادة العدّ تغيّران الرقم "
        "اثنين، والمطالبة كلها."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a delivery note", "the paper the driver brings, and wants signed",
          "إشعار تسليم", "الورقة التي يحضرها السائق ويريد توقيعها",
          "invoice"),
         ("a batch", "all the goods made at one time, with one number",
          "دفعة", "كل البضاعة المصنوعة في وقت واحد برقم واحد", "suffix_tag"),
         ("a pallet", "a wooden base goods are stacked on", "منصة",
          "قاعدة خشبية تُرصّ عليها البضاعة", "crate"),
         ("a length", "one piece of steel bar", "قضيب",
          "قطعة واحدة من حديد التسليح", "steel"),
         ("a shortage", "fewer goods than the paper says", "نقص",
          "بضاعة أقل مما تقوله الورقة", "variance")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "A note which says bar tells you nothing. A note which says 16 "
        "millimetre, batch H-2220, 38 lengths, signed by the man who "
        "counted, is a claim that gets paid.",
        "إشعار يقول «حديد تسليح» لا يخبرك بشيء. أما إشعار يقول ١٦ ملم، دفعة "
        "H-2220، ٣٨ قضيباً، موقّع ممن عدّ، فمطالبة تُدفع.",
        "match_docs"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What three things does Ms. Dana want before she signs?",
          "ما الأمور الثلاثة التي تريدها السيدة دانا قبل التوقيع؟"),
         ("What exactly does the delivery note say?",
          "ماذا يقول إشعار التسليم بالضبط؟"),
         ("Where did they find the real identification?",
          "أين وجدا التعريف الحقيقي؟"),
         ("How many lengths were counted, and how many were expected?",
          "كم قضيباً عُدّ، وكم كان متوقعاً؟"),
         ("What reason does Ms. Dana give the driver for his office?",
          "ما السبب الذي تعطيه السيدة دانا للسائق ليقوله لمكتبه؟")]),
    discussion=common.talk(
        "The driver had counted and was certain. Why did counting again "
        "give a different number, and whose fault is that?",
        "السائق كان قد عدّ وكان واثقاً. فلماذا أعطت إعادة العدّ رقماً "
        "مختلفاً، ومن المسؤول؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u6a1")
