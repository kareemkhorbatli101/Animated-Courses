# -*- coding: utf-8 -*-
"""Companion Unit 7, Listening 1 — Audio 1: Let me read that back to you."""
import common
from common import cue

SPK = {
    "maya": common.person("maya", "the Alten IL counter",
                          "counter", "left", placeAr="شباك ألتن إيل، دمشق"),
    "cust": common.guest(
        "The customer", "A builder from Jaramana", "بنّاء من جرمانا",
        "delgado", "en-US-AndrewNeural", "the Alten IL counter", "counter",
        "right", color="#c08a4a", placeAr="شباك ألتن إيل"),
}

D = [
    ("maya", "Good morning. What can I get you?",
     "صباح الخير. ماذا أقدّم لك؟", "warm",
     [cue("morning", "shop", "at the counter")]),
    ("cust", "I need bar. Five millimetre, forty lengths.",
     "أحتاج حديد تسليح. خمسة ملم، أربعين قضيباً.", "neutral",
     [cue("millimetre", "steel", "5 mm · 40 lengths", tone="key")]),
    ("maya", "Five millimetre, forty lengths. When do you need it?",
     "خمسة ملم، أربعون قضيباً. متى تحتاجه؟", "neutral",
     [cue("When", "calendar2", "she repeats as she writes")]),
    ("cust", "Thursday. The site starts on Thursday.",
     "الخميس. الورشة تبدأ يوم الخميس.", "neutral",
     [cue("Thursday", "due_date", "Thursday · the site starts")]),
    ("maya", "And where is the site?",
     "وأين الورشة؟", "neutral",
     [cue("where", "question", "where?")]),
    ("cust", "Jaramana. Off the main road, I will send the pin.",
     "جرمانا. بعيداً عن الطريق الرئيسي، سأرسل الموقع.", "neutral",
     [cue("Jaramana", "globe_scan", "Jaramana · pin to follow")]),
    ("maya", "Is there anything else?",
     "هل من شيء آخر؟", "neutral",
     [cue("else", "question", "anything else?")]),
    ("cust", "Sixty bags of cement. Same delivery, if you can.",
     "ستون كيس إسمنت. مع التسليمة نفسها إن أمكن.", "neutral",
     [cue("cement", "cement", "60 bags · same delivery")]),
    ("maya", "Let me read that back to you. Forty lengths of bar, five "
     "millimetre.",
     "دعني أقرأ عليك ما سجّلت. أربعون قضيباً، خمسة ملم.", "neutral",
     [cue("read", "log_list", "the read-back begins", tone="key",
          term=True)]),
    ("cust", "Yes.",
     "نعم.", "neutral",
     [cue("Yes", "approve", "he nods")]),
    ("maya", "Sixty bags of cement. Both to Jaramana, on Thursday.",
     "ستون كيس إسمنت. كلاهما إلى جرمانا يوم الخميس.", "neutral",
     [cue("Both", "lorry", "both items, one delivery")]),
    ("cust", "Yes. Sorry, fifty bags of cement. I said sixty, but it is "
     "fifty.",
     "نعم. عفواً، خمسون كيس إسمنت. قلت ستين لكنها خمسون.", "surprised",
     [cue("fifty", "variance", "60 → 50", tone="bad")]),
    ("maya", "Fifty. Good that you said so now.",
     "خمسون. حسناً أنك قلت ذلك الآن.", "warm",
     [cue("now", "clock_fast", "caught at the counter", tone="good")]),
    ("cust", "And the bar is six millimetre, not five. I always say five.",
     "والحديد ستة ملم لا خمسة. أنا أقول خمسة دائماً.", "concerned",
     [cue("six", "steel", "5 mm → 6 mm", tone="bad")]),
    ("maya", "Six millimetre. That is the one I would have got wrong.",
     "ستة ملم. هذه هي التي كنت سأخطئ فيها.", "neutral",
     [cue("wrong", "flag_alert", "the one she would have got wrong",
          tone="key")]),
    ("cust", "My own fault.",
     "خطئي أنا.", "concerned",
     [cue("fault", "question", "whose fault?")]),
    ("maya", "It is nobody's fault if we catch it at the counter. Forty "
     "lengths, six millimetre, fifty bags of cement, Jaramana, Thursday.",
     "لا ذنب لأحد إن أمسكناه عند الشباك. أربعون قضيباً، ستة ملم، خمسون كيس "
     "إسمنت، جرمانا، الخميس.", "warm",
     [cue("nobody", "shield", "caught early = nobody's fault", tone="good"),
      cue("Forty", "match_docs", "the corrected order, read again",
          tone="key")]),
    ("cust", "That is it.",
     "هذا كل شيء.", "neutral",
     [cue("That", "approve", "confirmed", tone="good")]),
    ("maya", "I will put the price on the pad and telephone you by two "
     "o'clock.",
     "سأدوّن السعر على الدفتر وأتصل بك قبل الثانية.", "warm",
     [cue("telephone", "phone_call", "a price, by two o'clock",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[7], number="Listening 1 · Audio 1",
    mode="inPerson",
    title="Let me read that back to you",
    titleAr="دعني أقرأ عليك ما سجّلت",
    setting="the Alten IL shop counter · thirty seconds that save a lorry",
    settingAr="شباك متجر ألتن إيل · ثلاثون ثانية تنقذ شاحنة",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What the customer asks for the first time",
          "ما يطلبه الزبون أول مرة", "steel"),
         ("The order Ms. Maya reads back",
          "الترتيب الذي تقرأ به السيدة مايا", "log_list"),
         ("The two things the customer corrects",
          "الأمران اللذان يصححهما الزبون", "variance"),
         ("What Ms. Maya says about fault",
          "ماذا تقول السيدة مايا عن الذنب", "shield")],
        "He asks for five-millimetre bar and sixty bags. Neither number is "
        "right, and he does not know it until she reads it back.",
        "يطلب حديد خمسة ملم وستين كيساً. ولا رقم منهما صحيح، ولا يعرف ذلك "
        "حتى تقرأ عليه ما سجّلت."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a read-back", "repeating an order out loud to check it",
          "إعادة قراءة", "تكرار الطلبية بصوت عالٍ للتحقق", "log_list"),
         ("a length", "one piece of steel bar", "قضيب",
          "قطعة واحدة من حديد التسليح", "steel"),
         ("a site", "the place where building is happening", "ورشة",
          "المكان الذي يجري فيه البناء", "city"),
         ("a pin", "a map location sent on a telephone", "موقع مرسل",
          "موقع على الخريطة يُرسل بالهاتف", "globe_scan"),
         ("accurate", "exactly right, with nothing changed", "دقيق",
          "صحيح تماماً دون تغيير", "match_docs")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Read it back: size, quantity, date. Thirty seconds at the counter "
        "costs nothing. The same mistake found at a building site costs a "
        "whole day and a lorry.",
        "اقرأ ما سجّلت: القياس والكمية والتاريخ. ثلاثون ثانية عند الشباك لا "
        "تكلف شيئاً، والخطأ نفسه إن اكتُشف في الورشة كلّف يوماً كاملاً "
        "وشاحنة.",
        "clock_fast"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What does the customer ask for at first?",
          "ماذا يطلب الزبون في البداية؟"),
         ("In which order does Ms. Maya read the order back?",
          "بأي ترتيب تقرأ السيدة مايا الطلبية؟"),
         ("Which two details does the customer correct?",
          "أي تفصيلين يصححهما الزبون؟"),
         ("Why does Ms. Maya say it is nobody's fault?",
          "لماذا تقول السيدة مايا إنه لا ذنب لأحد؟"),
         ("What will she do by two o'clock?",
          "ماذا ستفعل قبل الثانية؟")]),
    discussion=common.talk(
        "The customer says he always says five when he means six. How many "
        "customers at your counter have a habit like that?",
        "يقول الزبون إنه يقول خمسة دائماً وهو يقصد ستة. كم زبوناً عند شباكك "
        "لديه عادة كهذه؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u7a1")
