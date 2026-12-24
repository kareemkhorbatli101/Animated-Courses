# -*- coding: utf-8 -*-
"""Companion Unit 7, Grammar — say, tell, ask and reported speech."""
import common
from common import teach

Q = common.blocks([
    (teach("TELL needs a person straight after it. SAY does not take one at "
           "all.",
           "tell تحتاج شخصاً مباشرة بعدها، و say لا تأخذ شخصاً أبداً.",
           icon="role_card",
           note="He told her that… · He said that… · Not: he said her",
           noteAr="He told her that… · He said that… · وخطأ: he said her"),
     "Which is right?",
     "أيها صحيح؟",
     ["He said her that the cement had arrived.",
      "He told her that the cement had arrived."],
     1, 4,
     "TELL takes the person. SAY never does.",
     "tell تأخذ الشخص، و say لا تأخذه أبداً.",
     "no_edit", True),

    (None,
     "And the other way round: “He ____ that the lorry was full.”",
     "وبالعكس: «He ____ that the lorry was full».",
     ["told", "said"], 1, 4,
     "No person here, so SAY. TOLD would need somebody after it.",
     "لا شخص هنا، إذاً say. أما told فتحتاج شخصاً بعدها.",
     "lorry", True),

    (teach("The verb steps back one tense. Present becomes past, WILL "
           "becomes WOULD, CAN becomes COULD.",
           "يتراجع الفعل زمناً واحداً: المضارع يصير ماضياً، و will تصير "
           "would، و can تصير could.",
           icon="two_clocks",
           note="I need bar → He said he needed bar",
           noteAr="I need bar ← He said he needed bar"),
     "Report: “I will call back at four.”",
     "انقل: «سأعاود الاتصال في الرابعة».",
     ["He said he will call back at four.",
      "He said he would call back at four."],
     1, 4,
     "WILL becomes WOULD. One step back, every time.",
     "will تصير would. خطوة واحدة إلى الوراء في كل مرة.",
     "phone_call", True),

    (None,
     "Report: “The Thursday lorry is full.”",
     "انقل: «شاحنة الخميس ممتلئة».",
     ["He said the Thursday lorry is full.",
      "He said the Thursday lorry was full."],
     1, 4,
     "IS becomes WAS. The lorry may still be full; the grammar steps back "
     "anyway.",
     "is تصير was. وقد تظل الشاحنة ممتلئة، لكن القاعدة تتراجع على أي حال.",
     "lorry", True),

    (teach("One exception: if the fact is still true now, you may leave the "
           "tense alone.",
           "استثناء واحد: إن كانت الحقيقة ما زالت صحيحة الآن، يجوز إبقاء "
           "الزمن.",
           icon="history_good",
           note="He said the depot closes at five. (both forms correct)",
           noteAr="He said the depot closes at five. (كلتا الصيغتين صحيحة)"),
     "“He said the depot closes at five.” Is that correct?",
     "«He said the depot closes at five». هل هذا صحيح؟",
     ["No, it must be closed.", "Yes, because it still closes at five."],
     1, 5,
     "Both forms are correct here. Choose the one that sounds right to you.",
     "كلتا الصيغتين صحيحة هنا. اختر ما يبدو صحيحاً لك.",
     "clock_late", True),

    (teach("ASK carries questions. Use WHETHER or IF for yes-or-no.",
           "ask تحمل الأسئلة. واستخدم whether أو if لأسئلة نعم أو لا.",
           icon="question",
           note="He asked whether delivery was included.",
           noteAr="سأل إن كان التسليم مشمولاً."),
     "Report: “Is delivery included?”",
     "انقل: «هل التسليم مشمول؟»",
     ["He asked was delivery included.",
      "He asked whether delivery was included."],
     1, 4,
     "WHETHER, and then an ordinary sentence. No inversion.",
     "whether ثم جملة عادية، بلا قلب.",
     "lorry", True),

    (teach("In a reported question there is no DO, no DID, no inversion and "
           "no question mark.",
           "في السؤال المنقول لا do ولا did ولا قلب ولا علامة استفهام.",
           icon="no_edit",
           note="Not: He asked me where is the site.",
           noteAr="خطأ: He asked me where is the site."),
     "Find the mistake.",
     "جد الخطأ.",
     ["He asked me where the site was.",
      "He asked me where is the site."],
     1, 4,
     "The question word stays; the word order becomes a statement.",
     "تبقى أداة الاستفهام ويصير ترتيب الكلمات ترتيب جملة خبرية.",
     "globe_scan", True),

    (None,
     "Report: “How much is 16-millimetre bar?”",
     "انقل: «كم سعر حديد ١٦ ملم؟»",
     ["He asked how much 16-millimetre bar was.",
      "He asked how much was 16-millimetre bar?"],
     0, 5,
     "No inversion and no question mark, even though a question was asked.",
     "لا قلب ولا علامة استفهام، وإن كان السؤال قد طُرح.",
     "price_tag", True),

    (teach("ASK also needs the person when you name one: he asked me, she "
           "asked him.",
           "ask تحتاج الشخص أيضاً إن سمّيته: he asked me، she asked him.",
           icon="users_group",
           note="He asked whether… · He asked me whether…",
           noteAr="He asked whether… · He asked me whether…"),
     "Which is wrong?",
     "أيها خاطئ؟",
     ["He asked whether we could take two bags back.",
      "He asked to me whether we could take two bags back."],
     1, 4,
     "No TO. Ask takes the person directly, like tell.",
     "بلا to. فـ ask تأخذ الشخص مباشرة مثل tell.",
     "no_edit", True),

    (teach("Now the business use. A reported message must carry what the "
           "person wanted DONE.",
           "والآن الاستعمال العملي: الرسالة المنقولة يجب أن تحمل ما أراد "
           "المتكلم أن يُفعل.",
           icon="agenda",
           note="He said the lorry was full. He asked whether Sunday was "
                "acceptable.",
           noteAr="قال إن الشاحنة ممتلئة. وسأل إن كان الأحد مقبولاً."),
     "Which message can be acted on?",
     "أي رسالة يمكن التصرف بناءً عليها؟",
     ["Mr. Haitham telephoned about the lorry.",
      "Mr. Haitham said the Thursday lorry was full and asked whether "
      "Sunday was acceptable."],
     1, 5,
     "The second contains a fact and a question. The first contains a name.",
     "الثانية فيها واقعة وسؤال. أما الأولى ففيها اسم.",
     "reminder", True),

    (None,
     "Which detail did the Homs message lack?",
     "أي تفصيل افتقرت إليه رسالة حمص؟",
     ["the price", "the quantity"], 1, 5,
     "A price without a quantity is a guess, so the message cannot be "
     "answered.",
     "السعر بلا كمية تخمين، فلا يمكن الرد على الرسالة.",
     "price_gap", True),

    (teach("Last one. Reported speech is how a business remembers what it "
           "was told.",
           "الأخيرة: الكلام المنقول هو كيف تتذكر الشركة ما قيل لها.",
           icon="ledger",
           note="He said · she asked · they told us — all of it, in "
                "writing",
           noteAr="قال · سألت · أخبرونا — كل ذلك كتابةً"),
     "Why write messages down in reported speech instead of quoting?",
     "لماذا تُكتب الرسائل بالكلام المنقول بدل الاقتباس؟",
     ["Because it is more polite.",
      "Because it records who said it, and what they wanted, in one "
      "sentence."],
     1, 5,
     "Quotation marks need the exact words. Reported speech needs only the "
     "facts, and keeps the owner.",
     "الاقتباس يحتاج الكلمات الحرفية. أما الكلام المنقول فيحتاج الوقائع "
     "فقط، ويحفظ صاحبها.",
     "role_card", True),
])

LESSON = common.quiz(
    unit=common.UNIT[7], number="Grammar",
    title="say, tell, ask and reported speech",
    titleAr="say و tell و ask والكلام المنقول",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Which verb takes a person and which does not",
          "أي فعل يأخذ شخصاً وأيها لا", "role_card"),
         ("The one-step-back rule, and its one exception",
          "قاعدة التراجع خطوة واستثناؤها الوحيد", "two_clocks"),
         ("WHETHER, and reported questions without question marks",
          "whether والأسئلة المنقولة بلا علامات استفهام", "question"),
         ("What makes a message worth passing on",
          "ما يجعل الرسالة تستحق النقل", "reminder")],
        "Half the mistakes in this lesson are about one word: whether you "
        "may put a person after say. You may not.",
        "نصف أخطاء هذه الحصة عن كلمة واحدة: هل يجوز وضع شخص بعد say. لا "
        "يجوز."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("to report", "to tell somebody what another person said", "ينقل",
          "يخبر أحداً بما قاله شخص آخر", "broadcast"),
         ("whether", "the word that carries a yes-or-no question", "إن كان",
          "الكلمة التي تحمل سؤال نعم أو لا", "question"),
         ("inversion", "putting the verb before the subject", "القلب",
          "وضع الفعل قبل الفاعل", "swap"),
         ("a tense", "the time a verb is in", "زمن",
          "الزمن الذي يقع فيه الفعل", "two_clocks"),
         ("a message", "what one person leaves for another", "رسالة",
          "ما يتركه شخص لآخر", "reminder")]),
    quiz=Q,
    takeaway=common.takeaway(
        "SAY takes no person, TELL needs one, ASK carries questions with "
        "WHETHER and no question mark. Step the verb back one tense — and "
        "always write down what the person wanted done.",
        "say لا تأخذ شخصاً، و tell تحتاج شخصاً، و ask تحمل الأسئلة بـ whether "
        "وبلا علامة استفهام. تراجع بالفعل زمناً واحداً — واكتب دائماً ما أراد "
        "المتكلم أن يُفعل.",
        "two_clocks"),
    discussion=common.talk(
        "Report the last three messages somebody left for you, out loud, "
        "each in one sentence that names what they wanted done.",
        "انقل آخر ثلاث رسائل تركها لك أحدهم، بصوت مسموع، كل منها في جملة "
        "تسمّي ما أراده.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u7gram")
