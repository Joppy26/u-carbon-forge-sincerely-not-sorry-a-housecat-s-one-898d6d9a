#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to /output/entry.txt: the shameless apology
a housecat gives after knocking a full cup of coffee onto a keyboard.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "I knocked your coffee onto the keyboard because it was squatting in my "
    "sunbeam, and honestly the keys needed a bath more than you needed "
    "that meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
