#!/bin/bash
# Assemble pilot chapters into one docx plus per-volume docx files.
set -e
cd "$(dirname "$0")"
REF=canon/sie-ref.docx
ORDER="611 601 603 617 605 613 615 607"
TITLES=""
OUT=/tmp/claude-0/s/523762154307/scratchpad/pilot_combined.md

cat > "$OUT" <<'HDR'
---
title: "Systems Intelligence Engineering — Year 1 Textbook Series"
subtitle: "Pilot: Chapter 1 of all eight volumes"
---

# About this pilot

This document contains chapter 1 of each of the eight Year 1 volumes of the
Systems Intelligence Engineering textbook series. The eight chapters were
written simultaneously by eight independent authoring agents, each of which
saw only the frozen canon pack and its own course specification. None saw
another's output.

The purpose of the pilot is to test, before committing to the remaining
eighty-eight chapters, whether a frozen canon pack produces consistency
across independent authors; whether the case-density and currency standard
is achievable; whether the section structure reads as a web page; and
whether the artefacts are usable rather than decorative.

Each chapter ends with a **handback note** written by its author, recording
word count, case counts by tier, conflicts between the canon and the
syllabus, claims that could not be supported, and where the public evidence
was thin. Those notes are the most useful part of this document.

\newpage

HDR

for c in $ORDER; do
  f=pilot/SIE_${c}_ch1.md
  [ -f "$f" ] || { echo "MISSING $f"; continue; }
  echo "" >> "$OUT"
  cat "$f" >> "$OUT"
  echo -e "\n\n\\\\newpage\n" >> "$OUT"
  pandoc "$f" -o "pilot/SIE_${c}_ch1.docx" --reference-doc="$REF" --toc --toc-depth=2 2>/dev/null || true
done

pandoc "$OUT" -o SIE_Pilot_Chapter1_AllVolumes.docx --reference-doc="$REF" \
  --toc --toc-depth=2 2>&1 | head -5
echo "built: $(ls -la SIE_Pilot_Chapter1_AllVolumes.docx | awk '{print $5}') bytes"
