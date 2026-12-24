# -*- coding: utf-8 -*-
"""Companion Unit 9, Vocabulary practice — delays, causes and action plans."""
import common
from common import teach

Q = common.blocks([
    (teach("A DELAY is time lost against the plan. A BREAKDOWN is a machine "
           "that stops working. One causes the other; they are not the "
           "same.",
           "التأخير وقت ضائع مقابل الخطة، والعطل آلة تتوقف عن العمل. أحدهما "
           "يسبب الآخر وليسا سواء.",
           icon="clock_late",
           note="the breakdown lasted 36 hours · the delay is four days",
           noteAr="العطل استمر ٣٦ ساعة · والتأخير أربعة أيام"),
     "The line was down for a day and a half. The customer's order is four "
     "days late. The four days are…",
     "توقف الخط يوماً ونصفاً، وطلبية الزبون متأخرة أربعة أيام. الأيام "
     "الأربعة هي…",
     ["the breakdown", "the delay"], 1, 5,
     "A delay is always longer than the breakdown that caused it.",
     "التأخير أطول دائماً من العطل الذي سببه.",
     "variance", True),

    (teach("A ROOT CAUSE is the thing underneath, not the thing on top.",
           "السبب الجذري هو ما تحت لا ما فوق.",
           icon="audit_trail",
           note="on top: the generator · underneath: the empty shelf",
           noteAr="فوق: المولّد · تحت: الرف الفارغ"),
     "The generator failed and the spare was in Aleppo. The root cause is…",
     "تعطّل المولّد وكانت القطعة في حلب. السبب الجذري هو…",
     ["the generator", "nobody replaced the spares"], 1, 5,
     "Generators fail. Shelves are only empty because somebody did not "
     "fill them.",
     "المولّدات تتعطل، أما الرفوف فلا تفرغ إلا لأن أحداً لم يملأها.",
     "patch", True),

    (teach("To INVESTIGATE is to find out what really happened. A REPORT is "
           "the written account of it.",
           "to investigate اكتشاف ما حدث حقاً، والتقرير سرده المكتوب.",
           icon="inspect",
           note="investigate the scene, report both halves",
           noteAr="حقّق في المشهد وأبلغ عن النصفين"),
     "Which question starts a real investigation?",
     "أي سؤال يبدأ تحقيقاً حقيقياً؟",
     ["What happened?", "What was happening before it happened?"],
     1, 5,
     "The second finds the engineer on leave. The first finds a generator.",
     "الثاني يجد المهندس في إجازة، والأول يجد مولّداً.",
     "two_clocks", True),

    (teach("A CONSEQUENCE is what follows from something — for the "
           "customer, not for you.",
           "النتيجة ما يترتب على أمر — بالنسبة للزبون لا لك.",
           icon="growth_arrow",
           note="his pour was planned for Friday",
           noteAr="كان صبّه مقرراً ليوم الجمعة"),
     "Which sentence names the consequence?",
     "أي جملة تسمّي النتيجة؟",
     ["Our line was down for a day and a half.",
      "Your pour cannot happen on Friday now."],
     1, 5,
     "He does not care about your line. He cares about his Friday.",
     "لا يهمه خطك، بل يهمه يوم جمعته.",
     "cement", True),

    (teach("To APOLOGISE is to say you are sorry — once, properly.",
           "to apologise أن تقول إنك آسف — مرة واحدة كما ينبغي.",
           icon="handshake",
           note="one clear apology, not three weak ones",
           noteAr="اعتذار واحد واضح لا ثلاثة ضعيفة"),
     "How many times should an apology appear in a letter?",
     "كم مرة ينبغي أن يظهر الاعتذار في رسالة؟",
     ["once", "in every paragraph"], 0, 4,
     "Repeating it makes the reader doubt the first one.",
     "تكراره يجعل القارئ يشك في أوله.",
     "approve", True),

    (teach("An ACTION PLAN says what will be done, BY WHOM, by when. Three "
           "parts, never two.",
           "خطة العمل تقول ماذا سيُنجز ومن يُنجزه ومتى. ثلاثة أجزاء لا "
           "اثنان.",
           icon="log_list",
           note="120 tonnes · tomorrow · Rami",
           noteAr="١٢٠ طناً · غداً · رامي"),
     "Which is an action plan?",
     "أيها خطة عمل؟",
     ["We will improve our spare parts process.",
      "Eng. Bilal will put two generator spares on the shelf by 30 May."],
     1, 5,
     "A name, a thing and a date. The other sentence cannot be checked by "
     "anybody.",
     "اسم وأمر وتاريخ. أما الجملة الأخرى فلا يستطيع أحد التحقق منها.",
     "role_card", True),

    (None,
     "What is missing from “We will telephone customers faster”?",
     "ما الناقص في «سنتصل بالزبائن أسرع»؟",
     ["a name and a deadline", "a reason"], 0, 5,
     "One name, two hours, no exceptions — that is the version that works.",
     "اسم واحد وساعتان ولا استثناءات — تلك هي الصيغة الناجعة.",
     "block_rule", True),

    (teach("To PREVENT is to stop something happening at all. To RESOLVE is "
           "to settle a problem and close it.",
           "to prevent الحيلولة دون الحدوث أصلاً، و to resolve تسوية المشكلة "
           "وإغلاقها.",
           icon="shield",
           note="resolve this one · prevent the next one",
           noteAr="سوِّ هذه · وامنع التالية"),
     "Two lorries on Monday, one at our cost. That is…",
     "شاحنتان يوم الاثنين إحداهما على حسابنا. هذا…",
     ["prevention", "resolution"], 1, 4,
     "It settles this order. Prevention is the spare on the shelf.",
     "تسوّي هذه الطلبية. أما الوقاية فهي الاحتياطي على الرف.",
     "handshake", True),

    (None,
     "And putting a name beside the customer call is…",
     "ووضع اسم إلى جانب مكالمة الزبون هو…",
     ["prevention", "resolution"], 0, 4,
     "It stops the next delay from arriving as a surprise.",
     "يمنع التأخير التالي من أن يصل مفاجأة.",
     "phone_early", True),

    (teach("A SHORTAGE here means not enough of something — hours, parts or "
           "people.",
           "النقص هنا يعني عدم كفاية شيء: ساعات أو قطع أو أشخاص.",
           icon="empty_account",
           note="no spare, no engineer, no owner for the call",
           noteAr="لا احتياطي ولا مهندس ولا صاحب للمكالمة"),
     "Three shortages were in the room that night. Which was the most "
     "expensive?",
     "ثلاثة أوجه نقص كانت في الغرفة تلك الليلة. أيها الأغلى؟",
     ["the missing spare", "the missing telephone call"], 1, 5,
     "The spare cost a day and a half. The silence cost the customer's "
     "trust.",
     "القطعة كلّفت يوماً ونصفاً، أما الصمت فكلّف ثقة الزبون.",
     "phone_off", True),

    (teach("Who telephones first decides how the whole story is told.",
           "من يتصل أولاً يقرر كيف تُروى الحكاية كلها.",
           icon="phone_early",
           note="he telephoned before the customer found out",
           noteAr="اتصل قبل أن يكتشف الزبون"),
     "Why does Rami telephone before the customer discovers the delay?",
     "لماذا يتصل رامي قبل أن يكتشف الزبون التأخير؟",
     ["Because it is polite.",
      "Because the first person to speak chooses what the conversation is "
      "about."],
     1, 5,
     "Go second and the conversation is about why nobody told him.",
     "تأخّر فيصير الحوار عن سبب عدم إخباره.",
     "broadcast", True),

    (teach("Last one: the sentence that belongs in every report.",
           "الأخيرة: الجملة التي تنتمي إلى كل تقرير.",
           icon="handwritten",
           note="Nobody was telephoning the customer.",
           noteAr="لم يكن أحد يتصل بالزبون."),
     "Why is that sentence the finding?",
     "لماذا كانت تلك الجملة هي النتيجة؟",
     ["Because it is the only part anybody could have changed that night.",
      "Because it is the shortest."],
     0, 5,
     "Everything else was a machine. That one was a decision nobody made.",
     "كل ما عداها كان آلة، أما هي فقرار لم يتخذه أحد.",
     "role_card", True),
])

LESSON = common.quiz(
    unit=common.UNIT[9], number="Vocabulary practice",
    title="Delays, causes and action plans",
    titleAr="التأخير والأسباب وخطط العمل",
    setting="Lesson 1 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الأول من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("Delay, breakdown and root cause",
          "التأخير والعطل والسبب الجذري", "audit_trail"),
         ("Consequence: the customer's day, not yours",
          "النتيجة: يوم الزبون لا يومك", "cement"),
         ("What an action plan must contain",
          "ما يجب أن تحتويه خطة العمل", "log_list"),
         ("Prevention and resolution, and the difference",
          "الوقاية والتسوية والفرق بينهما", "shield")],
        "A delay is a sentence. A root cause is a shelf. An action plan is a "
        "name, and a date beside it.",
        "التأخير جملة، والسبب الجذري رفّ، وخطة العمل اسم وإلى جانبه تاريخ."),
    vocab=common.words(
        "Eight words you will practise", "ثماني كلمات ستتدرّب عليها",
        [("a delay", "time lost against the plan", "تأخير",
          "وقت ضائع مقابل الخطة", "clock_late"),
         ("a breakdown", "a machine or a vehicle that stops working",
          "عطل", "آلة أو مركبة تتوقف عن العمل", "freeze"),
         ("a shortage", "not enough of something", "نقص",
          "عدم كفاية شيء", "empty_account"),
         ("to apologise", "to say you are sorry, once", "يعتذر",
          "يقول إنه آسف مرة واحدة", "handshake"),
         ("an action plan", "what will be done, by whom, by when",
          "خطة عمل", "ما سيُنجز ومن يُنجزه ومتى", "log_list"),
         ("to prevent", "to stop something happening at all", "يمنع",
          "يحول دون حدوثه أصلاً", "shield"),
         ("a root cause", "the thing underneath, not the thing on top",
          "سبب جذري", "ما تحت لا ما فوق", "audit_trail"),
         ("a report", "a written account of what happened", "تقرير",
          "سرد مكتوب لما حدث", "handwritten")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Report the scene, not only the blow. Name the consequence for the "
        "customer. Then give an action plan with a name and a date in it, "
        "because anything without those two is a wish.",
        "أبلغ عن المشهد لا الضربة وحدها. وسمِّ النتيجة على الزبون. ثم أعطِ "
        "خطة عمل فيها اسم وتاريخ، فما خلا منهما أمنية.",
        "log_list"),
    discussion=common.talk(
        "Take the last delay your company caused. Say who telephoned the "
        "customer, and how many hours after you knew.",
        "خذ آخر تأخير سببته شركتك. قل من اتصل بالزبون، وبعد كم ساعة من "
        "معرفتكم.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u9vocab")
