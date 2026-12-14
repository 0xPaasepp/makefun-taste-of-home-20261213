#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, for local runs).
The gate accepts UTF-8 text of 1 to 200 characters, not only whitespace.

The line leads with the sensory read (buttered outside, crackling crust,
cheddar pulling in strings), then the one doable trick — fry it in the
morning's unwashed bacon pan — and lands the family joke last, seasoning
versus evidence, so the humour grows out of the cooking itself.
"""

import os
import sys

LINE = (
    "Dad's grilled cheese, buttered outside, crust crackling, cheddar "
    "pulling in strings, tastes like home fried in the morning's unwashed "
    "bacon pan — he called it seasoning, Mum called it evidence."
)

MAX_CHARS = 200


def output_path():
    """Return where the entry text belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    """Check the line against the gate before anything is written."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d cap" % (len(line), MAX_CHARS)
        )


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back does not match the entry line")

    print(LINE)
    print("wrote %s (%d characters, cap %d)" % (path, len(LINE), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
