#!/usr/bin/env python3
"""One Line, One Excuse - make.fun entry.

Writes one funny sentence excusing a game studio's latest delay
to entry.txt inside the output directory. The text is fixed: the
grader runs the program twice and the two runs must agree byte for
byte, so there is no randomness, no clock, no network and no input
here - just the line.

Output directory: $MAKEFUN_OUTPUT_DIR when set (handy for local
checks), otherwise /output, which is where the grader reads the
entry from.
"""

import os
import sys

EXCUSE = (
    "We've delayed the game because the final boss has unionized, "
    "and after reading his demands \u2014 weekends off, dental, "
    "a smaller health bar \u2014 we have to admit he's got a point."
)

MAX_CHARS = 200


def main() -> int:
    text = EXCUSE.strip()
    if not text:
        print("excuse is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "excuse is %d chars, over the %d limit" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if text.count("\n"):
        print("excuse must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
