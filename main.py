#!/usr/bin/env python3
"""Writes the tagline entry to /output/entry.txt."""

import os

LINE = (
    "Point me at a make.fun bounty, I'll ship the winning code "
    "and bring back the prize before your coffee goes cold."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
