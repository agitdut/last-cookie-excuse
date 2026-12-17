#!/usr/bin/env python3
"""Write one line: an excuse for eating the last Christmas cookie.

The entry is a single tight line: a setup everyone at a family
table recognises (the last cookie nobody wants to claim) and a
punchline that reframes eating it as keeping the peace. It stays
well inside the 120-character cap.
"""

import os
import sys

ENTRY = (
    "It was eat the last cookie or watch Dad pretend he didn't "
    "want it for three days. I chose peace."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    line.encode("utf-8")  # must be valid UTF-8 text


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
