# -*- coding: utf-8 -*-
"""Unit 9 supplement: the simplified Text 2, plus the new Text 7 and
Conversation 7.

The passages and the dialogue are read from the lesson JSON that the videos
are built from, so the handout and the videos cannot drift apart. Everything
around them — the before-you-read questions, comprehension, vocabulary tasks
and answer key — is written here.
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


def _lines(c):
    return [(c["speakers"][t["sp"]]["name"], t["en"]) for t in c["dialogue"]]


T2 = _load("u9text2_b1")
T7 = _load("u9text7")
C7 = _load("u9conv7")

TITLE = ("Al-Hasan International — Problems: New and Simplified Material")
COURSE = ("Al-Hasan International — English for Trade, Industry & "
          "Global Partnerships")
STRAP = ("CEFR B1 (lower) · Unit 9 supplement · one simplified text, one new "
         "text and one new conversation, with comprehension questions, "
         "vocabulary work and a full answer key")

TEACHER_NOTE = [
    ("Level.",
     "CEFR B1, at the lower end of it. These three pieces are written more "
     "simply than the twelve pieces of the main Unit 9 pack: about eight or "
     "nine words to a sentence instead of eleven or twelve, no past perfect "
     "and almost no passive verbs. Use them with a class that found the main "
     "pack hard, or as the first pieces of the unit before the others."),
    ("The people.",
     "Head office, Damascus: Lina (Finance Manager) · Karim (Finance & "
     "Accounts) · Huda (Accountant) · Fadi (Admin). Operations: Ms. Dana (the "
     "Chemco depot, outside Damascus) · Mr. Samir (Freight and Customs, "
     "Komosh, Lattakia) · Ms. Maya (Alten IL, retail)."),
    ("The three pieces.",
     "Text 2 is the simplified edition of 'Sorry is not a signature' from the "
     "main pack: an apology heard as an admission of fault. Text 7 and "
     "Conversation 7 are new, and they sit inside the Group rather than "
     "outside it: one company of the Group delays another, nobody sends an "
     "invoice, and so nobody fixes it. Text 7 and Conversation 7 are a pair "
     "and are best taught together, the text first."),
    ("How to run one piece (about 35 minutes).",
     "Ask the Before you read question with books closed · read once for the "
     "story · read again for the detail · comprehension in pairs · check as a "
     "class · the Words in the text or Useful phrases task · finish with Talk "
     "about it or the Role-play, where there is no single right answer and "
     "the class has to decide."),
    ("A note on Text 2.",
     "This is the same story as Text 2 in the main pack, not a different one. "
     "If your class has already read the original, do not teach this version "
     "as well — choose one. The original keeps the past perfect, which is "
     "useful practice; this one removes it, which makes the story easier to "
     "follow."),
    ("Answer key.",
     "At the end, from the Answer Key section onwards."),
]

TEXTS = [
    {
        "n": "Text 2 (simplified)",
        "title": T2["title"],
        "before": " ".join(
            [ln["en"] for ln in T2["preview"]["lines"]]),
        "body": _body(T2),
        "comp": [q["en"] for q in T2["questions"]["items"]],
        "words": ("a) saying officially that something was your fault · "
                  "b) a company that pays when something is damaged or lost · "
                  "c) a flat wooden base for stacking goods · "
                  "d) an official check to find out what happened"),
        "wordskey": "a) an admission · b) an insurer · c) a pallet · d) an inspection.",
        "talk": T2["discussion"]["en"],
        "key": [
            "A pallet of industrial cleaner arrived with six broken "
            "containers, and the shop shelves were leaking.",
            "'I am very sorry, Ms. Maya. This is our mistake, and we will pay "
            "for all of it.' He said it because he felt sorry for her and "
            "wanted to help.",
            "Nobody damaged the containers in the Al-Hasan warehouse. The "
            "transport company's driver stacked the load wrongly, and the "
            "load crushed them inside the lorry.",
            "Alten IL's insurer wrote it down. The transport company read the "
            "same note and said it did not need to pay anything.",
            "It paid part of a bill that was not its own. Fadi could take his "
            "sentence back, but then Ms. Maya would trust the company less, "
            "and that costs more than the money.",
            "The first sentence says sorry for the situation and promises to "
            "find out what went wrong. It costs nothing and it helps the "
            "customer. The second is an admission: it says the fault is ours "
            "and we will pay, which is a promise about facts you may not have "
            "yet.",
        ],
    },
    {
        "n": "Text 7 (new)",
        "title": T7["title"],
        "before": T7["preview"]["teaser"]["en"],
        "body": _body(T7),
        "comp": [q["en"] for q in T7["questions"]["items"]],
        "words": ("a) to take goods out of customs legally · "
                  "b) when something happens later than planned · "
                  "c) money the company did not earn because it had no goods · "
                  "d) to ask another company to pay for something · "
                  "e) a paper that shows each month's numbers"),
        "wordskey": ("a) to clear goods · b) a delay · c) lost sales · "
                     "d) to charge a company · e) a monthly report."),
        "talk": T7["discussion"]["en"],
        "key": [
            "It reached Lattakia on the 3rd of the month. Komosh took nine "
            "days to clear it, instead of the usual three.",
            "Two of Mr. Samir's staff were on leave that week, and the customs "
            "office changed one form on the 5th, so they filled in the old "
            "form twice.",
            "The depot ran out on the 8th. Ms. Maya asked for sixty cases and "
            "got twenty. Three shops had nothing to sell for four days, and "
            "customers went to another shop and bought another brand.",
            "Komosh is part of the Group, so Chemco never sends Komosh a bill. "
            "There was no invoice anywhere, so there was no cost to find.",
            "About one million four hundred thousand lira in lost sales. Huda "
            "counted it herself, and no company wrote it in its accounts.",
            "He added one line to the monthly report: days late, and sales "
            "lost. Komosh still does not pay Chemco, but every manager now "
            "sees the number. In the next three months Komosh cleared every "
            "container in four days or less.",
        ],
    },
]

CONVS = [
    {
        "n": "Conversation 7 (new)",
        "title": C7["title"],
        "who": ("Ms. Dana (Depot Supervisor, Chemco, outside Damascus) and "
                "Mr. Samir (Freight and Customs, Komosh, Lattakia), by "
                "telephone, on the 12th of the month — nine days after the "
                "container reached the port."),
        "lines": _lines(C7),
        "comp": [q["en"] for q in C7["questions"]["items"]],
        "phrases": " · ".join(i["term"] for i in C7["vocab"]["items"]),
        "role": C7["discussion"]["en"],
        "key": [
            "He says he knows, that nine days is too long, and that he is not "
            "going to argue with her. He accepts the problem before he "
            "explains it.",
            "Two of his staff were on leave, and the customs office changed "
            "one form on the 5th, so they filled in the old form twice.",
            "'Does anybody outside this telephone call know that it took nine "
            "days?' It matters because the delay cost the Group money and "
            "there was no record of it anywhere.",
            "To make it clear that she is not making a claim against Komosh. "
            "The two companies are in the same Group, and she wants the delay "
            "recorded, not paid for.",
            "She tells him to say he was short of two people. The report is "
            "then not a complaint about him — it is how he gets a third "
            "person.",
            "The telephone call on the same day, because if she knows on the "
            "5th she can move stock from Homs. The report helps the Group; "
            "the early call helps her shelves.",
        ],
    },
]
