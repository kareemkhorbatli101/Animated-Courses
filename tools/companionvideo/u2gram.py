# -*- coding: utf-8 -*-
"""Companion Unit 2, Grammar — must, have to, mustn't, don't have to, can."""
import common
from common import teach

Q = common.blocks([
    (teach("MUST and HAVE TO both say a thing is necessary. At this level, "
           "treat them as the same.",
           "must و have to كلتاهما تقول إن الأمر ضروري. في هذا المستوى "
           "عاملهما كشيء واحد.",
           icon="block_rule",
           note="You must send it.  ·  You have to send it.",
           noteAr="يجب أن ترسلها. · عليك أن ترسلها."),
     "Which is NOT the same as the other two?",
     "أيها لا يشبه الآخرين؟",
     ["You must send the certificate.",
      "You have to send the certificate.",
      "You don't have to send the certificate."],
     2, 4,
     "The first two are a rule. The third says you are free not to.",
     "الأوليان قاعدة. والثالثة تقول إنك حرّ في ألا ترسلها.",
     "split", True),

    (teach("MUST is more common in rules and notices. HAVE TO is more common "
           "when we speak.",
           "must أكثر شيوعاً في القواعد واللوائح، و have to أكثر في الكلام.",
           icon="log_list",
           note="Notice: Visitors must report to reception.",
           noteAr="لافتة: على الزوار المراجعة في الاستقبال."),
     "Which would you expect on a notice at the gate?",
     "أيّها تتوقع أن تقرأ على لافتة عند البوابة؟",
     ["All drivers must report to the office.",
      "All drivers have to report to the office."],
     0, 4,
     "Both are correct. MUST is the one notices use.",
     "كلتاهما صحيحة، لكن اللافتات تستخدم must.",
     "block_rule", False),

    (teach("MUSTN'T means it is FORBIDDEN. DON'T HAVE TO means it is NOT "
           "NECESSARY. They are opposites, not degrees.",
           "mustn’t تعني ممنوع، و don’t have to تعني غير ضروري. هما نقيضان "
           "لا درجتان.",
           icon="padlock",
           note="You mustn't open it.  ≠  You don't have to open it.",
           noteAr="ممنوع أن تفتحه. ≠ لست مضطراً لفتحه."),
     "“You ____ send a price list” — it is allowed, but not needed.",
     "«____ إرسال قائمة أسعار» — مسموح لكنه غير مطلوب.",
     ["mustn't", "don't have to"], 1, 4,
     "Not needed, but allowed — don't have to.",
     "غير مطلوب لكنه مسموح — don’t have to.",
     "approve", True),

    (None,
     "“You ____ open the container before customs.” It is forbidden.",
     "«____ فتح الحاوية قبل الجمارك.» هذا ممنوع.",
     ["mustn't", "don't have to"], 0, 4,
     "Forbidden — mustn't.",
     "ممنوع — mustn’t.",
     "padlock", True),

    (None,
     "Which pair means the SAME thing?",
     "أي زوج يحمل المعنى نفسه؟",
     ["mustn't / don't have to", "must / have to"], 1, 4,
     "must and have to. The other pair are opposites.",
     "must و have to. أما الزوج الآخر فنقيضان.",
     "match_docs", True),

    (teach("CAN asks for and gives permission, and also says what is "
           "possible.",
           "can تطلب الإذن وتمنحه، وتقول أيضاً ما هو ممكن.",
           icon="approve",
           note="Can I ask you something?  ·  I can send it today.",
           noteAr="هل يمكنني أن أسألك شيئاً؟ · أستطيع إرسالها اليوم."),
     "“____ I ask you something about the rules?”",
     "«____ أن أسألك شيئاً عن القواعد؟»",
     ["Must", "Can"], 1, 4,
     "CAN. She is asking for permission, not stating a rule.",
     "can. فهي تطلب الإذن لا تذكر قاعدة.",
     "question", True),

    (teach("MAY is the polite form of CAN, used with customers and "
           "strangers.",
           "may هي الصيغة المهذبة من can، تُستعمل مع الزبائن والغرباء.",
           icon="handshake",
           note="May I ask what you thought of it?",
           noteAr="هل لي أن أسأل عن رأيكم فيها؟"),
     "A new supplier telephones you. Which does he say?",
     "يتصل بك مورّد جديد. ماذا يقول؟",
     ["Can I ask what you thought of it?",
      "May I ask what you thought of it?"],
     1, 4,
     "Both are possible; MAY is what a stranger uses on a first call.",
     "كلتاهما ممكنة، لكن الغريب يستخدم may في أول مكالمة.",
     "phone_call", True),

    (teach("Questions: Must I …? Do I have to …? Can I …? Note that HAVE TO "
           "needs DO, and MUST does not.",
           "الأسئلة: Must I…? و Do I have to…? و Can I…? لاحظ أن have to تحتاج "
           "do أما must فلا.",
           icon="question",
           note="Must I put it in an email?  ·  Do I have to send a list?",
           noteAr="هل يجب أن أضعها في رسالة؟ · هل عليّ إرسال قائمة؟"),
     "Which question is correct?",
     "أي سؤال صحيح؟",
     ["Do I must send a certificate?", "Must I send a certificate?"],
     1, 4,
     "MUST makes its own question. It never takes DO.",
     "must تكوّن سؤالها بنفسها ولا تأخذ do أبداً.",
     "no_edit", True),

    (teach("Never say MUST TO. The verb after must has no to and no -s.",
           "لا تقل must to أبداً. الفعل بعد must بلا to وبلا -s.",
           icon="no_edit",
           note="Not: You must to send it.  Say: You must send it.",
           noteAr="خطأ: You must to send it. والصواب: You must send it."),
     "Find the mistake.",
     "جد الخطأ.",
     ["You must send the certificate today.",
      "You must to send the certificate today."],
     1, 4,
     "MUST takes the bare verb: must send.",
     "must تأخذ الفعل مجرداً: must send.",
     "no_edit", True),

    (None,
     "And the third person: “He ____ send it.”",
     "والمفرد الغائب: «هو ____ يرسلها.»",
     ["must", "musts"], 0, 4,
     "MUST never changes. No -s, ever.",
     "must لا تتغير أبداً، ولا تأخذ -s إطلاقاً.",
     "shield", True),

    (None,
     "But HAVE TO does change. “He ____ send it.”",
     "أما have to فتتغير: «هو ____ يرسلها.»",
     ["have to", "has to"], 1, 4,
     "HAVE TO is an ordinary verb, so it takes has in the third person.",
     "have to فعل عادي، فيأخذ has مع المفرد الغائب.",
     "approve", True),

    (teach("Now the sentence this unit turns on. Rami says both of these in "
           "one telephone call.",
           "والآن الجملة التي تدور عليها الوحدة. يقول رامي كلتيهما في مكالمة "
           "واحدة.",
           icon="split",
           note="You have to send the certificate. You don't have to send a "
                "price list.",
           noteAr="عليك إرسال الشهادة. ولست مضطراً لإرسال قائمة الأسعار."),
     "What is the difference between those two sentences?",
     "ما الفرق بين هاتين الجملتين؟",
     ["One is stronger than the other.",
      "One is a rule; the other is a free choice."],
     1, 5,
     "They are not degrees of the same thing. One is necessary and one is "
     "optional.",
     "ليستا درجتين من شيء واحد: الأولى ضرورية والثانية اختيارية.",
     "split", True),
])

LESSON = common.quiz(
    unit=common.UNIT[2], number="Grammar",
    title="must, have to, mustn't, don't have to, can",
    titleAr="must و have to و mustn’t و don’t have to و can",
    setting="Lesson 3 of the unit · twelve questions, with a pause before "
            "every answer",
    settingAr="الدرس الثالث من الوحدة · اثنا عشر سؤالاً، مع وقفة قبل كل إجابة",
    preview=common.preview(
        "What this lesson gives you", "ما تقدّمه هذه الحصة",
        [("must and have to, which are the same",
          "must و have to وهما سواء", "block_rule"),
         ("mustn't and don't have to, which are opposites",
          "mustn’t و don’t have to وهما نقيضان", "padlock"),
         ("can and may, for permission",
          "can و may للإذن", "handshake"),
         ("The two mistakes everybody makes",
          "الخطآن اللذان يقع فيهما الجميع", "no_edit")],
        "Two of these five look alike and mean opposite things. Getting "
        "them the wrong way round closes a gate or opens one.",
        "اثنتان من هذه الخمس تتشابهان وتعنيان نقيضين. وخلطهما يُغلق بوابة أو "
        "يفتحها."),
    vocab=common.words(
        "The words of this grammar", "مصطلحات هذه القواعد",
        [("necessary", "it has to happen", "ضروري", "لا بد أن يحدث",
          "block_rule"),
         ("forbidden", "it is not allowed at all", "ممنوع",
          "غير مسموح إطلاقاً", "padlock"),
         ("optional", "you may, but you do not have to", "اختياري",
          "يمكنك، لكنك غير مضطر", "approve"),
         ("permission", "being allowed to do something", "إذن",
          "أن يُسمح لك بفعل شيء", "padlock_open"),
         ("a notice", "a written rule on a wall or a gate", "لافتة",
          "قاعدة مكتوبة على حائط أو بوابة", "log_list")]),
    quiz=Q,
    takeaway=common.takeaway(
        "Ask one question of every rule: is this forbidden, or merely not "
        "required? Mustn't and don't have to are not far apart on a scale — "
        "they are on opposite sides of the gate.",
        "اسأل عن كل قاعدة سؤالاً واحداً: هل هذا ممنوع أم غير مطلوب فحسب؟ "
        "mustn’t و don’t have to ليستا متقاربتين على سلّم واحد، بل على طرفي "
        "البوابة.",
        "padlock"),
    discussion=common.talk(
        "Name one thing you must do at work, one thing you mustn't do, and "
        "one thing you don't have to do but often do anyway.",
        "اذكر أمراً يجب أن تفعله في عملك، وأمراً ممنوعاً عليك، وأمراً لست "
        "مضطراً إليه لكنك تفعله غالباً.",
        headline="Now use it", headlineAr="استخدمها الآن"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u2gram")
