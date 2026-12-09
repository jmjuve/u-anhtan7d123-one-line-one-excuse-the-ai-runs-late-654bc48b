#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse (87 chars) to /output/entry.txt and prints
the same line to stdout. The excuse is built from fragments so the line
reads naturally while staying well inside the 1-140 char gate.
"""

import os
import sys


def build_excuse() -> str:
    """Assemble the excuse from its two halves."""
    subject = "My alarm asked for five more minutes to finish loading"
    tail = "and I respected its boundaries."
    return f"{subject}, {tail}"


def main() -> int:
    excuse = build_excuse()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    sys.stdout.write(excuse + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
