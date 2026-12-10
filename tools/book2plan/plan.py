# -*- coding: utf-8 -*-
"""
Content of the Book 2 video production plan.

Kept separate from the renderer (build_docx.py) so the plan can be edited
as prose without touching Word formatting code.
"""

TITLE = "Al-Hasan International Book 2 — Video Production Plan"
SUB = ("Student Book 2: English for Trade, Industry & Global Partnerships · CEFR B1 · "
       "ten units · book videos, case packs and case-pack videos")
STRAP = ("A self-sufficient specification. Any session that reads this document, with no "
         "other context, can produce a complete unit that matches the pilot.")

# ---------------------------------------------------------------- orientation
ORIENTATION = [
    ("Who this is for.",
     "This document is written so that a second or third session can pick up any unit "
     "and produce work that is indistinguishable from the pilot. It assumes no memory "
     "of the conversation that produced it. Everything needed — counts, file names, "
     "the lesson schema, the asset vocabularies, the build commands and the quality "
     "gates — is written down here. Where this document and your memory disagree, "
     "this document is wrong only if the repository says so; check the repository."),
    ("The source book.",
     "Al-Hasan International Student Book 2, supplied as a .docx. Ten units, each one "
     "built on exactly the same eleven-part skeleton. The regularity of that skeleton "
     "is what makes this plan mechanical: once Unit 1 is done, Units 2 to 10 are the "
     "same work with different content."),
    ("What is already built.",
     "The renderer lives at tools/unit7video and has produced roughly two hundred "
     "finished videos for earlier courses, including Book 1 of this same series. It "
     "is a deterministic HTML renderer driven by a JSON lesson file, captured frame by "
     "frame by parallel Playwright workers and muxed with Microsoft Edge neural "
     "text-to-speech. Nothing in this plan requires a new renderer; it requires one "
     "additive feature, specified in section 6."),
    ("The one rule that matters most.",
     "Never edit tools/unit7video/lib/*.js while a capture batch is running. The "
     "capture workers read those files per frame, and a mid-build edit silently "
     "breaks frame determinism — you get a video whose first half and second half do "
     "not match. Check with pgrep -f capture.js before touching the library."),
]

# ---------------------------------------------------------------- the ask
SCOPE_INTRO = (
    "Two families of video, for each of ten units. The first family comes out of the "
    "Student Book itself. The second comes out of a case pack written to extend the "
    "unit, in the manner of the Book 1 packs that already exist at "
    "tools/alhasan8pack, tools/alhasan9pack and tools/alhasan10pack.")

FAMILY_A = [
    ("Reading 1 — the unit Read passage", "b2u<N>read1",
     "Treatment A", "The main reading at the front of the unit."),
    ("Reading 2 — Part 5 Extended Reading", "b2u<N>read2",
     "Treatment A", "The longer argued text; one idea developed over six paragraphs."),
    ("Conversation 1 — Part 3, Dialogue 1", "b2u<N>conv1",
     "Treatment A", "Strand A, the import desk facing a supplier abroad."),
    ("Conversation 2 — Part 3, Dialogue 2", "b2u<N>conv2",
     "Treatment A", "Strand B, the Syrian market side."),
    ("Vocabulary — Part 1", "b2u<N>vocab",
     "Treatment B", "Terminology, matching, word bank, classification."),
    ("Grammar — Part 2", "b2u<N>gram",
     "Treatment B", "The unit's grammar point, taught then practised."),
    ("Review — Part 10", "b2u<N>review",
     "Treatment B", "Review and Can-Do: the whole unit, answered aloud."),
]

FAMILY_B = (
    "Twelve videos per unit, from the unit's own case pack: six texts "
    "(b2u<N>ctext1 … ctext6) and six conversations (b2u<N>cconv1 … cconv6). "
    "The texts use Treatment A in its reading form; the conversations use Treatment A "
    "in its dialogue form. These are the same two shapes already proven across the "
    "Book 1 packs and the thirty-six English for Dentists cases.")

TOTALS = [
    ("Per unit", "7 book videos + 12 case-pack videos = 19 videos, plus 1 case-pack .docx"),
    ("All ten units", "70 book videos + 120 case-pack videos = 190 videos, plus 10 .docx packs"),
    ("Pilot (Unit 1)", "19 videos and 1 case-pack .docx — the full unit, nothing sampled"),
    ("Render cost", "on a 4-core container: about 6–7 minutes of wall clock per "
     "Treatment A video, and 11–13 minutes per Treatment B video, which is longer "
     "because it has roughly twice the frames. Roughly two and a half hours for one "
     "whole unit — 19 videos — if the authoring is already done. Render one video at "
     "a time with four capture workers; two concurrent builds on four cores is "
     "slower than one, not faster"),
]

# ---------------------------------------------------------------- treatments
TREATMENT_A = [
    ("What it is.",
     "The arrangement already used for every reading and conversation video in this "
     "course family: an introduction that sets the scene and plants the vocabulary, "
     "the text or dialogue itself delivered with word-level karaoke subtitles in "
     "English and Arabic, and follow-up questions at the end. It is a lean-back "
     "treatment. The learner watches and reads; the thinking happens after."),
    ("The beats, in order.",
     "Title card · Preview (three or four lines of what to listen for, each with an "
     "icon, plus a one-line teaser) · Vocabulary (four to six terms, each with an "
     "English definition, the Arabic term and the Arabic definition, and an icon) · "
     "the Reading or the Dialogue, with visual cues firing on trigger words · Key "
     "Takeaway card · Follow-up questions, one at a time · a Discussion prompt · "
     "Outro."),
    ("Reading form (kind: reading).",
     "One narrator voice. The text is a list of chapters, each with its own scene "
     "backdrop and its own lines. A skyline or set backdrop "
     "sits behind the text at low opacity. Cues fire on trigger words to raise a prop "
     "or icon beside the text."),
    ("Dialogue form (kind: dialogue).",
     "Two speaker panels, left and right, each with a character portrait, a name "
     "chip, a role and a place. A third speaker, where the scene has one, goes in the "
     "extras strip above the cue stage and lights up when they talk. Each line is a "
     "turn with a mood and optional cues."),
    ("Length.",
     "Readings run five and a half to six and a half minutes; dialogues run three "
     "and a half to four and a half, because a dialogue has fewer words on screen. "
     "Measured on the Unit 1 pilot: Reading 1 5:57, Reading 2 5:35, Conversation 1 "
     "3:32. The dentistry set ran 5:20 to 6:20. Do not pad to hit a number."),
]

TREATMENT_B = [
    ("What it is.",
     "The interactive treatment, new for Book 2, for Vocabulary, Grammar and Review. "
     "The video teaches a point with rich visuals, then stops and asks the learner a "
     "question, holds a visible thinking pause, and reveals the answer. The learner "
     "is working, not watching. This is the treatment the client asked for in the "
     "words 'pausing a bit and asking questions then revealing the answer and show a "
     "lot of rich visuals'."),
    ("The beats, in order.",
     "Title card · Why this matters (one card, the point of the section in a sentence) "
     "· then a repeating block, eight to fourteen times: TEACH → ASK → THINK → REVEAL "
     "· a consolidation card that gathers the rule in three lines · Key Takeaway · "
     "Outro. There are no separate follow-up questions at the end: the whole body is "
     "questions."),
    ("TEACH.",
     "Ten to twenty-five seconds. One idea, one visual. For grammar this is the form "
     "on screen — have/has + past participle, the two halves in different colours, a "
     "timeline bar showing where the action sits relative to now. For vocabulary it "
     "is the term, its definition, the Arabic, and a picture of the thing. Never a "
     "wall of text: if the card needs more than about twenty-five English words, it "
     "is two cards."),
    ("ASK.",
     "The question appears, read aloud once. Four to twelve words. Multiple choice "
     "with two to four options, or a one-word gap, or 'which of these is wrong'. "
     "Options are lettered A/B/C/D and stay on screen through the pause."),
    ("THINK.",
     "Three to six seconds of silence with a visible countdown ring closing around "
     "the question. Nothing else moves. The pause length is declared per question so "
     "a one-word gap gets three seconds and an error-correction gets six."),
    ("REVEAL.",
     "The right option lights green, the wrong ones dim, and a one-line reason is "
     "spoken and shown — never just 'B'. Always say why. Where the book's own answer "
     "key gives the answer, use it verbatim; where it does not, derive it and mark it "
     "in the lesson file so a human can check."),
    ("Rich visuals, concretely.",
     "Every TEACH card and every REVEAL carries a prop or an icon. Grammar gets "
     "timelines, two-column contrast cards, a crossed-out wrong form beside a ticked "
     "right one. Vocabulary gets the goods themselves: a depot, a container, an "
     "invoice, a margin bar. Review gets the unit's own figures. A card with nothing "
     "but words on it is a defect in this treatment, not a style choice."),
    ("Length.",
     "Nine to eleven and a half minutes — substantially longer than Treatment A, "
     "because every THINK pause is real silence the learner spends. Measured on the "
     "Unit 1 pilot: Grammar 10:47 for fourteen blocks. Fourteen blocks is the "
     "practical ceiling; above that, split the section into two videos rather than "
     "shorten the pauses."),
]

# ---------------------------------------------------------------- renderer work
FEATURE = [
    ("Why a new feature is needed.",
     "The renderer today has a 'question' segment that shows a question and moves on. "
     "It has no answer, no options, no timed pause and no reveal. Treatment B needs "
     "all four. This is the only renderer work in the whole project."),
    ("Design rule: additive only.",
     "Every change must be scoped behind a new section key or a CSS class, so that a "
     "lesson that does not declare it renders byte-for-byte as before. This is how "
     "the badge and the speaking-extras features were added, and it is why two "
     "hundred earlier videos did not have to be re-rendered. Prove it with the pixel "
     "regression in section 10 before building anything."),
    ("The data: a new top-level section called 'quiz'.",
     "A lesson declaring quiz gets Treatment B. The section is a list of blocks. Each "
     "block has an optional teach card and a required ask/answer pair. Full schema in "
     "section 8."),
    ("The renderer additions, in one list.",
     "1 — timeline.js: emit 'teach', 'ask', 'think' and 'reveal' segments from "
     "quiz[], with the think segment taking its duration from the block's pause "
     "field rather than from a speech clip. 2 — scene.html: a #quizStage with an "
     "options grid, an #ansRing countdown ring drawn as an SVG circle with "
     "stroke-dashoffset animated by __seek, and .opt/.opt.right/.opt.wrong states. "
     "3 — scene.js: paint the options, drive the ring from segment-local time, and "
     "apply the reveal states. 4 — check.py: validate that every quiz block has an "
     "answer that is one of its options, a pause between 2 and 8 seconds, and a "
     "reason string."),
    ("Determinism.",
     "The countdown ring must be a pure function of time, exactly like everything "
     "else: compute its offset from the segment's elapsed seconds inside __seek. "
     "Never use CSS animation or requestAnimationFrame for it — parallel capture "
     "workers would disagree frame to frame and the video would flicker."),
    ("Audio.",
     "The think pause has no speech clip. mixaudio.py must tolerate a silent segment; "
     "confirm this before the first Treatment B build, and if it does not, pad with "
     "silence of the declared length rather than changing the timeline."),
]

# ---------------------------------------------------------------- schema
SCHEMA_INTRO = (
    "Every lesson is one JSON file at tools/unit7video/content/<id>.json, produced by "
    "a small Python module that imports a shared common.py and calls common.write(). "
    "Never hand-write the JSON. The Python source is what gets committed and reviewed; "
    "the JSON is a build artefact.")

SCHEMA_COMMON = [
    ("id", "string", "The file stem. Must match the naming table in section 4."),
    ("kind", "string", "'reading' | 'dialogue' | 'quiz'. Treatment B is its own "
     "kind: 'quiz', which declares a quiz array and no paragraphs, no dialogue and "
     "no questions. Do not give a Treatment B lesson kind 'reading' — the renderer "
     "branches on kind at init."),
    ("unit", "string", "The shoulder label, e.g. 'Book 2 · Unit 1'."),
    ("number", "string", "e.g. 'Reading 1', 'Conversation 2', 'Grammar'."),
    ("title / titleAr", "string", "The video's own title, English and Arabic."),
    ("setting / settingAr", "string", "One line of scene-setting, English and Arabic."),
    ("level", "string", "'CEFR B1' for all of Book 2."),
    ("course", "string", "'Al-Hasan International — English for Trade, Industry & "
     "Global Partnerships'."),
    ("accent", "string", "The palette key. 'cyber' for Book 2; keeps it visually "
     "distinct from the dentistry set."),
    ("speechScale", "number", "0.8. Scales speech-driven segment lengths."),
    ("badge", "object", "The Created By badge. Always present. See section 9."),
    ("narrator", "object", "{voice, rate, look}. Required for kind 'reading' and "
     "kind 'quiz'. 'look' names the portrait; omit it and a quiz lesson has no "
     "speaker to draw."),
    ("mode", "string", "DIALOGUE ONLY, MANDATORY. 'inPerson' | 'phone' | 'meeting' | "
     "'video'. See the warning in section 11."),
    ("speakers", "object", "DIALOGUE ONLY. Two keys. See section 9."),
    ("extras / extrasCap", "array / string", "DIALOGUE ONLY, for a third speaker."),
    ("preview", "object", "{headline, headlineAr, lines:[{en,ar,icon}], "
     "teaser:{en,ar}}."),
    ("vocab", "object", "{headline, headlineAr, items:[{term,def,ar,arDef,icon}]}."),
    ("paragraphs", "array", "READING ONLY. A list of chapter objects, each "
     "{chapter, chapterAr, scene, lines:[{en, ar, cues}]}. 'scene' must be one of "
     "bank, boardroom, damascus, datacenter, plant, port, shanghai — an unrecognised "
     "name falls back to damascus silently, so check.py validates it. The key is "
     "'paragraphs', not 'body'."),
    ("dialogue", "array", "DIALOGUE ONLY. A list of {sp, en, ar, mood, cues}."),
    ("quiz", "array", "TREATMENT B ONLY. See the quiz schema below."),
    ("takeaway", "object", "{en, ar, icon}."),
    ("questions", "object", "{headline, headlineAr, items:[{en,ar}]}. Omit for "
     "Treatment B."),
    ("discussion", "object", "{headline, headlineAr, en, ar}."),
]

SCHEMA_QUIZ = [
    ("teach", "object or null", "{en, ar, icon or prop, note, noteAr}. The TEACH card. "
     "Null for a question that follows straight on from the previous one."),
    ("q / qAr", "string", "The question, English and Arabic."),
    ("options", "array", "Two to four strings. Keep each under about six words."),
    ("answer", "integer", "Zero-based index into options. check.py enforces range."),
    ("pause", "number", "Seconds of silent thinking time. 2 to 8. Use 3 for a "
     "one-word gap, 4 for multiple choice, 6 for error correction."),
    ("why / whyAr", "string", "One line spoken and shown at REVEAL. Mandatory. "
     "'Because the time is finished, we use the past simple' — never just 'B'."),
    ("icon or prop", "string", "The visual for the REVEAL card."),
    ("fromKey", "boolean", "True when the answer is taken verbatim from the book's "
     "Answer Key. False means a human should check it."),
]

# ---------------------------------------------------------------- assets
ASSETS = [
    ("Looks (character faces).",
     "From lib/characters.js: narrator_m, lina, chen, rami, delgado, huda, omar, "
     "rana, maya, tarek, fadi, mansour, kamau, bilal. From lib/dental.js: nadia, "
     "meiling, beatriz, hugo, lena, pedro, amina. An undefined look falls back "
     "silently to lina, so a typo costs you a video — grep the file, do not guess."),
    ("Backdrops for Book 2 (skylines).",
     "From lib/skylines.js: damascus, shanghai, port, plant, bank, boardroom. Book 2 "
     "is a trading group, so these are the right family, not the dentistry sets."),
    ("Sets (rooms).",
     "From lib/sets.js: counter, dental_surgery, dispensary, phone_corner, "
     "practice_office, reception, shopfloor, staff_room, surgery. Dentistry-flavoured; "
     "prefer skylines for Book 2."),
    ("Voices.",
     "en-US: Ana, Andrew, Aria, Ava, Brian, Christopher, Emma, Eric, Guy, Jenny, "
     "Michelle, Roger, Steffan, and the Multilingual variants. en-GB: Libby, Maisie, "
     "Ryan, Sonia, Thomas. ar-EG: Salma, Shakir. ar-SA: Hamed, Zariyah. en-US-AnaNeural "
     "is a child voice — use it only for children. check.py validates the list."),
    ("Icons and props are two separate namespaces.",
     "This single confusion caused six build failures in the dentistry set. Icons: "
     "grep -ohE '^\\s*I\\.[a-z0-9_]+' lib/icons.js. Props: grep -ohE "
     "'^\\s*P\\.[A-Za-z0-9_]+\\s*=' lib/props.js lib/dental.js. Inside a cue "
     "dictionary either \"prop\": X or \"icon\": X is legal. Inside preview, vocab, "
     "takeaway or a quiz card, ONLY \"icon\": X is legal."),
    ("Props carry drawn text — audit it.",
     "Many props have words baked into their artwork ('4 MIN', 'TOTAL', '11 WEEKS'). "
     "A prop whose drawn text contradicts the lesson is a visible bug and has shipped "
     "before. Before using a prop, extract its SVG text and read it. If it does not "
     "match, use a text-free icon instead."),
    ("The speakers object is a DICT, not a list.",
     "This cost three failed validations in Book 2. 'speakers' maps a short speaker "
     "key to one record, and the same key is what each dialogue turn's 'sp' field "
     "names. Pass a list and check.py raises AttributeError: 'list' object has no "
     "attribute 'items'. Each record is {name, role, roleAr, place, placeAr, "
     "backdrop, side, look, color, voice, rate, arVoice, arRate}. 'side' is 'left' or "
     "'right'. There is no 'nameAr' — a speaker's name is never translated."),
    ("A name that exists in one namespace does not exist in the others.",
     "Backdrops, sets, looks, icons and props are five separate lists, and a name in "
     "one of them tells you nothing about the other four. Real examples from Book 2: "
     "'shop' is a valid icon and is NOT a backdrop; 'no_date' is a prop and is NOT an "
     "icon; 'container' is neither an icon nor a prop (use 'crate'); and there is no "
     "'karim' or 'jamil' look, however often those names appear in the book. Grep the "
     "list you actually need before you type the name, and never reuse a name across "
     "namespaces on the assumption that it exists in both."),
    ("Cue triggers.",
     "A cue's \"at\" must be a single word that actually appears in that line. "
     "Matching is lowercased, punctuation-stripped, prefix-allowed. A trigger that is "
     "not in the line simply never fires, and check.py will tell you."),
]

# ---------------------------------------------------------------- case pack
PACK = [
    ("What a case pack is.",
     "A standalone Word document that extends the Student Book unit with twelve "
     "pieces of original material: six texts and six conversations, each with "
     "comprehension questions, a vocabulary task, a discussion or role-play, and an "
     "answer key at the back. The Book 1 packs at tools/alhasan8pack, alhasan9pack "
     "and alhasan10pack are the model. Copy one wholesale and replace its content."),
    ("Where the content comes from.",
     "The book teaches the straightforward path. The pack is about where that path "
     "gets difficult. For Unit 1, the book says a holding group buys, moves and "
     "sells; the pack asks what happens when the depot is full and the shop is empty, "
     "when a subsidiary competes with its own customer, when 'we have grown' is true "
     "and 'we have grown profitably' is not."),
    ("The module shape.",
     "tools/book2pack/unit<N>/pack.py holds TITLE, COURSE, STRAP, TEACHER_NOTE, TEXTS "
     "and CONVS. A TEXT is {n, title, before, body[], comp[], words, talk, key[], "
     "wordskey}. A CONV is {n, title, who, lines[(speaker, text)], comp[], phrases, "
     "role, key[]}. build_docx.py renders it. Both files copy from alhasan9pack with "
     "the content swapped."),
    ("The cast, fixed across the whole book.",
     "Head office in Damascus: Mr. Adnan (Founder) · Mr. Tarek (General Manager) · "
     "Lina (Finance Manager) · Karim (Finance & Accounts) · Huda (Accountant) · Fadi "
     "(Admin) · Rami (Import Manager, Bashak). Operations: Mr. Samir (Freight and "
     "Customs, Komosh) · Ms. Dana (Chemco depot) · Ms. Maya (Alten IL retail) · Eng. "
     "Bilal · Mr. Haitham. Abroad: Ms. Chen (NorthBridge, Shanghai) · Mr. Mansour "
     "(Gulf Star, Dubai) · Mr. Kamau (Savanna Build, East Africa). Keep these people "
     "consistent across all ten packs; a learner who meets Rami in Unit 1 should meet "
     "the same Rami in Unit 9."),
    ("Pack videos.",
     "The six texts become b2u<N>ctext1–6 under Treatment A reading form. The six "
     "conversations become b2u<N>cconv1–6 under Treatment A dialogue form. Lift the "
     "English from the pack; write the Arabic line by line; add preview, vocab, "
     "takeaway, questions and discussion as the schema requires."),
]

# ---------------------------------------------------------------- pipeline
PIPELINE = [
    ("1 — Write the lesson module.",
     "tools/book2video/<id>.py, importing common.py from the same directory. Run it "
     "to emit tools/unit7video/content/<id>.json."),
    ("2 — Validate the content.",
     "cd tools/unit7video && python3 build/check.py <id>. With no argument it checks "
     "every lesson in content/. It enforces: mandatory mode on dialogues; every "
     "spoken speaker declared; a third speaker present in extras with a matching sp; "
     "shared backdrop AND place for inPerson and meeting scenes; valid voices; valid "
     "icon and prop names in the right namespaces; cue triggers present in their "
     "lines; the badge asset on disk; and, for Treatment B, answer in range, pause in "
     "range and a non-empty why."),
    ("3 — Build the video.",
     "bash build/make.sh content/<id>.json 4 — the 4 is the worker count, which "
     "matches the core count. Stages: tts.py (skipped when out/<id>/voice.json "
     "exists and SKIP_TTS=1) → timeline.js → mixaudio.py → capture.js → ffmpeg mux. "
     "Export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt and REQUESTS_CA_BUNDLE to the "
     "same path first, or edge-tts fails TLS."),
    ("4 — Prove the layout.",
     "node build/check_layout.js <id> walks the frame every half second and reports "
     "anything painted outside the 1920×1080 frame, any badge collision, and any "
     "subtitle child escaping the subtitle box. Read its output with judgement: a "
     "negative overflow number means the element is inside its box, which is not a "
     "problem."),
    ("5 — Clean up.",
     "rm -rf out/<id>/frames immediately after each mp4. Capture writes 1.1 to 1.6 GB "
     "of PNGs per video and the container has a fixed allowance. A driver must abort "
     "below 5 GB free."),
    ("6 — Deliver and commit.",
     "Send the mp4 to the client as it lands, one at a time, rather than batching at "
     "the end. Commit the Python sources and the content JSON; never commit the mp4s, "
     "which are gitignored."),
]

DRIVER = """#!/bin/bash
# One unit of Book 2. Edit IDS, run with setsid nohup ... & disown.
cd /home/user/Animated-Courses/tools/unit7video
export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=/root/.ccr/ca-bundle.crt
IDS="b2u1read1 b2u1conv1 b2u1read2 b2u1conv2 b2u1vocab b2u1gram b2u1review"
for id in $IDS; do
  python3 build/check.py "$id" >/dev/null 2>&1 || { echo "INVALID $id"; continue; }
  [ -f "out/$id.mp4" ] && { rm -rf "out/$id/frames"; echo "SKIP $id"; continue; }
  avail=$(df --output=avail -BG /home/user | tail -1 | tr -dc '0-9')
  [ "${avail:-0}" -lt 5 ] && { echo "ABORT $id: ${avail}G free"; break; }
  tries=0
  until [ $tries -ge 3 ]; do
    tries=$((tries+1))
    echo "=== $id attempt $tries $(date +%H:%M:%S) ==="
    [ -f "out/$id/voice.json" ] && export SKIP_TTS=1 || unset SKIP_TTS
    bash build/make.sh content/$id.json 4 && { echo "DONE $id"; break; }
    echo "RETRY $id"; rm -rf "out/$id/frames"; sleep 10
  done
  [ -f "out/$id.mp4" ] && { rm -rf "out/$id/frames"; echo "CLEANED $id"; } \\
                       || echo "FAILED $id"
done
echo "ALL FINISHED $(date +%H:%M:%S)"
"""

# ---------------------------------------------------------------- QA
QA = [
    ("Pixel regression — run this before and after any renderer change.",
     "node build/capture.js out/u8text1 --shots 62,140 must give md5 "
     "6573faeb07cf8e2521732ce33da35d2b for s62 and df950bf5fd2fd40fd990dc66c6159ba6 "
     "for s140. Second reference, meeting mode with extras: u8conv3 s40 = "
     "5299b93a493b975fb192fe2cb3ed6fab, s90 = e9e9f6b3dadd1248f73fc228b6331aec; "
     "u8text1 s40 = 75bfdc3e538bb8177f92ed16cb4de7cc, s90 = "
     "dfd45ac48036019776d7349a346ad8ea. The --shots values are SECONDS and output "
     "lands at out/<id>/shots/sNN.png. If these hashes move, your change was not "
     "additive and every earlier video is at risk."),
    ("Watch the phone-mode trap.",
     "lib/scene.js reads (tl.meta.mode || 'phone'). A dialogue that omits mode ships "
     "as a telephone call, with handsets drawn on both speakers and a dashed call arc "
     "between them, even when the script says the two people are in the same room. "
     "This shipped once and had to be re-rendered. common.py defaults mode to "
     "inPerson and check.py refuses a dialogue without one; do not remove either "
     "guard."),
    ("Watch the same-room trap.",
     "An inPerson or meeting scene whose speakers have different backdrops draws two "
     "people in two different buildings while the caption says they are face to face. "
     "Four instances of this were found and fixed in Book 1 Units 9 and 10. check.py "
     "now refuses it. When you add a speaker, set backdrop and place from the same "
     "source of truth."),
    ("Watch the prop-text trap.",
     "See section 9. Read a prop's drawn text before using it."),
    ("Watch the answer-key trap, new for Treatment B.",
     "Every quiz answer must be traceable. Where the book's Answer Key covers the "
     "item, copy it and set fromKey true. Where you derived it, set fromKey false and "
     "list those items in the delivery note so a human can check them. Do not quietly "
     "invent answers to the client's own book."),
]

# ---------------------------------------------------------------- units
UNITS = [
    (1, "The Group and Its Companies",
     "present perfect (for/since · already/yet/just · ever/never) vs past simple",
     "Trade + Admin"),
    (2, "Sourcing a Supplier",
     "must · have to · mustn't · don't have to · can for permission", "Trade + Admin"),
    (3, "Offers, Prices and the Margin",
     "first conditional · unless · time clauses (when/as soon as/until)",
     "Finance + Trade"),
    (4, "Ordering and Paying Across Borders",
     "will · going to · present continuous for arrangements", "Finance + Admin"),
    (5, "Shipping In and Clearing Customs",
     "the passive — present simple and past simple · by + agent", "Logistics"),
    (6, "Goods In: Quality, Quantity and Stock",
     "defining relative clauses — who · which · that · where", "Trade + Logistics"),
    (7, "Selling in Syria",
     "reported speech — say · tell · ask (statements and questions)", "Trade"),
    (8, "Getting Paid and Giving Credit",
     "should · shouldn't · could · may · might", "Finance + Admin"),
    (9, "When It Goes Wrong",
     "past continuous vs past simple · because of · so · although",
     "Logistics · Finance · Admin"),
    (10, "Reporting the Year and Growing",
     "review of Units 1–9 (no new forms) · the language of figures and trends",
     "Trade · Finance · Logistics · Admin"),
]

UNIT_PARTS = [
    ("Warm Up", "Context questions before reading. Feeds the Reading 1 preview."),
    ("Read", "The main passage. → Reading 1 video."),
    ("Part 1 · Vocabulary and Terminology", "→ Vocabulary video, Treatment B."),
    ("Part 2 · Grammar", "→ Grammar video, Treatment B."),
    ("Part 3 · Listening and Dialogue", "Two dialogues. → Conversation 1 and 2."),
    ("Part 4 · Speaking and Your Role", "Role-play. Feeds discussion prompts."),
    ("Part 5 · Extended Reading", "The argued text. → Reading 2 video."),
    ("Part 6 · Writing (a real email)", "Not filmed."),
    ("Part 7 · Trade-Skills Track", "Not filmed; mine it for vocabulary visuals."),
    ("Part 8 · Consolidation", "Not filmed; a source of extra quiz items."),
    ("Part 9 · Case Studies and Decisions", "Not filmed; seeds the case pack."),
    ("Part 10 · Review and Can-Do", "→ Review video, Treatment B."),
    ("Part 11 · Foundations for Further Study", "Not filmed; seeds the case pack."),
]

# ---------------------------------------------------------------- pilot
PILOT = [
    ("What the pilot is.",
     "Unit 1 in full: all seven book videos, the Unit 1 case pack .docx, and all "
     "twelve case-pack videos. Nineteen videos and one document. Nothing sampled, "
     "nothing deferred — the point of a full pilot is that the client can approve the "
     "shape once and the remaining nine units follow without further decisions."),
    ("Unit 1 specifics.",
     "Title: The Group and Its Companies. Grammar: present perfect vs past simple, "
     "with for/since, already/yet/just and ever/never. Reading 1 is the annual review "
     "at head office. Reading 2 is 'Why a trading group owns its own trucks'. "
     "Conversation 1 is Rami and Ms. Chen on the telephone — mode 'phone', two "
     "different places, which is correct here. Conversation 2 is Karim and Ms. Maya "
     "about the shops — mode 'inPerson', so both speakers take the same backdrop and "
     "the same place."),
    ("Unit 1 case pack theme.",
     "The book shows a group that buys, moves and sells, and a founder who asks "
     "whether what we buy matches what we sell. The pack takes the question "
     "seriously: a full depot and an empty shop both reported as success · a "
     "subsidiary that undercuts its own group customer · 'we have grown' when the "
     "margin has not · a supplier relationship that reverses direction · the "
     "twelve-company structure as seen by someone outside it · and the annual review "
     "where the figures agree and the story does not."),
    ("Order of work.",
     "Renderer feature first, with the pixel regression green before and after. Then "
     "the two readings and two conversations, which need no new feature and can "
     "render while the Treatment B lessons are being written. Then vocabulary, "
     "grammar and review. Then the case pack document. Then the twelve pack videos. "
     "Overlapping authoring with rendering this way is what kept the thirty-six "
     "dentistry videos inside one working day."),
]

HANDOFF = [
    ("Taking a unit.",
     "Say which unit you are taking before you start, and work only on "
     "tools/book2video/b2u<N>*.py and tools/book2pack/unit<N>/. Those paths cannot "
     "collide with another session's unit."),
    ("Do not touch, once the pilot is approved.",
     "tools/unit7video/lib/*.js, build/timeline.js, build/scene.js and build/check.py "
     "are shared by every course in the repository. A change there affects two "
     "hundred existing videos. If a unit genuinely needs a renderer change, say so "
     "rather than making it."),
    ("Branch and commits.",
     "Develop on the branch the session is told to use. Commit the Python sources and "
     "the emitted content JSON. Never commit mp4s — tools/unit7video/out is "
     "gitignored, and the repository is public."),
    ("Definition of done, per unit.",
     "Nineteen mp4s delivered · one case-pack .docx delivered · check.py green across "
     "all nineteen · check_layout.js run on at least one Treatment A and one "
     "Treatment B video · frames directories deleted · sources committed and pushed · "
     "a delivery note listing any quiz answer with fromKey false."),
]
