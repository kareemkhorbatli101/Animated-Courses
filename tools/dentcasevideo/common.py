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
BADGE = {
    "avatar": "badge/avatar.png",
    "label": "Created By:",
    "name": "Mohamad Khorbatli",
    "phone": "+963-955785033",
}

SC = {
    1:  "Level 1 · Scenario 1",
    2:  "Level 1 · Scenario 2",
    3:  "Level 1 · Scenario 3",
    4:  "Level 1 · Scenario 4",
    5:  "Level 2 · Scenario 5",
    6:  "Level 2 · Scenario 6",
    7:  "Level 2 · Scenario 7",
    8:  "Level 2 · Scenario 8",
    9:  "Level 3 · Scenario 9",
    10: "Level 3 · Scenario 10",
    11: "Level 3 · Scenario 11",
    12: "Level 3 · Scenario 12",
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
    """A study case. Conversation only - this course has no readings.

    mode is declared here rather than left to the renderer, which defaults an
    absent mode to 'phone' and draws a handset on both speakers. Every case in
    this course is face to face; a telephone case must pass mode="phone"
    explicitly. build/check.py refuses a dialogue with no mode at all.
    """
    kw.setdefault("mode", "inPerson")
    kw.setdefault("badge", BADGE)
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
