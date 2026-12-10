# -*- coding: utf-8 -*-
"""Unit 1, Conversation 1 — Part 3 Dialogue 1: a year of business.

Rami is at the import desk in Damascus; Ms. Chen is at NorthBridge in
Shanghai. They are on the telephone, so mode is 'phone' and the two
speakers correctly have different places and different backdrops.
"""
import common

SPK = {
    "rami": {
        "name": "Rami", "role": "Import Manager, Bashak",
        "roleAr": "مدير الاستيراد، باشاك",
        "place": "Damascus", "placeAr": "دمشق", "backdrop": "damascus",
        "side": "left", "look": "rami", "color": "#2bb3a3",
        "voice": "en-GB-RyanNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
    "chen": {
        "name": "Ms. Chen", "role": "NorthBridge Industrial Trading",
        "roleAr": "نورثبريدج للتجارة الصناعية",
        "place": "Shanghai", "placeAr": "شانغهاي", "backdrop": "shanghai",
        "side": "right", "look": "chen", "color": "#5ea9f0",
        "voice": "en-US-MichelleNeural", "rate": "-4%",
        "arVoice": "ar-SY-LaithNeural", "arRate": "-4%"},
}

D = [
    ("rami", "Good morning, Ms. Chen. Rami here, from Bashak. It has been a "
     "year already!",
     "صباح الخير سيدة تشن. معك رامي من باشاك. لقد مضى عام بالفعل!",
     "warm", [{"at": "year", "icon": "calendar2", "label": "it has been a year"}]),
    ("chen", "Good morning, Rami. Yes — a whole year since my first visit to "
     "Damascus.",
     "صباح الخير رامي. نعم، عام كامل منذ أول زيارة لي إلى دمشق.",
     "warm", [{"at": "since", "icon": "history_good", "label": "since my first visit"}]),
    ("rami", "A good year. We have placed eleven orders with your group since "
     "January.",
     "عام جيد. لقد قدّمنا أحد عشر طلباً لمجموعتكم منذ كانون الثاني.",
     "neutral", [{"at": "eleven", "icon": "po", "label": "11 orders since January"}]),
    ("chen", "Eleven? I have only counted nine. Let me check my file.",
     "أحد عشر؟ أنا أحصيت تسعة فقط. دعني أتحقق من ملفي.",
     "concerned", [{"at": "nine", "icon": "variance", "label": "11 or 9?"}]),
    ("rami", "Nine are shipped. Two are still open — we haven’t received them yet.",
     "تسعة شُحنت. واثنان ما زالا مفتوحين؛ لم نستلمهما بعد.",
     "neutral", [{"at": "yet", "icon": "clock_late", "label": "haven’t … yet"}]),
    ("chen", "Ah, I see them now. Rami, I have some news. NorthBridge has "
     "opened a machines division.",
     "آه، أراهما الآن. رامي، لديّ خبر. افتتحت نورثبريدج قسماً للآلات.",
     "warm", [{"at": "news", "icon": "alert_mail", "label": "a machines division"}]),
    ("rami", "Machines? So you would like to sell to us, not only buy from us.",
     "آلات؟ إذاً تريدون أن تبيعوا لنا، لا أن تشتروا منا فحسب.",
     "surprised", [{"at": "sell", "icon": "swap", "label": "both directions"}]),
    ("chen", "Exactly. Have you ever imported packing machines?",
     "تماماً. هل سبق أن استوردتم آلات تغليف؟",
     "neutral", [{"at": "ever", "icon": "question", "label": "Have you ever …?"}]),
    ("rami", "Never. But Chemac has asked for two, so your timing is good.",
     "أبداً. لكن شيماك طلبت اثنتين، فتوقيتك جيد.",
     "warm", [{"at": "Never", "icon": "no_stamp", "label": "Never."}]),
    ("chen", "Then I will send the catalogue today. Thank you, Rami.",
     "إذاً سأرسل الكتالوج اليوم. شكراً لك رامي.",
     "warm", [{"at": "catalogue", "icon": "three_docs", "label": "catalogue today"}]),
]

LESSON = common.dialogue(
    unit=common.UNIT[1], number="Conversation 1",
    mode="phone",
    title="It has been a year already",
    titleAr="لقد مضى عام بالفعل",
    setting="the import desk in Damascus and NorthBridge in Shanghai · "
            "a yearly call that turns into news",
    settingAr="مكتب الاستيراد في دمشق ونورثبريدج في شانغهاي · مكالمة سنوية "
              "تتحوّل إلى خبر",
    speakers=SPK,
    preview={
        "headline": "Listen for these four things",
        "headlineAr": "انتبه لهذه الأمور الأربعة",
        "lines": [
            {"en": "How long it is since Ms. Chen’s first visit",
             "ar": "كم مضى منذ أول زيارة للسيدة تشن", "icon": "calendar2"},
            {"en": "Why they disagree about the number of orders",
             "ar": "لماذا يختلفان على عدد الطلبات", "icon": "variance"},
            {"en": "NorthBridge’s news, and what it changes",
             "ar": "خبر نورثبريدج، وما الذي يغيّره", "icon": "swap"},
            {"en": "The ever / never question at the end",
             "ar": "سؤال ever / never في النهاية", "icon": "question"},
        ],
        "teaser": {
            "en": "Two people check the same year against two different files — "
                  "and then the supplier asks to become a seller.",
            "ar": "شخصان يراجعان العام نفسه في ملفّين مختلفين — ثم يطلب المورّد "
                  "أن يصبح بائعاً."},
    },
    vocab={
        "headline": "Five words before you listen",
        "headlineAr": "خمس كلمات قبل الاستماع",
        "items": [
            {"term": "to place an order", "def": "to formally ask a supplier to send goods",
             "ar": "يقدّم طلبية", "arDef": "يطلب رسمياً من المورّد إرسال بضاعة",
             "icon": "po"},
            {"term": "an order is open", "def": "it is placed but not yet delivered",
             "ar": "طلبية مفتوحة", "arDef": "قُدّمت ولم تُسلَّم بعد", "icon": "clock_late"},
            {"term": "a division", "def": "one part of a larger company",
             "ar": "قسم", "arDef": "جزء من شركة أكبر", "icon": "partnership"},
            {"term": "a catalogue", "def": "a book of the products a company sells",
             "ar": "كتالوج", "arDef": "كرّاس بالمنتجات التي تبيعها الشركة",
             "icon": "three_docs"},
            {"term": "timing", "def": "whether something happens at a useful moment",
             "ar": "التوقيت", "arDef": "أن يحدث الشيء في لحظة مفيدة", "icon": "clock_fast"},
        ],
    },
    dialogue=common.turns(D),
    takeaway={
        "en": "Use the present perfect when the time is still open — eleven "
              "orders this year, two not received yet. Use the past simple "
              "when the time is finished.",
        "ar": "استخدم المضارع التام حين يكون الزمن ما زال مفتوحاً — أحد عشر "
              "طلباً هذا العام، واثنان لم يصلا بعد. واستخدم الماضي البسيط حين "
              "ينتهي الزمن.",
        "icon": "two_clocks"},
    questions={
        "headline": "Answer in your own words",
        "headlineAr": "أجب بكلماتك",
        "items": [
            {"en": "How long is it since Ms. Chen’s first visit?",
             "ar": "كم مضى منذ أول زيارة للسيدة تشن؟"},
            {"en": "How many orders have been shipped, and how many are still open?",
             "ar": "كم طلبية شُحنت، وكم ما زالت مفتوحة؟"},
            {"en": "What is NorthBridge’s news?",
             "ar": "ما خبر نورثبريدج؟"},
            {"en": "Has Bashak ever imported packing machines?",
             "ar": "هل سبق لباشاك أن استوردت آلات تغليف؟"},
            {"en": "Why is Ms. Chen’s timing good?",
             "ar": "لماذا توقيت السيدة تشن جيد؟"},
        ],
    },
    discussion={
        "headline": "Talk about it",
        "headlineAr": "تحدّث عن ذلك",
        "en": "Rami says eleven and Ms. Chen says nine, and both are right. "
              "What should a company count as an order — the one it placed, or "
              "the one that arrived?",
        "ar": "يقول رامي أحد عشر وتقول السيدة تشن تسعة، وكلاهما محق. ماذا ينبغي "
              "أن تعدّه الشركة طلبية: ما قدّمته أم ما وصل؟"},
)

if __name__ == "__main__":
    common.write(LESSON, "b2u1conv1")
