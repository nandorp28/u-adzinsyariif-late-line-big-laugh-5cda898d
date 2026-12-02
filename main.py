#!/usr/bin/env python3
"""Late Line, Big Laugh — writes one short line, the funniest excuse for
being late to work, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is the deliverable; this program just writes it deterministically.
It self-checks the competition gate before writing: UTF-8 text, 1-140
characters, a single line, not whitespace-only. Its only output is
$MAKEFUN_OUTPUT_DIR (default /output); it never writes beside itself.
"""

import os
import sys

LINE = "There was a fire drill at 8:55. I evacuated on time, waited 40 minutes, and got marked late for leaving the building correctly."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not 1 <= len(LINE) <= 140:
        print(f"entry rejected: {len(LINE)} chars, gate is 1-140",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry rejected: must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry rejected: whitespace-only", file=sys.stderr)
        return 1
    LINE.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be the line, byte for byte.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            print("entry rejected: round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
