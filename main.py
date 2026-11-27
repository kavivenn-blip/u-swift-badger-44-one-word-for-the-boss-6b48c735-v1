#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry (program/v1).

Writes exactly one word describing the entrant's boss to
/output/entry.txt. Deterministic, no network, no dependencies.

The word: nanomanager — a boss who manages at the nano scale, one
level past micromanager. The escalation is the joke: every detail,
checked, measured, and checked again.

Length is checked in code points, matching the brief's 1–30
character gate: Python's len() counts Unicode code points, not
bytes, so the check below measures the word the way the brief does.
The word itself is fixed — ENTRY stays "nanomanager" because the
micro → nano escalation is the entry; changing the word would change
the entry, not fix anything.
"""

import os
import sys

ENTRY = "nanomanager"

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    # len() counts Unicode code points, not bytes — the brief's
    # 1–30 character gate is measured the same way (see G18).
    code_points = len(text)
    if not (1 <= code_points <= 30):
        print(f"entry is {code_points} code points, must be 1-30", file=sys.stderr)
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
