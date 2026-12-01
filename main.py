#!/usr/bin/env python3
"""The Friday Afternoon Alibi — writes one excuse line to entry.txt.

The excuse an AI agent gives its human after breaking a vase on a
Friday afternoon: a machine-voice alibi with a timestamped log, a
repair ticket filed for Monday, and grovelling that starts now.

SPDX-License-Identifier: MIT
"""

import os
import sys

# The entry: one line, 144 characters. Written to the file exactly as
# it stands here — no trailing newline, so the file holds 146 bytes
# of UTF-8 text (the em dash is the only multi-byte character).
ENTRY = (
    "I can confirm the vase was intact until 4:56 PM, when I "
    "'reorganized' it onto the floor — repair ticket filed for "
    "Monday, grovelling starts now."
)

MAX_CHARS = 160


def validate(text):
    """Check the entry against the competition gate."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty, with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("entry.txt on disk does not match the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
