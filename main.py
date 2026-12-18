#!/usr/bin/env python3
"""Write one funny excuse for being late to work to /output/entry.txt."""

import os

LINE = (
    "My alarm chose silence, my keys hid in yesterday's jeans, "
    "and my cat sat on my shoes like it was paying rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
