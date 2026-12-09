# -*- coding: utf-8 -*-
"""Shared metadata for the English for Dentists study-case videos.

Thirty-six conversation videos, three per scenario, twelve scenarios, three
levels. One video per study case in tools/dentcases.
"""

COURSE = "English for Dentists"

LEVELS = {
    1: "Level 1",
    2: "Level 2",
    3: "Level 3",
}

# Scenario 1-12. The label the video prints top-left.
SC = {
    1:  "Level 1 · Scenario 1 — Reception and the First Two Minutes",
    2:  "Level 1 · Scenario 2 — Taking the Medical History",
    3:  "Level 1 · Scenario 3 — Pain, and the Word for It",
    4:  "Level 1 · Scenario 4 — Before You Do It, Say It",
    5:  "Level 2 · Scenario 5 — The Treatment Plan",
    6:  "Level 2 · Scenario 6 — Costs, and What Is Covered",
    7:  "Level 2 · Scenario 7 — Consent",
    8:  "Level 2 · Scenario 8 — Writing It Down",
    9:  "Level 3 · Scenario 9 — Fear in the Chair",
    10: "Level 3 · Scenario 10 — Talking to Other Professionals",
    11: "Level 3 · Scenario 11 — Afterwards",
    12: "Level 3 · Scenario 12 — When Something Goes Wrong",
}

LEVEL = "CEFR A2+"


def lesson(**kw):
    base = {
        "visual": "set",
        "level": LEVEL,
        "course": COURSE,
        "accent": "cyber",
        "speechScale": 0.8,
    }
    base.update(kw)
    return base


def case(**kw):
    """A study case. Conversation only - this course has no readings."""
    return lesson(kind="dialogue", arabicAudio=False,
                  narrator={"voice": "en-GB-RyanNeural", "rate": "-6%"},
                  **kw)


def write(mod_lesson, name):
    import io, json, os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "unit7video", "content", name + ".json")
    io.open(out, "w", encoding="utf-8").write(
        json.dumps(mod_lesson, ensure_ascii=False, indent=2) + "\n")
    c = sum(len(t.get("cues", [])) for t in mod_lesson["dialogue"])
    print("%s: %d turns, %d cues" % (name, len(mod_lesson["dialogue"]), c))
