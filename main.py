#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse for Being Late.

Writes one funny, human, original one-line excuse for being late, in 120
characters or less. The line is the winner of 7 candidates scored against
the judge rubric in CANDIDATES.md (24/25): three alarms that conspired, and
a narrator who respects the teamwork.
"""

import os

LINE = "I set three alarms. All three of them conspired to let me sleep in, and I respect the teamwork."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
