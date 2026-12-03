#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original late-for-work excuse, one line, to
/output/entry.txt. No input is read, no network is used.
"""

import os

ENTRY = "Sorry I'm late \u2014 my smartwatch declared today a rest day and locked my front door for my own good."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
