# -*- coding: utf-8 -*-
"""Unit 7, Grammar — Part 2: reported speech (say · tell · ask).

Treatment B. Every answer is the Student Book's own (P2 A-J).
"""
import common
from common import teach

Q = common.blocks([
    (teach("The difference that every learner gets wrong once.",
           "الفرق الذي يخطئ فيه كل متعلّم مرة.",
           icon="training",
           note="SAY when you do not name the listener · TELL when you do — "
                "she SAID that… · she TOLD HIM that…",
           noteAr="say حين لا تسمّي المستمع · وtell حين تسمّيه — she said "
                  "that… · she told him that…"),
     "She ____ me the price included delivery.",
     "____ لي إنّ السعر يشمل التسليم.",
     ["said", "told"], 1, 3,
     "Told — the listener is named. We never say “she said me”.",
     "told — فالمستمع مُسمّى. ولا نقول «she said me» أبداً.",
     "clerk", True),

    (None,
     "They ____ they would confirm on Thursday.",
     "____ إنهم سيؤكّدون الخميس.",
     ["told", "said"], 1, 3,
     "Said — no listener is named. We never say “they told that”.",
     "said — فلا مستمع مُسمّى. ولا نقول «they told that» أبداً.",
     "email_confirm", True),

    (None,
     "I ____ him that we had it in stock.",
     "____ه أنّ لدينا منه مخزوناً.",
     ["said", "told"], 1, 3,
     "Told him. Say that…, but tell somebody that…",
     "told him. فـ say that…، أما tell فـ tell somebody that…",
     "crate", True),

    (teach("What was present becomes past.",
           "ما كان حاضراً يصير ماضياً.",
           icon="two_clocks",
           note="the verb steps back one tense — “we have it” → she said "
                "they HAD it · “I will pay” → he said he WOULD pay",
           noteAr="يتراجع الفعل زمناً واحداً — «we have it» ← she said they "
                  "had it · «I will pay» ← he said he would pay"),
     "“We have it in stock.” → She said they ____ it in stock.",
     "«لدينا منه مخزون». ← قالت إنّ لديهم ____ منه مخزوناً.",
     ["have", "had"], 1, 3,
     "Had. The present steps back to the past.",
     "had. فالحاضر يتراجع إلى الماضي.",
     "two_clocks", True),

    (None,
     "“I will pay in sixty days.” → He said he ____ pay in sixty days.",
     "«سأدفع في ستين يوماً». ← قال إنه ____ يدفع في ستين يوماً.",
     ["will", "would"], 1, 3,
     "Would. “Will” steps back to “would”.",
     "would. فـ«will» تتراجع إلى «would».",
     "credit_line", True),

    (teach("The pronouns and the times move as well.",
           "والضمائر والأزمنة تتحرّك أيضاً.",
           icon="swap",
           note="I → he or she · we → they · today → that day · yesterday → "
                "the day before · tomorrow → the next day",
           noteAr="I ← he أو she · we ← they · today ← that day · yesterday "
                  "← the day before · tomorrow ← the next day"),
     "“Our price is firm this month.” → She said their price was firm ____.",
     "«سعرنا ثابت هذا الشهر». ← قالت إنّ سعرهم كان ثابتاً ____.",
     ["this month", "that month"], 1, 3,
     "That month. “This” becomes “that” once you are reporting later.",
     "that month. فـ«this» تصير «that» حين تبلّغ لاحقاً.",
     "calendar2", True),

    (teach("A reported question is not a question any more.",
           "السؤال المُبلَّغ لم يبقَ سؤالاً.",
           icon="question",
           note="use ASK, put the words back into statement order, and add "
                "IF or WHETHER for a yes/no question",
           noteAr="استخدم ask، وأعد الكلمات إلى ترتيب الجملة الخبرية، "
                  "وأضف if أو whether لسؤال نعم/لا"),
     "“Do you have cement?” → He asked ____.",
     "«هل لديكم إسمنت؟» ← سأل ____.",
     ["did we have cement", "if we had cement"], 1, 3,
     "If we had cement. No question word order, and no auxiliary “did”.",
     "if we had cement. فلا ترتيب سؤال، ولا فعل مساعد «did».",
     "cement", True),

    (None,
     "“Can I pay in sixty days?” → He asked ____.",
     "«هل أستطيع الدفع في ستين يوماً؟» ← سأل ____.",
     ["if he could pay in sixty days", "could he pay in sixty days"], 0, 3,
     "If he could pay in sixty days. “Can” steps back to “could”, and “I” "
     "becomes “he”.",
     "if he could pay in sixty days. فـ«can» تتراجع إلى «could»، و«I» تصير "
     "«he».",
     "credit_line", True),

    (teach("A wh- question keeps its question word.",
           "سؤال الاستفهام يحفظ كلمة استفهامه.",
           icon="ref_line",
           note="“Where is the site?” → she asked WHERE THE SITE WAS — the "
                "word stays, the order changes",
           noteAr="«Where is the site?» ← she asked where the site was — "
                  "الكلمة تبقى، والترتيب يتغيّر"),
     "“Where is the site?” → He asked ____.",
     "«أين الموقع؟» ← سأل ____.",
     ["where was the site", "where the site was"], 1, 3,
     "Where the site was. Keep the question word, lose the question order.",
     "where the site was. احفظ كلمة الاستفهام، واترك ترتيب السؤال.",
     "globe_scan", True),

    (None,
     "“How much is a tonne?” → The customer asked ____.",
     "«بكم الطنّ؟» ← سأل العميل ____.",
     ["how much a tonne was", "how much was a tonne"], 0, 3,
     "How much a tonne was. The same rule, every time.",
     "how much a tonne was. القاعدة نفسها، في كل مرة.",
     "price_tag", True),

    (teach("Watch out! Never use “say” with a person.",
           "احترس! لا تستخدم «say» مع شخص أبداً.",
           icon="no_edit",
           note="WRONG: he said me · RIGHT: he told me — and WRONG: she "
                "told that · RIGHT: she said that",
           noteAr="خطأ: he said me · صواب: he told me — وخطأ: she told that "
                  "· صواب: she said that"),
     "Correct this: “He said me he needed 200 tonnes.”",
     "صحّح هذه: «He said me he needed 200 tonnes».",
     ["He told me he needed 200 tonnes.",
      "He said to me that he needed 200 tonnes."], 0, 3,
     "He told me. With a listener, use “tell”.",
     "He told me. فمع مستمع، استخدم tell.",
     "clerk", True),

    (None,
     "Correct this: “She told that the price was delivered.”",
     "صحّح هذه: «She told that the price was delivered».",
     ["She asked that the price was delivered.",
      "She said that the price was delivered."], 1, 3,
     "She said that… “Tell” needs a person after it.",
     "She said that… فـtell تحتاج شخصاً بعدها.",
     "lorry", True),

    (teach("Watch out! A reported question keeps no auxiliary.",
           "احترس! السؤال المُبلَّغ لا يحفظ فعلاً مساعداً.",
           icon="block_rule",
           note="WRONG: he asked did we have it · RIGHT: he asked if we had "
                "it — and WRONG: she asked where is the site",
           noteAr="خطأ: he asked did we have it · صواب: he asked if we had "
                  "it — وخطأ: she asked where is the site"),
     "Correct this: “He asked did we have cement.”",
     "صحّح هذه: «He asked did we have cement».",
     ["He asked if we had cement.", "He asked do we have cement."], 0, 3,
     "He asked if we had cement. The “did” goes, and the order is a "
     "statement.",
     "He asked if we had cement. فـ«did» تذهب، والترتيب ترتيب جملة خبرية.",
     "cement", True),

    (None,
     "Correct this: “She asked me where is the site.”",
     "صحّح هذه: «She asked me where is the site».",
     ["She asked me where was the site.", "She asked me where the site was."],
     1, 3,
     "She asked me where the site was. The question word stays; the order "
     "does not.",
     "She asked me where the site was. فكلمة الاستفهام تبقى؛ والترتيب لا "
     "يبقى.",
     "globe_scan", True),
])

LESSON = common.quiz(
    unit=common.UNIT[7], number="Grammar",
    title="say · tell · ask",
    titleAr="say · tell · ask",
    setting="Part 2 · reported speech · two conversations, carried to one "
            "desk",
    settingAr="الجزء الثاني · الكلام المنقول · محادثتان، تُحمَلان إلى مكتب "
              "واحد",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "A rule, a picture, and two examples",
             "ar": "قاعدة وصورة ومثالان", "icon": "training"},
            {"en": "Then a question — and the video waits",
             "ar": "ثم سؤال — والفيديو ينتظر", "icon": "question"},
            {"en": "Answer out loud before the ring closes",
             "ar": "أجب بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, with the reason",
             "ar": "ثم الجواب، مع السبب", "icon": "approve"},
        ],
        "teaser": {
            "en": "Information inside a company travels by being repeated. "
                  "Three verbs carry it — say, tell and ask — and the way "
                  "you choose between them is almost mechanical once you "
                  "see it.",
            "ar": "المعلومة داخل الشركة تنتقل بأن تُكرَّر. وثلاثة أفعال "
                  "تحملها — say وtell وask — وطريقة الاختيار بينها تكاد "
                  "تكون آلية حين تراها."},
    },
    vocab={
        "headline": "The form, in one line",
        "headlineAr": "الصيغة، في سطر",
        "items": [
            {"term": "say (that) + clause",
             "def": "no listener named: she said that the price was "
                    "delivered",
             "ar": "say (that) + جملة",
             "arDef": "لا مستمع مُسمّى: قالت إنّ السعر مُسلَّم",
             "icon": "broadcast"},
            {"term": "tell + somebody + (that) + clause",
             "def": "listener named: she told him that it was delivered",
             "ar": "tell + شخص + (that) + جملة",
             "arDef": "المستمع مُسمّى: أخبرته أنه مُسلَّم", "icon": "clerk"},
            {"term": "ask + if / whether + statement",
             "def": "a yes/no question: he asked if we had cement",
             "ar": "ask + if / whether + جملة خبرية",
             "arDef": "سؤال نعم/لا: سأل إن كان لدينا إسمنت",
             "icon": "question"},
            {"term": "ask + wh-word + statement",
             "def": "he asked where the site was",
             "ar": "ask + كلمة استفهام + جملة خبرية",
             "arDef": "سأل أين كان الموقع", "icon": "ref_line"},
            {"term": "the verb steps back one tense",
             "def": "have → had · will → would · can → could",
             "ar": "يتراجع الفعل زمناً واحداً",
             "arDef": "have ← had · will ← would · can ← could",
             "icon": "two_clocks"},
            {"term": "not: he asked did we have it",
             "def": "no auxiliary, no question order",
             "ar": "لا: he asked did we have it",
             "arDef": "لا فعل مساعد، ولا ترتيب سؤال", "icon": "no_edit"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Name the listener and you need “tell”; leave them out and you "
              "need “say”. Report a question with “ask”, add “if” for a "
              "yes/no, keep the question word for a wh-, and step every "
              "verb back one tense.",
        "ar": "سمِّ المستمع فتحتاج tell؛ واتركه فتحتاج say. وأبلغ السؤال "
              "بـask، وأضف if لسؤال نعم/لا، واحفظ كلمة الاستفهام لسؤال "
              "الاستفهام، وتراجع بكل فعل زمناً واحداً.",
        "icon": "match_docs"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Report two things a colleague or a customer said to you this "
              "week — one with “told” and one with “asked if”. Then report "
              "one thing you refused, and the reason you gave.",
        "ar": "أبلغ أمرين قالهما لك زميل أو عميل هذا الأسبوع — واحداً "
              "بـ«told» وآخر بـ«asked if». ثم أبلغ أمراً رفضته، والسبب "
              "الذي أعطيته."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u7gram")
