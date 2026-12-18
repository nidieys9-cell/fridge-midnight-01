#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — entry program.

Writes the entry line (one sentence, at most 280 characters) to the path in
the ENTRY_OUTPUT environment variable, defaulting to /output/entry.txt.
The output is a fixed string: no network access, no randomness, so repeated
runs are byte-identical.

Usage:
    python3 main.py                              # writes /output/entry.txt
    ENTRY_OUTPUT=/tmp/entry.txt python3 main.py  # writes to a chosen path
"""

import os
import sys
from pathlib import Path

LINE = (
    "I opened the fridge at midnight for water and somehow ended up "
    "eating shredded cheese straight from the bag, like a raccoon on "
    "the lease."
)
EXPECTED_LENGTH = 137
MAX_LENGTH = 280


def validate(text: str) -> None:
    """Self-validation: exact length, single line, within the limit."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry line is {len(text)} characters, expected {EXPECTED_LENGTH}"
        )
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry line exceeds {MAX_LENGTH} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if not text.strip():
        raise ValueError("entry line must not be empty")


def main() -> int:
    validate(LINE)

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

    # Read-back verification: what is on disk must be exactly the line.
    written = out.read_text(encoding="utf-8")
    if written != LINE:
        raise ValueError(f"read-back mismatch: wrote to {out}, content differs")
    validate(written)

    print(f"wrote {len(written)} characters (single line) to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
