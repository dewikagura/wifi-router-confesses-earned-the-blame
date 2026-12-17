#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Wi-Fi Router Confesses It Finally Earned the Blame.

Writes one line (130 characters, inside the 1-280 gate) to
/output/entry.txt.
"""
import os

ENTRY = (
    "I die during your last ranked match every night because you blamed "
    "me for the first four losses, and I decided to finally earn it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
