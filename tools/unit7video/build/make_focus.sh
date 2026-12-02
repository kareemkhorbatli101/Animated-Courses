#!/usr/bin/env bash
# Build the people-focused edition of a lesson.
#   build/make_focus.sh content/u8conv1.json [workers]
#
# Reuses the speech already synthesised for the standard edition, so the voices
# are identical and nothing is re-sent to the TTS service. The standard build
# must exist first (out/<id>/voice.json).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONTENT="$1"
WORKERS="${2:-4}"
ID="$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['id'])" "$CONTENT")"
SRC="$ROOT/out/$ID"
OUT="$ROOT/out/${ID}_focus"

cd "$ROOT"
echo "=== ${ID}_focus ========================================"

if [ ! -f "$SRC/voice.json" ]; then
  echo "no standard build at $SRC — run build/make.sh $CONTENT first" >&2
  exit 1
fi

mkdir -p "$OUT"
cp "$SRC/voice.json" "$OUT/voice.json"
ln -sfn "../$ID/audio" "$OUT/audio"

node build/timeline_focus.js "$CONTENT" "$SRC" "$OUT"
python3 build/mixaudio.py "$OUT"

if [ "${SKIP_FRAMES:-0}" != "1" ]; then
  rm -rf "$OUT/frames"
  node build/capture.js "$OUT" --workers "$WORKERS"
fi

echo "[mux] encoding ${ID}_focus.mp4"
ffmpeg -v error -nostats -y \
  -framerate 25 -i "$OUT/frames/f%06d.jpg" \
  -i "$OUT/voice.m4a" \
  -map 0:v -map 1:a \
  -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p \
  -profile:v high -level 4.0 -g 50 \
  -c:a aac -b:a 128k -shortest -movflags +faststart \
  "$ROOT/out/${ID}_focus.mp4"

SIZE=$(du -h "$ROOT/out/${ID}_focus.mp4" | cut -f1)
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$ROOT/out/${ID}_focus.mp4")
printf '[done] %s  %s  %.1fs\n' "$ROOT/out/${ID}_focus.mp4" "$SIZE" "$DUR"
