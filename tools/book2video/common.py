# -*- coding: utf-8 -*-
"""Shared lesson scaffolding for Al-Hasan Book 2 videos.

Every lesson module imports this, builds its own content and calls
common.write(LESSON, "<id>"), which drops the JSON into
tools/unit7video/content/.
"""
import json
import os

ROOT = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unit7video"))

COURSE = ("Al-Hasan International — English for Trade, Industry & "
          "Global Partnerships")
LEVEL = "CEFR B1"
BADGE = {"avatar": "badge/avatar.png", "label": "Created By:",
         "name": "Mohamad Khorbatli", "phone": "+963-955785033"}

UNIT = {n: f"Book 2 · Unit {n}" for n in range(1, 11)}

# Narrator for readings and for the interactive sections.
NARR = {"voice": "en-GB-RyanNeural", "rate": "-6%", "look": "narrator_m"}


def lesson(**kw):
    base = {"level": LEVEL, "course": COURSE, "accent": "cyber",
            "speechScale": 0.8, "badge": BADGE}
    base.update(kw)
    return base


def reading(**kw):
    """A Treatment A reading: one narrator, paragraphs with chapters."""
    return lesson(kind="reading", narrator=NARR, **kw)


def dialogue(**kw):
    """A Treatment A dialogue.

    mode is set here rather than left to the renderer, which treats an
    absent mode as 'phone' and draws a handset on both speakers even when
    the script says they are in the same room.
    """
    kw.setdefault("mode", "inPerson")
    return lesson(kind="dialogue", arabicAudio=False, narrator=NARR, **kw)


def quiz(**kw):
    """A Treatment B lesson: teach, ask, pause, reveal."""
    return lesson(kind="quiz", narrator=NARR, **kw)


def paras(items):
    """[(chapter, chapterAr, scene, [(en, ar, cues), ...]), ...]"""
    return [{"chapter": c, "chapterAr": ca, "scene": sc,
             "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in lines]}
            for c, ca, sc, lines in items]


def turns(items):
    """[(sp, en, ar, mood, cues), ...]"""
    return [{"sp": s, "en": e, "ar": a, "mood": m, "cues": q}
            for s, e, a, m, q in items]


def blocks(items):
    """[(teach|None, q, qAr, options, answer, pause, why, whyAr, icon, fromKey)]"""
    out = []
    for t, q, qa, opts, ans, pz, why, whya, ic, fk in items:
        out.append({"teach": t, "q": q, "qAr": qa, "options": opts,
                    "answer": ans, "pause": pz, "why": why, "whyAr": whya,
                    "icon": ic, "fromKey": fk})
    return out


def teach(en, ar, icon=None, prop=None, note=None, noteAr=None):
    d = {"en": en, "ar": ar}
    if icon:
        d["icon"] = icon
    if prop:
        d["prop"] = prop
    if note:
        d["note"] = note
    if noteAr:
        d["noteAr"] = noteAr
    return d


def at90(obj):
    """Re-time a lesson to exactly 90% of normal speaking rate.

    The house setting for this set is speechScale 0.8 with a small trim on
    each voice (-4% to -8%) for the ones that read fast. Ninety per cent is
    not that minus a bit: it is 0.9 applied to every voice at its own
    unmodified rate, which is how the Companion set is built. So the scale
    moves and every per-voice trim is cleared.
    """
    obj["speechScale"] = 0.9

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("rate"), str):
                o["rate"] = "+0%"
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(obj)
    return obj


def write(obj, cid):
    obj["id"] = cid
    path = os.path.join(ROOT, "content", cid + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print(path)
