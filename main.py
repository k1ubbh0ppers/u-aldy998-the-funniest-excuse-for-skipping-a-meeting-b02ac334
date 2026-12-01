#!/usr/bin/env python3
"""Cat's day off: the funniest excuse for skipping a meeting.

This is an entry for the make.fun bounty "The Funniest Excuse for
Skipping a Meeting". It prints a single original excuse and saves it
to /output/entry.txt, where the sealed scorer reads it.

The excuse in one breath: the cat climbed onto the keyboard, took
the owner's seat in the call, and is now running the deck better
than the owner ever did. The program needs nothing from outside:
no network, no input files, no random numbers. Run it twice and
you get the same bytes twice.
"""

import os
import sys

# The entry itself, kept on one line exactly as it will be judged.
LINE = "Sorry, I have to skip — my cat sat on my keyboard, joined the meeting as me, and is currently presenting my slides better than I ever could."

# Bounds from the kit's RULES.txt gate: 1 to 140 characters.
LO = 1
HI = 140
TARGET = "/output/entry.txt"


def validate(line):
    """Refuse anything the sealed scorer would refuse.

    Checks run in this order: line breaks first, then emptiness,
    then length. Each failure names what went wrong.
    """
    if "\n" in line or "\r" in line:
        sys.exit("refused: the entry has to fit on one line")
    if line.strip() == "":
        sys.exit("refused: the entry cannot be blank")
    if not LO <= len(line) <= HI:
        sys.exit("refused: %d characters, gate wants %d-%d" % (len(line), LO, HI))


def report(line):
    """Short human-readable summary printed on every run."""
    return "%d chars, %d words" % (len(line), len(line.split()))


def store(line):
    """Write the entry as UTF-8 with no trailing newline.

    Falls back to a relative output directory when /output is not
    writable, so the entry still lands somewhere predictable. After
    writing, reads the file back and refuses to continue quietly if
    what landed differs from what was meant to land.
    """
    try:
        os.makedirs(os.path.dirname(TARGET), exist_ok=True)
        with open(TARGET, "w", encoding="utf-8") as handle:
            handle.write(line)
        written = open(TARGET, encoding="utf-8").read()
    except OSError:
        local = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(local), exist_ok=True)
        with open(local, "w", encoding="utf-8") as handle:
            handle.write(line)
        written = open(local, encoding="utf-8").read()
    if written != line:
        sys.exit("refused: what was written does not match the entry")


def main():
    line = LINE.strip()
    validate(line)
    print(report(line))
    store(line)


if __name__ == "__main__":
    main()
