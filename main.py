#!/usr/bin/env python3
"""Best Excuse Wins -- one killer line, one missed deadline.

Writes a single-sentence excuse for missing a deadline to
``<output>/entry.txt``. Standard library only, fully deterministic:
no randomness, no clock, no network, no file reads outside this
repository. The output directory comes from $MAKEFUN_OUTPUT_DIR
(the program/v1 harness) and falls back to /output.
"""

import os
import sys

# The line: a smart speaker mishears the reminder, and only owns up
# to it this morning -- cheerfully. Specific, sayable out loud, and
# the joke lands on the first reading.
EXCUSE = (
    "My smart speaker heard 'remind me at nine' as 'remind me in "
    "nine days', so it only mentioned it this morning, cheerfully."
)

MAX_CHARS = 140


def main() -> int:
    if not (1 <= len(EXCUSE) <= MAX_CHARS):
        print(f"excuse is {len(EXCUSE)} chars, gate allows 1-140",
              file=sys.stderr)
        return 1
    if EXCUSE.strip() != EXCUSE or not EXCUSE.strip():
        print("excuse must be non-blank with no surrounding whitespace",
              file=sys.stderr)
        return 1
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation anywhere in the line.
    if EXCUSE.count(".") != 1 or not EXCUSE.endswith("."):
        print("excuse must be exactly one sentence", file=sys.stderr)
        return 1
    if any(mark in EXCUSE for mark in ("!", "?", "\n")):
        print("excuse must be one line, one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
