# -*- coding: utf-8 -*-
"""Unit 5 case pack, Conversation 3 — do not promise Thursday."""
import common
import _u5spk as S

SPK = S.pair(("maya", S.MAYA_HO), ("rami", S.RAMI_HO))

T = common.turns([
    ("maya", "Rami, he wants a date. My colleague says Thursday. Can I say "
             "Thursday?",
     "رامي، يريد تاريخاً. وزميلي يقول الخميس. فهل أقول الخميس؟",
     "urgent",
     [{"at": "Thursday", "icon": "calendar_fri", "label": "“can I say Thursday?”"}]),
    ("rami", "The goods have not been released. If I say Thursday I am "
             "guessing four times in a row.",
     "لم يُفرج عن البضاعة. وإن قلت الخميس فأنا أخمّن أربع مرات على التوالي.",
     "firm",
     [{"at": "four", "icon": "scale_fair", "label": "four guesses in a row"}]),
    ("maya", "Four?",
     "أربع؟",
     "neutral",
     [{"at": "Four", "icon": "question", "label": "“four?”"}]),
    ("rami", "The declaration is accepted. No container is selected for "
             "inspection. The duty is paid the same afternoon. The release "
             "order is issued on Wednesday. Four.",
     "يُقبل البيان. ولا تُختار حاوية للفحص. وتُدفع الرسوم بعد الظهر نفسه. "
     "ويُصدَر أمر الإفراج الأربعاء. أربع.",
     "clear",
     [{"at": "declaration", "icon": "log_list", "label": "four conditions"}]),
    ("maya", "Each one is normal.",
     "كلٌّ منها عادي.",
     "neutral",
     [{"at": "normal", "icon": "history_good", "label": "each one is normal"}]),
    ("rami", "Each one is normal and together they are sixty-five per cent. "
             "Would you promise a customer something you are sixty-five per "
             "cent sure of?",
     "كلٌّ منها عادي ومعاً هي خمسة وستون بالمئة. فهل تعدين زبوناً بشيء أنت "
     "واثقة منه خمسة وستين بالمئة؟",
     "firm",
     [{"at": "sixty", "icon": "profit_loss", "label": "together: 65%"}]),
    ("maya", "No. But I cannot tell him I do not know. He has men booked.",
     "لا. لكني لا أستطيع أن أقول له لا أعرف. فعنده رجال محجوزون.",
     "concerned",
     [{"at": "booked", "icon": "users_group", "label": "he has men booked"}]),
    ("rami", "Then do not give him a date. Give him the next event and give "
             "him yourself.",
     "فلا تعطيه تاريخاً. أعطيه الحادثة التالية وأعطيه نفسك.",
     "warm",
     [{"at": "next", "icon": "agenda", "label": "the next event · yourself"}]),
    ("maya", "Meaning?",
     "بمعنى؟",
     "curious",
     [{"at": "Meaning", "icon": "question", "label": "“meaning?”"}]),
    ("rami", "The ship has arrived, clearance is in progress, you will "
             "telephone him within one hour of release, and the steel is on "
             "his site two days after that call.",
     "السفينة وصلت، والتخليص جارٍ، وستتّصلين به خلال ساعة من الإفراج، "
     "والحديد في موقعه بعد يومين من تلك المكالمة.",
     "clear",
     [{"at": "telephone", "icon": "phone_call", "label": "a call, then two days"}]),
    ("maya", "That is more useful than Thursday, actually. He can book his "
             "men off my call.",
     "ذلك أنفع من الخميس، فعلاً. يستطيع أن يحجز رجاله على مكالمتي.",
     "approving",
     [{"at": "useful", "icon": "approve", "label": "more useful than a date"}]),
    ("rami", "Promise the call. Never promise the gate.",
     "عِدي بالمكالمة. ولا تعِدي بالبوّابة أبداً.",
     "firm",
     [{"at": "Promise", "icon": "handwritten", "label": "“promise the call”"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Case Conversation 3",
    title="Do not promise Thursday",
    titleAr="لا تعِد بالخميس",
    setting="Case pack · a customer on another line, a colleague with a "
            "guess, and four conditions nobody at Al-Hasan controls",
    settingAr="حزمة الحالات · زبون على خطّ آخر، وزميل بتخمين، وأربعة شروط "
              "لا يسيطر عليها أحد في الحسن",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "Why Thursday is four guesses",
             "ar": "لماذا الخميس أربع تخمينات", "icon": "scale_fair"},
            {"en": "Why sixty-five is the real number",
             "ar": "لماذا خمسة وستون هو الرقم الحقيقي", "icon": "profit_loss"},
            {"en": "What to give instead of a date",
             "ar": "ما تعطيه بدلاً من تاريخ", "icon": "agenda"},
            {"en": "The six words at the end",
             "ar": "الكلمات الست في النهاية", "icon": "handwritten"},
        ],
        "teaser": {
            "en": "She cannot say Thursday and she cannot say she does not "
                  "know. Listen for the third answer — the one that is true "
                  "and more useful than either.",
            "ar": "لا تستطيع أن تقول الخميس ولا أن تقول لا تعرف. استمع "
                  "للجواب الثالث — الصحيح والأنفع من كليهما."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "If I say Thursday I am guessing four times in a row.",
             "def": "count your guesses out loud",
             "ar": "إن قلت الخميس فأنا أخمّن أربع مرات على التوالي",
             "arDef": "عُدّ تخميناتك بصوت عالٍ", "icon": "scale_fair"},
            {"term": "Each one is normal and together they are sixty-five "
                     "per cent.",
             "def": "normal is not the same as certain",
             "ar": "كلٌّ منها عادي ومعاً هي خمسة وستون بالمئة",
             "arDef": "العادي ليس كاليقيني", "icon": "profit_loss"},
            {"term": "I cannot tell him I do not know. He has men booked.",
             "def": "name what the customer actually needs",
             "ar": "لا أستطيع أن أقول له لا أعرف. فعنده رجال محجوزون",
             "arDef": "سمِّ ما يحتاجه الزبون فعلاً", "icon": "users_group"},
            {"term": "Give him the next event and give him yourself.",
             "def": "an event and a person beat a date",
             "ar": "أعطيه الحادثة التالية وأعطيه نفسك",
             "arDef": "حادثة وشخص أفضل من تاريخ", "icon": "agenda"},
            {"term": "He can book his men off my call.",
             "def": "check that your answer is usable",
             "ar": "يستطيع أن يحجز رجاله على مكالمتي",
             "arDef": "تحقّق أنّ جوابك قابل للاستخدام", "icon": "phone_call"},
            {"term": "Promise the call. Never promise the gate.",
             "def": "promise only what you control",
             "ar": "عِد بالمكالمة. ولا تعِد بالبوّابة أبداً",
             "arDef": "عِد بما تسيطر عليه فقط", "icon": "handwritten"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "Promise only the part you control. A call you will certainly "
              "make, at a moment that will certainly come, plus a period "
              "after it — that is something a customer can book men "
              "against.",
        "ar": "عِد بالجزء الذي تسيطر عليه فقط. مكالمة ستجريها يقيناً، في "
              "لحظة ستأتي يقيناً، ومدة بعدها — فذلك ما يستطيع زبون أن يحجز "
              "رجالاً عليه.",
        "icon": "phone_call"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What has happened, and what has not?",
             "ar": "ما حدث، وما لم يحدث؟"},
            {"en": "What are the four things Rami is unwilling to guess?",
             "ar": "ما الأمور الأربعة التي يأبى رامي تخمينها؟"},
            {"en": "Why is sixty-five per cent the real figure?",
             "ar": "لماذا خمسة وستون بالمئة هو الرقم الحقيقي؟"},
            {"en": "Why can Ms. Maya not simply say she does not know?",
             "ar": "لماذا لا تستطيع السيدة مايا أن تقول ببساطة إنها لا "
                   "تعرف؟"},
            {"en": "What does she promise instead of a date?",
             "ar": "بماذا تعد بدلاً من تاريخ؟"},
        ],
    },
    discussion={
        "headline": "Role-play",
        "headlineAr": "لعب الأدوار",
        "en": "A must give a customer something today. B will not guess and "
              "must offer something better than a guess. End with a form of "
              "words A can say on the telephone immediately, with no date in "
              "it.",
        "ar": "أ يجب أن يعطي زبوناً شيئاً اليوم. وب لن يخمّن وعليه أن يعرض "
              "شيئاً أفضل من تخمين. اختموا بصياغة يستطيع أ أن يقولها على "
              "الهاتف فوراً، بلا تاريخ فيها."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5cconv3")
