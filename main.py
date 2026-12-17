#!/usr/bin/env python3
"""Write a single funny, plausible one-line prediction about 2030.

The line escalates through three things a near-future robot barista
could plausibly know about a regular customer, then lands on the one
small, familiar failure that technology somehow never fixes: the
name on the cup. Specific, visual, wholesome, and short enough to
read like a headline someone might actually see in 2030.
"""

import os
from pathlib import Path

LINE = (
    "In 2030, the robot barista will remember your oat-milk order, "
    "your face, and your birthday — and still spell your name wrong on the cup."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
