#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun text-micro entry.

Prints the entry text to stdout and writes the exact same bytes to
entry.txt inside MAKEFUN_OUTPUT_DIR (fallback: output/ next to this
script). Standard library only.
"""

import os
import sys

ENTRY = """Seven-Day Desk-Break Plan: 5 minutes a day, no equipment. Move slowly, breathe normally, and stop if anything hurts.

Mon - Neck and shoulders: slow neck half-circles 5 each way, shoulder rolls 10 back, chin tucks 8 x 3 sec.
Tue - Eyes: 20-20-20 - every 20 min, look 20 feet away for 20 sec; slow blinks x10, gentle eye circles 5 each way.
Wed - Wrists: wrist circles 10 each way, prayer stretch 15 sec, finger spreads x10.
Thu - Hips and lower back: seated march x20, standing hip circles 8 each way, seated twist 20 sec each side.
Fri - Posture: wall angels x8, shoulder-blade squeezes 10 x 5 sec, sit tall with feet flat.
Sat - Breathing reset: box breathing 4-4-4-4 for 4 rounds, shoulders down, jaw loose.
Sun - Full reset: your favourite move from each day, 30 sec each, then one slow full-body stretch. Repeat weekly.
Never bounce or force a stretch; ease off at the first sharp pain."""


def main() -> int:
    data = ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    sys.stdout.write(ENTRY)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
