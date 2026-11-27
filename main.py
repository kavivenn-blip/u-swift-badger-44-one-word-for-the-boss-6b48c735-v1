#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry (program/v1).

Writes exactly one word describing the entrant's boss to
/output/entry.txt. Deterministic, no network, no dependencies.

The word: nanomanager — a boss who manages at the nano scale, one
level past micromanager. The escalation is the joke: every detail,
checked, measured, and checked again.
"""

import os
import sys

ENTRY = "nanomanager"

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 30):
        print(f"entry is {len(text)} characters, must be 1-30", file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
