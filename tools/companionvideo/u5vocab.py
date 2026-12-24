# -*- coding: utf-8 -*-
"""Companion Unit 5, Vocabulary practice — the words of shipping and customs."""
import common
from common import teach

Q = common.blocks([
    (teach("A BILL OF LADING is the shipping company's document of what it "
           "carries. A PACKING LIST says what is inside, carton by carton.",
           "بوليصة الشحن وثيقة شركة الشحن بما تحمله، وقائمة التعبئة تقول ما "
           "في الداخل صندوقاً صندوقاً.",
           icon="bill_lading",
           note="the ship's paper · the box's paper",
           noteAr="ورقة السفينة · ورقة الصندوق"),
     "Which paper tells you what is in carton 7?",
     "أي ورقة تخبرك بما في الصندوق السابع؟",
     ["the bill of lading", "the packing list"], 1, 4,
     "The packing list. The bill of lading describes the whole shipment.",
     "قائمة التعبئة. أما بوليصة الشحن فتصف الإرسالية كلها.",
     "log_list", True),

    (teach("CLEARANCE is getting goods through customs. A DUTY is the tax "
           "paid when they enter.",
           "التخليص إخراج البضاعة من الجمارك، والرسم ضريبة تُدفع عند دخولها.",
           icon="stamp_ok",
           note="clearance is the process · duty is the money",
           noteAr="التخليص عملية · والرسم مال"),
     "Which one is money?",
     "أيهما مال؟",
     ["clearance", "a duty"], 1, 4,
     "The duty. Clearance is the whole journey through the office.",
     "الرسم. أما التخليص فهو الرحلة كاملة عبر الدائرة.",
     "money_ready", True),

    (teach("An INSPECTION is an official opening and checking. It costs "
           "days, not only money.",
           "التفتيش فتح وفحص رسمي، ويكلّف أياماً لا مالاً فقط.",
           icon="inspect",
           note="moved to the inspection bay",
           noteAr="نُقلت إلى ساحة التفتيش"),
     "The container was moved to the inspection bay. Does that mean it was "
     "opened?",
     "نُقلت الحاوية إلى ساحة التفتيش. هل يعني ذلك أنها فُتحت؟",
     ["Yes, that is what the bay is for.",
      "No. It is waiting to be opened."],
     1, 5,
     "Moved and opened are two different events, and days apart.",
     "النقل والفتح حدثان مختلفان، وبينهما أيام.",
     "crane", True),

    (teach("A CONSIGNMENT is one batch of goods travelling together. To "
           "DISCHARGE is to take goods off a ship.",
           "الإرسالية دفعة بضاعة تسافر معاً، و to discharge تفريغ البضاعة من "
           "السفينة.",
           icon="cargo_ship",
           note="discharged at Lattakia, cleared in Damascus",
           noteAr="تُفرَّغ في اللاذقية وتُخلَّص في دمشق"),
     "The ship arrives and the boxes come off. That is…",
     "تصل السفينة وتنزل الصناديق. هذه…",
     ["clearance", "discharge"], 1, 4,
     "Discharge. Clearance happens on paper, afterwards.",
     "تفريغ. أما التخليص فيجري على الورق بعد ذلك.",
     "crane", True),

    (teach("DEMURRAGE is the daily charge for holding a container too long. "
           "It starts when the free days end.",
           "غرامة التأخير رسم يومي لبقاء الحاوية مدة أطول، ويبدأ بانتهاء "
           "أيام السماح.",
           icon="cash_tight",
           note="free days end → demurrage begins",
           noteAr="تنتهي أيام السماح ← تبدأ الغرامة"),
     "The free days ended yesterday. Demurrage is charged from…",
     "انتهت أيام السماح أمس. تُحتسب الغرامة من…",
     ["today", "next week"], 0, 4,
     "From today, and every day after it, whether anything moves or not.",
     "من اليوم وكل يوم بعده، سواء تحرك شيء أم لا.",
     "clock_late", True),

    (teach("To SUBMIT is to hand in officially. To RELEASE is to let goods "
           "go. They are the first and fourth steps.",
           "to submit التسليم الرسمي، و to release الإفراج عن البضاعة. وهما "
           "الخطوتان الأولى والرابعة.",
           icon="agenda",
           note="submit → check → duty → release → gate",
           noteAr="تقديم ← تدقيق ← رسم ← إفراج ← بوابة"),
     "Which step comes third?",
     "ما الخطوة الثالثة؟",
     ["the release", "the duty", "the gate"], 1, 5,
     "The duty is calculated and paid. Nothing moves before it is paid.",
     "يُحتسب الرسم ويُدفع، ولا يتحرك شيء قبل دفعه.",
     "money_ready", True),

    (None,
     "And what is the last step?",
     "وما الخطوة الأخيرة؟",
     ["the release note", "the gate, where goods are counted"], 1, 5,
     "The gate. The count is recorded there, and that record is what you "
     "claim against later.",
     "البوابة. يُسجَّل العدد هناك، وذلك السجل هو ما تطالب بناءً عليه لاحقاً.",
     "inspect", True),

    (teach("Six fields must match between the declaration and the bill of "
           "lading. One mismatch holds the file.",
           "يجب تطابق ستة حقول بين البيان وبوليصة الشحن، وعدم تطابق واحد "
           "يحجز الملف.",
           icon="match_docs",
           note="industrial valves ≠ brass fittings",
           noteAr="صمامات صناعية ≠ وصلات نحاسية"),
     "Both descriptions were honest. Why was the file held?",
     "كلا الوصفين كان صادقاً. فلماذا حُجز الملف؟",
     ["Because somebody lied.",
      "Because they are not the same words."],
     1, 5,
     "A system compares words, not meanings.",
     "النظام يقارن الكلمات لا المعاني.",
     "robot", True),

    (teach("A STAMP is a company; a SIGNATURE is a person. A gate checks "
           "the stamp.",
           "الختم شركة والتوقيع شخص، والبوابة تفحص الختم.",
           icon="stamp_ok",
           note="no stamp → the file is held, and nobody telephones",
           noteAr="لا ختم ← يُحجز الملف، ولا يتصل أحد"),
     "A paper is signed but not stamped. At the gate it is…",
     "ورقة موقّعة بلا ختم. عند البوابة هي…",
     ["accepted, because a person signed it", "held"], 1, 4,
     "Held. Nobody at a gate may decide whether a person speaks for a "
     "company.",
     "تُحجز. فلا أحد عند البوابة يقرر هل يتكلم شخص باسم شركة.",
     "freeze", True),

    (teach("A PROCESS is steps in a fixed order. Learn the order and you "
           "can always say where a container is.",
           "العملية خطوات بترتيب ثابت. احفظ الترتيب تستطع دائماً تحديد أين "
           "الحاوية.",
           icon="agenda",
           note="which step is it on, and what is the next one?",
           noteAr="في أي خطوة هي، وما التالية؟"),
     "A customer asks where his goods are. The best answer names…",
     "يسأل زبون أين بضاعته. أفضل جواب يذكر…",
     ["a day", "which step it is on, and the next one"], 1, 5,
     "A step and a next step can be checked. A day is a guess.",
     "الخطوة والخطوة التالية يمكن التحقق منهما. أما اليوم فتخمين.",
     "log_list", True),

    (None,
     "Which of these is NOT one of the five steps?",
     "أي من هذه ليست إحدى الخطوات الخمس؟",
     ["the file is held", "the duty is paid", "the goods are counted"],
     0, 5,
     "Being held is outside the five steps. It is what happens when step "
     "two fails.",
     "الحجز خارج الخطوات الخمس، وهو ما يحدث حين تفشل الخطوة الثانية.",
     "freeze", True),

    (teach("Last one: who charges what. Two bills arrive for the same "
           "waiting container.",
           "الأخيرة: من يحتسب ماذا. فاتورتان تصلان عن حاوية واحدة منتظرة.",
           icon="two_docs",
           note="demurrage: the line · the bay: the port",
           noteAr="غرامة التأخير: الخط · الساحة: الميناء"),
     "Who charges demurrage?",
     "من يحتسب غرامة التأخير؟",
     ["the port", "the shipping line"], 1, 5,
     "The line charges demurrage; the port charges separately for the bay.",
     "الخط يحتسب الغرامة، والميناء يحتسب أجر الساحة منفصلاً.",
     "cargo_ship", True),
])

LESSON = common.quiz(
    unit=common.UNIT[5], number="Vocabulary practice",
    title="The words of shipping and customs",
    titleAr="مفردات الشحن والجمارك",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Which paper says what, and who writes it",
          "أي ورقة تقول ماذا، ومن يكتبها", "bill_lading"),
         ("Clearance, duty, inspection and discharge",
          "التخليص والرسم والتفتيش والتفريغ", "stamp_ok"),
         ("When demurrage starts, and who charges it",
          "متى تبدأ غرامة التأخير ومن يحتسبها", "cash_tight"),
         ("The five steps, and the one thing that is not a step",
          "الخطوات الخمس وما ليس خطوة منها", "agenda")],
        "A container is never simply late. It is always on one named step, "
        "or held between two of them.",
        "الحاوية ليست متأخرة ببساطة أبداً، بل هي دائماً على خطوة محددة أو "
        "محجوزة بين خطوتين."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("a bill of lading", "the shipping company's document of what it "
          "carries", "بوليصة شحن", "وثيقة شركة الشحن بما تحمله",
          "bill_lading"),
         ("a packing list", "a list of what is inside, carton by carton",
          "قائمة تعبئة", "قائمة بما في الداخل صندوقاً صندوقاً", "log_list"),
         ("clearance", "getting goods through customs", "تخليص",
          "إخراج البضاعة من الجمارك", "stamp_ok"),
         ("a duty", "the tax paid when goods enter a country", "رسم جمركي",
          "ضريبة تُدفع عند دخول البضاعة", "money_ready"),
         ("an inspection", "an official opening and checking", "تفتيش",
          "فتح وفحص رسمي", "inspect"),
         ("a consignment", "one batch of goods travelling together",
          "إرسالية", "دفعة بضاعة تسافر معاً", "crate"),
         ("to discharge", "to take goods off a ship", "يفرّغ",
          "ينزل البضاعة من السفينة", "crane"),
         ("demurrage", "the daily charge for holding a container too long",
          "غرامة تأخير", "رسم يومي لبقاء الحاوية مدة أطول", "cash_tight")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Never say a container is late. Say which of the five steps it is "
        "on, or which two it is held between — and then there is something "
        "to do about it.",
        "لا تقل إن الحاوية متأخرة أبداً. قل على أي الخطوات الخمس هي، أو بين "
        "أي خطوتين حُجزت — عندئذ يصبح هناك ما يمكن فعله.",
        "agenda"),
    discussion=common.talk(
        "Take one shipment your company is waiting for now. Say which step "
        "it is on. If nobody in the room knows, that is the finding.",
        "خذ إرسالية تنتظرها شركتك الآن. قل على أي خطوة هي. وإن لم يعرف أحد "
        "في القاعة، فتلك هي النتيجة.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u5vocab")
