# -*- coding: utf-8 -*-
"""Shared metadata for the Fairgate case-pack videos."""

UNIT = "Unit 1 · Who Does What"
UNIT2 = "Unit 2 · The First Two Minutes"
UNIT3 = "Unit 3 · Before the Mirror"
UNIT4 = "Unit 4 · Ninety Seconds"
UNIT5 = "Unit 5 · Eleven Words"
UNIT6 = "Unit 6 · The Price Before the Drill"
UNIT7 = "Unit 7 · Pain, and the Word for It"
UNIT8 = "Unit 8 · The Child in the Chair"
UNIT9 = "Unit 9 · What You Say Afterwards"
UNIT10 = "Unit 10 · When Something Goes Wrong"
COURSE = "English for Dentists — In the Chair"
LEVEL = "CEFR A2+"


def lesson(**kw):
    """Fill in everything that is the same in all six."""
    base = {
        "visual": "set",
        "unit": UNIT,
        "level": LEVEL,
        "course": COURSE,
        "accent": "teal",
        "speechScale": 0.8,
    }
    base.update(kw)
    return base


def reading(**kw):
    d = lesson(kind="reading",
               narrator={"voice": "en-US-AvaNeural", "rate": "-6%", "look": "nadia"},
               **kw)
    return d


def dialogue(**kw):
    d = lesson(kind="dialogue", arabicAudio=False,
               narrator={"voice": "en-US-BrianNeural", "rate": "-6%"},
               **kw)
    return d


def write(mod_lesson, name):
    import io, json, os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "unit7video", "content", name + ".json")
    io.open(out, "w", encoding="utf-8").write(
        json.dumps(mod_lesson, ensure_ascii=False, indent=2) + "\n")
    if mod_lesson["kind"] == "reading":
        n = sum(len(p["lines"]) for p in mod_lesson["paragraphs"])
        c = sum(len(l.get("cues", [])) for p in mod_lesson["paragraphs"] for l in p["lines"])
        print("%s: %d paragraphs, %d lines, %d cues"
              % (name, len(mod_lesson["paragraphs"]), n, c))
    else:
        c = sum(len(t.get("cues", [])) for t in mod_lesson["dialogue"])
        print("%s: %d turns, %d cues" % (name, len(mod_lesson["dialogue"]), c))
