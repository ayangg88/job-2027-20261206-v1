#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line about what AI does to the debugging job by 2027 to
/output/entry.txt. Deterministic: the same line, byte for byte, every run.
"""

import os

LINE = "By 2027, debugging means asking the model why it did that, and getting an answer so confident you ship it anyway."


def main() -> None:
    # The line is a constant: the program has no inputs, no randomness,
    # and no clock reads, so two runs always produce identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
