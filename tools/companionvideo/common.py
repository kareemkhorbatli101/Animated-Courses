# -*- coding: utf-8 -*-
"""Shared scaffolding for the Book 2 Companion video set.

Seventy videos: for each of the ten units, four listening videos (one per
printed audio script), one grammar video, one vocabulary-practice video and
one writing-scaffolding video.

Speech runs at 90% of normal. That is done here and nowhere else: every voice
is declared at "+0%" and speechScale is 0.9, so tts.scale_rate() turns every
line into exactly -10%. Do not put a rate on a speaker; it would multiply.

Each unit module builds its content and calls common.write(LESSON, "<id>"),
which drops the JSON into tools/unit7video/content/.
"""
import json
import os

ROOT = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unit7video"))

COURSE = ("Al-Hasan International — Student Book 2 Companion  ·  "
          "Lower B1")
LEVEL = "CEFR A2+/B1"
BADGE = {"avatar": "badge/avatar.png", "label": "Created By:",
         "name": "Mohamad Khorbatli", "phone": "+963-955785033"}

SPEECH = 0.9          # 90% of normal speaking rate, applied to every voice
RATE = "+0%"          # never override this on a speaker

UNIT = {n: f"Companion · Unit {n}" for n in range(1, 11)}

NARR = {"voice": "en-GB-RyanNeural", "rate": RATE, "look": "narrator_m"}

# --------------------------------------------------------------- the cast
#
# Fourteen faces exist in lib/characters.js. The Companion's recurring people
# are mapped to them once, here, so that a person looks and sounds the same in
# every unit of the course. Guests (a supplier, a customer, a bank clerk) reuse
# a free face and are given the guest's own name.
CAST = {
    # --- Al-Hasan, head office
    "tarek":   {"name": "Mr. Tarek", "nameAr": "السيد طارق",
                "role": "General Manager, Al-Hasan Holding Group",
                "roleAr": "المدير العام، مجموعة الحسن القابضة",
                "look": "tarek", "voice": "en-GB-RyanNeural",
                "color": "#2bb3a3"},
    "rami":    {"name": "Rami", "nameAr": "رامي",
                "role": "Import Manager",
                "roleAr": "مدير الاستيراد",
                "look": "omar", "voice": "en-GB-ThomasNeural",
                "color": "#5ea9f0"},
    "rana":    {"name": "Rana", "nameAr": "رنا",
                "role": "Office Administrator",
                "roleAr": "مسؤولة المكتب",
                "look": "rana", "voice": "en-GB-SoniaNeural",
                "color": "#e0a040"},
    "haitham": {"name": "Mr. Haitham", "nameAr": "السيد هيثم",
                "role": "Logistics Manager",
                "roleAr": "مدير اللوجستيات",
                "look": "kamau", "voice": "en-US-ChristopherNeural",
                "color": "#9b7ede"},
    "fadi":    {"name": "Fadi", "nameAr": "فادي",
                "role": "Administration",
                "roleAr": "الشؤون الإدارية",
                "look": "fadi", "voice": "en-US-SteffanNeural",
                "color": "#4fb3d9"},
    "karim":   {"name": "Karim", "nameAr": "كريم",
                "role": "Finance",
                "roleAr": "القسم المالي",
                "look": "rami", "voice": "en-US-GuyNeural",
                "color": "#6fbf73"},
    "lina":    {"name": "Lina", "nameAr": "لينا",
                "role": "Accounts",
                "roleAr": "الحسابات",
                "look": "lina", "voice": "en-US-JennyNeural",
                "color": "#ef8aa8"},
    "huda":    {"name": "Huda", "nameAr": "هدى",
                "role": "Credit Control",
                "roleAr": "متابعة التحصيل",
                "look": "huda", "voice": "en-GB-LibbyNeural",
                "color": "#d98a5e"},
    "maya":    {"name": "Ms. Maya", "nameAr": "السيدة مايا",
                "role": "Sales",
                "roleAr": "المبيعات",
                "look": "maya", "voice": "en-US-AriaNeural",
                "color": "#c678dd"},
    "bilal":   {"name": "Eng. Bilal", "nameAr": "المهندس بلال",
                "role": "Production, Khalifa factory",
                "roleAr": "الإنتاج، معمل خليفة",
                "look": "bilal", "voice": "en-US-EricNeural",
                "color": "#7fb069"},
    "samir":   {"name": "Mr. Samir", "nameAr": "السيد سمير",
                "role": "Customs and Clearance",
                "roleAr": "الجمارك والتخليص",
                "look": "mansour", "voice": "en-US-RogerNeural",
                "color": "#e4a04c"},
    "dana":    {"name": "Ms. Dana", "nameAr": "السيدة دانا",
                "role": "Goods In, the depot",
                "roleAr": "استلام البضائع، المستودع",
                "look": "chen", "voice": "en-US-MichelleNeural",
                "color": "#58b8c8"},
    "adnan":   {"name": "Mr. Adnan", "nameAr": "السيد عدنان",
                "role": "Board, Al-Hasan Holding Group",
                "roleAr": "مجلس الإدارة، مجموعة الحسن",
                "look": "delgado", "voice": "en-US-AndrewNeural",
                "color": "#8fa5c9"},
}

# Faces free for guests, by gender, so a unit module can borrow one.
GUEST_M = ["delgado", "bilal", "fadi", "mansour", "kamau", "tarek"]
GUEST_F = ["chen", "huda", "maya", "rana", "lina"]

# Where a scene can be set.
#
# Two different backdrop libraries exist and the renderer uses one or the
# other for the whole video. SKY draws a city or industrial horizon behind
# each speaker and is the default. SETS draws the inside of a room and is
# selected by visual="set"; a name from the wrong library silently falls back
# to a Shanghai skyline, which is how a quiet mistake reaches a finished file.
#
# Telephone calls use SKY, because the two speakers are in different places
# and the horizon says so. Anything face to face uses SETS, because the two
# speakers must be in one room.
SKY = {"damascus", "shanghai", "port", "plant", "bank", "boardroom",
       "datacenter"}
SETS = {"practice_office", "reception", "staff_room", "shopfloor", "counter",
        "phone_corner", "dispensary", "surgery", "dental_surgery"}


def person(key, place, backdrop, side, **kw):
    """A speaker panel built from the cast, placed in a room."""
    c = dict(CAST[key])
    sp = {"name": c["name"], "role": c["role"], "roleAr": c["roleAr"],
          "place": place, "placeAr": kw.pop("placeAr", place),
          "backdrop": backdrop, "side": side, "look": c["look"],
          "color": c["color"], "voice": c["voice"], "rate": RATE,
          "arVoice": kw.pop("arVoice", None), "arRate": RATE}
    if sp["arVoice"] is None:
        sp["arVoice"] = ("ar-SA-ZariyahNeural"
                         if c["look"] in ("rana", "lina", "maya", "huda",
                                          "chen")
                         else "ar-SA-HamedNeural")
    sp.update(kw)
    return sp


def guest(name, role, roleAr, look, voice, place, backdrop, side,
          color="#9aa7b8", **kw):
    """A speaker who is not part of the recurring cast."""
    sp = {"name": name, "role": role, "roleAr": roleAr, "place": place,
          "placeAr": kw.pop("placeAr", place), "backdrop": backdrop,
          "side": side, "look": look, "color": color, "voice": voice,
          "rate": RATE,
          "arVoice": ("ar-SA-ZariyahNeural"
                      if look in ("rana", "lina", "maya", "huda", "chen")
                      else "ar-SA-HamedNeural"),
          "arRate": RATE}
    sp.update(kw)
    return sp


# ------------------------------------------------------------- treatments
def lesson(**kw):
    base = {"level": LEVEL, "course": COURSE, "accent": "cyber",
            "speechScale": SPEECH, "badge": BADGE}
    base.update(kw)
    return base


def dialogue(**kw):
    """A listening video with two or three speakers.

    mode is declared by the caller; an absent mode makes the renderer draw a
    handset on everybody, which is wrong for a meeting. Anything that is not a
    telephone call is drawn inside a room, so visual is set here from the mode
    rather than left to each unit module to remember.
    """
    kw.setdefault("mode", "inPerson")
    if kw["mode"] != "phone":
        kw.setdefault("visual", "set")
    bad = [f"{k}={sp.get('backdrop')!r}"
           for k, sp in (kw.get("speakers") or {}).items()
           if sp.get("backdrop") not in
           (SETS if kw.get("visual") == "set" else SKY)]
    if bad:
        raise SystemExit(
            f"{kw.get('title')!r}: backdrop from the wrong library for "
            f"visual={kw.get('visual')!r}: " + ", ".join(bad))
    return lesson(kind="dialogue", arabicAudio=False, narrator=NARR, **kw)


def monologue(**kw):
    """A listening video with one speaker.

    The printed scripts for exercise G are one person explaining something to
    a colleague. Two speaker panels with one person in them looks like a fault,
    so these use the reading treatment, with the speaker as the narrator.
    """
    return lesson(kind="reading", **kw)


def quiz(**kw):
    """Teach, ask, pause, reveal — grammar, vocabulary and writing."""
    return lesson(kind="quiz", narrator=NARR, **kw)


# ----------------------------------------------------------------- bodies
def turns(items):
    """[(sp, en, ar, mood, cues), ...]"""
    return [{"sp": s, "en": e, "ar": a, "mood": m, "cues": q}
            for s, e, a, m, q in items]


def paras(items):
    """[(chapter, chapterAr, scene, [(en, ar, cues), ...]), ...]"""
    return [{"chapter": c, "chapterAr": ca, "scene": sc,
             "lines": [{"en": e, "ar": a, "cues": q} for e, a, q in lines]}
            for c, ca, sc, lines in items]


def blocks(items):
    """[(teach|None, q, qAr, options, answer, pause, why, whyAr, icon, fromKey)]"""
    return [{"teach": t, "q": q, "qAr": qa, "options": opts, "answer": ans,
             "pause": pz, "why": why, "whyAr": whya, "icon": ic,
             "fromKey": fk}
            for t, q, qa, opts, ans, pz, why, whya, ic, fk in items]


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


def cue(at, icon, label, tone=None, term=False):
    d = {"at": at, "icon": icon, "label": label}
    if tone:
        d["tone"] = tone
    if term:
        d["term"] = True
    return d


def preview(headline, headlineAr, lines, teaser, teaserAr):
    """The 'listen for these things' card that opens every video."""
    return {"headline": headline, "headlineAr": headlineAr,
            "lines": [{"en": e, "ar": a, "icon": i} for e, a, i in lines],
            "teaser": {"en": teaser, "ar": teaserAr}}


def words(headline, headlineAr, items):
    """[(term, definition, ar, arDef, icon), ...]"""
    return {"headline": headline, "headlineAr": headlineAr,
            "items": [{"term": t, "def": d, "ar": a, "arDef": ad, "icon": i}
                      for t, d, a, ad, i in items]}


def review(headline, headlineAr, items):
    """The questions asked after the listening. [(en, ar), ...]"""
    return {"headline": headline, "headlineAr": headlineAr,
            "items": [{"en": e, "ar": a} for e, a in items]}


def takeaway(en, ar, icon):
    return {"en": en, "ar": ar, "icon": icon}


def talk(en, ar, headline="Talk about it", headlineAr="تحدّث عن ذلك"):
    return {"headline": headline, "headlineAr": headlineAr, "en": en, "ar": ar}


def write(obj, cid):
    obj["id"] = cid
    path = os.path.join(ROOT, "content", cid + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print(path)
