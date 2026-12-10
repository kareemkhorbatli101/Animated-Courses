# -*- coding: utf-8 -*-
"""Unit 5 case pack, Text 4 — the door that could not be dated."""
import common

P = common.paras([
    ("Everybody agreed about the bend", "اتّفق الجميع على الانثناء",
     "damascus", [
        ("One container out of forty-eight had a bent door. Everybody agreed "
         "about that.",
         "حاوية واحدة من ثمانٍ وأربعين بابها منثنٍ. اتّفق الجميع على ذلك.",
         [{"at": "bent", "icon": "crate", "label": "one bent door of 48"}]),
        ("Nobody could agree about when.",
         "ولم يستطع أحد أن يتّفق على متى.",
         [{"at": "when", "icon": "question", "label": "but not on when"}]),
    ]),
    ("Three positions", "ثلاثة مواقف", "port", [
        ("The shipping line's position was that the container left the port "
         "in the condition recorded at discharge, and that condition was "
         "sound.",
         "كان موقف خطّ الشحن أنّ الحاوية غادرت الميناء بالحال المسجّلة عند "
         "التفريغ، وكانت تلك الحال سليمة.",
         [{"at": "sound", "icon": "approve", "label": "“discharged sound”"}]),
        ("The depot's position was that the bend was found before unloading, "
         "which it was, because Ms. Dana photographed it.",
         "وكان موقف المستودع أنّ الانثناء وُجد قبل التفريغ، وقد كان، لأنّ "
         "السيدة دانا صوّرته.",
         [{"at": "before", "icon": "inspect", "label": "found before unloading"}]),
        ("The insurer's position was that a photograph taken at a depot "
         "proves damage at a depot, unless something else proves otherwise.",
         "وكان موقف المؤمّن أنّ صورة مأخوذة في مستودع تثبت ضرراً في "
         "مستودع، ما لم يثبت شيء آخر غير ذلك.",
         [{"at": "insurer", "icon": "shield", "label": "the insurer's rule"}]),
    ]),
    ("The one fact no sentence contains",
     "الحقيقة الوحيدة التي لا تحملها جملة", "damascus", [
        ("Three statements, all in the passive, and the whole argument lives "
         "in the gap between them.",
         "ثلاث إفادات، كلها بالمجهول، والجدال كله يسكن في الفجوة بينها.",
         [{"at": "passive", "icon": "three_docs", "label": "three passive statements"}]),
        ("The container was discharged sound. The damage was found at the "
         "depot. It was not opened by customs.",
         "فُرّغت الحاوية سليمة. ووُجد الضرر في المستودع. ولم تُفتح من "
         "الجمارك.",
         [{"at": "discharged", "icon": "log_list", "label": "all three are true"}]),
        ("Who bent the door is the one fact that no sentence contains.",
         "ومن ثنى الباب هو الحقيقة الوحيدة التي لا تحملها جملة.",
         [{"at": "Who", "icon": "no_name", "label": "nobody is named"}]),
    ]),
    ("Seal, door, number, one frame", "ختم، وباب، ورقم، وإطار واحد",
     "damascus", [
        ("What settled it was something nobody had planned. Ms. Dana's "
         "photograph showed the seal, the door and the container number in "
         "one frame.",
         "وما حسمه شيء لم يخطّطه أحد. فصورة السيدة دانا أظهرت الختم والباب "
         "ورقم الحاوية في إطار واحد.",
         [{"at": "frame", "icon": "match_docs", "label": "three things, one frame"}]),
        ("Because Mr. Samir had told her to do exactly that.",
         "لأنّ السيد سمير كان قد أخبرها أن تفعل ذلك بالضبط.",
         [{"at": "told", "icon": "training", "label": "because he had told her"}]),
        ("The seal was the original mill seal, intact, with the number "
         "matching the packing list.",
         "كان الختم ختم المصنع الأصلي، سليماً، ورقمه مطابق لقائمة التعبئة.",
         [{"at": "intact", "icon": "padlock", "label": "the mill seal, intact"}]),
        ("A container whose door has been forced at a depot does not have an "
         "intact mill seal, and a container opened by customs does not have "
         "a mill seal at all.",
         "والحاوية التي فُتح بابها عنوةً في مستودع ليس لها ختم مصنع سليم، "
         "والحاوية المفتوحة من الجمارك ليس لها ختم مصنع أصلاً.",
         [{"at": "forced", "icon": "padlock_open", "label": "forced ≠ intact"}]),
    ]),
    ("Eleven weeks, which is fast", "أحد عشر أسبوعاً، وذلك سريع", "damascus", [
        ("So the bend happened with the door shut and the seal untouched, "
         "which means it was handled, not opened.",
         "فحدث الانثناء والباب مغلق والختم غير ممسوس، ومعناه أنها نُقلت، "
         "ولم تُفتح.",
         [{"at": "handled", "icon": "crane", "label": "handled, not opened"}]),
        ("At sea, or by a crane. The claim was accepted against the line's "
         "insurance eleven weeks later, which is fast.",
         "في البحر، أو من رافعة. وقُبلت المطالبة على تأمين الخطّ بعد أحد "
         "عشر أسبوعاً، وذلك سريع.",
         [{"at": "claim", "icon": "approve", "label": "accepted in 11 weeks"}]),
        ("The steel inside was undamaged. The amount was small. The "
         "precedent was not.",
         "كان الحديد في الداخل سليماً. وكان المبلغ صغيراً. ولم تكن السابقة "
         "صغيرة.",
         [{"at": "precedent", "icon": "history_good", "label": "a small amount, a big precedent"}]),
        ("Komosh's drivers were issued with a one-line instruction, and it "
         "is the shortest document in the company. Seal, door, number, one "
         "frame.",
         "وأُعطي سائقو كوموش تعليمة من سطر واحد، وهي أقصر وثيقة في الشركة. "
         "ختم، وباب، ورقم، وإطار واحد.",
         [{"at": "shortest", "icon": "role_card", "label": "the shortest document"}]),
    ]),
])

LESSON = common.reading(
    unit=common.UNIT[5], number="Case Text 4",
    title="The door that could not be dated",
    titleAr="الباب الذي لم يمكن تأريخه",
    setting="Case pack · three true passive sentences, none of which says "
            "who did it, and one photograph that does",
    settingAr="حزمة الحالات · ثلاث جمل مجهولة صحيحة، لا تقول إحداها من "
              "فعلها، وصورة واحدة تقول",
    preview={
        "headline": "Before you listen",
        "headlineAr": "قبل أن تستمع",
        "lines": [
            {"en": "What everybody agreed, and what nobody did",
             "ar": "ما اتّفق عليه الجميع، وما لم يتّفق عليه أحد",
             "icon": "question"},
            {"en": "The three positions",
             "ar": "المواقف الثلاثة", "icon": "three_docs"},
            {"en": "What was in the photograph",
             "ar": "ما كان في الصورة", "icon": "match_docs"},
            {"en": "Why an intact seal settles it",
             "ar": "لماذا يحسمها ختم سليم", "icon": "padlock"},
        ],
        "teaser": {
            "en": "The container was discharged sound. The damage was found "
                  "at the depot. It was not opened by customs. All three "
                  "sentences are true, and not one of them says who bent the "
                  "door.",
            "ar": "فُرّغت الحاوية سليمة. ووُجد الضرر في المستودع. ولم تُفتح "
                  "من الجمارك. الجمل الثلاث صحيحة، ولا واحدة منها تقول من "
                  "ثنى الباب."},
    },
    vocab={
        "headline": "Four words before you listen",
        "headlineAr": "أربع كلمات قبل الاستماع",
        "items": [
            {"term": "sound", "def": "in good condition, undamaged",
             "ar": "سليم", "arDef": "بحال جيدة، غير متضرّر", "icon": "approve"},
            {"term": "intact", "def": "whole, not broken or opened",
             "ar": "سليم غير ممسوس", "arDef": "كامل، غير مكسور أو مفتوح",
             "icon": "padlock"},
            {"term": "a claim",
             "def": "a formal request for money for damage or loss",
             "ar": "مطالبة", "arDef": "طلب رسمي لمال عن ضرر أو خسارة",
             "icon": "statement"},
            {"term": "a precedent",
             "def": "an earlier case that decides how later ones are handled",
             "ar": "سابقة",
             "arDef": "حالة أسبق تقرّر كيف تُعالج اللاحقات",
             "icon": "history_good"},
        ],
    },
    paragraphs=P,
    takeaway={
        "en": "The passive describes a procedure honestly and hides a doer "
              "completely. When the doer is the question, do not argue with "
              "sentences — photograph the seal, the door and the number in "
              "one frame.",
        "ar": "المجهول يصف عملية بصدق ويخفي الفاعل تماماً. فحين يكون الفاعل "
              "هو السؤال، لا تجادل بالجمل — بل صوّر الختم والباب والرقم في "
              "إطار واحد.",
        "icon": "match_docs"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did everybody agree about, and what could nobody "
                   "agree about?",
             "ar": "ما اتّفق عليه الجميع، وما لم يستطع أحد الاتفاق عليه؟"},
            {"en": "What were the three positions?",
             "ar": "ما المواقف الثلاثة؟"},
            {"en": "What did Ms. Dana's photograph show?",
             "ar": "ما أظهرته صورة السيدة دانا؟"},
            {"en": "Why does an intact mill seal settle the question?",
             "ar": "لماذا يحسم ختم المصنع السليم السؤال؟"},
            {"en": "What was the claim actually for?",
             "ar": "علامَ كانت المطالبة فعلاً؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Three true passive sentences left out the one fact that "
              "mattered. Is that a weakness of the passive, or of the people "
              "writing it?",
        "ar": "ثلاث جمل مجهولة صحيحة أسقطت الحقيقة الوحيدة المهمّة. فهل ذلك "
              "ضعف في المجهول، أم في من يكتبه؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u5ctext4")
