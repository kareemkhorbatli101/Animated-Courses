#!/bin/bash
# Assemble every chapter written so far into:
#   SIE_Year1_Bound.docx          one document, eight volumes, chapters in order
#   volumes/SIE_6XX.docx          one document per volume
#   chapters/SIE_6XX_chN.docx     one document per chapter
# Chapters are picked up from pilot/*.md, so this is re-runnable after each wave.
set -e
cd "$(dirname "$0")"
REF=canon/sie-ref.docx
ORDER="611 601 603 617 605 613 615 607"
SCRATCH=/tmp/claude-0/s/523762154307/scratchpad
BOUND=$SCRATCH/sie_bound.md
mkdir -p volumes chapters

declare -A NAME=(
  [601]="Foundations of Systems Intelligence Engineering"
  [603]="Anatomy of Systems of Record"
  [605]="Language Models as Engineering Components"
  [607]="Data Contracts, Retrieval and Permission-Aware Access"
  [611]="The Determinism Boundary"
  [613]="Deployment Topologies"
  [615]="Security, Identity and Adversarial Exposure"
  [617]="AI-Directed Construction"
)

cat > "$BOUND" <<'HDR'
---
title: "Systems Intelligence Engineering"
subtitle: "Year 1 Textbook Series"
---

# About this series

These are the eight Year 1 volumes of the Systems Intelligence Engineering
textbook series. Each volume carries twelve chapters, one per syllabus unit
and one per teaching week.

Every chapter was written by an independent authoring agent which saw only
the frozen canon pack, its own course specification, and a ledger of what
earlier chapters of its own volume had already established. No author saw
another volume's draft. The consistency of the determinism boundary, the
evidence-grading protocol, the three sandbox systems, the section schema and
the artefact form across the series is therefore a property of the canon
pack rather than of editorial reconciliation after the fact.

Each chapter divides into four to six sections of roughly seven hundred
words. A section is one idea, carries at least two documented cases, and
ends in a question block — applied, judgement, discussion, case extension,
diagnostic or evidence drill. A section is the unit that becomes one page of
the online course.

Every chapter ends with two things worth reading before the chapter itself.
The **case register** lists each piece of evidence with its tier, its grade,
its date, where it was read and what it does not show. The **handback note**
is the author's own account of what it could not support, where the public
evidence was thin, where the syllabus specification conflicted with the
canon, and what a later revision should fix.

Evidence grades run A to D. A is binding legal or standards text, peer
review, or controlled measurement. B is a large structured survey, an
audited benchmark, or an operator's instrumented measurement with method. C
is a single non-peer-reviewed report, an analyst forecast, a preprint, or a
vendor claim with a stated method. D is secondary aggregation or marketing,
and **Grade D supports no assertion in this series**. Where a figure could
not be obtained, the chapter says so and names the search that failed; a
declared absence is worth more than a confident number with no provenance.

\newpage

HDR

for c in $ORDER; do
  chs=$(ls pilot/SIE_${c}_ch*.md 2>/dev/null | sed 's/.*_ch\([0-9]*\)\.md/\1/' | sort -n)
  [ -n "$chs" ] || { echo "no chapters for SIE $c"; continue; }
  VOL=$SCRATCH/sie_vol_$c.md
  cat > "$VOL" <<EOF
---
title: "SIE $c — ${NAME[$c]}"
subtitle: "Systems Intelligence Engineering, Year 1"
---

EOF
  printf '\n# SIE %s — %s\n\n\\newpage\n\n' "$c" "${NAME[$c]}" >> "$BOUND"
  for n in $chs; do
    f=pilot/SIE_${c}_ch${n}.md
    for t in "$VOL" "$BOUND"; do
      echo "" >> "$t"; cat "$f" >> "$t"; printf '\n\n\\newpage\n\n' >> "$t"
    done
    pandoc "$f" -o "chapters/SIE_${c}_ch${n}.docx" --reference-doc="$REF" 2>/dev/null || true
  done
  pandoc "$VOL" -o "volumes/SIE_${c}.docx" --reference-doc="$REF" --toc --toc-depth=2 2>/dev/null || true
  echo "SIE $c: chapters $(echo $chs | tr '\n' ' ')-> volumes/SIE_${c}.docx"
done

pandoc "$BOUND" -o SIE_Year1_Bound.docx --reference-doc="$REF" --toc --toc-depth=2 2>&1 | head -3
echo "bound: $(stat -c%s SIE_Year1_Bound.docx) bytes, $(grep -c '^## ' "$BOUND") sections"
