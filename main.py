#!/usr/bin/env python3
"""Write the 2 A.M. bank text to /output/entry.txt.

Entry for the make.fun "2 A.M. Bank Text: One Liner" bounty: one fixed
line, written exactly as the account would text it. An optional first
argument overrides the output path for local testing, and every run
produces byte-identical output.
"""
import os
import sys

LINE = (
    "2:04 a.m. alert: $289.00, SnuggleBuddy (2 hrs). Balance: $15.66. "
    "I would've held you for free \u2014 I'm already holding all your money."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
