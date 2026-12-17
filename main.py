#!/usr/bin/env python3
"""Print one self-incriminating bug-report subject line.

The line was chosen from sixty scored candidates; see STUDY.md for the
full brainstorm, the rubric, and why this one won. The program writes the
line to /output/entry.txt (the graded artifact) and echoes it to stdout.
It is deterministic: every run produces exactly the same bytes.
"""

import os
import sys

# The winning subject line. The reporter installed the baby gate
# backwards, locked himself in the nursery, and is now the crying
# "baby" his own monitor keeps reporting. The confession lands on the
# final word.
LINE = (
    "[P1] Baby monitor keeps reporting a crying baby — it's me, "
    "locked in the nursery by the baby gate I installed backwards"
)

# The gate accepts UTF-8 text of 1 to 200 characters.
MAX_CHARS = 200

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} characters; cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("line must be a single non-empty line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(LINE)
    print(f"({len(LINE)} characters, cap {MAX_CHARS})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
