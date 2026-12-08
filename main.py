#!/usr/bin/env python3
"""One line of advice for a fresh start.

The entry is a single sentence, assembled here from its three
clauses and handed over to /output/entry.txt. Nothing here touches
the network, the clock, or any source of randomness: run it twice
and the file comes out byte-identical both times.
"""

import os

# The sentence, kept as clauses so the punctuation and the em dash
# stay exactly where the author put them.
CLAUSES = (
    "Finish one small thing today",
    "\u2014",
    "a finished thing is the first proof that starting over works.",
)

DESTINATION = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def stitch(clauses):
    """Join the clauses into the single advice line."""
    return " ".join(clause.strip() for clause in clauses)


def acceptable(line):
    """The competition only accepts lines of 1-120 characters."""
    return MIN_CHARS <= len(line) <= MAX_CHARS


def hand_over(line, destination):
    """Write the line out, make it world-readable, and echo it."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(destination, 0o644)
    print(line)


def main():
    line = stitch(CLAUSES)
    if not acceptable(line):
        raise SystemExit(
            "advice line is %d characters; must be %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    hand_over(line, DESTINATION)


if __name__ == "__main__":
    main()
