# -*- coding: utf-8 -*-
"""Companion Unit 1, Listening 2 — Audio 2: Mr. Tarek explains the Group.

Face to face in a meeting room at head office, so both speakers share one
room and the handsets are off.
"""
import common
from common import cue

SPK = {
    "visitor": common.guest(
        "The visitor", "Relationship Manager, a bank",
        "مدير علاقات في مصرف", "delgado", "en-US-AndrewNeural",
        "head office, Damascus", "practice_office", "left",
        color="#8fa5c9", placeAr="المكتب الرئيسي، دمشق"),
    "tarek": common.person("tarek", "head office, Damascus",
                           "practice_office", "right",
                           placeAr="المكتب الرئيسي، دمشق"),
}

D = [
    ("visitor", "Mr. Tarek, how many companies are there in the Group?",
     "سيد طارق، كم شركة في المجموعة؟", "neutral",
     [cue("many", "question", "how many companies?")]),
    ("tarek", "Twelve. But there are only four jobs.",
     "اثنتا عشرة. لكن هناك أربع وظائف فقط.", "neutral",
     [cue("four", "split", "12 companies · 4 jobs", tone="key", term=True)]),
    ("visitor", "Only four?",
     "أربع فقط؟", "surprised",
     [cue("four", "flag_alert", "only four?")]),
    ("tarek", "Four. Buy, move, sell, make. Every company does one.",
     "أربع: يشتري، ينقل، يبيع، يصنع. كل شركة تؤدي واحدة.", "neutral",
     [cue("Buy", "po", "buy · move · sell · make", tone="key")]),
    ("visitor", "Give me one of each.",
     "أعطني مثالاً عن كل واحدة.", "neutral",
     [cue("each", "agenda", "one example each")]),
    ("tarek", "Bashak buys. It imports steel and fuel. Komosh moves: it "
     "clears customs and books the trucks.",
     "باشاك تشتري: تستورد الحديد والوقود. وكوموش تنقل: تخلّص الجمارك وتحجز "
     "الشاحنات.", "neutral",
     [cue("Bashak", "steel", "Bashak · buys"),
      cue("Komosh", "lorry", "Komosh · moves")]),
    ("visitor", "And selling?",
     "والبيع؟", "neutral",
     [cue("selling", "shop", "who sells?")]),
    ("tarek", "Alten IL sells to ordinary people, in three shops. Altintash "
     "sells to businesses.",
     "ألتن إي إل تبيع للأفراد في ثلاثة متاجر. وألتنتاش تبيع للشركات.",
     "neutral",
     [cue("ordinary", "users_group", "Alten IL · to people"),
      cue("businesses", "partnership", "Altintash · to businesses")]),
    ("visitor", "So what do you make?",
     "إذاً ماذا تصنعون؟", "neutral",
     [cue("make", "factory", "and making?")]),
    ("tarek", "Cement, in Aleppo, at Chemac. And two Khalifa factories.",
     "الإسمنت، في حلب، في شيماك. ومعملا خليفة.", "neutral",
     [cue("Cement", "cement", "Chemac · cement, Aleppo")]),
    ("visitor", "Which job earns the most?",
     "أي وظيفة تحقق الربح الأكبر؟", "neutral",
     [cue("earns", "profit_loss", "which earns most?")]),
    ("tarek", "Making. Which job is the biggest? Buying. That is our "
     "problem, and we have known it for a year.",
     "الصناعة. وأي وظيفة هي الأكبر؟ الشراء. تلك مشكلتنا، ونعرفها منذ عام.",
     "concerned",
     [cue("Making", "growth_arrow", "earns most: making", tone="good"),
      cue("Buying", "variance", "biggest: buying", tone="bad"),
      cue("known", "two_clocks", "have known · for a year", tone="key",
          term=True)]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Listening 2 · Audio 2",
    mode="meeting",
    title="Mr. Tarek explains the Group",
    titleAr="السيد طارق يشرح المجموعة",
    setting="head office, Damascus · a visitor from a bank asks what twelve "
            "companies actually do",
    settingAr="المكتب الرئيسي، دمشق · زائر من مصرف يسأل عمّا تفعله اثنتا "
              "عشرة شركة فعلاً",
    speakers=SPK,
    preview=common.preview(
        "Listen for these four things", "انتبه لهذه الأمور الأربعة",
        [("How many companies, and how many jobs",
          "كم شركة، وكم وظيفة", "split"),
         ("The four jobs, in the order he says them",
          "الوظائف الأربع بالترتيب الذي يذكره", "agenda"),
         ("One company named for each job",
          "شركة واحدة لكل وظيفة", "partnership"),
         ("Which job earns most, and which is biggest",
          "أي وظيفة تربح أكثر، وأيها الأكبر", "variance")],
        "Twelve companies sound complicated until somebody tells you there "
        "are only four jobs in the whole group.",
        "تبدو اثنتا عشرة شركة أمراً معقداً، حتى يخبرك أحدهم أن المجموعة كلها "
        "فيها أربع وظائف لا غير."),
    vocab=common.words(
        "Five words before you listen", "خمس كلمات قبل الاستماع",
        [("a holding group", "a parent company that owns other companies",
          "مجموعة قابضة", "شركة أم تملك شركات أخرى", "partnership"),
         ("to import", "to bring goods in from another country", "يستورد",
          "يجلب بضاعة من بلد آخر", "cargo_ship"),
         ("to clear customs", "to get official permission to bring goods in",
          "يخلّص الجمارك", "يحصل على إذن رسمي بإدخال البضاعة", "stamp_ok"),
         ("a trade customer", "a business that buys to sell again",
          "زبون تجاري", "شركة تشتري لتبيع من جديد", "shop"),
         ("the margin", "what is left between cost and price", "الهامش",
          "ما يتبقى بين التكلفة والسعر", "profit_loss")]),
    dialogue=common.turns(D),
    takeaway=common.takeaway(
        "Twelve names, four jobs. Ask of any company only this: does it buy, "
        "move, sell or make? The last answer is the one that pays, and it is "
        "the smallest part of the Group.",
        "اثنا عشر اسماً، وأربع وظائف. اسأل عن أي شركة سؤالاً واحداً: هل تشتري "
        "أم تنقل أم تبيع أم تصنع؟ الإجابة الأخيرة هي التي تربح، وهي أصغر جزء "
        "في المجموعة.",
        "split"),
    questions=common.review(
        "Answer in your own words", "أجب بكلماتك",
        [("How many companies are in the Group, and how many jobs?",
          "كم شركة في المجموعة، وكم وظيفة؟"),
         ("What are the four jobs?", "ما الوظائف الأربع؟"),
         ("Which company clears customs and books the trucks?",
          "أي شركة تخلّص الجمارك وتحجز الشاحنات؟"),
         ("What is the difference between Alten IL and Altintash?",
          "ما الفرق بين ألتن إي إل وألتنتاش؟"),
         ("Which job earns the most, and which job is the biggest?",
          "أي وظيفة تربح أكثر، وأي وظيفة هي الأكبر؟")]),
    discussion=common.talk(
        "Mr. Tarek says the Group has known its problem for a year. Why "
        "would a company know a problem for a whole year and not fix it?",
        "يقول السيد طارق إن المجموعة تعرف مشكلتها منذ عام. لماذا تعرف شركة "
        "مشكلتها عاماً كاملاً ولا تعالجها؟"),
)

if __name__ == "__main__":
    common.write(LESSON, "c2u1a2")
