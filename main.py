#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original late-for-work excuse, one line, to
/output/entry.txt. No input is read, no network is used.
"""

import os

ENTRY = "Sorry I'm late \u2014 my smartwatch declared today a rest day and locked my front door for my own good."

# Validation gate: the scorer only accepts 1-120 non-blank UTF-8 chars.
assert 1 <= len(ENTRY) <= 120 and ENTRY.strip(), "entry fails the 1-120 char gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back: refuse to report success unless the file holds exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("written entry does not match ENTRY")


if __name__ == "__main__":
    main()
