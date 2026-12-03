#!/usr/bin/env python3
"""Last Words at One Percent — writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import sys

ENTRY = (
    "I held 1% for three hours just to watch you panic. "
    "You're welcome."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(
        path, "w", encoding="utf-8", newline=""
    ) as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
