#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes exactly one line (1-280 UTF-8 characters) to /output/entry.txt:
what the entrant would spend their last $100 on, and why.
Deterministic, no network, no input files.
"""

import os

ENTRY = (
    "$99 for the first hour of the divorce lawyer, $1 for the coffee "
    "I drink while I finally say it out loud \u2014 because the last $100 "
    "should buy the sentence I've owed myself for six years."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
