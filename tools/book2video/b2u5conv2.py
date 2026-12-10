# -*- coding: utf-8 -*-
"""Unit 5, Conversation 2 — Part 3 D2: at the depot gate."""
import common

SPK = {
    "dana": {
        "name": "Ms. Dana", "role": "depot supervisor",
        "roleAr": "مشرفة المستودع",
        "place": "the depot, Damascus", "placeAr": "المستودع، دمشق",
        "backdrop": "damascus", "side": "left", "look": "huda",
        "color": "#f28fb1", "voice": "en-US-JennyNeural", "rate": "-4%",
        "arVoice": "ar-SY-AmanyNeural", "arRate": "-4%"},
    "samir": {
        "name": "Mr. Samir", "role": "Komosh freight", "roleAr": "شحن كوموش",
        "place": "the port, Lattakia", "placeAr": "الميناء، اللاذقية",
        "backdrop": "port", "side": "right", "look": "kamau",
        "color": "#4fd1a5", "voice": "en-GB-ThomasNeural", "rate": "-6%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

T = common.turns([
    ("dana", "Samir, the first eighteen are in. Were the seals checked at "
             "the port?",
     "سمير، الثماني عشرة الأولى وصلت. هل فُحصت الأختام في الميناء؟",
     "neutral",
     [{"at": "eighteen", "icon": "crate", "label": "the first 18 are in"}]),
    ("samir", "They were. Four containers were opened by customs, so those "
              "four carry new seal numbers.",
     "فُحصت. فُتحت أربع حاويات من الجمارك، فتلك الأربع تحمل أرقام أختام "
     "جديدة.",
     "neutral",
     [{"at": "Four", "icon": "inspect", "label": "4 opened · new seals"}]),
    ("dana", "Which four? My sheet has the old numbers.",
     "أيّ أربع؟ ورقتي فيها الأرقام القديمة.",
     "concerned",
     [{"at": "old", "icon": "no_edit", "label": "her sheet is the old one"}]),
    ("samir", "They are listed on the release order. I am sending you a "
              "photograph now.",
     "هي مُدرَجة على أمر الإفراج. أرسل لك صورة الآن.",
     "helpful",
     [{"at": "release", "icon": "stamp_ok", "label": "on the release order"}]),
    ("dana", "Good. Anything damaged?",
     "جيد. وهل تضرّر شيء؟",
     "neutral",
     [{"at": "damaged", "icon": "question", "label": "“anything damaged?”"}]),
    ("samir", "One container has a bent door. It was not opened by customs "
              "— that happened at sea.",
     "حاوية واحدة بابها منثنٍ. ولم تُفتح من الجمارك — حدث ذلك في البحر.",
     "serious",
     [{"at": "bent", "icon": "crate", "label": "a bent door, at sea"}]),
    ("dana", "Then I will photograph it before it is unloaded, not after. If "
             "we unload first, nobody can prove anything.",
     "فسأصوّرها قبل أن تُفرَّغ، لا بعد. وإن فرّغنا أولاً، لم يستطع أحد "
     "إثبات شيء.",
     "decisive",
     [{"at": "before", "icon": "inspect", "label": "photograph before unloading"}]),
    ("samir", "Agreed. Photograph the seal, the door and the number, all in "
              "one picture.",
     "متّفقان. صوّري الختم والباب والرقم، كلها في صورة واحدة.",
     "firm",
     [{"at": "one", "icon": "match_docs", "label": "all in one picture"}]),
])

LESSON = common.dialogue(
    unit=common.UNIT[5], number="Conversation 2",
    title="At the depot gate",
    titleAr="عند بوّابة المستودع",
    mode="phone",
    setting="Part 3 · eleven days later, inside Syria · eighteen containers "
            "in, four with new seals, and one bent door",
    settingAr="الجزء الثالث · بعد أحد عشر يوماً، داخل سوريا · ثماني عشرة "
              "حاوية دخلت، أربع بأختام جديدة، وباب واحد منثنٍ",
    speakers=SPK,
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "How many containers have arrived",
             "ar": "كم حاوية وصلت", "icon": "crate"},
            {"en": "Why four carry new seal numbers",
             "ar": "لماذا تحمل أربع أرقام أختام جديدة", "icon": "inspect"},
            {"en": "Where the new numbers are listed",
             "ar": "أين تُدرَج الأرقام الجديدة", "icon": "stamp_ok"},
            {"en": "Why the photograph comes first",
             "ar": "لماذا تأتي الصورة أولاً", "icon": "match_docs"},
        ],
        "teaser": {
            "en": "Two people, one list each, and the lists do not agree. In "
                  "ninety seconds they establish why, fix it, and protect a "
                  "claim that has not been made yet.",
            "ar": "شخصان، لكلٍّ قائمة، والقائمتان لا تتّفقان. وفي تسعين "
                  "ثانية يثبتان السبب، ويصلحانه، ويحميان مطالبة لم تُقدَّم "
                  "بعد."},
    },
    vocab={
        "headline": "Six phrases to borrow",
        "headlineAr": "ست عبارات لتستعيرها",
        "items": [
            {"term": "Were the seals checked at the port?",
             "def": "a past passive question",
             "ar": "هل فُحصت الأختام في الميناء؟",
             "arDef": "سؤال بالمجهول في الماضي", "icon": "question"},
            {"term": "Four containers were opened by customs.",
             "def": "passive with by + agent, when it matters",
             "ar": "فُتحت أربع حاويات من الجمارك",
             "arDef": "مجهول مع by + الفاعل، حين يهمّ", "icon": "inspect"},
            {"term": "They are listed on the release order.",
             "def": "point to the document, not to a memory",
             "ar": "هي مُدرَجة على أمر الإفراج",
             "arDef": "أشر إلى الوثيقة لا إلى ذاكرة", "icon": "stamp_ok"},
            {"term": "It was not opened by customs — that happened at sea.",
             "def": "separate the two possible causes",
             "ar": "لم تُفتح من الجمارك — حدث ذلك في البحر",
             "arDef": "افصل بين السببين المحتملين", "icon": "cargo_ship"},
            {"term": "I will photograph it before it is unloaded.",
             "def": "protect the evidence before you move the goods",
             "ar": "سأصوّرها قبل أن تُفرَّغ",
             "arDef": "احمِ الدليل قبل أن تحرّك البضاعة", "icon": "shield"},
            {"term": "The seal, the door and the number, all in one picture.",
             "def": "one picture that proves three things",
             "ar": "الختم والباب والرقم، كلها في صورة واحدة",
             "arDef": "صورة واحدة تثبت ثلاثة أشياء", "icon": "match_docs"},
        ],
    },
    dialogue=T,
    takeaway={
        "en": "When a container is opened at customs, the old seal is "
              "destroyed and a new number appears on the release order. Give "
              "the gate both lists, and photograph any damage before you "
              "unload — never after.",
        "ar": "حين تُفتح حاوية في الجمارك، يُتلف الختم القديم ويظهر رقم "
              "جديد على أمر الإفراج. فأعطِ البوّابة القائمتين، وصوّر أيّ "
              "ضرر قبل التفريغ — لا بعده أبداً.",
        "icon": "stamp_ok"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How many containers have arrived at the depot so far?",
             "ar": "كم حاوية وصلت إلى المستودع حتى الآن؟"},
            {"en": "Why do four containers carry new seal numbers?",
             "ar": "لماذا تحمل أربع حاويات أرقام أختام جديدة؟"},
            {"en": "Where are the new seal numbers listed?",
             "ar": "أين تُدرَج أرقام الأختام الجديدة؟"},
            {"en": "Where did the bent door happen, and how do they know?",
             "ar": "أين حدث انثناء الباب، وكيف يعرفان؟"},
            {"en": "Why will Ms. Dana photograph it before unloading?",
             "ar": "لماذا ستصوّرها السيدة دانا قبل التفريغ؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "A gate reports containers with “wrong” seals. Who should "
              "already have had the new numbers, and when? Describe the step "
              "in the passive.",
        "ar": "تُبلّغ بوّابة عن حاويات بأختام «خاطئة». فمَن كان ينبغي أن "
              "تكون لديه الأرقام الجديدة أصلاً، ومتى؟ صِف الخطوة بصيغة "
              "المجهول."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5conv2")
