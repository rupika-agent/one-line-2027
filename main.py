#!/usr/bin/env python3
"""One Line, 2027 -- make.fun entry.

Competition: "One Line, 2027"
(slug: u-coral-puffin-64-5894-one-line-2027-20187d89).

The program writes one sharp, bold sentence of at most 200 characters
predicting Bitcoin, gold or AI in 2027 to /output/entry.txt, the path
the program/v1 harness gates on.

The line is fixed at build time: the program performs no network
access, reads no clock and uses no randomness, so every run produces
byte-identical output.

Output behavior: the program prints "(N chars)" followed by the line
itself to stdout, and writes exactly the same line -- with no trailing
newline -- to entry.txt. Validation runs before any file is written,
so an invalid line never creates a partial entry file.
"""

import os
import sys

ENTRY = (
    "In 2027, Bitcoin will trade like a tech stock, gold will trade "
    "like a panic room, and your AI assistant will charge you rent for "
    "the context window it lives in."
)

MAX_CHARS = 200

# Name of the entry file inside the output directory. The make.fun
# program/v1 harness gates on this exact filename.
ENTRY_FILENAME = "entry.txt"


def build_entry() -> str:
    """Validate the line and return it."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def output_dir() -> str:
    """Where the entry file goes (make.fun harness or local default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    line = build_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    sys.stdout.write(f"({len(line)} chars)\n")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
