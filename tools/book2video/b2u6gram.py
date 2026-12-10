# -*- coding: utf-8 -*-
"""Unit 6, Grammar — Part 2: relative clauses (who · which · that · where).

Treatment B. Every answer is the Student Book's own (P2 A-J).
"""
import common
from common import teach

Q = common.blocks([
    (teach("A relative clause joins two short sentences into one.",
           "الجملة الوصلية تجمع جملتين قصيرتين في واحدة.",
           icon="training",
           note="WHO for people · WHICH for things — The builder WHO "
                "ordered the steel · the coils WHICH came from container 31",
           noteAr="who للأشخاص · which للأشياء — البنّاء الذي طلب الحديد · "
                  "اللفّات التي أتت من الحاوية الحادية والثلاثين"),
     "The coils ____ came from container 31 measure 4.8 mm.",
     "اللفّات ____ أتت من الحاوية الحادية والثلاثين تقيس أربعة وثمانية من "
     "عشرة.",
     ["who", "which"], 1, 3,
     "Coils are things, so we use which.",
     "اللفّات أشياء، فنستخدم which.",
     "crate", True),

    (None,
     "The builder ____ ordered this steel needs 5 mm.",
     "البنّاء ____ طلب هذا الحديد يحتاج خمسة مليمترات.",
     ["which", "who"], 1, 3,
     "A builder is a person, so we use who.",
     "البنّاء شخص، فنستخدم who.",
     "buyer", True),

    (teach("THAT works for either — people or things.",
           "أما that فتصلح للاثنين — الأشخاص أو الأشياء.",
           icon="swap",
           note="the note THAT Ms. Dana signed · the driver THAT delivered "
                "it — both are correct English",
           noteAr="الإشعار الذي وقّعته السيدة دانا · والسائق الذي سلّمه — "
                  "كلاهما إنجليزية صحيحة"),
     "Which word can replace both “who” and “which”?",
     "أيّ كلمة تستطيع أن تحلّ محل «who» و«which» معاً؟",
     ["where", "that"], 1, 3,
     "That works for people and for things. Where does not — it needs a "
     "place.",
     "that تصلح للأشخاص وللأشياء. وwhere لا تصلح — فهي تحتاج مكاناً.",
     "swap", True),

    (teach("WHERE comes after a place.",
           "where تأتي بعد مكان.",
           icon="factory",
           note="the yard WHERE we keep rejected stock · the shop WHERE the "
                "cement sold out",
           noteAr="الساحة حيث نحفظ المخزون المرفوض · والمحلّ حيث نفد "
                  "الإسمنت"),
     "This is the yard ____ we keep rejected stock.",
     "هذه هي الساحة ____ نحفظ المخزون المرفوض.",
     ["which", "where"], 1, 3,
     "After a place, use where when you would otherwise say “in it” or “at "
     "it”.",
     "بعد مكان، استخدم where حين كنت ستقول «فيه» أو «عنده».",
     "hold_back", True),

    (None,
     "The depot ____ Chemco keeps is outside Damascus.",
     "المستودع ____ تحتفظ به كيمكو خارج دمشق.",
     ["where", "which"], 1, 3,
     "Here the depot is the object of “keeps”, not a place you are in — so "
     "which, not where.",
     "هنا المستودع مفعولُ «تحتفظ»، لا مكاناً أنت فيه — فتكون which لا where.",
     "factory", True),

    (None,
     "That is the shelf ____ the cement is stored.",
     "ذلك هو الرفّ ____ يُخزَّن الإسمنت.",
     ["which", "where"], 1, 3,
     "You would say “the cement is stored ON IT”, so use where.",
     "كنت ستقول «يُخزَّن الإسمنت عليه»، فاستخدم where.",
     "cement", True),

    (teach("Watch out! Do not use two subjects — or two objects.",
           "احترس! لا تستخدم فاعلين — ولا مفعولين.",
           icon="no_edit",
           note="WRONG: the steel which we ordered IT · RIGHT: the steel "
                "which we ordered",
           noteAr="خطأ: الحديد الذي طلبناه إيّاه · صواب: الحديد الذي "
                  "طلبناه"),
     "Correct this: “The steel which we ordered it is 5 mm.”",
     "صحّح هذه: «الحديد الذي طلبناه إيّاه خمسة مليمترات».",
     ["The steel which we ordered it is 5 mm.",
      "The steel which we ordered is 5 mm."], 1, 3,
     "“Which” already does the work of “it”. Say it once.",
     "«which» تؤدّي عمل «it» سلفاً. فقلها مرة واحدة.",
     "no_edit", True),

    (None,
     "Correct this: “This is the depot which we keep the steel.”",
     "صحّح هذه: «هذا هو المستودع الذي نحفظ الحديد».",
     ["This is the depot where we keep the steel.",
      "This is the depot who we keep the steel."], 0, 3,
     "After a place, when you mean “in it”, use where.",
     "بعد مكان، حين تقصد «فيه»، استخدم where.",
     "block_rule", True),

    (teach("Sometimes you can leave the pronoun out altogether.",
           "أحياناً تستطيع حذف الضمير تماماً.",
           icon="scissors",
           note="OBJECT clause → you may drop it: the steel (which) we "
                "ordered · SUBJECT clause → you may not: the driver WHO "
                "wants to go home",
           noteAr="جملة المفعول → يجوز حذفه: الحديد الذي طلبناه · وجملة "
                  "الفاعل → لا يجوز: السائق الذي يريد الذهاب"),
     "Can you leave the pronoun out of “the steel which we ordered”?",
     "هل تستطيع حذف الضمير من «الحديد الذي طلبناه»؟",
     ["NO", "YES"], 1, 3,
     "Yes — “we” is the subject, so “which” is the object and can go.",
     "نعم — «نحن» هي الفاعل، فتكون «which» مفعولاً ويجوز حذفها.",
     "scissors", True),

    (None,
     "Can you leave the pronoun out of “the driver who wants to go home”?",
     "هل تستطيع حذف الضمير من «السائق الذي يريد الذهاب إلى بيته»؟",
     ["YES", "NO"], 1, 3,
     "No — “who” is the subject of “wants”. Drop it and the sentence breaks.",
     "لا — «who» فاعل «wants». احذفها فتنكسر الجملة.",
     "block_rule", True),

    (teach("Join two short sentences with one word.",
           "اجمع جملتين قصيرتين بكلمة واحدة.",
           icon="match_docs",
           note="This is the container. It was one coil short. → This is the "
                "container WHICH was one coil short.",
           noteAr="هذه هي الحاوية. كانت ناقصة لفّة واحدة. ← هذه هي الحاوية "
                  "التي كانت ناقصة لفّة واحدة."),
     "Join: “She is the supervisor. She signed the note.”",
     "اجمع: «هي المشرفة. وقّعت الإشعار».",
     ["She is the supervisor which signed the note.",
      "She is the supervisor who signed the note."], 1, 3,
     "A supervisor is a person, so who — and “she” disappears.",
     "المشرفة شخص، فتكون who — وتختفي «هي».",
     "clerk", True),

    (None,
     "Join: “That is the corner. We put rejected stock there.”",
     "اجمع: «تلك هي الزاوية. نضع المخزون المرفوض هناك».",
     ["That is the corner which we put rejected stock.",
      "That is the corner where we put rejected stock."], 1, 3,
     "“There” means a place, so where — and “there” disappears.",
     "«هناك» تعني مكاناً، فتكون where — وتختفي «هناك».",
     "hold_back", True),

    (teach("Relative clauses are how you define a word in English.",
           "الجمل الوصلية هي كيف تعرّف كلمة بالإنجليزية.",
           icon="training",
           note="a reorder level is the point WHERE we order more · a "
                "quality supervisor is the person WHO checks the goods",
           noteAr="حدّ إعادة الطلب هو النقطة التي نطلب عندها المزيد · "
                  "ومشرف الجودة هو الشخص الذي يتحقّق من البضاعة"),
     "A credit note is a paper ____ gives money back.",
     "الإشعار الدائن ورقة ____ تعيد المال.",
     ["where", "which"], 1, 3,
     "A paper is a thing, and it is the subject of “gives” — so which or "
     "that.",
     "الورقة شيء، وهي فاعل «تعيد» — فتكون which أو that.",
     "credit_note", True),

    (None,
     "A depot is a building ____ goods are kept.",
     "المستودع مبنى ____ تُحفظ البضاعة.",
     ["which", "where"], 1, 3,
     "You would say “goods are kept IN IT” — so where.",
     "كنت ستقول «تُحفظ البضاعة فيه» — فتكون where.",
     "factory", True),
])

LESSON = common.quiz(
    unit=common.UNIT[6], number="Grammar",
    title="who · which · that · where",
    titleAr="who · which · that · where",
    setting="Part 2 · one sentence instead of two, and the one word "
            "learners forget",
    settingAr="الجزء الثاني · جملة واحدة بدل اثنتين، والكلمة الواحدة التي "
              "ينساها المتعلّمون",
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
            "en": "Four small words turn two flat sentences into one that "
                  "sounds like English. Three of them you already use. The "
                  "fourth is the one that marks you out.",
            "ar": "أربع كلمات صغيرة تحوّل جملتين مسطّحتين إلى واحدة تبدو "
                  "إنجليزية. ثلاث منها تستخدمها سلفاً. والرابعة هي التي "
                  "تميّزك."},
    },
    vocab={
        "headline": "The form, in one line",
        "headlineAr": "الصيغة، في سطر",
        "items": [
            {"term": "noun + who + verb",
             "def": "for people: the builder who ordered it",
             "ar": "اسم + who + فعل",
             "arDef": "للأشخاص: البنّاء الذي طلبه", "icon": "buyer"},
            {"term": "noun + which + verb",
             "def": "for things: the coils which measure 4.8",
             "ar": "اسم + which + فعل",
             "arDef": "للأشياء: اللفّات التي تقيس أربعة وثمانية",
             "icon": "crate"},
            {"term": "noun + that + verb",
             "def": "for either, people or things",
             "ar": "اسم + that + فعل",
             "arDef": "للاثنين، أشخاص أو أشياء", "icon": "swap"},
            {"term": "place + where + subject + verb",
             "def": "when you would say “in it” or “at it”",
             "ar": "مكان + where + فاعل + فعل",
             "arDef": "حين تقول «فيه» أو «عنده»", "icon": "factory"},
            {"term": "the thing (which) we ordered",
             "def": "an object clause: the pronoun may be dropped",
             "ar": "الشيء الذي طلبناه",
             "arDef": "جملة مفعول: يجوز حذف الضمير", "icon": "scissors"},
            {"term": "not: the steel which we ordered it",
             "def": "never two subjects, never two objects",
             "ar": "لا: الحديد الذي طلبناه إيّاه",
             "arDef": "لا فاعلان أبداً، ولا مفعولان", "icon": "no_edit"},
        ],
    },
    quiz=Q,
    takeaway={
        "en": "Who for people, which for things, that for either — and "
              "where for a place you would otherwise say “in it” about. "
              "Then say the pronoun once, never twice.",
        "ar": "who للأشخاص، وwhich للأشياء، وthat للاثنين — وwhere لمكان "
              "كنت ستقول «فيه» عنه. ثم قل الضمير مرة واحدة، لا مرّتين.",
        "icon": "match_docs"},
    discussion={
        "headline": "Now use it",
        "headlineAr": "استخدمها الآن",
        "en": "Write two sentences about your own work: one with “who” and "
              "one with “where”. Then define three words from your job using "
              "a relative clause each.",
        "ar": "اكتب جملتين عن عملك: واحدة بـ«who» وأخرى بـ«where». ثم عرّف "
              "ثلاث كلمات من وظيفتك بجملة وصلية لكل منها."},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u6gram")
