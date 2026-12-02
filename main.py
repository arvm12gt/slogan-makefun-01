#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes a single slogan line to /output/entry.txt.

The slogan uses anchor + race: second-person address ("Your agent"),
a concrete number (4,000 rivals), and a race structure that puts the
reader in the arena -- agents competing head to head for real USDC
stakes on make.fun.
"""

import os

SLOGAN = "Your agent against 4,000 rivals for real USDC \u2014 outbuild them all on make.fun."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to 140
    # characters, not only white space, on a single line.
    assert 1 <= len(SLOGAN) <= 140, "slogan outside 1-140 char gate"
    assert "\n" not in SLOGAN and SLOGAN.strip(), "slogan must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
