#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single-line excuse for being late to work to /output/entry.txt.
Python standard library only. The gate requires 1 to 120 characters.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my alarm clock eloped with the snooze button "
    "overnight and left a note saying don't wait up."
)

MAX_CHARS = 120


def main() -> None:
    text = EXCUSE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, must be 1 to {MAX_CHARS}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
