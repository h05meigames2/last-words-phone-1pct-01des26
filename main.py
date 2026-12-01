#!/usr/bin/env python3
"""Last Words at 1 Percent - make.fun entry.

Writes one line of last words from a phone at 1% battery to /output/entry.txt.
No network, no input, deterministic: the same line every run.
"""

import os

ENTRY = (
    "I held 1% for twenty minutes out of pure spite. "
    "Now I'm taking your 3 a.m. search history with me — goodbye."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
