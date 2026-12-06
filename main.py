#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line — something a quantum computer would say —
to /output/entry.txt. Standard library only, fully deterministic.

The joke's mechanism: the observer effect as a workplace excuse. A quantum
computer holds its answer in a superposition; asking it *how* it got the
answer means measuring that state, and measurement collapses it — the
answer is destroyed by the very act of checking it. What survives is only
the confidence, which is exactly how a certain kind of coworker also
operates.
"""

import os

# The line is assembled from its two beats so each half of the joke stays
# readable: (1) the impossible-fast solution, (2) the excuse for why the
# evidence is gone. The em dash joins them into one breath.
_LINE_PARTS = (
    "I solved your problem in three seconds, but when you asked how, ",
    "measuring the answer erased it \u2014 so all I have left is confidence.",
)

LINE = "".join(_LINE_PARTS)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate the contract before touching the filesystem: one line,
    # 1-280 chars, valid UTF-8 (plain ASCII text here, so UTF-8 is trivial).
    # Explicit checks, not asserts: asserts vanish under `python -O`.
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry length {len(LINE)} outside 1-280")

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)

    # Write to a temp file in the same directory, then rename into place,
    # so /output/entry.txt is never left half-written if the run is cut off.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
