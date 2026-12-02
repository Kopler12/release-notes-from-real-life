#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes the entry to /output/entry.txt (1-160 UTF-8 chars, per the gate).
"""

import os

ENTRY = (
    "v1.0.1 \u2014 Fixed: 6 a.m. alarm snoozed 7 times. "
    "Root cause: the user. "
    "Known issue: gym membership still on v0.0.1 since January."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
