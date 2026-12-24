#!/usr/bin/env python3
"""
Regression guard for the lesson set.

    python3 build/check.py text1 text2 ...        # content checks
    python3 build/check.py --built text1 ...      # also check what was rendered

Content checks catch the mistakes that are expensive to find in a finished
video: a conversation that still dubs its Arabic, a lesson that forgot to be
slow, an icon name the library does not define, a cue whose trigger word is not
in the line it belongs to, or a missing Arabic translation.
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORD = re.compile(r"[^\s]+")
STRIP = re.compile(r"^[^\w$£€%]+|[^\w$£€%]+$", re.UNICODE)


def icon_names():
    src = open(os.path.join(ROOT, "lib", "icons.js"), encoding="utf-8").read()
    return set(re.findall(r"^\s*I\.([A-Za-z_][\w]*)\s*=", src, re.M))


def _lib(*names):
    """Read several library files as one string. dental.js adds rooms, objects
    and faces to the same globals, so the names it defines count too."""
    out = []
    for n in names:
        out.append(open(os.path.join(ROOT, "lib", n), encoding="utf-8").read())
    return "\n".join(out)


def prop_names():
    src = _lib("props.js", "dental.js")
    return set(re.findall(r"^\s*P\.([A-Za-z_][\w]*)\s*=", src, re.M))


def set_names():
    src = _lib("sets.js", "dental.js")
    return set(re.findall(r"^\s*SETS\.([A-Za-z_][\w]*)\s*=", src, re.M))


def norm(w):
    return STRIP.sub("", w).lower()


PROPS = prop_names()
SETS = set_names()

# Voices the Edge service actually serves. A name that is not here fails TTS
# halfway through a build with "No audio was received", which reads like a
# network fault; catching it at validation time costs nothing.
VOICES = {
    "en-US-AnaNeural", "en-US-AndrewMultilingualNeural", "en-US-AndrewNeural",
    "en-US-AriaNeural", "en-US-AvaMultilingualNeural", "en-US-AvaNeural",
    "en-US-BrianMultilingualNeural", "en-US-BrianNeural", "en-US-ChristopherNeural",
    "en-US-EmmaMultilingualNeural", "en-US-EmmaNeural", "en-US-EricNeural",
    "en-US-GuyNeural", "en-US-JennyNeural", "en-US-MichelleNeural",
    "en-US-RogerNeural", "en-US-SteffanNeural",
    "en-GB-LibbyNeural", "en-GB-MaisieNeural", "en-GB-RyanNeural",
    "en-GB-SoniaNeural", "en-GB-ThomasNeural",
    "ar-EG-SalmaNeural", "ar-EG-ShakirNeural",
    "ar-SA-HamedNeural", "ar-SA-ZariyahNeural",
}


def voices_used(c):
    """Every voice the content asks for, with a label for the error message."""
    out = []
    n = c.get("narrator")
    if isinstance(n, dict) and n.get("voice"):
        out.append(("narrator", n["voice"]))
    for key, sp in (c.get("speakers") or {}).items():
        if isinstance(sp, dict) and sp.get("voice"):
            out.append((key, sp["voice"]))
    return out



SCENES = {"bank", "boardroom", "damascus", "datacenter", "plant", "port",
          "shanghai"}


NOTES = []


def check_content(cid, icons, problems):
    path = os.path.join(ROOT, "content", cid + ".json")
    c = json.load(open(path, encoding="utf-8"))
    say = lambda m: problems.append(f"{cid}: {m}")

    # 0.8 is the house rate for the main sets; 0.64 is the deliberately slow
    # simplified edition; 0.9 is the Book 2 Companion set, which the user
    # asked for at 90% of normal. Anything else is a typo.
    if c.get("speechScale") not in (0.8, 0.64, 0.9):
        say(f"speechScale is {c.get('speechScale')!r}, expected one of "
            "0.8, 0.64 or 0.9")

    for who, v in voices_used(c):
        if v not in VOICES:
            say(f"{who} voice {v!r} is not a voice the service serves")

    if c["kind"] == "dialogue":
        if c.get("arabicAudio") is not False:
            say("arabicAudio is not false — the Arabic would be spoken")

        # The renderer defaults an absent mode to 'phone' and draws a handset on
        # both speakers. A face-to-face scene that forgets to say so therefore
        # ships as a telephone call. Make the declaration compulsory.
        MODES = {"phone", "inPerson", "meeting", "video"}
        mode = c.get("mode")
        if mode is None:
            say("no 'mode' — the renderer would default to 'phone' and draw "
                "handsets on both speakers. Declare one of " + ", ".join(sorted(MODES)))
        elif mode not in MODES:
            say(f"mode {mode!r} is not one of " + ", ".join(sorted(MODES)))

        # The stage has two speaker panels, filled from the first two speaker
        # keys. A third speaker would have a subtitle and no face, so any
        # speaker beyond the first two must be declared in 'extras' with a
        # matching 'sp', which lights their avatar when it is their turn.
        keys = list((c.get("speakers") or {}).keys())
        spoken = {ln["sp"] for ln in c["dialogue"]}
        for k in spoken:
            if k not in keys:
                say(f"dialogue uses speaker {k!r}, which is not declared")
        beyond = [k for k in keys[2:] if k in spoken]
        covered = {x.get("sp") for x in (c.get("extras") or []) if x.get("sp")}
        for k in beyond:
            if k not in covered:
                say(f"speaker {k!r} is the {keys.index(k)+1}rd in the room and "
                    "speaks, but has no 'extras' entry with sp=" + repr(k)
                    + " — they would appear with no face")
        for x in (c.get("extras") or []):
            k = x.get("sp")
            if k and k in keys[:2]:
                say(f"extras entry sp={k!r} is already one of the two panels")
            if k and k not in keys:
                say(f"extras entry sp={k!r} is not a declared speaker")

        # Two people in the same room must be shown in the same room.
        if mode in ("inPerson", "meeting"):
            backs = {k: (sp.get("backdrop") or sp.get("place"))
                     for k, sp in (c.get("speakers") or {}).items()}
            if len(set(backs.values())) > 1:
                say(f"mode is {mode!r} but the speakers have different backdrops: "
                    + ", ".join(f"{k}={v!r}" for k, v in sorted(backs.items())))
            places = {sp.get("place") for sp in (c.get("speakers") or {}).values()}
            if len(places) > 1:
                say(f"mode is {mode!r} but the speakers name different places: "
                    + ", ".join(repr(x) for x in sorted(places)))
        for i, ln in enumerate(c["dialogue"]):
            if not ln.get("ar", "").strip():
                say(f"dialogue line {i} has no Arabic subtitle")
        lines = [(f"d{i}", ln["en"], ln.get("cues", []))
                 for i, ln in enumerate(c["dialogue"])]
    elif c["kind"] == "quiz":
        lines = []
        blocks = c.get("quiz") or []
        if not blocks:
            say("kind is 'quiz' but the quiz section is empty")
        if c.get("questions"):
            say("a quiz lesson must not also declare a questions section")
        unsourced = 0
        for i, b in enumerate(blocks):
            opts = b.get("options") or []
            if not 2 <= len(opts) <= 4:
                say(f"quiz {i}: {len(opts)} options, expected 2 to 4")
            a = b.get("answer")
            if not isinstance(a, int) or not 0 <= a < len(opts):
                say(f"quiz {i}: answer {a!r} is not an index into its options")
            pz = b.get("pause")
            if not isinstance(pz, (int, float)) or not 2 <= pz <= 8:
                say(f"quiz {i}: pause {pz!r} is not between 2 and 8 seconds")
            for f in ("q", "qAr", "why", "whyAr"):
                if not (b.get(f) or "").strip():
                    say(f"quiz {i}: {f} is empty")
            if (b.get("why") or "").strip().rstrip(".") in "ABCD":
                say(f"quiz {i}: why must give a reason, not just the letter")
            t = b.get("teach")
            if t:
                if not (t.get("en") or "").strip():
                    say(f"quiz {i}: teach card has no English")
                if not (t.get("ar") or "").strip():
                    say(f"quiz {i}: teach card has no Arabic")
                if not t.get("icon") and not t.get("prop"):
                    say(f"quiz {i}: teach card has neither an icon nor a prop")
                if t.get("icon") and t["icon"] not in icons:
                    say(f"quiz {i}: teach icon {t['icon']!r} is not an icon")
            if b.get("icon") and b["icon"] not in icons:
                say(f"quiz {i}: reveal icon {b['icon']!r} is not an icon")
            if not b.get("fromKey"):
                unsourced += 1
        if unsourced:
            # Informational, not a failure: it tells the author which answers a
            # human still has to check against the book.
            NOTES.append(
                f"{cid}: {unsourced} of {len(blocks)} quiz answers are not "
                f"marked fromKey — check them against the book's answer key")
    else:
        lines = []
        for pi, para in enumerate(c["paragraphs"]):
            if not para.get("scene"):
                say(f"paragraph {pi} has no scene")
            elif str(para["scene"]).replace("office_", "") not in SCENES:
                # An unknown scene does not fail; it silently falls back to
                # Damascus, so the video looks fine and is simply wrong.
                say(f"paragraph {pi} scene {para['scene']!r} is not a backdrop "
                    f"({', '.join(sorted(SCENES))})")
            for li, ln in enumerate(para["lines"]):
                if not ln.get("ar", "").strip():
                    say(f"p{pi}l{li} has no Arabic subtitle")
                lines.append((f"p{pi}l{li}", ln["en"], ln.get("cues", [])))

    # every icon must exist, and every cue must fire on a word that is there
    def walk_icons(o, where):
        if isinstance(o, dict):
            n = o.get("icon")
            if isinstance(n, str) and n not in icons:
                say(f"{where}: icon '{n}' is not defined")
            n = o.get("prop")
            if isinstance(n, str) and n not in PROPS:
                say(f"{where}: prop '{n}' is not defined")
            for v in o.values():
                walk_icons(v, where)
        elif isinstance(o, list):
            for v in o:
                walk_icons(v, where)

    if c.get("visual") == "set":
        rooms = SETS
        for pi, para in enumerate(c.get("paragraphs", [])):
            if para.get("scene") not in rooms:
                say(f"paragraph {pi}: set '{para.get('scene')}' is not defined")
        for k, sp in (c.get("speakers") or {}).items():
            if sp.get("backdrop") not in rooms:
                say(f"speaker {k}: set '{sp.get('backdrop')}' is not defined")

    b = c.get("badge")
    if b:
        av = os.path.join(ROOT, "lib", b.get("avatar") or "badge/avatar.png")
        if not os.path.exists(av):
            say(f"badge avatar {b.get('avatar')!r} is not in lib/")
        for f in ("name", "phone"):
            if not str(b.get(f, "")).strip():
                say(f"badge has no {f}")

    walk_icons(c.get("preview"), "preview")
    walk_icons(c.get("vocab"), "vocab")
    walk_icons(c.get("takeaway"), "takeaway")

    for lid, en, cues in lines:
        words = {norm(m.group(0)) for m in WORD.finditer(en)}
        for ci, cue in enumerate(cues):
            walk_icons(cue, f"{lid} cue {ci}")
            at = norm(cue.get("at", ""))
            if at and at not in words and not any(w.startswith(at) for w in words):
                say(f"{lid} cue {ci}: trigger '{cue.get('at')}' is not in the line")
            if cue.get("kind") == "compare":
                for side in ("a", "b"):
                    if not isinstance(cue.get(side), dict):
                        say(f"{lid} cue {ci}: compare card has no '{side}' side")
            if cue.get("kind") == "doc" and not cue.get("rows"):
                say(f"{lid} cue {ci}: doc card has no rows")
            if not cue.get("kind") and not cue.get("icon") and not cue.get("prop"):
                say(f"{lid} cue {ci}: no icon and no prop")
    return c


def check_built(cid, problems):
    out = os.path.join(ROOT, "out", cid)
    say = lambda m: problems.append(f"{cid}: {m}")
    vp = os.path.join(out, "voice.json")
    if not os.path.exists(vp):
        return say("no voice.json — not built")
    v = json.load(open(vp, encoding="utf-8"))
    tl = json.load(open(os.path.join(out, "timeline.json"), encoding="utf-8"))

    if tl["kind"] == "dialogue":
        spoken_ar = [u for u in v["utterances"] if u["voice"].startswith("ar-")]
        if spoken_ar:
            say(f"{len(spoken_ar)} Arabic clips were synthesised")
        slots = [s for s in tl["segments"]
                 if s["type"] == "turn" and s.get("audio2At") is not None]
        if slots:
            say(f"{len(slots)} turns still reserve time for Arabic audio")

    mp4 = os.path.join(ROOT, "out", cid + ".mp4")
    if not os.path.exists(mp4):
        return say("mp4 not rendered")
    # a stale mp4 passes every other check while showing the old lesson
    tlp = os.path.join(out, "timeline.json")
    if os.path.getmtime(mp4) < os.path.getmtime(tlp):
        return say("mp4 is older than its timeline — stale render")
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration",
         "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.split()
    durs = [float(x.split(",")[1]) for x in probe if "," in x]
    if len(durs) < 2:
        say("mp4 is missing a video or audio stream")
    elif abs(durs[0] - durs[1]) > 0.25:
        say(f"audio and video differ by {abs(durs[0]-durs[1]):.2f}s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--built", action="store_true")
    a = ap.parse_args()

    icons = icon_names()
    problems = []
    for cid in a.ids:
        check_content(cid, icons, problems)
        if a.built:
            check_built(cid, problems)

    for n in NOTES:
        print(f"NOTE — {n}")
    if problems:
        print(f"FAIL — {len(problems)} problem(s):")
        for p in problems:
            print("  •", p)
        return 1
    print(f"OK — {len(a.ids)} lessons pass "
          f"({'content + build' if a.built else 'content'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
