# -*- coding: utf-8 -*-
"""Companion Unit 4, Listening 4 — Audio 4: Who signs this week?"""
import common
from common import cue

SPK = {
    "fadi": common.person("fadi", "head office, Damascus", "practice_office",
                          "left", placeAr="المكتب الرئيسي، دمشق"),
    "tarek": common.person("tarek", "head office, Damascus",
                           "practice_office", "right",
                           placeAr="المكتب الرئيسي، دمشق"),
}

D = [
    ("fadi", "Mr. Adnan is away until Thursday. Who signs?",
     "السيد عدنان مسافر حتى الخميس. من يوقّع؟", "concerned",
     [cue("signs", "handwritten", "who signs?", tone="key", term=True)]),
    ("tarek", "How much is waiting?",
     "كم المبلغ المنتظر؟", "neutral",
     [cue("waiting", "queue", "how much is waiting?")]),
    ("fadi", "Two forms. Thirty-one thousand and nine thousand.",
     "استمارتان. واحد وثلاثون ألفاً، وتسعة آلاف.", "neutral",
     [cue("Two", "two_docs", "$31,000 + $9,000")]),
    ("tarek", "Both are under fifty. I will sign them myself.",
     "كلاهما دون الخمسين. سأوقّعهما بنفسي.", "neutral",
     [cue("will", "approve", "decided now: will sign", tone="key")]),
    ("fadi", "You are travelling on Tuesday as well.",
     "وأنت مسافر يوم الثلاثاء أيضاً.", "concerned",
     [cue("travelling", "schedule", "arrangement: Tuesday")]),
    ("tarek", "I am going to Lattakia, and I am back on Wednesday.",
     "أنا ذاهب إلى اللاذقية، وأعود يوم الأربعاء.", "neutral",
     [cue("going", "lorry", "Lattakia · back Wednesday")]),
    ("fadi", "So Tuesday has nobody in the building.",
     "إذاً الثلاثاء لا أحد في المبنى.", "concerned",
     [cue("nobody", "no_name", "Tuesday: nobody", tone="bad")]),
    ("tarek", "Then bring me every form that is waiting, now. Not Tuesday. "
     "Now.",
     "إذاً أحضر لي كل استمارة منتظرة، الآن. لا يوم الثلاثاء. الآن.",
     "concerned",
     [cue("now", "rush", "now, not Tuesday", tone="key")]),
    ("fadi", "I will bring the whole tray.",
     "سأحضر الدرج كله.", "neutral",
     [cue("will", "three_docs", "the whole tray", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Listening 4 · Audio 4",
    mode="inPerson",
    title="Who signs this week?",
    titleAr="من يوقّع هذا الأسبوع؟",
    setting="head office · one signature missing, and a day with nobody in "
            "the building",
    settingAr="المكتب الرئيسي · توقيع مفقود، ويوم لا أحد فيه في المبنى",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Who is away, and until when",
          "من المسافر، وحتى متى", "door_open"),
         ("How many forms are waiting, and for how much",
          "كم استمارة منتظرة، وبكم", "two_docs"),
         ("Why Mr. Tarek can sign them himself",
          "لماذا يستطيع السيد طارق أن يوقّعها بنفسه", "approve"),
         ("What he asks for, and when",
          "ماذا يطلب، ومتى", "rush")],
        "Two people are away on different days, and between them there is "
        "one day when nothing at all can be signed.",
        "شخصان مسافران في يومين مختلفين، وبينهما يوم واحد لا يمكن فيه توقيع "
        "شيء على الإطلاق."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("to authorise", "to give official permission", "يفوّض",
          "يمنح إذناً رسمياً", "approve"),
         ("a signature", "a name written to approve something", "توقيع",
          "اسم يُكتب للموافقة", "handwritten"),
         ("a limit", "the most one person may approve", "سقف",
          "أقصى ما يوافق عليه شخص واحد", "scale_fair"),
         ("a form", "a printed paper with boxes to fill", "استمارة",
          "ورقة مطبوعة بخانات تُملأ", "two_docs"),
         ("a tray", "where papers wait on a desk", "درج الأوراق",
          "حيث تنتظر الأوراق على المكتب", "queue")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Mr. Tarek does not solve Tuesday. He moves the work to today, "
        "because the only reliable thing about a day with nobody in it is "
        "that it will come.",
        "لا يعالج السيد طارق يوم الثلاثاء، بل ينقل العمل إلى اليوم، لأن "
        "الشيء الوحيد المؤكد في يوم بلا أحد هو أنه سيأتي.",
        "rush"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("Who is away, and until when?", "من المسافر، وحتى متى؟"),
         ("How many forms are waiting, and for how much?",
          "كم استمارة منتظرة، وبكم؟"),
         ("Why can Mr. Tarek sign them?",
          "لماذا يستطيع السيد طارق توقيعها؟"),
         ("Where is he going on Tuesday, and when is he back?",
          "إلى أين يذهب يوم الثلاثاء، ومتى يعود؟"),
         ("What does he tell Fadi to do, and when?",
          "ماذا يطلب من فادي أن يفعل، ومتى؟")]),
    discussion=common.talk(
        "Who signs at your company when the person who signs is away? If "
        "the answer is nobody, what happens to the work?",
        "من يوقّع في شركتك حين يغيب من يوقّع؟ وإن كان الجواب «لا أحد»، فماذا "
        "يحدث للعمل؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u4a4")
