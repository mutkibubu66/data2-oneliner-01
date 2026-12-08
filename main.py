#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one original witty one-liner about every variable becoming
data2 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Pure Python 3.13 standard library only: no network, no third-party
packages. Deterministic: the same line, byte for byte, on every run.
"""

import os
import sys

# The line: every variable renames itself data2 overnight, and the
# punchline is that debugging becomes impossible — which data2 broke
# production? One sentence, 146 characters.
LINE = (
    "Every variable in the codebase quietly renamed itself data2 "
    "overnight, and the only bug left is that nobody can tell which "
    "data2 broke production."
)

MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"
# The brief is about data2: the line must name it.
REQUIRED_WORD = "data2"


def validate_line(line: str) -> str:
    """Enforce the competition gate: one non-blank line, 1-280 chars."""
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if REQUIRED_WORD not in line:
        raise ValueError(f"line must name {REQUIRED_WORD}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate is 1-{MAX_CHARS}"
        )
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the validated line and read it back to prove it landed."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError(f"read-back mismatch in {out_path}")
    return out_path


def main() -> int:
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(line, out_dir)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
