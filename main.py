#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes one pitch line to /output/entry.txt.

The line (138 characters):
  THE LAUNDROMAT: run a laundromat where washing a coat washes its
  memories — fold them neatly, or the owner returns and finds nothing left.

Deterministic: the same bytes on every run. No network, no dependencies,
no environment reads, no files outside this repository.
"""

import os

LINE = "THE LAUNDROMAT: run a laundromat where washing a coat washes its memories \u2014 fold them neatly, or the owner returns and finds nothing left."

# Sealed gate for this bounty (RULES.txt): /output/entry.txt is UTF-8 text
# of 1 to 140 characters, not only white space. Measured in code points.
MAX_CHARS = 140
MIN_CHARS = 1

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, same rule as the sealed scorer: 1 to 140 characters.
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise SystemExit("line is %d characters, outside the 1-140 gate" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
