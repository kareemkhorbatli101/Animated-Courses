#!/bin/bash
# Zip one series' six books (the .docx only) into packs/.
# Usage: ./packseries.sh <series-code>
set -e
cd /home/user/Animated-Courses/coursegen
c="$1"
mkdir -p packs
n=$(ls "$c"/out/*.docx 2>/dev/null | wc -l)
[ "$n" -ge 1 ] || { echo "no books for $c"; exit 1; }
# name the pack after the books themselves, not the internal code
title=$(ls "$c"/out/*.docx | head -1 | xargs -n1 basename | sed -E 's/_(A2|B1|B2|C1)-[12]_.*//')
rm -f "packs/${title}_${n}_Books.zip"
( cd "$c/out" && zip -qj "../../packs/${title}_${n}_Books.zip" *.docx )
echo "$c -> packs/${title}_${n}_Books.zip  ($n books, $(du -h packs/${title}_${n}_Books.zip | cut -f1))"
