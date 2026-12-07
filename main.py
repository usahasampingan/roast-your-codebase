#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast of a messy codebase to
/output/entry.txt, after checking it against the bounty gate:
1-180 characters, one line, one sentence, non-whitespace, plain ASCII.
"""

import os
import sys

ROAST = "Your codebase has a function called doEverything that does nothing well, guarded by TODOs older than the interns who wrote them."

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"
SENTENCE_ENDERS = (".", "!", "?")


def find_problems(text):
    """Return a list of gate violations for the roast line."""
    problems = []
    if not text.strip():
        problems.append("line is empty or only whitespace")
    if text != text.strip():
        problems.append("line has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "line is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("line contains a line break, so it is not one line")
    if any(ord(ch) > 127 for ch in text):
        problems.append("line contains non-ASCII characters")
    enders = sum(text.count(mark) for mark in SENTENCE_ENDERS)
    if enders != 1 or not text.rstrip().endswith(SENTENCE_ENDERS):
        problems.append("line must be exactly one sentence")
    return problems


def write_entry(text):
    """Write the validated line to the output path with mode 0644."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    problems = find_problems(ROAST)
    if problems:
        for problem in problems:
            print("gate failed: " + problem, file=sys.stderr)
        return 1

    write_entry(ROAST)
    print("wrote %d chars to %s" % (len(ROAST), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
