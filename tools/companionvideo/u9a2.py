# -*- coding: utf-8 -*-
"""Companion Unit 9, Listening 2 — Audio 2: Telling the customer."""
import common
from common import cue

SPK = {
    "rami": common.person("rami", "head office, Damascus", "damascus",
                          "left", placeAr="الإدارة العامة، دمشق"),
    "hamdan": common.guest(
        "Mr. Hamdan", "A trade customer in Homs", "زبون تجاري في حمص",
        "delgado", "en-US-AndrewNeural", "his office in Homs", "boardroom",
        "right", color="#7d6fa8", placeAr="مكتبه في حمص"),
}

D = [
    ("rami", "Mr. Hamdan, this is Rami at Al-Hasan. I have bad news and I "
     "would rather give it to you myself.",
     "سيد حمدان، معك رامي من الحسن. لديّ خبر سيئ وأفضّل أن أبلغك إياه بنفسي.",
     "concerned",
     [cue("myself", "phone_call", "he calls first, himself", tone="key")]),
    ("hamdan", "Go on.",
     "تفضّل.", "neutral",
     [cue("Go", "question", "go on")]),
    ("rami", "Your 300 tonnes will be four days late. It is now leaving on "
     "Monday, not Thursday.",
     "ستتأخر طلبيتكم البالغة ثلاثمئة طن أربعة أيام. ستغادر الاثنين لا "
     "الخميس.", "concerned",
     [cue("late", "clock_late", "four days · Monday, not Thursday",
          tone="bad")]),
    ("hamdan", "Four days. What happened?",
     "أربعة أيام. ماذا حدث؟", "concerned",
     [cue("happened", "question", "what happened?")]),
    ("rami", "Our generator failed on Tuesday night and the line was down "
     "for a day and a half. The spare part came from Aleppo.",
     "تعطّل مولّدنا ليلة الثلاثاء وتوقف الخط يوماً ونصفاً. وجاءت قطعة الغيار "
     "من حلب.", "neutral",
     [cue("failed", "freeze", "the cause, in two sentences", tone="key")]),
    ("hamdan", "And what does that mean for my site?",
     "وماذا يعني ذلك لورشتي؟", "concerned",
     [cue("site", "city", "what does it mean for ME?", tone="key")]),
    ("rami", "Your pour was planned for Friday. It cannot happen on Friday "
     "now.",
     "كان صبّكم مقرراً ليوم الجمعة. ولا يمكن أن يحدث الجمعة الآن.", "neutral",
     [cue("pour", "cement", "he names the customer's own plan",
          tone="key")]),
    ("hamdan", "No, it cannot.",
     "لا، لا يمكن.", "concerned",
     [cue("cannot", "no_stamp", "agreed, and painful")]),
    ("rami", "Here is what we are doing. The first 120 tonnes are already "
     "made and they go out tomorrow.",
     "وإليك ما نفعله: أول مئة وعشرين طناً جاهزة وتخرج غداً.", "neutral",
     [cue("tomorrow", "lorry", "120 tonnes · tomorrow", tone="good")]),
    ("hamdan", "Tomorrow. That is something.",
     "غداً. هذا شيء.", "neutral",
     [cue("something", "approve", "something to work with")]),
    ("rami", "The rest follows on Monday, in two lorries, at our cost for "
     "the second one.",
     "والباقي يتبع الاثنين في شاحنتين، والثانية على حسابنا.", "neutral",
     [cue("cost", "money_part", "two lorries · we pay for one",
          tone="good")]),
    ("hamdan", "And if Monday slips?",
     "وإن تأخر الاثنين؟", "concerned",
     [cue("slips", "question", "and if Monday slips?")]),
    ("rami", "It should not. I will telephone you on Saturday morning "
     "either way, whether there is news or not.",
     "لا ينبغي. وسأتصل بك صباح السبت في الحالتين، سواء كان هناك خبر أم لا.",
     "neutral",
     [cue("either", "reminder", "Saturday, news or no news", tone="good")]),
    ("hamdan", "Saturday. I will expect the call.",
     "السبت. سأنتظر المكالمة.", "neutral",
     [cue("expect", "calendar2", "he will expect it")]),
    ("rami", "You will get it. I am sorry about Friday. I am not going to "
     "apologise twice, so let me say it once properly.",
     "ستصلك. وأنا آسف بشأن الجمعة. ولن أعتذر مرتين، فدعني أقولها مرة واحدة "
     "كما ينبغي.", "warm",
     [cue("apologise", "handshake", "once, properly", tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[9], number="Listening 2 · Audio 2",
    mode="phone",
    title="Telling the customer",
    titleAr="إبلاغ الزبون",
    setting="a telephone call · bad news delivered before it is discovered",
    settingAr="مكالمة هاتفية · خبر سيئ يُبلَّغ قبل أن يُكتشف",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How many days, and which two days are named",
          "كم يوماً، وأي يومين يُذكران", "clock_late"),
         ("What Rami says about the customer's own plan",
          "ماذا يقول رامي عن خطة الزبون نفسه", "cement"),
         ("The two things being done, and who pays",
          "الأمران الجاريان ومن يدفع", "money_part"),
         ("The promise about Saturday",
          "الوعد بشأن السبت", "reminder")],
        "He telephones before the customer finds out. Everything that "
        "follows — the numbers, the lorries, the Saturday call — is only "
        "possible because he went first.",
        "يتصل قبل أن يكتشف الزبون. وكل ما يتبع — الأرقام والشاحنات ومكالمة "
        "السبت — ممكن فقط لأنه بادر."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a delay", "time lost against the plan", "تأخير",
          "وقت ضائع مقابل الخطة", "clock_late"),
         ("a pour", "the day concrete is poured on a site", "صبّ",
          "يوم صبّ الخرسانة في الورشة", "cement"),
         ("to slip", "to move later than planned", "ينزلق",
          "يتأخر عما خُطط له", "calendar2"),
         ("at our cost", "we pay for it, not you", "على حسابنا",
          "نحن ندفع لا أنتم", "money_part"),
         ("to apologise", "to say you are sorry, once", "يعتذر",
          "يقول إنه آسف، مرة واحدة", "handshake")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Telephone before he does. Name what it costs HIM, not what went "
        "wrong with you. Then give two dates, say who pays, and promise one "
        "call whether there is news or not.",
        "اتصل قبل أن يتصل هو. وسمِّ ما يكلفه الأمر هو، لا ما ساء عندك. ثم أعطِ "
        "تاريخين، وقل من يدفع، وعِد بمكالمة واحدة سواء كان هناك خبر أم لا.",
        "phone_early"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("How late is the order, and which two days are named?",
          "كم تأخرت الطلبية، وأي يومين ذُكرا؟"),
         ("What caused the delay?", "ما سبب التأخير؟"),
         ("What does it mean for Mr. Hamdan's site?",
          "ماذا يعني ذلك لورشة السيد حمدان؟"),
         ("What two things is Al-Hasan doing, and who pays for the second "
          "lorry?",
          "ما الأمران اللذان تفعلهما الحسن، ومن يدفع ثمن الشاحنة الثانية؟"),
         ("What exactly does Rami promise about Saturday?",
          "بماذا يعد رامي بالضبط بشأن السبت؟")]),
    discussion=common.talk(
        "Rami says he will not apologise twice. Why is one proper apology "
        "worth more than three weak ones?",
        "يقول رامي إنه لن يعتذر مرتين. فلماذا يساوي اعتذار واحد صحيح أكثر من "
        "ثلاثة ضعيفة؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u9a2")
