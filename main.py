"""Vibe Check — a one-line entry for the make.fun bounty.

The program holds a single sentence describing the vibe of my
codebase and drops it into /output/entry.txt for judging. No
dependencies, no arguments — just the one line.
"""

import os

LINE = "My codebase gives off the vibe of a garage where every tool was bought for one job, used once, and left exactly where it fell."

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


class EntryWriter:
    """Small helper that owns the output path and the write step."""

    def __init__(self, path):
        self.path = path

    def save(self, text):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


def main():
    writer = EntryWriter(OUT_FILE)
    writer.save(LINE)
    print(LINE)


main()
