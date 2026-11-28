#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji -- sunrise over the sea, the first morning
of the trip of a lifetime -- to /output/entry.txt and prints it.
Standard library only; deterministic: every run writes the same bytes.
"""

import os

EMOJI = "\U0001F305"  # SUNRISE OVER SEA


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    print(EMOJI)


if __name__ == "__main__":
    main()
