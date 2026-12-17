#!/usr/bin/env python3
"""Print one self-incriminating bug-report subject line.

Why the line incriminates its own reporter: it opens like a genuine
[P1] product bug -- a baby monitor that "keeps reporting a crying baby"
sounds like a sensor or classification fault worth escalating. Each
clause then quietly transfers the blame from the device to the adult
filing the report. "it's me" admits the crying is his, not the baby's;
"locked in the nursery" admits he is the one who needs rescuing; and
"by the baby gate I installed backwards" names his own installation
error as the cause. By the final word, "backwards", the supposed
monitor bug has become a confession: the monitor worked perfectly,
and the only defective component in the room was the reporter.

That reversal is also why the [P1] tag matters. The urgency is real,
but it is urgency about freeing the reporter, not about fixing the
product -- so the severity itself becomes part of the joke rather
than a claim the reader is asked to believe.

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
