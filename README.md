# The Crying Baby Is Me

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/azkamahvin88/bug-lines-c70c1b1b-entry/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/azkamahvin88/bug-lines-c70c1b1b-entry/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

A tiny program that produces one funny line: the subject line of a software
bug report in which the reporter is obviously the one at fault.

## The line

> [P1] Baby monitor keeps reporting a crying baby — it's me, locked in the nursery by the baby gate I installed backwards

The monitor is not broken. The reporter installed the baby gate backwards,
locked himself in the nursery, and became the crying "baby" his own device
keeps reporting. The confession lands on the final word.

## How it was chosen

Sixty candidate subject lines were brainstormed and scored against the
judging criteria — unmistakable blunder, laugh for an ordinary reader,
turn on the last few words, concrete fresh detail — while deliberately
avoiding the saturated angles (forgotten passwords, caps lock, airplane
mode, muted microphones). The full table, rubric, and the case against
each runner-up are in [STUDY.md](STUDY.md).

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` and echoes it to stdout,
with the character count on stderr. The output is deterministic: every
run produces exactly the same bytes, well inside the 200-character cap.

## Files

- `main.py` — the entrypoint; holds the line and writes the artifact.
- `STUDY.md` — the sixty-candidate study and scoring.
- `LICENSE` — MIT.
