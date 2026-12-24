# -*- coding: utf-8 -*-
"""Companion Unit 4, Listening 1 — Audio 1: When will the money leave?"""
import common
from common import cue

SPK = {
    "karim": common.person("karim", "head office, Damascus", "damascus",
                           "left", placeAr="المكتب الرئيسي، دمشق"),
    "bank": common.guest(
        "The bank", "Transfers desk", "قسم الحوالات", "chen",
        "en-US-MichelleNeural", "the branch", "bank", "right",
        color="#58b8c8", placeAr="الفرع"),
}

D = [
    ("karim", "Good morning. I am calling about the transfer we sent on "
     "Thursday.",
     "صباح الخير. أتصل بخصوص الحوالة التي أرسلناها يوم الخميس.", "neutral",
     [cue("transfer", "bank_send", "a transfer, sent Thursday", term=True)]),
    ("bank", "I can see it. It left us the same evening.",
     "أراها. غادرت عندنا في المساء نفسه.", "neutral",
     [cue("evening", "clock_fast", "left Thursday evening")]),
    ("karim", "When will it reach the beneficiary?",
     "متى تصل إلى المستفيد؟", "neutral",
     [cue("beneficiary", "role_card", "the beneficiary")]),
    ("bank", "It is going to arrive on Monday. Thursday evening always "
     "means Monday.",
     "ستصل يوم الاثنين. مساء الخميس يعني الاثنين دائماً.", "neutral",
     [cue("going", "calendar2", "going to · already known", tone="key",
          term=True)]),
    ("karim", "Monday is too late. The supplier is loading on Tuesday.",
     "الاثنين متأخر. المورّد يحمّل يوم الثلاثاء.", "concerned",
     [cue("loading", "crane", "loading Tuesday", tone="warn")]),
    ("bank", "Then Monday is fine. He will see it before he loads.",
     "إذاً الاثنين مناسب. سيراها قبل أن يحمّل.", "neutral",
     [cue("will", "approve", "will · deciding now")]),
    ("karim", "Will he? Or will he see it on Tuesday morning?",
     "أسيراها؟ أم سيراها صباح الثلاثاء؟", "concerned",
     [cue("Tuesday", "question", "or Tuesday morning?")]),
    ("bank", "He is going to see it on Monday. Our message reaches his bank "
     "before noon.",
     "سيراها يوم الاثنين. رسالتنا تصل مصرفه قبل الظهر.", "neutral",
     [cue("noon", "swift", "the message lands before noon")]),
    ("karim", "All right. I will telephone him on Monday to make sure.",
     "حسناً. سأتصل به يوم الاثنين للتأكد.", "neutral",
     [cue("will", "phone_call", "decided now: will", tone="key")]),
    ("bank", "That is wise. Are you sending anything else this week?",
     "هذا تصرف حكيم. هل سترسلون شيئاً آخر هذا الأسبوع؟", "warm",
     [cue("sending", "question", "arrangement question")]),
    ("karim", "Yes. I am sending a second transfer on Wednesday, for the "
     "balance.",
     "نعم. أرسل حوالة ثانية يوم الأربعاء، لتسديد الرصيد.", "neutral",
     [cue("sending", "calendar2", "arrangement: Wednesday", tone="key",
          term=True)]),
    ("bank", "How much is it going to be?",
     "كم ستكون؟", "neutral",
     [cue("much", "money_ready", "how much?")]),
    ("karim", "Forty-two thousand. The deposit was thirty per cent.",
     "اثنان وأربعون ألفاً. وكانت الدفعة ثلاثين بالمئة.", "neutral",
     [cue("Forty-two", "money_part", "$42,000 balance · 30% paid")]),
    ("bank", "Wednesday is good. Avoid Thursday if you can.",
     "الأربعاء جيد. وتجنّب الخميس إن استطعت.", "neutral",
     [cue("Avoid", "flag_alert", "avoid Thursday", tone="warn")]),
    ("karim", "I know. I will bring the form in myself on Wednesday morning.",
     "أعلم. سأحضر الاستمارة بنفسي صباح الأربعاء.", "neutral",
     [cue("bring", "three_docs", "bringing it himself")]),
    ("bank", "We are closing at one on Wednesday. There is a staff meeting.",
     "نغلق عند الواحدة يوم الأربعاء. هناك اجتماع للموظفين.", "neutral",
     [cue("closing", "clock_late", "closing at one", tone="warn")]),
    ("karim", "Then I will come at eleven.",
     "إذاً سآتي عند الحادية عشرة.", "neutral",
     [cue("will", "approve", "decided on the spot")]),
    ("bank", "I am not here at eleven. Ask for Nour.",
     "لن أكون هنا عند الحادية عشرة. اسأل عن نور.", "neutral",
     [cue("Nour", "role_card", "ask for Nour")]),
    ("karim", "Nour at eleven on Wednesday. I will write it down now.",
     "نور، الحادية عشرة، الأربعاء. سأدوّنها الآن.", "warm",
     [cue("write", "living_doc", "write it down", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[4], number="Listening 1 · Audio 1",
    mode="phone",
    title="When will the money leave?",
    titleAr="متى يغادر المال؟",
    setting="a telephone call · head office and the transfers desk at the "
            "bank",
    settingAr="مكالمة هاتفية · المكتب الرئيسي وقسم الحوالات في المصرف",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What Thursday evening always means",
          "ماذا يعني مساء الخميس دائماً", "calendar2"),
         ("Why Monday is nearly too late",
          "لماذا يكاد الاثنين يكون متأخراً", "crane"),
         ("The second transfer: how much, and when",
          "الحوالة الثانية: كم ومتى", "money_part"),
         ("Two things that change Karim's Wednesday",
          "أمران يغيّران أربعاء كريم", "clock_late")],
        "Three different futures in one telephone call, and the speakers "
        "change between them without noticing.",
        "ثلاثة أزمنة مستقبلية في مكالمة واحدة، والمتحدثان يتنقلان بينها دون "
        "أن ينتبها."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a transfer", "money sent from one bank to another", "حوالة",
          "مال يُرسل من مصرف إلى آخر", "bank_send"),
         ("a beneficiary", "the person or company that receives the money",
          "مستفيد", "الشخص أو الشركة التي تستلم المال", "role_card"),
         ("the balance", "the rest of the money", "الرصيد",
          "بقية المبلغ", "money_part"),
         ("to release", "to let the goods go", "يفرج",
          "يسمح للبضاعة بالمغادرة", "padlock_open"),
         ("to clear", "when money actually reaches the account", "يُحصَّل",
          "حين يصل المال فعلاً إلى الحساب", "paid")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "The bank says it is going to arrive on Monday, because that is "
        "already decided. Karim says I will telephone him, because he "
        "decided it in that second. Both are the future.",
        "يقول المصرف «ستصل يوم الاثنين» لأن ذلك محسوم سلفاً. ويقول كريم "
        "«سأتصل به» لأنه قرر ذلك في تلك اللحظة. وكلاهما مستقبل.",
        "two_clocks"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("When did the transfer leave, and when will it arrive?",
          "متى غادرت الحوالة، ومتى تصل؟"),
         ("Why is Karim worried about Monday?",
          "لماذا يقلق كريم من يوم الاثنين؟"),
         ("How much is the second transfer, and when is he sending it?",
          "كم الحوالة الثانية، ومتى يرسلها؟"),
         ("Why must he avoid Thursday?", "لماذا عليه تجنّب الخميس؟"),
         ("Who will he ask for, and at what time?",
          "عمّن سيسأل، وفي أي ساعة؟")]),
    discussion=common.talk(
        "The clerk says Thursday evening always means Monday. What does "
        "your own company always have to wait for, and does everybody know "
        "it?",
        "يقول الموظف إن مساء الخميس يعني الاثنين دائماً. ما الذي تنتظره "
        "شركتك دائماً، وهل يعرفه الجميع؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u4a1")
