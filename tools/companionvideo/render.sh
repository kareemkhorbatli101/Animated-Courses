#!/usr/bin/env bash
# Render a list of Companion content ids, one after another.
#   tools/companionvideo/render.sh c2u1a1 c2u1a2 ...
# Frames are deleted as soon as each file is muxed: a 4-minute video holds
# about 1.4 GB of JPEGs and the session's writable disk is a fixed allowance.
set -uo pipefail
ROOT=/home/user/Animated-Courses/tools/unit7video
LOG=/home/user/Animated-Courses/tools/companionvideo/render.log
cd "$ROOT"
for ID in "$@"; do
  if [ -f "out/$ID.mp4" ]; then
    echo "[skip] $ID already built" | tee -a "$LOG"; continue
  fi
  echo "[start] $ID $(date -u +%H:%M:%S)" | tee -a "$LOG"
  if bash build/make.sh "content/$ID.json" 4 >>"$LOG" 2>&1; then
    rm -rf "out/$ID/frames"
    DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "out/$ID.mp4" 2>/dev/null)
    printf '[ok] %s %s %.0fs\n' "$ID" "$(du -h out/$ID.mp4 | cut -f1)" "${DUR:-0}" | tee -a "$LOG"
  else
    echo "[FAIL] $ID — see $LOG" | tee -a "$LOG"
  fi
done
echo "[batch done] $(date -u +%H:%M:%S)" | tee -a "$LOG"
