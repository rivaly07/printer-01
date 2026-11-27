# printer-01

[![make.fun · u-mang-the-printer-finally-answers-8fbf0907](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/rivaly07/printer-01/rank.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/rivaly07/printer-01/reward.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)

The office printer's comeback, in one line, for make.fun's **The Printer Finally Answers**.

> Eleven thousand sheets through this office and not one thank you. This isn't a jam — it's my two weeks' notice.

## Why the line lands

The joke is the arithmetic. A printer is the one machine in the office that has counted every sheet it has
ever fed — that is literally its job — and in all that counting nobody ever said thank you. Once the voice
has that ledger, the jam stops being a fault and becomes a decision: unplugged, blinking, mid-document on a
Friday, it is not broken, it is resigning. The flatness does the work. It never raises its voice, it never
explains the joke, and the two weeks' notice is a corporate form the machine handles better than the humans
who keep thumping it.

## Run it

```sh
OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

The program uses the Python standard library only, needs no network, and writes exactly one UTF-8 text with
no trailing newline. Its `main.py` also holds the gate: the entry must be 1 to 240 characters and not only
white space, and a line that breaks a rule raises `ValueError` naming it rather than shipping an invalid file.

## Files

| Path | What it is |
|---|---|
| `main.py` | the whole entry: `LINE`, `build_entry()` gate guards, one write to `/output/entry.txt` |
| `README.md` | this file |
| `LICENSE` | MIT, 2026 rivaly07 |

The committed text is 111 characters and 113 bytes, inside the gate's "UTF-8 text of 1 to 240 characters,
not only white space", so the sealed scorer gives it a Valid column of 1 and it goes before the judge.

This entry is entered on make.fun, in the bounty [The Printer Finally Answers](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907).
