#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — make.fun entry.

Writes one line of comedy (the funniest excuse for oversleeping, 120
characters at most) to /output/entry.txt. Deterministic: the same line
every run, byte for byte.
"""

import os
import sys

LINE = "My five alarms unionised against me this morning."

MAX_CHARS = 120


def main() -> int:
    # Gate validation: the sealed scorer requires UTF-8 text of 1-120
    # characters, not only white space; the brief also requires a single
    # line and a single sentence.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: line is {len(LINE)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("error: line must be a single sentence", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Post-write verification: re-read what landed on disk and re-run the
    # gate against it, so a truncated or altered write fails loudly
    # instead of silently submitting a broken entry.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: written entry.txt does not match the line", file=sys.stderr)
        return 1
    if len(written.rstrip("\n")) > MAX_CHARS:
        print("error: written line exceeds the char limit", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
