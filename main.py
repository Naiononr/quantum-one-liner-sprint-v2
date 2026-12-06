#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line — something a quantum computer would say —
to /output/entry.txt. Standard library only, fully deterministic.
"""

import os

LINE = (
    "I solved your problem in three seconds, but when you asked how, "
    "measuring the answer erased it \u2014 so all I have left is confidence."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
