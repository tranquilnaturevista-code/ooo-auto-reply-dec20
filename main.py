#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply - entry program.

Writes one out-of-office auto-reply line to /output/entry.txt for the
house judge. The gate is UTF-8 text of 1-200 characters, not only
whitespace.

The line opens like a genuine away message ("I'm out until Monday"),
then hands the sender's email to "Future Me" - and lands on its
strongest beat: Future Me has already filed a complaint, before the
email has even been read. Short setup, one turn, punchline last.
"""

import os
import sys

ENTRY = (
    "I'm out until Monday, so your email is now Future Me's problem "
    "— and Future Me has already filed a complaint."
)


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 200:
        print("entry fails the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(path, "rb") as handle:
        if handle.read() != ENTRY.encode("utf-8"):
            print("entry on disk differs from ENTRY", file=sys.stderr)
            return 1
    print("Wrote entry.txt: %d characters" % len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
