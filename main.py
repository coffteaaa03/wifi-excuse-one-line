#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping (make.fun entry).

Writes one funny line in the router's own voice to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "Your cat chewed my Ethernet cable at 11:06, then sat on my warm vents like a landlord; I blinked SOS in red while your boss watched you freeze mid-apology."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (1 line, 1-200 chars):
    # a silent invalid write would fail grading with no clue why.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be one line of 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
