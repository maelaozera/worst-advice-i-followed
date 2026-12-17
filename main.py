#!/usr/bin/env python3
"""Write a one-line confession about the worst advice ever followed.

The competition gate accepts a single UTF-8 line of 1 to 140
characters in /output/entry.txt. This program keeps the entry in
one constant, checks it against that gate before writing, and
creates the output directory when the harness has not done so.
"""

import os
import sys

MAX_CHARACTERS = 140
DEFAULT_OUTPUT_PATH = "/output/entry.txt"

# Final entry: quoted advice first, then the concrete cost of
# following it, so the absurd purchase lands as the punchline.
# The em dash gives the confession a beat before the damage.
ENTRY = (
    '"Never apologize, it shows weakness" — I doubled down so '
    "hard I now own a timeshare I bought just to win an argument."
)


def validate_entry(text):
    """Raise ValueError unless text is one valid competition line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters; the limit is %d"
            % (len(text), MAX_CHARACTERS)
        )
    return text


def output_path():
    """Return the harness path, allowing an override for local tests."""
    return os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT_PATH)


def main():
    text = validate_entry(ENTRY)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
