#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — a dog's complaint about its human.

The line: the dog complains that its human locks the bathroom door, as if
the dog had not already heard him singing to the shampoo bottle.
"""

import os

ENTRY = (
    "He started locking the bathroom door, like I haven't already heard him "
    "sing to the shampoo bottle."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
