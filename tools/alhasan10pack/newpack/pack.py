# -*- coding: utf-8 -*-
"""Unit 10 supplement: the basic-B1 editions of Texts 1, 2 and 3.

The passages are read from the lesson JSON the videos are built from, so the
handout and the videos cannot drift apart. Everything around them — the
before-you-read question, comprehension, vocabulary task and answer key — is
written here.

There are no conversations in this pack. The three pieces are readings only,
and each one has a 0.64-speed video of the same words.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.normpath(os.path.join(HERE, "..", "..", "unit7video", "content"))
DERIVE = os.path.normpath(os.path.join(HERE, "..", "simple"))


def _load(cid):
    """Read a lesson. Derived editions are gitignored, so regenerate first."""
    path = os.path.join(CONTENT, cid + ".json")
    if not os.path.exists(path) and cid.endswith("_b1"):
        script = os.path.join(DERIVE, cid + ".py")
        if os.path.exists(script):
            subprocess.run([sys.executable, script, "--scale", "0.64"],
                           cwd=DERIVE, check=True)
    if not os.path.exists(path):
        raise SystemExit(
            f"missing {path}\n"
            f"run: python3 {os.path.join(DERIVE, cid + '.py')}")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _body(c):
    """One prose paragraph per chapter."""
    return [" ".join(ln["en"] for ln in p["lines"]) for p in c["paragraphs"]]


T1 = _load("u10text1_b1")
T2 = _load("u10text2_b1")
T3 = _load("u10text3_b1")

TITLE = "Al-Hasan International — Unit 10: Texts 1 to 3, Basic B1 Edition"
COURSE = ("Al-Hasan International — English for Trade, Industry & "
          "Global Partnerships")
STRAP = ("CEFR B1 (lower) · Unit 10 supplement · the first three readings "
         "rewritten in simpler language, with comprehension questions, "
         "vocabulary work and a full answer key")

TEACHER_NOTE = [
    ("What this is.",
     "The first three readings of Unit 10, rewritten in simpler English. The "
     "stories, the people, the numbers and the lesson of each piece are "
     "unchanged — only the language is easier. Sentences run about seven or "
     "eight words instead of ten to twelve, there is no past perfect and "
     "there are no passive verbs. Each piece has a video of exactly these "
     "words, narrated at 0.64 of normal speed."),
    ("Choose one edition, not both.",
     "These are the same three texts as in the main Unit 10 pack, not three "
     "new ones. Do not teach both editions of a text to the same class — "
     "choose the one that fits. The main pack keeps the past perfect and the "
     "longer sentences, which are useful practice at full B1; this edition "
     "removes them, which makes the story easier to follow. Use this one with "
     "a class that found the main pack hard, or as the way into the unit "
     "before the harder pieces."),
    ("The people.",
     "Head office, Damascus: Mr. Tarek (General Manager) · Lina (Finance "
     "Manager) · Karim (Finance & Accounts) · Huda (Accountant) · Fadi "
     "(Admin). Group companies: Rami (Bashak, import). Abroad: Mr. Mansour "
     "(Gulf Star Trading, Dubai) · Ms. Chen (NorthBridge, Shanghai)."),
    ("Text 1 — Price is not the issue.",
     "A six-week regional cement shortage. A new construction customer needs "
     "800 tonnes urgently and says outright that price is not the issue. One "
     "order could earn a normal quarter's profit, and charging the market "
     "rate would not be dishonest. Mr. Tarek asks what the Group wants from "
     "this buyer in three years, and the quotation goes out at the standard "
     "price list. In September the customer returns with a standing "
     "contract. The question behind it: what a quoted number tells a buyer "
     "about you for the next ten years."),
    ("Text 2 — The partner we only called to sell.",
     "Gulf Star has been a steady partner for two years. In the third year "
     "Al-Hasan is busy, and every message becomes a sale. Mr. Mansour counts "
     "it out gently — eleven letters in eight months, every one about money, "
     "not one about his business. Rami's repair is a diary entry: one call a "
     "month with nothing to sell. The third such call produces a tip that "
     "becomes a new product line. The question behind it: the difference "
     "between a customer you bill and a partner you call."),
    ("Text 3 — One job twice, one job never.",
     "The NorthBridge partnership runs as a quarterly cycle and six busy "
     "people keep it going. In one week two things go wrong: NorthBridge gets "
     "the same payment reminder twice, from Huda and from Karim, and nobody "
     "sends the quarterly shipping summary at all, because each of three "
     "people assumed another owned it. One root cause: the roles were never "
     "written down. Lina's role card fixes it in an hour. The question behind "
     "it: why a busy team still drops a task that has no name on it."),
    ("How to run one piece (about 35 minutes).",
     "Ask the Before you read question with books closed · play the video or "
     "read once for the story · read again for the detail · comprehension in "
     "pairs · check as a class · the Words in the text task · finish with "
     "Talk about it, where there is no single right answer and the class has "
     "to decide."),
    ("Answer key.",
     "At the end, from the Answer Key section onwards."),
]

TEXTS = [
    {
        "n": "Text 1",
        "title": T1["title"],
        "before": " ".join(ln["en"] for ln in T1["preview"]["lines"]),
        "body": _body(T1),
        "comp": [q["en"] for q in T1["questions"]["items"]],
        "words": ("a) the manager who buys for a company · "
                  "b) a time when there is not enough of something to buy · "
                  "c) an agreement to supply regularly, not just once · "
                  "d) a written offer of goods at a price · "
                  "e) quickly, because it is needed now"),
        "wordskey": ("a) a purchasing director · b) a shortage · "
                     "c) a standing contract · d) a quotation · e) urgently."),
        "talk": T1["discussion"]["en"],
        "key": [
            "In May two cement plants in the region stopped for repairs, and "
            "they stopped in the same week. For about six weeks there was not "
            "enough cement for everybody.",
            "A construction company asked for eight hundred tonnes, urgently. "
            "It was a new customer that had never bought from Al-Hasan "
            "before. Their purchasing director said, 'Price is not the "
            "issue.'",
            "At that month's prices the one order could earn as much as a "
            "normal quarter. The shortage was real, the customer's hurry was "
            "real, and charging the market price is not dishonest.",
            "'What do we want from this buyer in three years?' He asked it "
            "before anyone named a number.",
            "The market is difficult this month. This is our normal price. It "
            "will still be our normal price when the market is calm again. "
            "The quotation itself went out at the standard price list.",
            "The same company came back — not with one urgent order this "
            "time, but with a standing contract. The purchasing director "
            "wrote his reason down: 'We learned your prices when you could "
            "have charged us anything. Now we know what they will be "
            "forever.' All through the shortage, companies he had known for "
            "years had quoted him double.",
        ],
    },
    {
        "n": "Text 2",
        "title": T2["title"],
        "before": " ".join(ln["en"] for ln in T2["preview"]["lines"]),
        "body": _body(T2),
        "comp": [q["en"] for q in T2["questions"]["items"]],
        "words": ("a) happening regularly and dependably · "
                  "b) a useful piece of information given quietly · "
                  "c) something that keeps happening in the same way · "
                  "d) a product or group of products a company sells · "
                  "e) a company you do business with over a long time"),
        "wordskey": ("a) steady · b) a tip · c) a pattern · "
                     "d) a product line · e) a partner."),
        "talk": T2["discussion"]["en"],
        "key": [
            "Two years, and a steady one. The first trial order grew into "
            "regular business, Mr. Mansour paid on time and he rarely "
            "complained.",
            "In the third year Al-Hasan was busy, and the relationship "
            "changed quietly. Every email from Damascus was now about a sale: "
            "a new product, a price increase, an order to finish the quarter. "
            "All of them useful, and all of them asking for something.",
            "That in eight months Rami had written eleven times, that every "
            "message wanted his money, and that not one asked about his "
            "business. He said it gently, at the end of another call.",
            "A diary entry: once a month Rami telephoned with nothing to "
            "sell, and asked one real question — how is business, and is "
            "anything coming that we should prepare for. It was not a "
            "discount and not a gift.",
            "That a large Gulf retailer was going to ask for a new product. "
            "Al-Hasan did not make it yet but could make it easily. That tip "
            "became a new product line the next year.",
            "A customer is someone you bill. A partner is someone you would "
            "still call if you had nothing to sell — especially then.",
        ],
    },
    {
        "n": "Text 3",
        "title": T3["title"],
        "before": " ".join(ln["en"] for ln in T3["preview"]["lines"]),
        "body": _body(T3),
        "comp": [q["en"] for q in T3["questions"]["items"]],
        "words": ("a) to believe something without checking it · "
                  "b) a letter asking a customer to pay · "
                  "c) the exact limits of a person's work · "
                  "d) to say officially that a task is yours · "
                  "e) a page listing who does each task"),
        "wordskey": ("a) to assume · b) a payment reminder · "
                     "c) the edges of a job · d) to claim a task · "
                     "e) a role card."),
        "talk": T3["discussion"]["en"],
        "key": [
            "Deliver, invoice, confirm payment, review, repeat. The five "
            "steps ran every quarter, and six busy people kept them running.",
            "NorthBridge got two identical payment reminders for the same "
            "invoice — one from Huda, one from Karim, and neither of them "
            "knew about the other. To the partner it looks as though nobody "
            "is keeping track of what has already been paid.",
            "Each of the three thought somebody else owned it. Lina assumed "
            "Fadi owned it, Fadi assumed Rami owned it, and Rami assumed Lina "
            "owned it.",
            "Nobody ever wrote the roles down. Everyone knew their own work, "
            "but nobody agreed the edges of it.",
            "One page. Down one side, every task that comes back every "
            "quarter. Beside each task, one name — not a department, a name. "
            "At the bottom, the tasks nobody had claimed before, now with "
            "names on them too.",
            "That being busy does not mean every job has an owner. Six busy "
            "people can still leave a job on the floor if no name is on it.",
        ],
    },
]

CONVS = []
