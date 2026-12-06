#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line giving a cat's name and why it is called that,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set).

The cat is Pickle. The name comes from a single accident of fate: we
found her wedged inside a pickle jar on the pantry shelf, licking the
glass, with no plan and no regrets - so the jar named her. The line
gives the name, the reason, and a concrete image that paints this one
specific cat instead of a generic cute cat. The closing beat is the
punch: no plan, no regrets.

Standard library only. Deterministic: no network, no clock, no
randomness, no input. Running it twice produces byte-identical output.
"""

import os
import sys

LINE = (
    "Pickle \u2014 because we found her wedged inside a pickle jar on "
    "the pantry shelf, licking the glass, with no plan and no regrets."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280):
        print(f"line is {len(LINE)} characters, must be 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE:
        print("line must be exactly one line, no leading/trailing space",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back and verify: what the grader reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        print("verification failed: written bytes differ from the line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
