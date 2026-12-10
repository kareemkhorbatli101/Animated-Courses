# -*- coding: utf-8 -*-
"""Unit 5, Grammar — Part 2: the passive, present and past simple.

Treatment B. Every answer is the Student Book's own (P2 A/B/C/D/E/G/I/J).
"""
import common
from common import teach

Q = common.blocks([
    (teach("We use the PASSIVE when the action matters more than the person "
           "who does it.",
           "نستخدم المجهول حين يكون الفعل أهمّ من الشخص الذي يفعله.",
           icon="inspect",
           note="“The containers are inspected at the port.” Nobody needs to "
                "say who.",
           noteAr="«تُفحص الحاويات في الميناء». ولا يحتاج أحد أن يقول من."),
     "Why does English say “the containers are inspected”?",
     "لماذا تقول الإنجليزية «تُفحص الحاويات»؟",
     ["because nobody knows who did it",
      "because everybody already knows who does it"], 1, 4,
     "Customs officers inspect containers — it is obvious, so it is left "
     "out.",
     "ضبّاط الجمارك يفحصون الحاويات — وهذا واضح، فيُحذف.",
     "inspect", True),

    (teach("Present passive: AM / IS / ARE + the past participle.",
           "المجهول في المضارع: am / is / are + التصريف الثالث.",
           icon="log_list",
           note="“The declaration IS SUBMITTED on the morning of arrival.”",
           noteAr="«يُقدَّم البيان في صباح الوصول»."),
     "“The containers ____ inspected at the port.”",
     "«____ الحاويات في الميناء».",
     ["is", "are"], 1, 3,
     "Containers is plural, so ARE inspected.",
     "«الحاويات» جمع، فـ are inspected.",
     "crate", True),

    (None,
     "“The duty ____ calculated from the invoice value.”",
     "«____ الرسوم من قيمة الفاتورة».",
     ["are", "is"], 1, 3,
     "Duty is singular, so IS calculated.",
     "«الرسوم» مفرد هنا، فـ is calculated.",
     "statement", True),

    (teach("Past passive: WAS / WERE + the past participle.",
           "المجهول في الماضي: was / were + التصريف الثالث.",
           icon="two_clocks",
           note="“The vessel WAS LOADED on the tenth. The containers WERE "
                "DISCHARGED on the twenty-sixth.”",
           noteAr="«حُمّلت السفينة في العاشر. وفُرّغت الحاويات في السادس "
                  "والعشرين»."),
     "“The vessel ____ loaded on the tenth.”",
     "«____ السفينة في العاشر».",
     ["were", "was"], 1, 3,
     "One vessel, so WAS loaded.",
     "سفينة واحدة، فـ was loaded.",
     "cargo_ship", True),

    (None,
     "“Four containers ____ opened at the port.”",
     "«____ أربع حاويات في الميناء».",
     ["was", "were"], 1, 3,
     "Four containers is plural, so WERE opened.",
     "أربع حاويات جمع، فـ were opened.",
     "crate", True),

    (teach("Build the passive from the PAST PARTICIPLE, not the past simple.",
           "ابنِ المجهول من التصريف الثالث، لا من الماضي البسيط.",
           icon="alert_mail",
           note="send → SENT · hold → HELD · take → TAKEN · pay → PAID · "
                "give → GIVEN",
           noteAr="send → sent · hold → held · take → taken · pay → paid · "
                  "give → given"),
     "Which is correct?",
     "ما الصحيح؟",
     ["The papers were send by courier.",
      "The papers were sent by courier."], 1, 4,
     "WERE SENT — the past participle of send is sent, not send.",
     "were sent — فالتصريف الثالث لـ send هو sent لا send.",
     "email_doc", True),

    (None,
     "“The consignment ____ for two days last week.” (hold)",
     "«____ الشحنة يومين الأسبوع الماضي». (hold)",
     ["was hold", "was held"], 1, 3,
     "The past participle of hold is held.",
     "التصريف الثالث لـ hold هو held.",
     "hold_back", True),

    (teach("Do NOT use the passive with a verb that takes no object.",
           "لا تستخدم المجهول مع فعل لا يأخذ مفعولاً.",
           icon="block_rule",
           note="✗ The ship was arrived.  ✓ The ship arrived.",
           noteAr="✗ The ship was arrived.  ✓ The ship arrived."),
     "Which is correct?",
     "ما الصحيح؟",
     ["The ship was arrived on the twenty-fifth.",
      "The ship arrived on the twenty-fifth."], 1, 4,
     "Arrive takes no object, so it has no passive at all.",
     "arrive لا يأخذ مفعولاً، فلا مجهول له أصلاً.",
     "cargo_ship", True),

    (teach("Leave out the doer when it is obvious.",
           "احذف الفاعل حين يكون واضحاً.",
           icon="no_name",
           note="“Customs inspect the containers.” → “The containers are "
                "inspected.”",
           noteAr="«تفحص الجمارك الحاويات». → «تُفحص الحاويات»."),
     "Make it passive: “Someone opened four containers.”",
     "اجعلها مجهولة: «فتح أحدهم أربع حاويات».",
     ["Four containers were opened by someone.",
      "Four containers were opened."], 1, 4,
     "“Someone” adds nothing, so it goes.",
     "«أحدهم» لا تضيف شيئاً، فتذهب.",
     "crate", True),

    (teach("Keep the doer when naming them adds information.",
           "احفظ الفاعل حين تضيف تسميته معلومة.",
           icon="handshake",
           note="“The chamber issued the certificate.” → “The certificate was "
                "issued BY THE CHAMBER.”",
           noteAr="«أصدرت الغرفة الشهادة». → «أُصدرت الشهادة من الغرفة»."),
     "Make it passive: “Komosh cleared the goods.”",
     "اجعلها مجهولة: «خلّصت كوموش البضاعة».",
     ["The goods were cleared.", "The goods were cleared by Komosh."], 1, 4,
     "Which company cleared them matters, so keep BY KOMOSH.",
     "أيّ شركة خلّصتها أمر يهمّ، فاحفظ by Komosh.",
     "partnership", True),

    (teach("Turning a passive back into an active sentence.",
           "تحويل المجهول إلى معلوم مرة أخرى.",
           icon="swap",
           note="“The goods are cleared by Komosh.” → “Komosh clears the "
                "goods.”",
           noteAr="«تُخلَّص البضاعة من كوموش». → «تخلّص كوموش البضاعة»."),
     "Make it active: “The steel was loaded by the mill on the tenth.”",
     "اجعلها معلومة: «حُمّل الحديد من المصنع في العاشر».",
     ["The steel loaded the mill on the tenth.",
      "The mill loaded the steel on the tenth."], 1, 4,
     "The doer becomes the subject: the mill loaded the steel.",
     "الفاعل يصبح الفاعل النحوي: المصنع حمّل الحديد.",
     "factory", True),

    (teach("Questions in the passive keep the same shape.",
           "الأسئلة بالمجهول تحفظ الشكل نفسه.",
           icon="question",
           note="“WHEN WAS the vessel LOADED?” · “HOW MANY containers WERE "
                "INSPECTED?”",
           noteAr="«متى حُمّلت السفينة؟» · «كم حاوية فُحصت؟»"),
     "Which question is right?",
     "أيّ سؤال صحيح؟",
     ["When did the vessel loaded?", "When was the vessel loaded?"], 1, 4,
     "WAS + the past participle. The question word goes first.",
     "was + التصريف الثالث. وأداة السؤال تتقدّم.",
     "two_clocks", True),

    (teach("Describing a whole process: the passive is its normal voice.",
           "وصف عملية كاملة: المجهول صيغتها المعتادة.",
           icon="three_docs",
           note="The steel IS LOADED · the containers ARE DISCHARGED · four "
                "ARE INSPECTED · the steel IS HAULED to Damascus",
           noteAr="يُحمّل الحديد · تُفرَّغ الحاويات · تُفحص أربع · ويُنقل "
                  "الحديد إلى دمشق"),
     "“The seal numbers ____ when the container is opened.” (record)",
     "«____ أرقام الأختام حين تُفتح الحاوية». (record)",
     ["record", "are recorded"], 1, 3,
     "The numbers do not record anything — they ARE RECORDED.",
     "الأرقام لا تسجّل شيئاً — بل تُسجَّل.",
     "ledger", True),

    (teach("The last trap: a verb that is NOT a past participle.",
           "الفخّ الأخير: فعل ليس تصريفاً ثالثاً.",
           icon="patch",
           note="✗ The duty is calculate.  ✓ The duty is calculated.  ✗ "
                "cleared FROM Komosh  ✓ cleared BY Komosh",
           noteAr="✗ The duty is calculate.  ✓ The duty is calculated.  ✗ "
                  "cleared from Komosh  ✓ cleared by Komosh"),
     "Which is correct?",
     "ما الصحيح؟",
     ["The goods are cleared from Komosh.",
      "The goods are cleared by Komosh."], 1, 4,
     "The doer follows BY, never FROM.",
     "الفاعل يتبع by، لا from أبداً.",
     "partnership", True),
])

LESSON = common.quiz(
    unit=common.UNIT[5], number="Grammar",
    title="The passive: the voice of a process",
    titleAr="المجهول: صيغة العملية",
    setting="Part 2 · present and past simple passive, by + agent, and the "
            "three mistakes that give it away",
    settingAr="الجزء الثاني · المجهول في المضارع والماضي، وby + الفاعل، "
              "والأخطاء الثلاثة التي تفضحه",
    preview={
        "headline": "What this video does",
        "headlineAr": "ما يفعله هذا الفيديو",
        "lines": [
            {"en": "One rule at a time, with a picture",
             "ar": "قاعدة واحدة في المرة، مع صورة", "icon": "training"},
            {"en": "Then a sentence to finish",
             "ar": "ثم جملة لإكمالها", "icon": "question"},
            {"en": "Say it out loud before the ring closes",
             "ar": "قلها بصوت عالٍ قبل أن تُغلق الحلقة", "icon": "countdown"},
            {"en": "Then the answer, and why",
             "ar": "ثم الجواب، ولماذا", "icon": "approve"},
        ],
        "teaser": {
            "en": "Almost every procedure in the world is written in the "
                  "passive — a shipping update, a safety instruction, a "
                  "bank's terms. Learn it and you can read all of them.",
            "ar": "تكاد كل عملية في العالم تُكتب بالمجهول — تحديث شحنة، "
                  "وتعليمة سلامة، وشروط بنك. تعلّمه فتستطيع قراءتها كلها."},
    },
    vocab={
        "headline": "The form, in six lines",
        "headlineAr": "الصيغة، في ستة أسطر",
        "items": [
            {"term": "present passive",
             "def": "am / is / are + past participle",
             "ar": "المجهول في المضارع",
             "arDef": "am / is / are + التصريف الثالث", "icon": "log_list"},
            {"term": "past passive",
             "def": "was / were + past participle",
             "ar": "المجهول في الماضي",
             "arDef": "was / were + التصريف الثالث", "icon": "two_clocks"},
            {"term": "the doer, if needed",
             "def": "by + person or company",
             "ar": "الفاعل، إن احتيج إليه",
             "arDef": "by + شخص أو شركة", "icon": "handshake"},
            {"term": "the participle, not the past",
             "def": "it was sent, not it was send",
             "ar": "التصريف الثالث لا الماضي",
             "arDef": "it was sent لا it was send", "icon": "alert_mail"},
            {"term": "no object, no passive",
             "def": "the ship arrived — never was arrived",
             "ar": "لا مفعول، فلا مجهول",
             "arDef": "the ship arrived — وليس was arrived", "icon": "block_rule"},
            {"term": "by, never from",
             "def": "cleared by Komosh",
             "ar": "by لا from", "arDef": "cleared by Komosh",
             "icon": "partnership"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Use the passive for the procedure and the active for the "
              "people. Name the doer only when naming them adds something — "
              "and never use the grammar to avoid a sentence you ought to "
              "write.",
        "ar": "استخدم المجهول للعملية والمعلوم للأشخاص. وسمِّ الفاعل فقط حين "
              "تضيف تسميته شيئاً — ولا تستخدم القواعد قطّ لتفادي جملة ينبغي "
              "أن تكتبها.",
        "icon": "scale_fair"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Describe one process at your work in five passive sentences "
              "with no names. Then find the one step where naming the person "
              "really would add information, and rewrite it.",
        "ar": "صِف عملية واحدة في عملك بخمس جمل مجهولة بلا أسماء. ثم جد "
              "الخطوة الواحدة التي تضيف فيها تسمية الشخص معلومة حقاً، "
              "وأعد كتابتها."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5gram")
