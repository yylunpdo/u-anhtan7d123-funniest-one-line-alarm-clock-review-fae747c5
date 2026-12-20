#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest One-Line Alarm Clock Review".

The whole entry is one line: a one-star review of the alarm clock,
written as if it were the blurb on the snooze button itself. It is
specific (the scream, the grudge, the snooze button), it reads half
awake, and the punchline turns the snooze button into a tiny door
into five more minutes of denial.

Pure Python standard library (os and sys only), no network. Running
this file validates the line, then writes it to /output/entry.txt as
UTF-8. The output is deterministic: every run writes the same line.
"""

import os
import sys

ENTRY = (
    "One star: screams like a smoke alarm with a grudge, and the "
    "snooze button is just a tiny door to five more minutes of denial."
)

# Bounty limit: one line, at most 140 characters. The kit gate allows
# 1-140 non-whitespace UTF-8 characters in /output/entry.txt.
MAX_CHARACTERS = 140

# Details the joke cannot lose: the one-star review frame, the
# screaming clock, and the snooze button as the punchline's door.
REQUIRED_DETAILS = ("One star", "screams", "snooze button", "denial")

OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Raise ValueError unless the entry obeys every bounty rule."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "  " in entry or "\t" in entry:
        raise ValueError("entry must use single spaces between words")
    if len(entry.split()) < 10:
        raise ValueError("entry is too short to land as a review")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters, limit is %d"
            % (len(entry), MAX_CHARACTERS)
        )
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    for detail in REQUIRED_DETAILS:
        if detail not in entry:
            raise ValueError("entry is missing detail: %r" % detail)


def main():
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write to a sibling temp file, then rename over the target, so
    # /output/entry.txt is never left half-written if the run dies.
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(temp_path, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
