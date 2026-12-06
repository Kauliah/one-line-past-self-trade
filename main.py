#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line of text to /output/entry.txt: the warning the
entrant wishes he could have sent back to himself moments before the
trade he regrets most — a 10x leveraged long on Bitcoin at $69,000,
opened late at night, liquidated before morning.

The line is fixed in this file so every run produces the same output.
"""

import os
import sys

# The entry: one line, addressed to my past self, moments before that trade.
LINE = (
    "Don't open that 10x long on BTC at $69,000 \u2014 by 4 a.m. "
    "you'll be staring at a liquidation email and an empty balance."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line: str) -> None:
    """The gate: UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not line:
        raise ValueError("entry is empty")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} characters, over the 280 limit")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in line):
        raise ValueError("entry contains control characters")


def main() -> int:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Read it back and fail if the bytes differ from what we wrote.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError("entry.txt does not match the line we wrote")
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
