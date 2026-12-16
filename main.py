#!/usr/bin/env python3
"""Write exactly one line to /output/entry.txt: an excuse for one more snooze."""
import os

EXCUSE = "I hit snooze because my dream had a cliffhanger and I don't abandon a plot that good."
OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    if len(EXCUSE) > 120:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, max 120")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
