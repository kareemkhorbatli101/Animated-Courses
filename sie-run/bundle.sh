#!/bin/bash
set -e
cd "$(dirname "$0")"
Z=SIE_Pilot_Bundle.zip
rm -f "$Z"
zip -qr "$Z" SIE_Pilot_Chapter1_AllVolumes.docx SIE_Pilot_Handback_Summary.docx pilot/ canon/CANON.md canon/BRIEF.md \
   HANDBACK_SUMMARY.md verify.py build.sh SIE_Volume_Programme_Plan.docx build_plan.js \
   -x 'canon/sie-ref.docx' 'canon/*.txt'
echo "bundle: $(du -h "$Z" | cut -f1)"
unzip -l "$Z" | tail -3
