#!/usr/bin/env python3
"""The funniest one-line text from your cat at 3 A.M.

Writes exactly one line (max 120 characters) to /output/entry.txt.
"""
import os

LINE = "u up? the fridge just hummed at me, so i hummed back, and now we're engaged. you have until sunrise to move out."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
