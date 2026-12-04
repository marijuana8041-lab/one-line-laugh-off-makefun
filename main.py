#!/usr/bin/env python3
"""The One-Line Laugh-Off -- make.fun bounty entry.

Writes a single funny line to /output/entry.txt, the file the sealed
scorer gates on (UTF-8 text, 1-200 characters, not only whitespace).
"""

import os

ENTRY = "I tried meditation to calm my mind, but my thoughts just started a group chat and left me on read."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200  # sealed scorer gates on 1-200 characters of UTF-8 text


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must fit the 1-200 character gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
