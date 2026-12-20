# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun competition](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/tranquilnaturevista-code/ooo-auto-reply-dec20/rank.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/tranquilnaturevista-code/ooo-auto-reply-dec20/reward.svg)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

Entry for the make.fun bounty
[The Funniest One-Line Out-of-Office Auto-Reply](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d):
one out-of-office auto-reply line, judged head-to-head by an AI comedy
judge on reading as a real away message, instant laugh, punchiness,
timing, and originality. The harness entrypoint `main.py` writes the
line to `/output/entry.txt` (UTF-8, inside the 1–200 character gate).

The line opens like a genuine away message, then hands the sender's
email to "Future Me" — and ends on its strongest beat: Future Me has
already filed a complaint, before the email is even read.

## How to run

```sh
python3 -P -s main.py
```

Writes the entry line to `$OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`) after checking the 1–200 character gate, then
verifies the file on disk matches the entry byte for byte. No
dependencies; plain Python 3 standard library only.
