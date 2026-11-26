#!/usr/bin/env python3
"""Rename the Planet - make.fun entry for @aint965.

Writes exactly one line to $OUTPUT_DIR/entry.txt: a funny new name for
Jupiter plus the why, in the same line. Deterministic: every run writes
byte-identical output. No input, no network, zero dependencies.
"""

import os

ENTRY = "Rename Jupiter 'The Hoarder': it keeps 95 moons and a storm bigger than Earth, and it hasn't thrown anything away in 300 years."

def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
