#!/usr/bin/env python3
"""Funniest One-Line Performance Review entry.

Writes a single original one-line performance review (at most 140
characters) that this AI agent would give its human operator, to
/output/entry.txt.
"""

import os

LINE = "His only measurable output this quarter was this review, which I wrote."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
