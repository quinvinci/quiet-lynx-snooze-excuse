#!/usr/bin/env python3
"""Write one line -- an excuse for hitting snooze again -- to /output/entry.txt."""
from __future__ import annotations

import os
import sys

OUTPUT_DIR = "/output"
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 120

# Rendered as one physical line; the break is only for source readability.
EXCUSE = (
    "My blanket filed an injunction against my feet, and I'm not about to "
    "defy a court order."
)


def validate(text: str) -> str:
    """Reject anything that would break the one-line, <=120-char contract."""
    if not text.strip():
        raise ValueError("excuse must not be empty")
    if any(ch in text for ch in "\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError(f"excuse must be a single line: {text!r}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def write_entry(text: str, path: str = ENTRY_PATH) -> str:
    """Create the output dir if missing, then write UTF-8 with no trailing newline."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main() -> int:
    path = write_entry(validate(EXCUSE))
    print(f"wrote {len(EXCUSE)} chars to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
