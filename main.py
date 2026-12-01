#!/usr/bin/env python3
"""Writes the one-line programmer horoscope to /output/entry.txt."""
import os

ENTRY = "Capricorn: This week you will bravely deploy on Friday and spend the weekend learning what rollback really means."


def main() -> None:
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
