#!/usr/bin/env python3
"""make.fun entry: Thank You for the Two Drops, Truly.

Writes a hilariously polite note taped to the shared coffee machine.
"""

import os

ENTRY = (
    "Thank you for the two drops you left in the pot. I have never seen anyone take "
    "so much and leave so little. I savoured them, and the spider plant is now the "
    "best-watered thing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
