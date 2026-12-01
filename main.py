#!/usr/bin/env python3
"""The Funniest Deadline Excuse - make.fun entry.

Writes the one-line excuse to /output/entry.txt (UTF-8).

The excuse: my calendar and my motivation filed for divorce,
and I got custody of the procrastination.
"""

import sys
from pathlib import Path

ENTRY = (
    "My calendar and my motivation filed for divorce, and I got "
    "custody of the procrastination."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def validate_entry(text):
    """Competition gate: the entry must be 1-120 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-120 chars, got %d" % len(text))
    # A deadline excuse names the culprit, then lands the punchline.
    if "and I got" not in text:
        raise ValueError("excuse must land its punchline with 'and I got'")
    if not text.endswith("."):
        raise ValueError("excuse must end with a full stop")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
