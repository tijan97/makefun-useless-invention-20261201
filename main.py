#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry.

Writes one deadpan pitch line for a completely useless everyday
invention to <output dir>/entry.txt.
"""

import os
import sys

PITCH = (
    "The Self-Locking Door: locks itself the instant you step "
    "outside without your keys. Security so thorough, even you "
    "can't get in."
)


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    line = PITCH.strip()
    if not line or line.isspace() or len(line) > 200:
        print(f"pitch invalid: {len(line)} chars", file=sys.stderr)
        return 1
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {out} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
