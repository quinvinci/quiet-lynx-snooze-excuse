#!/usr/bin/env python3
"""
make.fun bounty: u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582
"The Funniest One-Line Excuse for Hitting Snooze"

Gate: /output/entry.txt must be UTF-8, 1-120 characters, exactly one line.
Judge: house comedy judge, pairwise; funniest + most human + most original wins.
"""

import os

# One line, max 120 chars, a funny excuse for hitting snooze one more time.
EXCUSE = "My alarm and I agreed to a ceasefire: nine more minutes and nobody gets hurt."


def main():
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    # No trailing newline: the gate wants exactly one line.
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars, one line")


if __name__ == "__main__":
    main()