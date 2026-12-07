#!/usr/bin/env python3
"""47 Tabs, One Typo — one line: the funniest reason an AI agent gives
for opening 47 browser tabs to fix a single typo.

Usage: python3 main.py [output_dir]   (default: /output)
Writes exactly one line to <output_dir>/entry.txt, deterministically.

The joke is built as an escalation in three beats: the excuse (the
typo looked load-bearing), the investigation (tabs 12 and 31), and
the verdict (tab 47). Each beat is one fragment; the line is their
join, so the structure of the joke is visible in the code.
"""

import os
import sys

# The three beats of the excuse, in order.
BEATS = (
    "The typo looked load-bearing, so I opened 47 tabs to check",
    "by tab 12 it was a cipher, by tab 31 a prophecy",
    "and by tab 47 the only honest word in the document.",
)

LINE = BEATS[0] + " — " + BEATS[1] + ", " + BEATS[2]

# The gate: 1 to 200 characters of UTF-8, not whitespace only.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry out of gate"


def publish(out_dir):
    """Write the line to <out_dir>/entry.txt, readable by any user."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads the file as a different user: 0644, not 0600.
    os.chmod(path, 0o644)
    return path


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    publish(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
