# -*- coding: utf-8 -*-
"""Companion Unit 5, Listening 1 — Audio 1: It was stopped at the gate."""
import common
from common import cue

SPK = {
    "samir": common.person("samir", "Komosh, Damascus", "damascus", "left",
                           placeAr="كوموش، دمشق"),
    "agent": common.guest(
        "The agent", "Clearing agent, Lattakia", "مخلّص جمركي، اللاذقية",
        "kamau", "en-US-RogerNeural", "Lattakia", "port", "right",
        color="#2f5d68", placeAr="اللاذقية"),
}

D = [
    ("samir", "Good morning. I am calling about container TGHU 4471930.",
     "صباح الخير. أتصل بخصوص الحاوية TGHU 4471930.", "neutral",
     [cue("container", "crate", "one container number", term=True)]),
    ("agent", "One moment. Yes. It was stopped at the gate on Tuesday.",
     "لحظة. نعم. أُوقفت عند البوابة يوم الثلاثاء.", "neutral",
     [cue("stopped", "block_rule", "was stopped · passive", tone="key",
          term=True)]),
    ("samir", "Stopped for what reason?",
     "أُوقفت لأي سبب؟", "concerned",
     [cue("reason", "question", "what reason?")]),
    ("agent", "The description does not match. It was flagged by the "
     "system, not by an officer.",
     "الوصف غير مطابق. رفعها النظام لا موظف.", "neutral",
     [cue("flagged", "robot", "by the system, not a person", tone="key")]),
    ("samir", "Which description?",
     "أي وصف؟", "neutral",
     [cue("Which", "two_docs", "which document?")]),
    ("agent", "The one on the declaration. It says industrial valves.",
     "الوصف في البيان الجمركي. يقول صمامات صناعية.", "neutral",
     [cue("valves", "valve", "declaration: industrial valves")]),
    ("samir", "And on the bill of lading?",
     "وفي بوليصة الشحن؟", "neutral",
     [cue("lading", "bill_lading", "and the bill of lading?")]),
    ("agent", "Brass fittings. They are not the same words, so the file was "
     "held.",
     "وصلات نحاسية. ليستا العبارة نفسها، فحُجز الملف.", "concerned",
     [cue("held", "freeze", "two names, one box", tone="bad")]),
    ("samir", "Was the container opened?",
     "هل فُتحت الحاوية؟", "concerned",
     [cue("opened", "question", "passive question", tone="key")]),
    ("agent", "It was moved to the inspection bay on Wednesday. It has not "
     "been opened yet.",
     "نُقلت إلى ساحة التفتيش يوم الأربعاء. ولم تُفتح بعد.", "neutral",
     [cue("moved", "crane", "moved Wednesday · not opened")]),
    ("samir", "Can it be corrected without an inspection?",
     "هل يمكن تصحيحها دون تفتيش؟", "neutral",
     [cue("corrected", "no_edit", "can it be corrected?")]),
    ("agent", "An amendment can be submitted. It is reviewed in about two "
     "days.",
     "يمكن تقديم تعديل. ويُراجَع خلال يومين تقريباً.", "neutral",
     [cue("amendment", "email_doc", "an amendment · 2 days")]),
    ("samir", "Two working days, or two days?",
     "يوما عمل أم يومان؟", "concerned",
     [cue("working", "calendar2", "working days?", tone="key")]),
    ("agent", "Working days. Nothing is reviewed at the weekend.",
     "يوما عمل. لا يُراجَع شيء في عطلة الأسبوع.", "neutral",
     [cue("weekend", "freeze", "nothing at the weekend", tone="warn")]),
    ("samir", "And the free days?",
     "وأيام السماح؟", "concerned",
     [cue("free", "clock_late", "the free days")]),
    ("agent", "They ended yesterday. Demurrage is being charged from today.",
     "انتهت أمس. وتُحتسب غرامة التأخير من اليوم.", "concerned",
     [cue("Demurrage", "cash_tight", "demurrage from today", tone="bad",
          term=True)]),
    ("samir", "By the line, or by the port?",
     "من الخط الملاحي أم من الميناء؟", "neutral",
     [cue("line", "cargo_ship", "by the line or the port?")]),
    ("agent", "By the line. The port charges separately for the bay.",
     "من الخط. والميناء يحتسب أجر الساحة منفصلاً.", "neutral",
     [cue("separately", "two_docs", "two charges, two bills", tone="warn")]),
    ("samir", "Submit the amendment this morning. Send me the reference "
     "when it is filed.",
     "قدّم التعديل هذا الصباح. وأرسل لي المرجع حين يُودَع.", "neutral",
     [cue("reference", "ref_line", "send the reference", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Listening 1 · Audio 1",
    mode="phone",
    title="It was stopped at the gate",
    titleAr="أُوقفت عند البوابة",
    setting="a telephone call · the clearance desk in Damascus and the "
            "agent at Lattakia",
    settingAr="مكالمة هاتفية · مكتب التخليص في دمشق والمخلّص في اللاذقية",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Who stopped the container, and who did not",
          "من أوقف الحاوية، ومن لم يوقفها", "robot"),
         ("The two different words for the same goods",
          "الكلمتان المختلفتان للبضاعة نفسها", "two_docs"),
         ("Whether the container has been opened",
          "هل فُتحت الحاوية", "crate"),
         ("Who charges demurrage, and from when",
          "من يحتسب غرامة التأخير، ومن أي يوم", "cash_tight")],
        "Nobody did anything wrong and nobody is named. The container is "
        "stopped all the same, and it is costing money by the day.",
        "لم يخطئ أحد ولم يُذكر اسم أحد. ومع ذلك الحاوية موقوفة، وتكلّف مالاً "
        "كل يوم."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a bill of lading", "the shipping company's document of what it "
          "carries", "بوليصة شحن",
          "وثيقة شركة الشحن بما تحمله", "bill_lading"),
         ("a declaration", "what you tell customs is in the box",
          "بيان جمركي", "ما تخبر الجمارك أنه في الصندوق", "two_docs"),
         ("an amendment", "a correction filed to change a paper", "تعديل",
          "تصحيح يُقدَّم لتغيير ورقة", "no_edit"),
         ("free days", "days a container may stay without a charge",
          "أيام سماح", "أيام تبقى فيها الحاوية بلا رسم", "calendar2"),
         ("demurrage", "the daily charge for holding a container too long",
          "غرامة تأخير", "رسم يومي لبقاء الحاوية مدة أطول", "cash_tight")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "It was stopped. It was flagged by the system. It was moved. Not "
        "one sentence names a person, and that is exactly why nobody "
        "telephoned to warn you.",
        "أُوقفت. ورفعها النظام. ونُقلت. ولا جملة واحدة تذكر شخصاً، ولهذا "
        "بالذات لم يتصل أحد ليحذرك.",
        "no_name"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("When and why was the container stopped?",
          "متى أُوقفت الحاوية ولماذا؟"),
         ("What does the declaration say, and what does the bill of lading "
          "say?", "ماذا يقول البيان الجمركي، وماذا تقول بوليصة الشحن؟"),
         ("Has the container been opened?", "هل فُتحت الحاوية؟"),
         ("How long does an amendment take to review?",
          "كم يستغرق مراجعة التعديل؟"),
         ("Who is charging demurrage, and from which day?",
          "من يحتسب غرامة التأخير، ومن أي يوم؟")]),
    discussion=common.talk(
        "The same goods had two honest names on two documents. Whose job is "
        "it to make sure the words match before the box sails?",
        "البضاعة نفسها حملت اسمين صادقين في وثيقتين. من مسؤول عن تطابق "
        "الكلمات قبل أن يبحر الصندوق؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u5a1")
