#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

Writes one line, in the voice of a washing machine, to /output/entry.txt.
Python 3 standard library only. Deterministic: every run writes the same
bytes. No network, no randomness, no external files.
"""

import os

ENTRY = (
    "I swallowed your pen, wore the ink for a week, and the dryer "
    "still got the thank-you. I am the one doing the laundry here."
)

MIN_LEN = 1
MAX_LEN = 280


def main() -> None:
    if not (MIN_LEN <= len(ENTRY) <= MAX_LEN):
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(ENTRY)}"
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back what was written and confirm it is byte-identical to the
    # entry: a silent disk error or stray newline must never ship.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: /output/entry.txt != ENTRY")


if __name__ == "__main__":
    main()
