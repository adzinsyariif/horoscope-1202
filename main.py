#!/usr/bin/env python3
"""Writes the one-line programmer horoscope to /output/entry.txt."""
import os

ENTRY = "Scorpio: Venus enters your standup; you will say almost done with such confidence the ticket starts believing you."


def main() -> None:
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
