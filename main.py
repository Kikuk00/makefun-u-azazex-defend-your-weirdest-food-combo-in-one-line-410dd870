#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

The pairing is pickles on peanut butter toast, defended on flavour
and texture contrast: sour crunch cutting through sticky sweet, so the
sandwich argues with itself yet still wins every bite. The defence is
assembled from word groups at runtime and written with no trailing
newline to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Deterministic: the same line on
every run.
"""

import os
import sys

# Word groups of the defence; joined with single spaces at runtime.
GROUPS = [
    "Pickles on peanut butter toast:",
    "sour crunch cuts the sticky sweet,",
    "so the sandwich argues with itself",
    "and still wins every bite.",
]

FLOOR = 1
CEILING = 199


def assemble(groups):
    """Join the word groups into the one defence line."""
    return " ".join(group for group in groups)


def main():
    defence = assemble(GROUPS)
    trimmed = defence.strip()
    if not trimmed:
        print("error: entry line is empty", file=sys.stderr)
        sys.exit(1)
    if not FLOOR <= len(trimmed) <= CEILING:
        print(
            "error: entry line is %d characters, must be %d-%d"
            % (len(trimmed), FLOOR, CEILING),
            file=sys.stderr,
        )
        sys.exit(1)

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, trimmed.encode("utf-8"))
    finally:
        os.close(fd)
    print("Wrote %d characters to %s" % (len(trimmed), target))


if __name__ == "__main__":
    main()
