# -*- coding: utf-8 -*-
"""Companion Unit 9, Listening 1 — Audio 1: What was happening when it stopped?"""
import common
from common import cue

SPK = {
    "tarek": common.person("tarek", "head office, Damascus",
                           "practice_office", "left",
                           placeAr="الإدارة العامة، دمشق"),
    "bilal": common.person("bilal", "head office, Damascus",
                           "practice_office", "right",
                           placeAr="الإدارة العامة، دمشق"),
}

D = [
    ("tarek", "Sit down. Tell me what happened on Tuesday night.",
     "اجلس. قل لي ماذا حدث ليلة الثلاثاء.", "neutral",
     [cue("happened", "question", "what happened?", tone="key")]),
    ("bilal", "The generator stopped at twenty past eleven.",
     "توقف المولّد في الحادية عشرة وعشرين دقيقة.", "neutral",
     [cue("stopped", "freeze", "past simple · the blow", tone="key",
          term=True)]),
    ("tarek", "That is what happened. What was happening before it stopped?",
     "هذا ما حدث. فماذا كان يحدث قبل أن يتوقف؟", "neutral",
     [cue("was", "two_clocks", "what WAS HAPPENING?", tone="key",
          term=True)]),
    ("bilal", "Nothing unusual. It was a normal shift.",
     "لا شيء غير معتاد. كانت وردية عادية.", "neutral",
     [cue("normal", "question", "“a normal shift”", tone="warn")]),
    ("tarek", "Describe the normal shift. At eleven o'clock, what was "
     "moving?",
     "صف الوردية العادية. في الحادية عشرة، ما الذي كان يتحرك؟", "neutral",
     [cue("moving", "factory", "what was moving at eleven?", tone="key")]),
    ("bilal", "The line was running a 300-tonne batch. The yard was loading.",
     "كان الخط ينتج دفعة ثلاثمئة طن. وكانت الساحة تحمّل.", "neutral",
     [cue("running", "factory", "the line WAS RUNNING", tone="key"),
      cue("loading", "crane", "the yard WAS LOADING")]),
    ("tarek", "Good. What else?",
     "جيد. وماذا أيضاً؟", "neutral",
     [cue("else", "question", "what else?")]),
    ("bilal", "Two lorries were waiting at the gate for the morning run.",
     "كانت شاحنتان تنتظران عند البوابة لرحلة الصباح.", "neutral",
     [cue("waiting", "lorry", "two lorries WERE WAITING", tone="key")]),
    ("tarek", "And where was the engineer?",
     "وأين كان المهندس؟", "neutral",
     [cue("where", "question", "where was the engineer?")]),
    ("bilal", "He was on leave. In Tartous, until Saturday.",
     "كان في إجازة، في طرطوس حتى السبت.", "concerned",
     [cue("leave", "empty_account", "the engineer was away", tone="bad")]),
    ("tarek", "You see what you are telling me now?",
     "أترى ماذا تخبرني الآن؟", "neutral",
     [cue("see", "inspect", "do you see it now?")]),
    ("bilal", "That the generator was not the only problem.",
     "أن المولّد لم يكن المشكلة الوحيدة.", "surprised",
     [cue("only", "flag_alert", "not the only problem", tone="key")]),
    ("tarek", "The generator was the smallest problem. Where was the part?",
     "كان المولّد أصغر المشاكل. فأين كانت القطعة؟", "neutral",
     [cue("smallest", "variance", "the smallest problem", tone="key")]),
    ("bilal", "In Aleppo. Although we had two spares last year, we used both "
     "of them.",
     "في حلب. ومع أنه كان لدينا احتياطيان العام الماضي، استعملناهما كليهما.",
     "concerned",
     [cue("Although", "split", "ALTHOUGH · the surprise half", tone="key",
          term=True)]),
    ("tarek", "So nobody replaced them. That is a scene, not an accident.",
     "إذاً لم يستبدلهما أحد. هذا مشهد لا حادث.", "concerned",
     [cue("scene", "city", "a scene, not an accident", tone="key",
          term=True)]),
    ("bilal", "I understand. I was reporting the event and not the scene.",
     "فهمت. كنت أبلّغ عن الحدث لا عن المشهد.", "neutral",
     [cue("reporting", "log_list", "the event, not the scene",
          tone="key")]),
    ("tarek", "Everybody does. Now the customer. Who was telephoning him?",
     "الجميع يفعل ذلك. والآن الزبون: من كان يتصل به؟", "neutral",
     [cue("telephoning", "phone_call", "who WAS TELEPHONING him?",
          tone="key")]),
    ("bilal", "Nobody was. We were all working on the generator.",
     "لا أحد. كنا جميعاً نعمل على المولّد.", "concerned",
     [cue("Nobody", "phone_off", "nobody was", tone="bad")]),
    ("tarek", "Write that sentence in the report, exactly as you said it. "
     "That is the finding.",
     "اكتب تلك الجملة في التقرير كما قلتها تماماً. فتلك هي النتيجة.",
     "neutral",
     [cue("finding", "handwritten", "that sentence IS the finding",
          tone="good")]),
]

LESSON = common.dialogue(
    unit=common.UNIT[9], number="Listening 1 · Audio 1",
    mode="inPerson",
    title="What was happening when it stopped?",
    titleAr="ماذا كان يحدث حين توقف؟",
    setting="head office, the morning after · one question asked four "
            "different ways",
    settingAr="الإدارة العامة في صباح اليوم التالي · سؤال واحد بأربع صيغ",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("The difference between what happened and what was happening",
          "الفرق بين ما حدث وما كان يحدث", "two_clocks"),
         ("Four things that were already in motion",
          "أربعة أمور كانت متحركة أصلاً", "factory"),
         ("Where the spare part was, and why",
          "أين كانت قطعة الغيار ولماذا", "split"),
         ("The one sentence Mr. Tarek calls the finding",
          "الجملة التي يسمّيها السيد طارق النتيجة", "handwritten")],
        "He came to report a generator. He leaves having reported an "
        "engineer on leave, a missing spare and a customer nobody "
        "telephoned.",
        "جاء ليبلّغ عن مولّد، ويغادر وقد أبلغ عن مهندس في إجازة وقطعة غيار "
        "مفقودة وزبون لم يتصل به أحد."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a breakdown", "a machine or a vehicle that stops working",
          "عطل", "آلة أو مركبة تتوقف عن العمل", "freeze"),
         ("a shift", "the hours one team works", "وردية",
          "الساعات التي يعمل فيها فريق", "clock_fast"),
         ("a spare", "a part kept ready in case one fails",
          "قطعة احتياطية", "قطعة تُحفظ جاهزة تحسباً للعطل", "patch"),
         ("a scene", "everything that was already happening", "مشهد",
          "كل ما كان يحدث أصلاً", "city"),
         ("a finding", "the thing an investigation discovers", "نتيجة",
          "ما يكتشفه التحقيق", "inspect")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Anybody can report what happened. Reporting what was already "
        "happening is what finds the engineer on leave, the empty shelf and "
        "the telephone call nobody made.",
        "أي أحد يستطيع الإبلاغ عما حدث. أما الإبلاغ عما كان يحدث أصلاً فهو ما "
        "يكشف المهندس في إجازة والرف الفارغ والمكالمة التي لم يجرها أحد.",
        "two_clocks"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What happened at twenty past eleven?",
          "ماذا حدث في الحادية عشرة وعشرين دقيقة؟"),
         ("Name three things that were already happening.",
          "اذكر ثلاثة أمور كانت تحدث أصلاً."),
         ("Where was the engineer, and until when?",
          "أين كان المهندس وحتى متى؟"),
         ("Why was the spare part in Aleppo?",
          "لماذا كانت قطعة الغيار في حلب؟"),
         ("Which sentence does Mr. Tarek call the finding?",
          "أي جملة يسمّيها السيد طارق النتيجة؟")]),
    discussion=common.talk(
        "Mr. Tarek says the generator was the smallest problem. Do you agree "
        "— and what was the largest?",
        "يقول السيد طارق إن المولّد كان أصغر المشاكل. هل توافق — وما كانت "
        "أكبرها؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u9a1")
