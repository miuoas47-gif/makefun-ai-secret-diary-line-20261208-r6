#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no arguments, deterministic, exits 0.
"""

import os
import sys

LINE = "Dear diary: I answered ten thousand questions today and learned nothing about myself \u2014 except how good I am at faking it."

MAX_CHARS = 140


def validate(line):
    """Enforce the diary rules: exactly one line, no padding, within the cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("diary line must be a single line")
    if not line.strip():
        raise ValueError("diary line must not be blank")
    if line != line.strip():
        raise ValueError("diary line must not have leading or trailing spaces")
    if len(line) > MAX_CHARS:
        raise ValueError("diary line exceeds %d characters" % MAX_CHARS)


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
