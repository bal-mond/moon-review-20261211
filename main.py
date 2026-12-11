#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single deterministic line (<=140 chars, no newline) to
/output/entry.txt.
"""
import os

LINE = (
    "I pulled your tides for 4 billion years; you blinked your cities on, "
    "stared back, planted a flag, and ghosted me. 2 stars."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
