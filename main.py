#!/usr/bin/env python3.13
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to /output/entry.txt: the cat's name and
why it is called that. Deterministic, offline, stdlib only.
"""
import sys
from pathlib import Path

ENTRY = "Pesto, because he was found in a basil pot on the balcony and smelled like an Italian restaurant for a week."

MIN_CHARS = 1
MAX_CHARS = 280


def self_check(line: str) -> None:
    """Check the entry against the bounty gate before writing it."""
    if not line:
        raise ValueError("entry is empty")
    if line.strip() == "":
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}")
    line.encode("utf-8")


def main(argv: list[str]) -> int:
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    self_check(ENTRY)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(ENTRY.encode("utf-8"))
    # Read back and verify what was written is exactly the entry.
    written = out.read_bytes().decode("utf-8")
    if written != ENTRY:
        raise ValueError("read-back mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
