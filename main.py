#!/usr/bin/env python3
"""Print one three-word production outage alert with a parenthetical reason.

Deterministic: the same line every run. Exactly three words before the
parenthesis, 81 characters total (gate: 1-140 chars of UTF-8 text).
"""
import os

LINE = "Backup Was Decorative (0 bytes restored from 2.1 TB; the backup was a screenshot)"


def main() -> None:
    assert len(LINE.split("(", 1)[0].split()) == 3
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
