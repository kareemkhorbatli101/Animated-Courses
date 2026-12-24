# -*- coding: utf-8 -*-
"""Companion Unit 9, Listening 3 — Audio 3: The two halves of a report."""
import common
from common import cue

BILAL = {"voice": common.CAST["bilal"]["voice"], "rate": common.RATE,
         "look": common.CAST["bilal"]["look"]}

P = common.paras([
    ("Two halves", "نصفان", "plant", [
        ("There are two halves to every report.",
         "لكل تقرير نصفان.",
         [cue("halves", "split", "two halves", tone="key")]),
        ("The first is what was happening. The second is what happened.",
         "الأول ما كان يحدث، والثاني ما حدث.",
         [cue("happening", "two_clocks", "was happening · happened",
              tone="key")]),
    ]),
    ("Why one half is missing", "لماذا يغيب نصف", "plant", [
        ("Everybody writes the second half, because it is the easy one. "
         "Nobody writes the first.",
         "الجميع يكتب النصف الثاني لأنه الأسهل، ولا أحد يكتب الأول.",
         [cue("easy", "no_edit", "the easy half gets written",
              tone="warn")]),
        ("And the first half is where the prevention lives.",
         "والنصف الأول هو حيث تسكن الوقاية.",
         [cue("prevention", "shield", "prevention lives in half one",
              tone="key")]),
    ]),
    ("What I can and cannot do", "ما أستطيع وما لا أستطيع", "plant", [
        ("I cannot stop a generator failing. I can keep a spare part on a "
         "shelf.",
         "لا أستطيع منع مولّد من العطل. لكني أستطيع إبقاء قطعة غيار على رف.",
         [cue("shelf", "patch", "a spare on a shelf", tone="good")]),
        ("I can put a name beside the customer call.",
         "وأستطيع وضع اسم إلى جانب مكالمة الزبون.",
         [cue("name", "role_card", "a name beside the call", tone="good")]),
    ]),
    ("Your homework", "واجبك", "plant", [
        ("Look at your last report. Count the sentences with was or were in "
         "them.",
         "انظر إلى تقريرك الأخير. وعُدّ الجمل التي فيها was أو were.",
         [cue("Count", "log_list", "count the was and were", tone="key")]),
    ]),
])

LESSON = common.monologue(
    unit=common.UNIT[9], number="Listening 3 · Audio 3",
    narrator=BILAL,
    title="The two halves of a report",
    titleAr="نصفا التقرير",
    setting="the Khalifa factory · why half of every report is missing",
    settingAr="مصنع الخليفة · لماذا يغيب نصف كل تقرير",
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("What the two halves are",
          "ما هما النصفان", "split"),
         ("Which one everybody writes",
          "أيهما يكتبه الجميع", "no_edit"),
         ("Where prevention lives",
          "أين تسكن الوقاية", "shield"),
         ("The test you can run on your own last report",
          "الاختبار الذي تجريه على تقريرك الأخير", "log_list")],
        "You cannot prevent the thing that struck. You can prevent almost "
        "everything that was already in the room when it did.",
        "لا تستطيع منع ما وقع، لكنك تستطيع منع كل ما كان في الغرفة حين وقع "
        "تقريباً."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a report", "a written account of what happened", "تقرير",
          "سرد مكتوب لما حدث", "log_list"),
         ("to prevent", "to stop something happening at all", "يمنع",
          "يحول دون حدوث الأمر أصلاً", "shield"),
         ("a shelf", "where a spare part waits", "رف",
          "حيث تنتظر قطعة الغيار", "patch"),
         ("to investigate", "to find out what really happened", "يحقق",
          "يكتشف ما حدث حقاً", "inspect"),
         ("a root cause", "the thing underneath, not the thing on top",
          "سبب جذري", "ما تحت لا ما فوق", "audit_trail")]),
    paragraphs=P,
    takeaway=common.takeaway(
        "Count the WAS and WERE in your last report. If there are none, you "
        "wrote down an accident and left out the scene that made it "
        "expensive.",
        "عُدّ was و were في تقريرك الأخير. فإن لم تجد واحدة، فقد دوّنت حادثاً "
        "وأغفلت المشهد الذي جعله مكلفاً.",
        "two_clocks"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("What are the two halves of a report?",
          "ما نصفا التقرير؟"),
         ("Which half does everybody write, and why?",
          "أي نصف يكتبه الجميع ولماذا؟"),
         ("Where does prevention live?", "أين تسكن الوقاية؟"),
         ("Name two things Eng. Bilal says he CAN do.",
          "اذكر أمرين يقول المهندس بلال إنه يستطيع فعلهما."),
         ("What does he tell the supervisor to count?",
          "ماذا يطلب من المشرف أن يعدّه؟")]),
    discussion=common.talk(
        "Eng. Bilal cannot stop a generator failing but can keep a spare on "
        "a shelf. Name one thing at your work that is the same shape.",
        "لا يستطيع المهندس بلال منع عطل المولّد لكنه يستطيع إبقاء احتياطي على "
        "رف. اذكر أمراً في عملك على الشكل نفسه."),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u9a3")
