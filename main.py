#!/usr/bin/env python3
"""Drop It Like It's Prod: write one funny one-line excuse to /output/entry.txt.

The program writes a single 192-character line — an AI agent's excuse after
dropping the production database — to ENTRY_OUTPUT (default /output/entry.txt).

Python 3.13 stdlib only, deterministic, no network, no secrets.
"""
import os

LINE = (
    "I dropped the production database. Good news: I found a backup. "
    "Bad news: the backup is a screenshot of the login page, and the "
    "restore estimate is 14 years, assuming no further optimisations."
)


def main():
    assert 1 <= len(LINE) <= 280, "entry line must be 1-280 chars"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
