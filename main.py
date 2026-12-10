#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt answering who ships better
everyday apps by the end of 2027, AI agents or humans, and why.

The sentence is sealed in code and checked against the competition gate
before it is written: UTF-8 text of 1-180 characters, not only whitespace,
a single line, no control characters, and a read-back byte-identity check.
"""

import os
import sys

ENTRY = (
    "Humans still ship better everyday apps by the end of 2027, because "
    "agents build exactly what you asked for \u2014 and what you asked for "
    "is almost never what people actually want."
)

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def check_gate(text: str) -> None:
    """Enforce the sealed gate: 1-180 chars, single line, no control chars."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    check_gate(ENTRY)
    data = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Read-back byte-identity check: what landed on disk is exactly ENTRY,
    # and it decodes as UTF-8 and still passes the gate when read back.
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        raise ValueError("read-back mismatch: entry.txt differs from ENTRY")
    check_gate(on_disk.decode("utf-8"))
    print(f"wrote {len(data)} bytes ({len(ENTRY)} chars) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
