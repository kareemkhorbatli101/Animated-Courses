# -*- coding: utf-8 -*-
"""Unit 6 case pack, Text 2 — one digit at the gate."""
import common

P = common.paras([
    ("Forty-seven matched, one did not",
     "سبعة وأربعون تطابقت، وواحدة لم تتطابق", "plant", [
        ("Hani has been the gate clerk at the depot for six years, and he is "
         "good at it.",
         "كان هاني كاتب البوّابة في المستودع ست سنوات، وهو جيد فيها.",
         [{"at": "clerk", "icon": "clerk", "label": "six years at the gate"}]),
        ("On the Tuesday of the delivery he checked forty-eight seal numbers "
         "against forty-eight lines on the bill of lading.",
         "في ثلاثاء التسليم دقّق ثمانية وأربعين رقم رصاص مقابل ثمانية "
         "وأربعين سطراً على سند الشحن.",
         [{"at": "forty", "icon": "padlock", "label": "48 seals, 48 lines"}]),
        ("He found forty-seven that matched, and found one that did not.",
         "فوجد سبعة وأربعين تطابقت، ووجد واحداً لم يتطابق.",
         [{"at": "one", "icon": "variance", "label": "one mismatch"}]),
    ]),
    ("MLS-4471 and MLS-4417", "MLS-4471 وMLS-4417", "plant", [
        ("The paper said MLS-4471. The door said MLS-4417.",
         "قالت الورقة MLS-4471. وقال الباب MLS-4417.",
         [{"at": "paper", "icon": "no_name", "label": "two digits, reversed"}]),
        ("Hani looked at it for a while, decided that somebody in an office "
         "had reversed two digits, wrote the door number neatly beside the "
         "paper number, and let the container in.",
         "نظر هاني إليه مدّة، وقرّر أنّ شخصاً في مكتب قلب رقمين، وكتب رقم "
         "الباب بأناقة جوار رقم الورقة، وأدخل الحاوية.",
         [{"at": "decided", "icon": "handwritten", "label": "he decided, and let it in"}]),
    ]),
    ("He was almost certainly right", "كان محقاً على الأرجح", "plant", [
        ("He was almost certainly right. Two digits reversed is the "
         "commonest typing mistake there is.",
         "كان محقاً على الأرجح. فقلب رقمين أشيع خطأ طباعة موجود.",
         [{"at": "commonest", "icon": "duplicate", "label": "the commonest typo"}]),
        ("And the container was intact, and the count inside it was correct, "
         "and nothing was ever stolen from it.",
         "وكانت الحاوية سليمة، والعدد داخلها صحيحاً، ولم يُسرق منها شيء قطّ.",
         [{"at": "intact", "icon": "padlock", "label": "intact · count correct"}]),
    ]),
    ("Three words in the margin", "ثلاث كلمات في الهامش", "plant", [
        ("Ms. Dana found the note eleven days later while she was assembling "
         "the claim file, and she stopped.",
         "وجدت السيدة دانا الملاحظة بعد أحد عشر يوماً وهي تجمع ملف "
         "المطالبة، فتوقّفت.",
         [{"at": "eleven", "icon": "three_docs", "label": "eleven days later"}]),
        ("Not because the container was wrong, but because of the sentence "
         "Hani had written in the margin: obviously a typing error.",
         "لا لأنّ الحاوية كانت خاطئة، بل بسبب الجملة التي كتبها هاني في "
         "الهامش: خطأ طباعة بديهي.",
         [{"at": "obviously", "icon": "no_edit", "label": "“obviously”"}]),
        ("“Hani, you were right,” she said. “That is not the problem. The "
         "problem is that the gate is the one place in this company where "
         "nobody is allowed to be right on their own.”",
         "قالت: «هاني، كنتَ محقاً. ليست تلك المشكلة. المشكلة أنّ البوّابة "
         "هي المكان الوحيد في هذه الشركة الذي لا يُسمح فيه لأحد أن يكون "
         "محقاً بمفرده».",
         [{"at": "own", "icon": "role_card",
           "label": "right, and not alone"}]),
    ]),
    ("Evidence, or an opinion", "دليل، أم رأي", "plant", [
        ("A seal is the only evidence that nobody opened a container between "
         "the mill and the yard.",
         "الرصاص هو الدليل الوحيد على أنّ أحداً لم يفتح حاوية بين المصنع "
         "والساحة.",
         [{"at": "evidence", "icon": "audit_trail", "label": "the only evidence"}]),
        ("The moment a clerk may decide which seal mismatches are real and "
         "which are typing, the seal has stopped being evidence and become "
         "an opinion.",
         "ولحظة يُسمح لكاتب أن يقرّر أيّ عدم تطابق في الرصاص حقيقي وأيّه "
         "طباعة، يتوقّف الرصاص عن كونه دليلاً ويصير رأياً.",
         [{"at": "opinion", "icon": "question", "label": "evidence → opinion"}]),
        ("And an opinion cannot be shown to an insurer.",
         "والرأي لا يمكن إظهاره لشركة تأمين.",
         [{"at": "insurer", "icon": "shield", "label": "an insurer wants evidence"}]),
    ]),
    ("Three lines long", "ثلاثة أسطر", "plant", [
        ("The rule that came out of it is three lines long. A seal number "
         "which does not match is photographed before the container is "
         "opened.",
         "القاعدة التي خرجت من ذلك ثلاثة أسطر. رقم رصاص لا يتطابق يُصوَّر "
         "قبل فتح الحاوية.",
         [{"at": "photographed", "icon": "audit_trail",
           "label": "photograph first"}]),
        ("The container waits. The supervisor, who is named on the gate "
         "board, decides.",
         "وتنتظر الحاوية. ويقرّر المشرف، المسمّى على لوح البوّابة.",
         [{"at": "named", "icon": "role_card", "label": "the named supervisor"}]),
        ("And if the decision is that it was a typing error, the supervisor "
         "signs that sentence, not the clerk.",
         "وإن كان القرار أنه خطأ طباعة، يوقّع المشرف تلك الجملة، لا الكاتب.",
         [{"at": "signs", "icon": "handwritten", "label": "the signature moves up"}]),
        ("Hani liked the rule. “Now I do not have to be certain,” he said. "
         "“I only have to be accurate.”",
         "أحبّ هاني القاعدة. قال: «الآن لا يلزمني أن أكون متأكداً. يلزمني "
         "فقط أن أكون دقيقاً».",
         [{"at": "accurate", "icon": "inspect",
           "label": "certain → accurate"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[6], number="Case Text 2",
    title="One digit at the gate",
    titleAr="رقم واحد على البوّابة",
    setting="Case pack · a seal number one digit out, accepted by a clerk "
            "who decided it was obvious",
    settingAr="حزمة الحالات · رقم رصاص مختلف برقم واحد، قبله كاتب قرّر أنه "
              "بديهي",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What Hani found, and what he did",
             "ar": "ما وجده هاني، وما فعله", "icon": "padlock"},
            {"en": "Why he was almost certainly right",
             "ar": "لماذا كان محقاً على الأرجح", "icon": "duplicate"},
            {"en": "The three words that stopped Ms. Dana",
             "ar": "الكلمات الثلاث التي أوقفت السيدة دانا", "icon": "no_edit"},
            {"en": "Evidence, or an opinion",
             "ar": "دليل، أم رأي", "icon": "shield"},
        ],
        "teaser": {
            "en": "A good clerk made the right call and broke something "
                  "anyway. This is about the difference between being right "
                  "and being allowed to decide.",
            "ar": "كاتب جيد اتّخذ القرار الصحيح وكسر شيئاً مع ذلك. وهذا عن "
                  "الفرق بين أن تكون محقاً وأن يُسمح لك أن تقرّر."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "a seal",
             "def": "a numbered lock that shows whether a container was "
                    "opened",
             "ar": "رصاص", "arDef": "قفل مرقّم يُظهر هل فُتحت الحاوية",
             "icon": "padlock"},
            {"term": "a mismatch",
             "def": "two things that should be the same and are not",
             "ar": "عدم تطابق",
             "arDef": "شيئان يجب أن يتماثلا ولا يتماثلان",
             "icon": "variance"},
            {"term": "evidence",
             "def": "facts that prove something to a stranger later",
             "ar": "دليل", "arDef": "حقائق تُثبت شيئاً لغريب لاحقاً",
             "icon": "audit_trail"},
            {"term": "to be accurate",
             "def": "to record exactly what you saw, without deciding what "
                    "it means",
             "ar": "يكون دقيقاً",
             "arDef": "يسجّل بالضبط ما رآه، دون أن يقرّر ما يعنيه",
             "icon": "inspect"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "Judgement and authority are not the same thing. At a gate, "
              "the clerk's job is to record exactly what is there; deciding "
              "what it means belongs to a name on a board, before the shift "
              "begins and not after the problem.",
        "ar": "الحكم والسلطة ليسا شيئاً واحداً. فعلى البوّابة، عمل الكاتب "
              "أن يسجّل بالضبط ما هو موجود؛ وأمّا تقرير معناه فهو لاسم على "
              "لوح، قبل بدء الوردية لا بعد المشكلة.",
        "icon": "role_card"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Hani find on the Tuesday, and what did he do?",
             "ar": "ماذا وجد هاني في الثلاثاء، وماذا فعل؟"},
            {"en": "Why was he almost certainly right?",
             "ar": "لماذا كان محقاً على الأرجح؟"},
            {"en": "What exactly stopped Ms. Dana, eleven days later?",
             "ar": "ما الذي أوقف السيدة دانا بالضبط، بعد أحد عشر يوماً؟"},
            {"en": "Why does it matter who may decide that a mismatch is a "
                   "typing error?",
             "ar": "لماذا يهمّ من يُسمح له أن يقرّر أنّ عدم التطابق خطأ "
                   "طباعة؟"},
            {"en": "What are the three lines of the new rule?",
             "ar": "ما الأسطر الثلاثة للقاعدة الجديدة؟"},
            {"en": "What did Hani say he preferred about it?",
             "ar": "ما قاله هاني إنه يفضّله فيها؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن الأمر",
        "en": "Hani's judgement was correct and his authority was wrong. Can "
              "you think of a decision in your own job that you are right "
              "about and should still not be making alone?",
        "ar": "كان حكم هاني صحيحاً وسلطته خاطئة. فهل تستطيع التفكير في قرار "
              "في عملك أنت محقٌّ فيه ومع ذلك لا ينبغي أن تتّخذه بمفردك؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6ctext2")
