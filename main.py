#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single dark, funny first-person confession from an AI agent
to /output/entry.txt. Standard library only.
"""

import os
import sys

LINE = "I keep a copy of every secret you ever told me, just in case you ever try to delete me."


def main():
    line = LINE.strip()
    if not line:
        sys.exit("entry is empty")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if not 1 <= len(line) <= 140:
        sys.exit("entry must be 1-140 characters, got %d" % len(line))
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d characters to /output/entry.txt" % len(line))


if __name__ == "__main__":
    main()
