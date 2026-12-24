#!/usr/bin/env python3
"""Render Book 2 Companion Unit 10. The work is all in ../render.py."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)

import render  # noqa: E402
import unit  # noqa: E402

if __name__ == "__main__":
    out = (sys.argv[1] if len(sys.argv) > 1
           else "out/AlHasan_Book2_Companion_Unit10.docx")
    problems = render.check(unit)
    render.build(unit, out)
    print("       checks:", "; ".join(problems) if problems else "all pass")
