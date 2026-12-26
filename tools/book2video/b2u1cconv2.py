# -*- coding: utf-8 -*-
"""Case pack, Conversation 2 — writing the rule that nobody had written.

Lina and Ms. Maya are face to face in Lina's office: mode 'inPerson',
one backdrop, one place.
"""
import common

SPK = {
    "lina": {
        "name": "Lina", "role": "Finance Manager",
        "roleAr": "مديرة المالية",
        "place": "Lina’s office, Damascus", "placeAr": "مكتب لينا، دمشق",
        "backdrop": "damascus", "side": "left", "look": "lina", "color": "#6c8cff",
        "voice": "en-GB-LibbyNeural", "rate": "-5%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "maya": {
        "name": "Ms. Maya", "role": "Alten IL, retail",
        "roleAr": "ألتن إي إل، التجزئة",
        "place": "Lina’s office, Damascus", "placeAr": "مكتب لينا، دمشق",
        "backdrop": "damascus", "side": "right", "look": "maya", "color": "#f5b942",
        "voice": "en-GB-SoniaNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("lina", "Maya, in March one of your salesmen sold six hundred bags of cement "
     "to Eng. Bilal at Maham. Do you remember it?",
     "مايا، في آذار باع أحد بائعيك ستمئة كيس إسمنت للمهندس بلال في مهام. "
     "أتذكرين ذلك؟",
     "neutral", [{"at": "March", "icon": "ledger", "label": "March · 600 bags"}]),
    ("maya", "I do. We had taken too much stock and we cleared it. Is something "
     "wrong?",
     "أذكر. كان لدينا مخزون زائد فصرّفناه. هل هناك خطأ؟",
     "surprised", [{"at": "cleared", "icon": "crate", "label": "we cleared the stock"}]),
    ("lina", "Nothing is wrong in your books. You sold stock you did not want, at "
     "a price above your cost. By your measure it was a good sale.",
     "لا خطأ في دفاترك. بعتِ مخزوناً لا تريدينه بسعر أعلى من كلفتك. فبمقياسك "
     "كان بيعاً جيداً.",
     "warm", [{"at": "measure", "icon": "scale_fair", "label": "by your measure, good"}]),
    ("maya", "But not by yours.",
     "لكن ليس بمقياسك.",
     "concerned", [{"at": "yours", "icon": "two_docs", "label": "two measures"}]),
    ("lina", "Not by the Group’s. Chemco had quoted Bilal that morning at the "
     "wholesale price. You sold under it, so the Group received less for the same "
     "cement.",
     "ليس بمقياس المجموعة. فقد عرضت شيمكو على بلال سعر الجملة ذلك الصباح. وبعتِ "
     "بأقل منه، فحصلت المجموعة على أقل مقابل الإسمنت نفسه.",
     "firm", [{"at": "under", "icon": "price_gap", "label": "sold under the quote"}]),
    ("maya", "Nobody told me Chemco had quoted him. I have never seen their "
     "quotations.",
     "لم يخبرني أحد أن شيمكو عرضت عليه سعراً. ولم أرَ عروضهم يوماً.",
     "firm", [{"at": "never", "icon": "no_edit", "label": "never seen their quotes"}]),
    ("lina", "I know. That is why I am not blaming you. I am asking a question "
     "nobody has answered in eleven years: who inside the Group may sell to whom, "
     "and at what price?",
     "أعلم. ولهذا لا ألومك. إنما أسأل سؤالاً لم يجب عنه أحد في أحد عشر عاماً: "
     "من يحق له داخل المجموعة أن يبيع لمن، وبأي سعر؟",
     "neutral", [{"at": "question", "icon": "question", "label": "who may sell to whom?"}]),
    ("maya", "And until somebody answers it, we will all keep doing what we are "
     "measured on.",
     "وحتى يجيب أحد عنه، سنستمر جميعاً في فعل ما نُقاس عليه.",
     "firm", [{"at": "measured", "icon": "role_card", "label": "we do what we are measured on"}]),
    ("lina", "Exactly. So help me write it. What rule would you accept?",
     "بالضبط. فساعديني في كتابتها. أي قاعدة تقبلينها؟",
     "warm", [{"at": "write", "icon": "contract", "label": "help me write it"}]),
    ("maya", "That I check with Chemco before I sell to any company inside the "
     "Group. But then Chemco must answer me the same day.",
     "أن أراجع شيمكو قبل أن أبيع لأي شركة داخل المجموعة. لكن على شيمكو أن تجيبني "
     "في اليوم نفسه.",
     "neutral", [{"at": "same", "icon": "two_clocks", "label": "same-day answer"}]),
    ("lina", "That is fair. I will put both halves in.",
     "هذا عدل. سأضع الشقّين كليهما.",
     "warm", [{"at": "halves", "icon": "handshake", "label": "both halves"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Case Conversation 2",
    mode="inPerson",
    title="Who is allowed to sell to whom?",
    titleAr="من يحق له أن يبيع لمن؟",
    setting="Lina’s office · a correct decision that cost money, and the rule "
            "written afterwards",
    settingAr="مكتب لينا · قرار صحيح كلّف مالاً، والقاعدة التي كُتبت بعده",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "Why the sale was good by Alten IL’s measure",
             "ar": "لماذا كان البيع جيداً بمقياس ألتن إي إل", "icon": "scale_fair"},
            {"en": "What Ms. Maya had never been shown",
             "ar": "ما لم تُطلع عليه السيدة مايا يوماً", "icon": "no_edit"},
            {"en": "The question Lina asks instead of blaming",
             "ar": "السؤال الذي تسأله لينا بدل اللوم", "icon": "question"},
            {"en": "What Ms. Maya asks for in return for the rule",
             "ar": "ما تطلبه السيدة مايا مقابل القاعدة", "icon": "two_clocks"},
        ],
        "teaser": {
            "en": "Lina does not want an apology. She wants a rule — and the "
                  "person who has to follow it names her price for doing so.",
            "ar": "لا تريد لينا اعتذاراً، بل قاعدة — ومن ستلتزم بها تسمّي "
                  "شرطها مقابل ذلك."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "your books", "def": "a company’s own accounts",
             "ar": "دفاترك", "arDef": "حسابات الشركة نفسها", "icon": "ledger"},
            {"term": "a quotation", "def": "a written price offered to a customer",
             "ar": "عرض سعر", "arDef": "سعر مكتوب يُعرض على زبون", "icon": "price_tag"},
            {"term": "to sell under a price", "def": "to sell for less than it",
             "ar": "يبيع بأقل من سعر", "arDef": "يبيع بأقل منه", "icon": "price_gap"},
            {"term": "to be measured on",
             "def": "to be judged by a particular result",
             "ar": "يُقاس على", "arDef": "يُحكم عليه بنتيجة معينة", "icon": "role_card"},
            {"term": "both halves", "def": "the two parts of an agreement",
             "ar": "الشقّان", "arDef": "جزءا الاتفاق", "icon": "handshake"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "A rule that only binds one side is a complaint. Ms. Maya accepts "
              "the duty and names the duty it creates for Chemco — and that is "
              "why the rule will survive.",
        "ar": "القاعدة التي تُلزم طرفاً واحداً شكوى لا قاعدة. قبلت السيدة مايا "
              "الالتزام وسمّت الالتزام المقابل على شيمكو — ولهذا ستصمد القاعدة.",
        "icon": "scale_fair"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "What did Ms. Maya’s salesman do in March?",
             "ar": "ماذا فعل بائع السيدة مايا في آذار؟"},
            {"en": "Why was it a good sale by Alten IL’s measure?",
             "ar": "لماذا كان بيعاً جيداً بمقياس ألتن إي إل؟"},
            {"en": "What did the Group and Chemco each lose?",
             "ar": "ما خسرته المجموعة وما خسرته شيمكو؟"},
            {"en": "Why does Lina say she is not blaming Ms. Maya?",
             "ar": "لماذا تقول لينا إنها لا تلوم السيدة مايا؟"},
            {"en": "What rule does Ms. Maya propose, and what does she ask for "
                   "in return?",
             "ar": "أي قاعدة تقترحها السيدة مايا، وما تطلبه مقابلها؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Lina blames the missing rule, not the person. When is that the "
              "right choice — and when does it let somebody off too easily?",
        "ar": "تلوم لينا القاعدة الغائبة لا الشخص. متى يكون هذا الخيار صحيحاً، "
              "ومتى يُعفي أحداً بسهولة أكثر من اللازم؟"},
)

if __name__ == "__main__":
    common.write(common.at90(LESSON), "b2u1cconv2")
