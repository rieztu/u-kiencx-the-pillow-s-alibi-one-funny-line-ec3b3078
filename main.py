#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Writes one funny line (at most 160 characters), spoken by a pillow
defending itself for making its owner late, to entry.txt in the
output directory.
"""

import os

ENTRY = (
    "In my defense, I'm just feathers in a pillowcase: you hit snooze "
    "six times, then blamed the only witness with no arms."
)


def main() -> None:
    assert len(ENTRY) <= 160, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
