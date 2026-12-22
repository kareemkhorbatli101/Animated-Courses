#!/bin/bash
# Rebuild every first-edition book from its authored units.
cd /home/user/Animated-Courses/coursegen
for d in */; do
  c=${d%/}
  [ -f "$c/make.py" ] || continue
  for L in $(ls "$c/units" 2>/dev/null); do
    [ -d "$c/units/$L" ] || continue
    echo "=== $c $L ==="
    ( cd "$c" && timeout 900 python3 make.py "$L" 2>&1 | tail -2 )
  done
done
echo "=== BUILD COMPLETE ==="
ls -la */out/*.docx 2>/dev/null | wc -l
