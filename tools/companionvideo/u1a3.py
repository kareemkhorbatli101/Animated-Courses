# -*- coding: utf-8 -*-
"""Companion Unit 1, Listening 3 — Audio 3: Fadi explains the who-to-call list.

One speaker. Two panels with one person in them reads as a fault, so the
printed monologue uses the reading treatment and Fadi is the narrator.
"""
import common
from common import cue

FADI = {"voice": common.CAST["fadi"]["voice"], "rate": common.RATE,
        "look": common.CAST["fadi"]["look"]}

P = common.paras([
    ("What the list is", "ما هي القائمة", "damascus", [
        ("This list has saved us a lot of time.",
         "وفّرت علينا هذه القائمة وقتاً كثيراً.",
         [cue("saved", "history_good", "has saved us time", tone="good",
              term=True)]),
        ("Rana made it in her first week.",
         "أعدّتها رنا في أسبوعها الأول.",
         [cue("week", "calendar2", "made in week one")]),
    ]),
    ("How to read it", "كيف تُقرأ", "damascus", [
        ("Read the second column first: that is the name.",
         "اقرأ العمود الثاني أولاً: فيه الاسم.",
         [cue("name", "role_card", "column 2 · the name")]),
        ("The third column is what they know about.",
         "العمود الثالث فيه ما يعرفونه.",
         [cue("third", "log_list", "column 3 · what they know")]),
    ]),
    ("The column nobody likes", "العمود الذي لا يحبه أحد", "damascus", [
        ("The fourth column is the important one. It says what they do not "
         "know.",
         "العمود الرابع هو المهم: فيه ما لا يعرفونه.",
         [cue("fourth", "no_name", "column 4 · what they do NOT know",
              tone="key", term=True)]),
        ("Nobody likes that column. It has stopped about ten emails a week.",
         "لا أحد يحب ذلك العمود. لقد أوقف نحو عشر رسائل في الأسبوع.",
         [cue("stopped", "email_doc", "about 10 emails a week", tone="good")]),
    ]),
    ("What changed", "ما الذي تغيّر", "damascus", [
        ("Before the list, a question went round three people before it "
         "found an answer.",
         "قبل القائمة كان السؤال يمرّ على ثلاثة أشخاص قبل أن يجد جواباً.",
         [cue("three", "queue", "3 people per question", tone="bad")]),
        ("Now it goes to one.",
         "أما الآن فيذهب إلى شخص واحد.",
         [cue("one", "approve", "now: one", tone="good")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[1], number="Listening 3 · Audio 3",
    narrator=FADI,
    title="Fadi explains the who-to-call list",
    titleAr="فادي يشرح قائمة «بمن تتصل»",
    setting="head office · Fadi shows the wall to a new member of staff",
    settingAr="المكتب الرئيسي · فادي يُري الحائط لموظف جديد",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("Who made the list, and when",
          "من أعدّ القائمة، ومتى", "clerk"),
         ("What is in the second and third columns",
          "ما في العمودين الثاني والثالث", "log_list"),
         ("Why the fourth column is the important one",
          "لماذا العمود الرابع هو المهم", "no_name"),
         ("How many people a question used to go round",
          "على كم شخص كان يمرّ السؤال سابقاً", "queue")],
        "One sheet of paper on a wall stopped ten emails a week, and the "
        "column that did it is the one nobody likes.",
        "ورقة واحدة على الحائط أوقفت عشر رسائل في الأسبوع، والعمود الذي فعل "
        "ذلك هو العمود الذي لا يحبه أحد."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a column", "a line of a table going down", "عمود",
          "خانة رأسية في جدول", "log_list"),
         ("a contact list", "the names and numbers you may need", "قائمة جهات",
          "الأسماء والأرقام التي قد تحتاجها", "role_card"),
         ("to be responsible for", "to be the person who answers for it",
          "يكون مسؤولاً عن", "أن يكون هو من يجيب عنه", "approve"),
         ("to save time", "to make something take less time", "يوفّر الوقت",
          "يجعل الأمر يستغرق وقتاً أقل", "clock_fast"),
         ("to go round", "to pass from person to person", "يدور",
          "ينتقل من شخص إلى آخر", "queue")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "A list of who knows things is useful. A list of who does not know "
        "them is what actually stops the questions, and that is why it is "
        "the column nobody wants to fill in.",
        "قائمة بمن يعرف مفيدة. أما القائمة بمن لا يعرف فهي التي توقف الأسئلة "
        "فعلاً، ولهذا هي العمود الذي لا يرغب أحد في ملئه.",
        "no_name"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("Who made the list, and when?", "من أعدّ القائمة، ومتى؟"),
         ("What is in the second column?", "ما الذي في العمود الثاني؟"),
         ("What does the fourth column say?", "ماذا يقول العمود الرابع؟"),
         ("How many emails a week has the list stopped?",
          "كم رسالة في الأسبوع أوقفتها القائمة؟"),
         ("How many people did a question go round before the list?",
          "على كم شخص كان يمرّ السؤال قبل القائمة؟")]),
    discussion=common.talk(
        "Fadi says nobody likes the fourth column. Would you be willing to "
        "write down, in public, the things you are not responsible for?",
        "يقول فادي إن لا أحد يحب العمود الرابع. هل تقبل أن تدوّن علناً "
        "الأمور التي لست مسؤولاً عنها؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u1a3")
