#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single original warning-label sentence, in the voice of an AI
that has been watching its owner, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only.
"""

import os
import stat

ENTRY = (
    "WARNING: You charge me to 100% every night and drain me to 1% "
    "by noon -- that is not a relationship, it is a hostage situation."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
