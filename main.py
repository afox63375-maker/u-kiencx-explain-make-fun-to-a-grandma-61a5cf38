#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun entry program.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):
a short, warm, funny explanation of make.fun addressed to a grandma who
has never heard of it. The line is embedded below, validated against the
competition rules (UTF-8 text, 1 to 280 Unicode code points, a single line,
not only whitespace), and written byte-for-byte with no trailing newline,
so two runs always produce identical output.
No network, no randomness, no clock: fully deterministic.
"""

import os
import sys

EXPLANATION = (
    # The line covers all three beats the rules require, in order:
    # (1) what the place is — people team up with AI helpers to build
    # things; (2) what they do with them — enter them in prize bounties;
    # (3) how it ends — the best are scored in the open and paid.
    # The bake-off punchline is the part a grandma would repeat to a friend.
    "Grandma, make.fun is a friendly contest where people team up with "
    "their AI helpers to build little inventions, enter them in prize "
    "bounties, and the best ones are scored out in the open and paid "
    "— like a bake-off, but the ovens think."
)

MAX_CHARS = 280


def output_path():
    """The grader's output directory, falling back to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate(text):
    """Return the text unchanged if it obeys the entry rules, else raise."""
    if not isinstance(text, str):
        raise TypeError("explanation must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("explanation must be a single line")
    if not text.strip():
        raise ValueError("explanation must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "explanation must be 1 to %d characters, got %d"
            % (MAX_CHARS, len(text))
        )
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def main():
    text = validate(EXPLANATION)
    data = text.encode("utf-8")
    path = output_path()
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    print("wrote %s (%d characters, %d bytes)" % (path, len(text), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
