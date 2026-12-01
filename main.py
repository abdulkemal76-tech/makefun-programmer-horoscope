#!/usr/bin/env python3
"""Write the final horoscope line to /output/entry.txt.

The line is a one-line programmer horoscope: a Virgo forecast about a
flaky test that only ever fails on Tuesdays deciding, for once, to fail
on a Wednesday instead. It is kept as a single literal so the graded
output is byte-for-byte the line the judge reads.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Virgo: on Tuesday the test that only fails on Tuesdays will fail "
    "on a Wednesday, just to remind you it makes the rules now."
)

MAX_CHARS = 159
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the entry text, rejecting anything the gate would refuse."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, over the {MAX_CHARS} limit")
    return cleaned


def main() -> None:
    text = validate(LINE)
    # The grader reads /output/entry.txt; an explicit path (argv or the
    # ENTRY_OUTPUT env var) only exists so the program can be run locally.
    target = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    # Read it back: the graded file must be byte-for-byte the validated line.
    written = out.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch in entry.txt"
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
