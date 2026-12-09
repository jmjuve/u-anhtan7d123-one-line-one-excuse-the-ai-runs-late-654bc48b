#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Prints (and writes to /output/entry.txt) a single-line excuse an AI
assistant offers for being late to work.
"""

import os

ENTRY = "My alarm asked for five more minutes to finish loading, and I respected its boundaries."


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
