#!/usr/bin/env python3
"""The Printer Apology — make.fun entry.

Writes one apology line from an office printer to /output/entry.txt.
The line must be 1-120 characters of UTF-8 text, not only whitespace.
"""

import os

LINE = "I'm sorry for the 200 copies. You clicked Print once; I heard a cry for help."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate self-check: the entry must be 1-120 characters, not only whitespace.
    if not (1 <= len(LINE) <= 120 and LINE.strip()):
        raise ValueError("entry line fails the 1-120 character gate: %r" % LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
