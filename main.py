#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift.

Writes one funny line in English, in Santa's own voice, to /output/entry.txt.
"""

import os

ENTRY = (
    "Kid, your handwriting's worse than a blizzard - "
    "I read 'bicycle' as 'buffet voucher,' "
    "so I brought you lunch instead of wheels. "
    "Just don't try riding the gravy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
