#!/usr/bin/env python3
"""Recompute case placement counts per volume directly from the chapters' yaml
front matter, which CANON C17a makes the authority.

The ledger's condensed index lists a key's placements as separate lines, so a
count read off it can disagree with the chapters. Three waves of agents hit
that divergence and each had to take a conservative reading; this script is
the authority instead, and ledger.py imports it.

A placement is one appearance of a key in one section's `cases:` list.
Excluded: grading references and back-references (C12k). Exempt from the
four-per-volume ceiling: statutory and standards keys, tier S1 (C12o).
"""
import re, glob, collections, json, sys


def _cases(path):
    out = []
    for line in re.findall(r"^cases: \[(.*)\]\s*$", open(path).read(), re.M):
        # Split on commas NOT inside parentheses: an annotation may itself
        # contain a comma, as in "CASE-x (P1, grading reference)", and a naive
        # split tears the annotation off its key, losing the C12k exclusion.
        for item in re.split(r",(?![^(]*\))", line):
            m = re.match(r"\s*(CASE-[A-Za-z0-9._-]+)\s*(?:\(([^)]*)\))?", item)
            if not m:
                continue
            ann = (m.group(2) or "").strip()
            if re.search(r"grading|not a placement|back-ref", ann, re.I):
                continue
            out.append((m.group(1), ann.split(",")[0].strip()))
    return out


def placements_by_volume():
    vols = collections.defaultdict(lambda: collections.defaultdict(list))
    tiers = collections.defaultdict(set)
    for p in sorted(glob.glob("pilot/SIE_*_ch*.md")):
        m = re.search(r"SIE_(\d+)_ch(\d+)\.md", p)
        vol, ch = m.group(1), int(m.group(2))
        for key, tier in _cases(p):
            vols[vol][key].append(ch)
            if tier:
                tiers[key].add(tier)
    report = {}
    for vol in sorted(vols):
        rows = []
        for key, chs in sorted(vols[vol].items()):
            seen = tiers.get(key, {"?"})
            rows.append({
                "key": key, "n": len(chs), "chapters": chs,
                "tier": "/".join(sorted(seen)),
                # A key re-tiered to S1 mid-run keeps its old annotation in
                # earlier chapters, so any S1 annotation confers the exemption.
                "exempt": "S1" in seen,
            })
        report[vol] = rows
    return report


if __name__ == "__main__":
    report = placements_by_volume()
    if "--json" in sys.argv:
        print(json.dumps(report, indent=1))
        sys.exit()
    for vol, rows in report.items():
        spent = [r for r in rows if r["n"] >= 4 and not r["exempt"]]
        near = [r for r in rows if r["n"] == 3 and not r["exempt"]]
        over = [r for r in rows if r["n"] > 4 and not r["exempt"]]
        print(f"\n=== SIE {vol} — {len(rows)} keys ===")
        print(f"  exhausted ({len(spent)}): " + ", ".join(r["key"] for r in spent))
        print(f"  one left  ({len(near)}): " + ", ".join(r["key"] for r in near))
        for r in over:
            print(f"  !! CEILING BREACH: {r['key']} at {r['n']} in chapters "
                  + ", ".join(str(c) for c in r["chapters"]))
        # CANON v2.9i resolved a conflict between C12o and C12t: the S1
        # exemption belongs to the instrument that creates the obligation,
        # never to a specification itself. A specification is T1 with no
        # exemption unless a named statute or regulator's instrument
        # incorporates it by reference. Rows annotated S1 before that
        # resolution carry an exemption they may not qualify for, so flag
        # them instead of silently reclassifying finished chapters -- the
        # placements are spent either way, and a loud flag is worth more
        # than a quiet recount (the lesson of the condensed-index defect).
        SPECY = re.compile(r"mcp|a2a|fhir|rfc|oauth|spiffe|odcs|openlineage"
                           r"|cyclonedx|spdx|slsa|in-?toto|jsonschema|otel",
                           re.I)
        prov = [r for r in rows if r["exempt"] and SPECY.search(r["key"])]
        for r in sorted(prov, key=lambda x: -x["n"]):
            mark = "OVER THE CEILING" if r["n"] > 4 else "at the ceiling" if r["n"] == 4 else "within it"
            print(f"  ?? S1 EXEMPTION UNCERTAIN (v2.9i): {r['key']} at {r['n']} "
                  f"({mark}) - specification, not a binding instrument; "
                  f"exempt only if a named regulation incorporates it")
