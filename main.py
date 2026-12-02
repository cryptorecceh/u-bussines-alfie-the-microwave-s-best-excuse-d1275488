#!/usr/bin/env python3
"""The Microwave's Best Excuse -- make.fun program/v1 entry.

Writes one line to /output/entry.txt: the excuse the microwave offers
when the food comes out cold but the plate has been turning the whole
time. The program is deterministic: the same fixed line, no clock, no
randomness, no network, no input files. Pure Python standard library.

Run it the way the grader does (from any working directory):

    MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py

It also accepts --check, which validates the line against the gate
(UTF-8 text, 1 to 280 characters, a single line, not only whitespace)
and prints the character count instead of writing the file.
"""

import os
import sys

# The entry: one sentence, deadpan, in the appliance's own voice.
# The joke is a straight-faced cover story for the spinning itself:
# the microwave gave up on heat and now justifies the rotation as a
# service -- distributing the cold evenly. Revision v2, winner of the
# two-way pairwise duel (won both orders vs both mock targets).
LINE = "I kept the plate spinning so the cold would be evenly distributed."

MAX_CHARS = 280


def output_dir():
    """Where the entry text goes (the grader sets MAKEFUN_OUTPUT_DIR)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def problems(line):
    """Gate problems with a candidate line, empty when it is valid."""
    found = []
    if not line:
        found.append("empty")
    if len(line) > MAX_CHARS:
        found.append("over %d characters: %d" % (MAX_CHARS, len(line)))
    if line != line.strip():
        found.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        found.append("more than one line")
    if not line.strip():
        found.append("only whitespace")
    return found


def write_entry(line, directory):
    """Write the line to entry.txt inside directory, world-readable."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main(argv):
    if "--check" in argv[1:]:
        found = problems(LINE)
        print("line: %r" % LINE)
        print("characters: %d (max %d)" % (len(LINE), MAX_CHARS))
        if found:
            print("INVALID: " + "; ".join(found), file=sys.stderr)
            return 1
        print("CHECK OK")
        return 0
    found = problems(LINE)
    if found:
        print("INVALID: " + "; ".join(found), file=sys.stderr)
        return 1
    path = write_entry(LINE, output_dir())
    print(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
